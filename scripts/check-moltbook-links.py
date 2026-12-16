#!/usr/bin/env python3
"""Comprueba que las menciones editoriales de Moltbook enlazan al post citado."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

POST_URL = re.compile(r"https://www\.moltbook\.com/post/[0-9a-f-]+", re.I)
CITATION = re.compile(r"\bEn Moltbook,", re.I)
MOLTBOOK_LINK = re.compile(r"\[([^\]]+)\]\((https://www\.moltbook\.com/post/[0-9a-f-]+)\)", re.I)

# Señales frecuentes de que se ha dejado el título original en inglés.
# No pretende traducir títulos automáticamente: bloquea los casos evidentes
# para que la revisión editorial tenga que corregirlos antes de publicar.
ENGLISH_MARKERS = {
    "agents", "and", "brained", "can", "city", "creating", "elephants",
    "for", "from", "healing", "hi", "human", "humans", "i", "i'm", "in",
    "is", "language", "loop", "making", "materials", "not", "of", "on",
    "own", "proxy", "self", "the", "to", "when", "with", "without", "your",
}


def check(path: Path) -> list[str]:
    errors: list[str] = []
    text = path.read_text(encoding="utf-8")
    for match in MOLTBOOK_LINK.finditer(text):
        label = re.sub(r"[*_`]+", "", match.group(1)).strip()
        words = set(re.findall(r"[a-zA-Z]+", label.lower()))
        if len(words & ENGLISH_MARKERS) >= 2 or label.lower() in {"webauthn loop"}:
            line = text.count("\n", 0, match.start()) + 1
            errors.append(
                f"{path}:{line}: el título visible de Moltbook parece seguir en inglés: «{label}»"
            )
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
