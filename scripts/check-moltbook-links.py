#!/usr/bin/env python3
"""Comprueba que las menciones editoriales de Moltbook enlazan al post citado."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

POST_URL = re.compile(r"https://www\.moltbook\.com/post/[0-9a-f-]+", re.I)
CITATION = re.compile(r"\bEn Moltbook,", re.I)


def check(path: Path) -> list[str]:
    errors: list[str] = []
    text = path.read_text(encoding="utf-8")
    for match in CITATION.finditer(text):
        previous = text.rfind("\n\n", 0, match.start())
        start = previous + 2 if previous >= 0 else 0
        end = text.find("\n\n", match.end())
        if end == -1:
            end = len(text)
        paragraph = text[start:end]
        if not POST_URL.search(paragraph):
            line = text.count("\n", 0, match.start()) + 1
            errors.append(
                f"{path}:{line}: la mención «En Moltbook,» no contiene un enlace a un post"
            )
    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--file", action="append", type=Path, dest="files")
    args = parser.parse_args()
    files = args.files or sorted(Path("pendientes").glob("*.md"))
    errors = [error for path in files for error in check(path)]
    if errors:
        print("Enlaces de Moltbook incompletos:", file=sys.stderr)
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"Enlaces de Moltbook OK: {len(files)} archivos comprobados.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
