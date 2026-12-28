"""De qué diccionario de py-words son las entradas que se muestran: de
todos (lo de siempre) o de uno solo de los que dieron entradas o
significados al diccionario (WORDS, Latham, Lewis y Short, De Miguel,
Echave-Sustaeta, el Wiktionary).

Cada uno se ofrece solo en su idioma: WORDS, Latham y Lewis y Short con
los significados en inglés; De Miguel y Echave-Sustaeta con los
significados en español; el Wiktionary, en los dos (available).  Con uno
elegido, los resultados solo muestran las entradas que ese diccionario
tiene: las suyas propias o las que tienen un significado tomado de él
(Meanings.has), con su significado, que dice de cuál es, "(De Miguel)";
las formas irregulares y los numerales, que no son de ningún diccionario,
se quedan.  Una palabra que ese diccionario no tiene muestra sus entradas
de siempre: el Wiktionary dio solo 1503 palabras y Echave-Sustaeta 168
significados, y un texto quedaría casi vacío.  Si el
idioma de los significados cambia a uno que el elegido no tiene, se
muestran todas, como siempre (effective), pero la elección se conserva.

La elección se guarda en la sección [search] del archivo de configuración
(meanings_from), para el próximo arranque de cualquiera de los programas.
"""

from __future__ import annotations

import config
from interface import N_, tr
from languages import REFERENCE, key
from model import Entry
from results import Origin, WordResult

#  Las marcas (un prefijo, un truco) que se muestran antes de las formas
#  de las entradas que siguen
MARKS = (Origin.ADDON, Origin.TRICK, Origin.SYNCOPE)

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
#  The languages each one wrote in; with English, the meaning of
#  dictionary.xml of its own entries is its own
LANGUAGES = {'words': ('en',), 'latham': ('en',), 'ls': ('en',),
             'miguel': ('es',), 'echave': ('es',),
             'wiktionary': ('en', 'es')}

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


def available(language: str) -> list[str]:
    """The codes of the dictionaries offered with the meanings in
    LANGUAGE: all, and those that wrote in it."""
    return [ALL] + [code for code, written in LANGUAGES.items()
                    if language in written]


def effective(code: str, language: str) -> str:
    """CODE if it has meanings in LANGUAGE, or else all (the usual)."""
    return code if code in available(language) else ALL


def not_in_language(code: str, language: str) -> str:
    """Why the dictionary CODE cannot be chosen with the meanings in
    LANGUAGE (its English name)."""
    return tr('{dictionary} has no meanings in {language}.',
              dictionary=name(code), language=tr(language))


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
    """The entries of one dictionary, CODE, with its meanings; LANGUAGES
    gives a language of the meanings by its code (as Lexicon.language)."""

    def __init__(self, code: str, languages):
        self.code = code if code in DICTIONARIES else ALL
        self.languages = languages

    @property
    def on(self) -> bool:
        return self.code != ALL

    @staticmethod
    def nobodys(entry: Entry) -> bool:
        """Whether ENTRY is no dictionary's: of the special dictionary or
        of the program itself (esse), like the irregular forms."""
        return entry.dictionary != 'general' or entry.uid <= 0

    def has(self, entry: Entry, current: str = REFERENCE) -> bool:
        """Whether ENTRY is shown with the dictionary chosen and the
        meanings in CURRENT: one of its own, one with a meaning taken
        from it, or one of nobody's."""
        return self.nobodys(entry) or self.owns(entry, current)

    def owns(self, entry: Entry, current: str = REFERENCE) -> bool:
        """Whether the dictionary chosen gave ENTRY, or a meaning of it in
        CURRENT."""
        if effective(self.code, current) == ALL or gave(self.code, entry):
            return True
        if self.nobodys(entry):
            return False
        try:
            lang = self.languages(current)
        except Exception:               # (un idioma que no se lee)
            return True
        given = lang.data.sources.get(key(entry))
        return given is not None and given.name == SOURCE.get(self.code)

    def keep(self, result: WordResult, current: str = REFERENCE
             ) -> WordResult | None:
        """RESULT with only the entries of the dictionary chosen, and the
        marks (affixes, tricks) of those that are left; the others as
        they were.  None if no entry of it is left (the word is shown as
        usual).  RESULT itself is not changed (the analyzer keeps it)."""
        out, pending, group_kept, after_entry = [], [], False, False
        for reading in result.readings:
            if reading.origin in MARKS:
                # unas marcas nuevas: las de antes eran de otras entradas
                if after_entry:
                    pending, group_kept = [], False
                pending.append(reading)
                after_entry = False
                continue
            after_entry = True
            if isinstance(reading.source, Entry) and \
                    not self.has(reading.source, current):
                continue
            if not group_kept:
                out += pending
                group_kept = True
            out.append(reading)
        # solo formas irregulares, numerales o entradas de nadie: ninguna
        # suya, así que la palabra se muestra como siempre
        if not any(isinstance(r.source, Entry) and
                   self.owns(r.source, current) for r in out):
            return None
        return WordResult(result.word, out, result.notes, result.trimmed)

    def meaning(self, thing, current: str = REFERENCE) -> str | None:
        """THING's meaning in the dictionary chosen, in the language
        CURRENT, followed by the name of the dictionary; None if it has
        none there (or if all are chosen)."""
        if effective(self.code, current) == ALL or \
                not isinstance(thing, Entry):
            return None
        label = f' ({DICTIONARIES[self.code]})'
        # el significado que se tomó de él en el archivo del idioma
        try:
            lang = self.languages(current)
        except Exception:               # (un idioma que no se lee)
            return None
        k = key(thing)
        given = lang.data.sources.get(k)
        text = lang.data.meanings.get(k)
        if given is not None and given.name == SOURCE.get(self.code) \
                and text:
            return text.strip() + label
        # en inglés, el de dictionary.xml de sus propias entradas
        if current == REFERENCE and gave(self.code, thing) and \
                thing.meaning.strip('| '):
            return thing.meaning.lstrip('|').strip() + label
        return None
