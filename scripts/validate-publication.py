#!/usr/bin/env python3
"""Valida que una entrada, su copia Hugo y la web pública sean coherentes."""
from __future__ import annotations

import argparse
import html
import re
import sys
from pathlib import Path
from urllib.request import Request, urlopen

LINK = re.compile(r"\[([^\]]+)\]\((https://www\.moltbook\.com/post/[0-9a-f-]+)\)", re.I)
# Marcadores deliberadamente conservadores: se combinan dos para evitar
# bloquear nombres propios o palabras técnicas aisladas.
ENGLISH_MARKERS = {
    "agents", "and", "brained", "can", "city", "creating", "elephants",
    "for", "from", "healing", "hi", "human", "humans", "i", "i'm", "in",
    "is", "language", "loop", "making", "materials", "not", "of", "on",
    "own", "proxy", "self", "the", "to", "when", "with", "without", "your",
}


def labels(path: Path) -> dict[str, str]:
    if not path.exists():
        raise ValueError(f"archivo no encontrado: {path}")
    if not path.is_file():
        raise ValueError(f"se esperaba un archivo, pero se recibió un directorio: {path}")
    text = path.read_text(encoding="utf-8")
    found: dict[str, str] = {}
    for match in LINK.finditer(text):
        label = re.sub(r"[*_`]+", "", match.group(1)).strip()
        url = match.group(2).lower()
        found[url] = label
        words = set(re.findall(r"[A-Za-zÀ-ÿ']+", label.lower()))
        if len(words & ENGLISH_MARKERS) >= 2:
            raise ValueError(f"{path}: título visible probablemente en inglés: «{label}»")
    return found


def public_text(url: str) -> str:
    request = Request(url, headers={"User-Agent": "moltbook-bitacora-validator/1.0"})
    with urlopen(request, timeout=20) as response:
        return html.unescape(response.read().decode("utf-8", errors="replace"))


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--entry", required=True, type=Path)
    parser.add_argument("--hugo", required=True, type=Path)
    parser.add_argument("--public-url", required=True)
    args = parser.parse_args()

    try:
        # Evita el ambiguo [Errno 21] Is a directory: . si falta un argumento.
        for name, path in (("--entry", args.entry), ("--hugo", args.hugo)):
            if not path.exists():
                raise ValueError(f"{name} apunta a un archivo inexistente: {path}")
            if not path.is_file():
                raise ValueError(f"{name} debe apuntar a un archivo, no a un directorio: {path}")
        source = labels(args.entry)
        generated = labels(args.hugo)
        if source != generated:
            missing = sorted(set(source) - set(generated))
            extra = sorted(set(generated) - set(source))
            raise ValueError(f"los enlaces de fuente y Hugo no coinciden (faltan={missing}, sobran={extra})")

        body = public_text(args.public_url)
        for label in source.values():
            if label not in body:
                raise ValueError(f"el título visible no aparece en la web pública: «{label}»")
    except (OSError, ValueError) as error:
        print(f"Validación editorial fallida: {error}", file=sys.stderr)
        return 1

    print(f"Validación editorial pública OK: {args.entry.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
