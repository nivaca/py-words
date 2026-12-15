"""Las novedades de cada versión, para Ayuda > Novedades de las ventanas.

Son las notas de la sección "Version" de cada README (README.md,
README_es.md, README_la.md), copiadas en data/news/ porque los paquetes
(el RPM, el .deb, el Flatpak...) solo instalan los módulos y data/, no los
README.  tools/news.py las copia de nuevo después de escribir las notas de
una versión, y tests/test_news.py comprueba que no se hayan quedado atrás.
"""

from __future__ import annotations

import html
import os
import re

import interface

REFERENCE = 'en'
FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data',
                      'news')
#  El README de cada idioma, y el título de su sección de versiones
READMES = {'en': ('README.md', 'Version'),
           'es': ('README_es.md', 'Versiones'),
           'la': ('README_la.md', 'Versiones')}

#  "- 3.44:" abre una versión; "- 1.0: first public version." la abre y la
#  cuenta en la misma línea
VERSION_LINE = re.compile(r'- (\d+(?:\.\d+)+):\s*(.*)$')
CODE = re.compile(r'`([^`]+)`')
#  las direcciones como <https://...> del Markdown
LINK = re.compile(r'<(https?://[^<>\s]+)>')


def section(readme: str, title: str) -> str:
    """The notes of the section TITLE (a setext heading) of the text of a
    README: its lines up to the next heading, without blank lines at the
    ends."""
    lines = readme.split('\n')
    for i in range(len(lines) - 1):
        if lines[i] == title and re.fullmatch(r'-{3,}', lines[i + 1]):
            break
    else:
        raise ValueError(f'no section "{title}"')
    out = []
    for j in range(i + 2, len(lines)):
        #  (el título siguiente: una línea subrayada con - o =)
        if j + 1 < len(lines) and lines[j] and \
                re.fullmatch(r'[-=]{3,}', lines[j + 1]):
            break
        out.append(lines[j])
    return '\n'.join(out).strip('\n') + '\n'


def path(code: str) -> str:
    return os.path.join(FOLDER, f'{code}.md')


def versions(text: str) -> list[tuple[str, list[str]]]:
    """[(version, [item, ...]), ...] of the notes TEXT, newest first; each
    item is one paragraph, its lines joined."""
    out: list[tuple[str, list[str]]] = []
    for line in text.split('\n'):
        top = VERSION_LINE.match(line)
        if top:
            out.append((top.group(1), [top.group(2)] if top.group(2) else []))
        elif not out or not line.strip():
            continue
        elif line.startswith('  - '):
            out[-1][1].append(line[4:].strip())
        elif out[-1][1]:
            #  continuación del punto anterior
            out[-1][1][-1] += ' ' + line.strip()
    return out


def read(code: str | None = None) -> list[tuple[str, list[str]]]:
    """The versions of the notes in the language CODE (the interface's, by
    default), or in English if there are none in it; [] if none can be
    read."""
    code = code or interface.code()
    for c in (code, REFERENCE):
        try:
            with open(path(c), encoding='utf-8') as f:
                return versions(f.read())
        except OSError:
            continue
    return []


def as_html(notes: list[tuple[str, list[str]]]) -> str:
    """NOTES for a window that shows HTML: a heading for each version, and
    its items as a list (`code` in a monospaced font)."""
    def inline(s: str) -> str:
        out, at = [], 0
        #  (las direcciones son enlaces; el resto se escapa)
        for m in LINK.finditer(s):
            out.append(code(s[at:m.start()]))
            url = html.escape(m.group(1))
            out.append(f'<a href="{url}">{url}</a>')
            at = m.end()
        out.append(code(s[at:]))
        return ''.join(out)

    def code(s: str) -> str:
        return CODE.sub(r'<code>\1</code>', html.escape(s, quote=False))
    parts = []
    for version, items in notes:
        parts.append(f'<h3>{html.escape(version)}</h3>')
        parts.append('<ul>' + ''.join(f'<li>{inline(i)}</li>' for i in items)
                     + '</ul>')
    return ''.join(parts)


def plain(s: str) -> str:
    """An item without the backquotes of `code` and the brackets of
    <https://...>."""
    return LINK.sub(r'\1', CODE.sub(r'\1', s))
