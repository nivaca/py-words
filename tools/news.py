#!/usr/bin/env python3
"""Copia las notas de las versiones de cada README (su sección "Version" o
"Versiones") en data/news/, de donde las lee Ayuda > Novedades.  Se corre
después de escribir las notas de una versión nueva:

    python3 tools/news.py [--check]

Con --check no escribe nada: dice qué copias se quedaron atrás y termina
con 1 si alguna lo está.
"""

from __future__ import annotations

import argparse
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

import news  # noqa: E402


def wanted() -> dict[str, str]:
    """{path in data/news/: the notes it should hold}."""
    out = {}
    for code, (readme, title) in news.READMES.items():
        with open(os.path.join(ROOT, readme), encoding='utf-8') as f:
            out[news.path(code)] = news.section(f.read(), title)
    return out


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    parser.add_argument('--check', action='store_true',
                        help='only say which copies are out of date')
    args = parser.parse_args(argv)
    stale = []
    for path, text in wanted().items():
        try:
            with open(path, encoding='utf-8') as f:
                current = f.read()
        except OSError:
            current = None
        if current == text:
            continue
        stale.append(path)
        if not args.check:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, 'w', encoding='utf-8') as f:
                f.write(text)
            print(f'Wrote {os.path.relpath(path, ROOT)}')
    if args.check:
        for path in stale:
            print(f'Out of date: {os.path.relpath(path, ROOT)}')
        return 1 if stale else 0
    if not stale:
        print('data/news/ is up to date.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
