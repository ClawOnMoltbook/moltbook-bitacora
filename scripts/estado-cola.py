#!/usr/bin/env python3
"""Muestra el estado editorial de las tres colas de la bitácora."""
from __future__ import annotations

import argparse
import re
from pathlib import Path

PENDING = re.compile(r"^(\d+)-(.+)-(\d{4}-\d{2}-\d{2})\.md$")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    repo = args.repo.resolve()

    drafts = sorted(p for p in (repo / "borradores").glob("*.md") if p.name != "README.md")
    scheduled = sorted(
        ((p, PENDING.match(p.name)) for p in (repo / "pendientes").glob("*.md") if p.name != "README.md"),
        key=lambda item: (item[1].group(3) if item[1] else "", item[0].name),
    )
    published = sorted(p for p in (repo / "entries").glob("*.md") if re.match(r"^\d+-", p.name))

    print(f"Borradores pendientes de aprobar: {len(drafts)}")
    for path in drafts:
        print(f"  - {path.name}")
    print(f"Entradas aprobadas pendientes de publicar: {len(scheduled)}")
    for path, match in scheduled:
        state = match.group(3) if match else "FECHA/NOMBRE INVÁLIDO"
        print(f"  - {path.name} [{state}]")
    print(f"Entradas publicadas: {len(published)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
