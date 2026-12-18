#!/usr/bin/env python3
"""Inserta una entrada en la cola y desplaza de forma atómica las siguientes.

Por defecto solo muestra el plan. Añadir --apply para escribir cambios.
"""
from __future__ import annotations

import argparse
import re
import shutil
import tempfile
from dataclasses import dataclass
from datetime import date, timedelta
from pathlib import Path

NAME_RE = re.compile(r"^(\d+)-(.+)-(\d{4}-\d{2}-\d{2})\.md$")
HEAD_RE = re.compile(r"^(##\s+)(\d+)(\.\s+.*)$")
DATE_RE = re.compile(r"^(\[?)(\d{2}/\d{2}/\d{4})(\s+\d{2}:\d{2}\]?)(\s*)$")
INDEX_RE = re.compile(r"^(index_title:\s*[\"']?)(\d+)(\.\s+.*)$", re.M)


@dataclass(frozen=True)
class Pending:
    path: Path
    number: int
    slug: str
    day: date


def parse_pending(path: Path) -> Pending:
    m = NAME_RE.match(path.name)
    if not m:
        raise ValueError(f"Nombre de pendiente inválido: {path.name}")
    return Pending(path, int(m.group(1)), m.group(2), date.fromisoformat(m.group(3)))


def rewrite_text(text: str, old_number: int, new_number: int, old_day: date, new_day: date) -> str:
    lines = text.splitlines(keepends=True)
    seen_heading = False
    seen_date = False
    for i, line in enumerate(lines):
        raw = line.rstrip("\r\n")
        ending = line[len(raw):]
        if not seen_heading:
            m = HEAD_RE.match(raw)
            if m and int(m.group(2)) == old_number:
                lines[i] = f"{m.group(1)}{new_number}{m.group(3)}{ending}"
                seen_heading = True
                continue
        if seen_heading and not seen_date:
            m = DATE_RE.match(raw)
            if m:
                lines[i] = f"{m.group(1)}{new_day:%d/%m/%Y}{m.group(3)}{ending}"
                seen_date = True
                break
    if not seen_heading:
        raise ValueError(f"No se encontró el heading ## {old_number}. en el contenido")
    if not seen_date:
        raise ValueError(f"No se encontró la fecha editorial tras ## {old_number}.")
    text = "".join(lines)
    text = INDEX_RE.sub(lambda m: f"{m.group(1)}{new_number}{m.group(3)}", text, count=1)
    return text


def validate(items: list[Pending]) -> None:
    seen_numbers: set[int] = set()
    seen_days: set[date] = set()
    for item in items:
        if item.number in seen_numbers:
            raise ValueError(f"Número duplicado en cola: {item.number}")
        if item.day in seen_days:
            raise ValueError(f"Fecha duplicada en cola: {item.day}")
        seen_numbers.add(item.number)
        seen_days.add(item.day)
    ordered = sorted(items, key=lambda x: x.day)
    for left, right in zip(ordered, ordered[1:]):
        if right.day != left.day + timedelta(days=1):
            raise ValueError(f"Hueco o salto de fechas: {left.day} → {right.day}")
        if right.number != left.number + 1:
            raise ValueError(f"Hueco o salto de numeración: {left.number} → {right.number}")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--repo", type=Path, default=Path(__file__).resolve().parents[1])
    ap.add_argument("--insert", type=Path, required=True, help="Borrador aprobado que se insertará")
    ap.add_argument("--date", required=True, help="Fecha de publicación YYYY-MM-DD")
    ap.add_argument("--apply", action="store_true", help="Aplicar; sin esto solo muestra el plan")
    args = ap.parse_args()
    repo = args.repo.resolve()
    pending_dir = repo / "pendientes"
    source = args.insert.resolve()
    insert_day = date.fromisoformat(args.date)
    if not source.exists():
        raise SystemExit(f"No existe el borrador: {source}")
    if source.parent == pending_dir:
        raise SystemExit("--insert debe apuntar a borradores/ u otra ruta, no a pendientes/")

    current = [parse_pending(p) for p in pending_dir.glob("*.md") if NAME_RE.match(p.name)]
    validate(current)
    if any(p.day < insert_day for p in current) and insert_day < min(p.day for p in current):
        raise SystemExit("La fecha de inserción no puede quedar antes de una cola ya iniciada sin revisar el calendario")
    if current:
        first_number = min(p.number for p in current)
    else:
        entries = [int(m.group(1)) for p in (repo / "entries").glob("*.md") if (m := re.match(r"^(\d+)-", p.name))]
        first_number = max(entries, default=0) + 1
    insert_number = first_number if not current or insert_day <= min(p.day for p in current) else max(p.number for p in current) + 1

    changes: list[tuple[Path, Path, Pending, int, date]] = []
    for item in current:
        if item.day >= insert_day:
            changes.append((item.path, pending_dir / f"{item.number + 1:02d}-{item.slug}-{item.day + timedelta(days=1):%Y-%m-%d}.md", item, item.number + 1, item.day + timedelta(days=1)))
        else:
            changes.append((item.path, item.path, item, item.number, item.day))
    source_slug = re.sub(r"^\d+-", "", source.stem)
    source_slug = re.sub(r"-\d{4}-\d{2}-\d{2}$", "", source_slug)
    new_source = pending_dir / f"{insert_number:02d}-{source_slug}-{insert_day:%Y-%m-%d}.md"
    print(f"Insertar: {source.name} → {new_source.name}")
    for old, new, item, number, day in sorted(changes, key=lambda x: x[0].name):
        if old != new:
            print(f"Mover: {old.name} → {new.name}")

    if not args.apply:
        print("SIMULACIÓN: no se ha modificado ningún archivo. Usa --apply para aplicar.")
        return

    # Preparar todo en temporales dentro del mismo directorio: los renombrados
    # son reversibles y nunca pisan otro nombre de la cola.
    with tempfile.TemporaryDirectory(prefix="reprogramar-cola-", dir=pending_dir) as tmp:
        tmpdir = Path(tmp)
        staged: list[tuple[Path, Path]] = []
        for old, new, item, number, day in changes:
            staged_path = tmpdir / old.name
            staged_path.write_text(rewrite_text(old.read_text(encoding="utf-8"), item.number, number, item.day, day), encoding="utf-8")
            staged.append((staged_path, new))
        staged_source = tmpdir / "__insert.md"
        source_text = source.read_text(encoding="utf-8")
        # Los borradores pueden no llevar todavía número ni fecha editorial.
        # Normalizarlos aquí evita que una aprobación válida falle antes del
        # renombrado atómico de la cola.
        if not re.search(r"^##\s+\d+\.", source_text, re.M):
            source_text = re.sub(
                r"^##\s+(.*)$",
                lambda m: f"## {insert_number}. {m.group(1)}\n\n{insert_day:%d/%m/%Y} 08:00",
                source_text,
                count=1,
                flags=re.M,
            )
        source_pending = Pending(source, insert_number, source_slug, insert_day)
        staged_source.write_text(rewrite_text(source_text, int(re.search(r"^##\s+(\d+)", source_text, re.M).group(1)), insert_number, insert_day, insert_day), encoding="utf-8")
        for old in pending_dir.glob("*.md"):
            old.unlink()
        for staged_path, target in staged:
            staged_path.replace(target)
        staged_source.replace(new_source)
        # Actualizar enlaces a slugs renumerados en todos los pendientes.
        slug_map = {item.path.stem.rsplit("-", 3)[0]: new.stem.rsplit("-", 3)[0] for old, new, item, _, _ in changes if old != new}
        for path in pending_dir.glob("*.md"):
            text = path.read_text(encoding="utf-8")
            for old_slug, new_slug in slug_map.items():
                text = text.replace(old_slug, new_slug)
            path.write_text(text, encoding="utf-8")
    final = [parse_pending(p) for p in pending_dir.glob("*.md") if NAME_RE.match(p.name)]
    validate(final)
    if source.parent == (repo / "borradores").resolve() and source.exists():
        trash = Path.home() / ".Trash"
        trash.mkdir(parents=True, exist_ok=True)
        target = trash / source.name
        if target.exists():
            target = trash / f"{source.stem}-{date.today():%Y%m%d%H%M%S}{source.suffix}"
        shutil.move(str(source), target)
        print(f"Borrador original movido a la papelera: {target}")
    print(f"Aplicado y validado: {len(final)} pendientes, sin duplicados ni huecos.")


if __name__ == "__main__":
    main()
