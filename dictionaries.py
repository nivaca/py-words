"""De qué diccionario de py-words se toman los significados: todos (lo de
siempre) o uno solo de los que dieron entradas o significados al
diccionario (WORDS, Latham, Lewis y Short, De Miguel, Echave-Sustaeta, el
Wiktionary).

Con uno elegido no se oculta ninguna entrada: la que tiene un significado
de ese diccionario lo muestra, en su propio idioma, en lugar del de
siempre, y dice de cuál es, "(De Miguel)"; las demás muestran el de
siempre.  Si el idioma no es el de los significados, lo dice delante,
"[es] ", como "[en] " ante lo que no está traducido.  De Miguel y
Echave-Sustaeta escriben en español; WORDS, Latham y Lewis y Short en
inglés; el Wiktionary, en los dos.

La elección se guarda en la sección [search] del archivo de configuración
(meanings_from), para el próximo arranque de cualquiera de los programas.
"""

from __future__ import annotations

import config
from interface import N_, tr
from languages import REFERENCE, key
from model import Entry

ALL = 'all'
#  {código: nombre}; los nombres son propios, salvo el primero
DICTIONARIES = {
    ALL: N_('All dictionaries'),
    'words': 'WORDS',
    'latham': 'Latham',
    'ls': 'Lewis and Short',
    'miguel': 'De Miguel',
    'echave': 'Echave-Sustaeta',
    'wiktionary': 'Wiktionary',
}
#  El código de cada uno en sources.xml (WORDS no tiene: sus entradas son
#  las de la primera versión, véase WORDS_LAST)
SOURCE = {'latham': 'M', 'ls': 'S', 'miguel': 'm', 'echave': 'A',
          'wiktionary': 'w'}
#  The last uid of the entries that came from WORDS itself: the first
#  version of the data (2.13) had 39,338 entries, all of WORDS, and later
#  entries got higher uids
WORDS_LAST = 39338
#  Los que escriben en inglés: el significado de dictionary.xml de sus
#  propias entradas es suyo
ENGLISH = ('words', 'latham', 'ls', 'wiktionary')

#  The section of the configuration file, shared with the direction
SECTION = 'search'
NAME = 'meanings_from'


def name(code: str) -> str:
    """The name of the dictionary CODE, in the language of the
    interface ("All dictionaries")."""
    return tr(DICTIONARIES[code]) if code == ALL else DICTIONARIES[code]


def code_of(text: str) -> str | None:
    """The code of a dictionary given by its code or by its name (or the
    start of it), or None."""
    folded = text.strip().casefold()
    if not folded:
        return None
    for code, dname in DICTIONARIES.items():
        if folded in (code, dname.casefold(), name(code).casefold()):
            return code
    for code, dname in DICTIONARIES.items():     # (el comienzo)
        if dname.casefold().startswith(folded) or \
                name(code).casefold().startswith(folded):
            return code
    return None


def saved() -> str:
    """The dictionary kept in the configuration file (all if none)."""
    code = config.section(SECTION).get(NAME)
    return code if code in DICTIONARIES else ALL


def save(code: str) -> str:
    """Keeps CODE for the next start; returns '' or why it could not be
    kept.  (Nothing is written if it is the one kept already.)"""
    if code not in DICTIONARIES or saved() == code:
        return ''
    try:
        config.update(SECTION, {**config.section(SECTION), NAME: code})
    except (OSError, config.ConfigError) as e:
        return tr('The settings were not saved: {error}', error=e)
    return ''


def gave(code: str, entry: Entry) -> bool:
    """Whether the dictionary CODE gave ENTRY itself (and so the meaning
    of dictionary.xml)."""
    if code == 'words':
        return 0 < entry.uid <= WORDS_LAST
    source = SOURCE.get(code)
    return source is not None and entry.codes.source.name == source


class Meanings:
    """The meanings of one dictionary, CODE, in front of the usual ones;
    LANGUAGES gives a language of the meanings by its code (as
    Lexicon.language), and NAMES the languages there are."""

    def __init__(self, code: str, languages, names):
        self.code = code if code in DICTIONARIES else ALL
        self.languages = languages
        self.names = list(names)

    def _language(self, code: str):
        # un idioma que no se puede leer se deja de lado
        try:
            return self.languages(code)
        except Exception:
            return None

    def meaning(self, thing, current: str = REFERENCE) -> str | None:
        """THING's meaning in the dictionary chosen, marked with the
        language when it is not CURRENT and followed by the name of the
        dictionary; None if it has none (or if all are chosen)."""
        if self.code == ALL or not isinstance(thing, Entry):
            return None
        label = f' ({DICTIONARIES[self.code]})'
        source = SOURCE.get(self.code)
        if source is not None:
            # los idiomas en que lo dio, el de los significados primero
            order = [current] + [c for c in self.names if c != current]
            for code in order:
                lang = self._language(code)
                if lang is None:
                    continue
                k = key(thing)
                given = lang.data.sources.get(k)
                text = lang.data.meanings.get(k)
                if given is not None and given.name == source and text:
                    return mark(code, current) + text.strip() + label
        if self.code in ENGLISH and gave(self.code, thing) and \
                thing.meaning.strip('| '):
            return mark(REFERENCE, current) + \
                thing.meaning.lstrip('|').strip() + label
        return None


def mark(code: str, current: str) -> str:
    """'[es] ' before a meaning in another language than CURRENT, or
    nothing."""
    return '' if code == current else f'[{code}] '
