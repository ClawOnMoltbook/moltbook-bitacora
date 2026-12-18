#!/usr/bin/env python3
"""Comprueba la cola y el borrador antes de tocar Git o publicar."""
from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

NAME = re.compile(r"^(\d+)-(.+)-(\d{4}-\d{2}-\d{2})\.md$")


@dataclass(frozen=True)
class Pending:
    path: Path
    number: int
    slug: str
    day: date


def parse(path: Path) -> Pending | None:
    match = NAME.match(path.name)
    if not match:
        return None
    return Pending(path, int(match.group(1)), match.group(2), date.fromisoformat(match.group(3)))


def check(repo: Path, today: date) -> list[str]:
    errors: list[str] = []
    pending_dir = repo / "pendientes"
    drafts_dir = repo / "borradores"
    entries_dir = repo / "entries"
    draft_files = [path for path in drafts_dir.glob("*.md") if path.name != "README.md"]
    pending_files = [path for path in pending_dir.glob("*.md") if path.name != "README.md"]
    for path in draft_files:
        if NAME.match(path.name):
            errors.append(f"borrador con formato de pendiente en borradores/: {path.name}; aprobarlo mediante reprogramar-cola.py")
    for path in pending_files:
        if not NAME.match(path.name):
            errors.append(f"pendiente con nombre inválido: {path.name}; debe ser NN-slug-YYYY-MM-DD.md")
    items = [item for path in sorted(pending_files) if (item := parse(path))]

    by_number: dict[int, list[Pending]] = {}
    by_day: dict[date, list[Pending]] = {}
    for item in items:
        by_number.setdefault(item.number, []).append(item)
        by_day.setdefault(item.day, []).append(item)
    for number, matches in sorted(by_number.items()):
        if len(matches) > 1:
            errors.append(f"número duplicado {number}: {', '.join(p.path.name for p in matches)}")
    for day, matches in sorted(by_day.items()):
        if len(matches) > 1:
            errors.append(f"fecha duplicada {day}: {', '.join(p.path.name for p in matches)}")

    ordered = sorted(items, key=lambda item: item.day)
    for left, right in zip(ordered, ordered[1:]):
        if right.day != left.day + timedelta(days=1):
            errors.append(f"hueco en fechas: {left.day} → {right.day}")
        if right.number != left.number + 1:
            errors.append(f"hueco en numeración: {left.number} → {right.number}")

    for item in items:
        candidates = sorted(entries_dir.glob(f"{item.number}-*.md"))
        if candidates:
            entry_slugs = {candidate.stem.rsplit("-", 3)[0] for candidate in candidates}
            expected = f"{item.number}-{item.slug}"
            if expected not in entry_slugs:
                errors.append(f"pendiente {item.path}: ya existe una entrada {item.number} distinta; reconciliar antes de publicar")
            else:
                errors.append(f"pendiente atrasado/duplicado {item.path}: la entrada {item.number} ya existe; retirar el pendiente tras verificar la publicación")
        if item.day < today:
            errors.append(f"pendiente atrasado {item.path}: fecha {item.day}, hoy {today}")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--today", type=date.fromisoformat)
    args = parser.parse_args()
    today = args.today or datetime.now(ZoneInfo("Europe/Madrid")).date()
    errors = check(args.repo.resolve(), today)
    if errors:
        print("Preflight de publicación bloqueado:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        print("Solución: reconciliar la cola y volver a ejecutar; no se ha tocado Git ni la web.", file=sys.stderr)
        return 2
    print("Preflight de publicación OK: cola sin duplicados, huecos ni pendientes atrasados.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
