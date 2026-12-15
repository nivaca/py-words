"""El idioma de la interfaz: los menús, botones, etiquetas, mensajes y
ayuda de los programas.  (Los resultados están en el idioma de los
significados: véase languages.py.)

La interfaz está escrita en inglés.  Cada uno de los otros idiomas tiene
un archivo junto al programa, data/interface/CODE.xml (véase words.xsd):

    <interface code="es" name="Spanish" native="Español">
      <text>
        <en>Save these settings?</en>
        <tr>¿Guardar estos ajustes?</tr>
      </text>
      ...
    </interface>

Un texto se encuentra por su inglés, con los espacios reducidos a uno
(así que un texto puede repartirse en varias líneas); la traducción se
muestra tal como está escrita.  Un texto puede tener partes con nombre,
como "Saved in {path}", que tr() rellena; la traducción tiene las mismas
partes.  Lo que el archivo no traduce se muestra en inglés.

El idioma es el ajuste `interface` del archivo de configuración
([parameters]; en, salvo que diga otra cosa).  Los programas llaman a
use() al arrancar, y otra vez cuando se cambia.
"""

from __future__ import annotations

import os
import re
import xml.etree.ElementTree as ET

REFERENCE = 'en'
FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data',
                      'interface')
PART = re.compile(r'\{(\w+)\}')

_code = REFERENCE
_texts: dict[str, str] = {}
_error = ''                     # por qué no se usó el último idioma pedido


class InterfaceError(Exception):
    """A file of the interface that cannot be read."""


def files() -> dict[str, str]:
    """{code: path} of the languages of the interface besides English."""
    try:
        names = sorted(os.listdir(FOLDER))
    except OSError:
        return {}
    return {name[:-4]: os.path.join(FOLDER, name) for name in names
            if name.endswith('.xml')}


#  The names read, and the files (and their dates) they were read from
_NAMES: tuple = ((), {})


def names() -> dict[str, str]:
    """{code: name} of the languages of the interface, each in itself
    (English, Español ...).  Read again only when the files change (the
    web page asks on every page)."""
    global _NAMES
    found = files()
    stamp = []
    for path in found.values():
        try:
            stamp.append((path, os.stat(path).st_mtime_ns))
        except OSError:
            stamp.append((path, None))
    if tuple(stamp) == _NAMES[0]:
        return dict(_NAMES[1])
    out = {REFERENCE: 'English'}
    for code, path in found.items():
        try:
            root = ET.parse(path).getroot()
        except (OSError, ET.ParseError):
            continue
        out[code] = root.get('native') or root.get('name') or code
    _NAMES = (tuple(stamp), out)
    return dict(out)


def read(path: str) -> dict[str, str]:
    """The texts of the interface file PATH: {English: translation}
    (raises InterfaceError)."""
    try:
        root = ET.parse(path).getroot()
    except (OSError, ET.ParseError) as e:
        raise InterfaceError(f'{path}: {e}') from None
    if root.tag != 'interface':
        raise InterfaceError(f'{path}: the root element must be '
                             '<interface>')
    texts = {}
    for item in root:
        english, translation = item.find('en'), item.find('tr')
        if item.tag != 'text' or english is None or translation is None:
            raise InterfaceError(f'{path}: each <text> needs an <en> and a '
                                 '<tr>')
        key = key_of(english.text or '')
        value = translation.text or ''
        if sorted(PART.findall(key)) != sorted(PART.findall(value)):
            raise InterfaceError(f'{path}: the parts of "{key}" are not '
                                 'those of its translation')
        if key in texts:
            raise InterfaceError(f'{path}: "{key}" is there twice')
        texts[key] = value
    return texts


def key_of(english: str) -> str:
    return ' '.join(english.split())


def use(code: str | None) -> bool:
    """Shows the interface in language CODE (English if None, or if there
    is no such language or its file is wrong).  Returns whether CODE is
    the one in use."""
    global _code, _texts, _error
    path = files().get(code or '')
    texts = {}
    _error = '' if path is not None or not code or code == REFERENCE \
        else f'there is no interface file for "{code}"'
    if path is not None:
        try:
            texts = read(path)
        except InterfaceError as e:
            path = None
            _error = str(e)
    _code = code if path is not None else REFERENCE
    _texts = texts
    return _code == (code or REFERENCE)


def error() -> str:
    """Why the language last given to use() is not the one in use ('' if
    it is)."""
    return _error


def use_configured() -> str:
    """Uses the language of the configuration file (before the settings
    are read: the programs call this first, for their help).  Returns its
    code."""
    import config
    try:
        code = config.read().get('parameters', {}).get('interface')
    except config.ConfigError:
        code = None
    use(code if isinstance(code, str) else None)
    return _code


def code() -> str:
    """The language of the interface in use."""
    return _code


#  Ojo: todo texto nuevo con tr() o N_() necesita su entrada en
#  data/interface/es.xml, o falla test_interface.  Y si sobra una, también.
def tr(english: str, /, **parts) -> str:
    """ENGLISH, a text of the interface, in the language in use, with its
    PARTS ({path} ...) filled in."""
    text = _texts.get(key_of(english)) if _texts else None
    if text is None:
        text = english
    else:                       # (with the spaces around the English)
        stripped = english.strip()
        if stripped:
            start = english.index(stripped[0])
            text = english[:start] + text.strip() + \
                english[start + len(stripped):]
    return text.format(**parts) if parts else text


def N_(english: str) -> str:
    """Marks a text to be translated where it is shown (with tr): the
    texts of tables made when the program starts."""
    return english


def translate_argparse() -> None:
    """Makes argparse write its own texts (usage:, options ...) in the
    language in use."""
    import argparse
    argparse._ = tr
    argparse.ngettext = lambda one, many, n: tr(one if n == 1 else many)


def yes(answer: str | None) -> bool:
    """Whether ANSWER, typed to a question that says (y/n), is yes (in
    English or in the language in use: s, sí)."""
    first = (answer or '').strip().lower()[:1]
    return bool(first) and first in ('y', tr('y').lower()[:1])


def translate_tk(root) -> None:
    """Tk's own dialogues (Yes, No, Cancel ...) in the language in use, if
    Tk has it (for the windows of Tk, when PySide6 is missing)."""
    try:
        root.tk.call('package', 'require', 'msgcat')
        root.tk.call('::msgcat::mclocale', _code)
    except Exception:               # (tkinter.TclError: no msgcat)
        pass


def mnemonics(labels: list[str]) -> list[int]:
    """For each of LABELS (the menus of a bar), the place of the letter
    that Alt opens it with: the first one not taken by an earlier label
    (-1, none)."""
    taken: set[str] = set()
    out = []
    for label in labels:
        place = -1
        for i, c in enumerate(label):
            if c.isalpha() and c.lower() not in taken:
                place = i
                taken.add(c.lower())
                break
        out.append(place)
    return out
