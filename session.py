"""Una sesión de WORDS: los datos, los ajustes y el idioma en uso.

Los significados están en el idioma de los ajustes (véase languages.py);
a la inversa (~E), las palabras de ese idioma se buscan en latín.  Con el
parámetro fuzzy_search, a una palabra que no encuentra nada le siguen los
resultados de sus grafías cercanas (véase fuzzy.py).

La última dirección elegida (del latín al idioma, o al revés) se guarda
en la sección [search] del archivo de configuración, para el siguiente
arranque de cualquiera de los programas (saved_to_latin, save_to_latin).
"""

from __future__ import annotations

from collections.abc import Callable

import colours
import config
import dictionaries
import reverse
import vocabulary
from analyzer import Analyzer, is_capitalized
from interface import tr
from languages import REFERENCE, Language
from lexicon import Lexicon
from model import Pos
from render import Renderer
from settings import Settings
from xmldata import DataError

#  La sección del archivo de configuración con la última dirección
#  elegida
SEARCH = 'search'


def saved_to_latin() -> bool:
    """Whether the direction last chosen was to Latin (from the language
    of the meanings)."""
    return config.section(SEARCH).get('to_latin') is True


def save_to_latin(to_latin: bool) -> str:
    """Keeps the direction, for the next start; returns '' or why it could
    not be kept.  (Nothing is written if it is the one kept already.)"""
    if saved_to_latin() == bool(to_latin):
        return ''
    try:
        config.update(SEARCH, {**config.section(SEARCH),
                               'to_latin': bool(to_latin)})
    except (OSError, config.ConfigError) as e:
        return tr('The settings were not saved: {error}', error=e)
    return ''

class Session:
    def __init__(self, lexicon: Lexicon, settings: Settings,
                 meanings_only: bool = False,
                 write: Callable[[str], None] = None):
        self.lexicon = lexicon
        self.settings = settings
        self.meanings_only = meanings_only
        self.reverse = False            # (del idioma al latín)
        self.language: Language | None = None
        self.notice = ''                # (why the language is not used)
        self.write = write or (lambda text: print(text, end=''))
        #  Otra fuente para las palabras latinas (véase logeion.py y
        #  words.py --logeion): una línea -> el texto que se muestra; None
        #  para este diccionario
        self.other_source: Callable[[str], str] | None = None
        #  (words.py: su búsqueda en Logeion, que se conserva mientras ~G
        #  la desactiva)
        self.logeion = None
        #  si los resultados se colorean para una terminal (colours.py)
        self.colour = False
        #  el diccionario cuyas entradas se muestran (dictionaries.py)
        self.meanings_from = dictionaries.ALL
        self.analyzer = Analyzer(lexicon, settings)
        self.settings_changed()

    def settings_changed(self):
        """Follows the settings: their language, and no cached results."""
        self._choose_language()
        self.analyzer.reset()

    def _choose_language(self):
        """The language of the settings, or English if it cannot be used
        (self.notice says why)."""
        code = self.settings.language
        if self.language is not None and self.language.code == code:
            return
        try:
            self.language = self.lexicon.language(code)
            self.notice = ''
        except (LookupError, DataError) as e:
            self.language = self.lexicon.language(REFERENCE)
            self.notice = tr('The meanings are in English: {error}.',
                             error=e)

    @property
    def language_code(self) -> str:
        return self.language.code if self.language else REFERENCE

    def meanings(self) -> dictionaries.Meanings | None:
        """The dictionary chosen (meanings_from), if it is one and has
        meanings in the language in use; None for all."""
        if dictionaries.effective(self.meanings_from, self.language_code) \
                == dictionaries.ALL:
            return None
        return dictionaries.Meanings(self.meanings_from,
                                     self.lexicon.language)

    def renderer(self, cls: type = Renderer) -> Renderer:
        """A renderer of the results (CLS: Renderer or a subclass)."""
        return cls(self.settings, self.meanings_only,
                   self.lexicon.glosses, self.language,
                   self.lexicon.long_stems, self.lexicon.uses,
                   meanings=self.meanings())

    # -----------------------------------------------------------------

    def set_language(self, code: str) -> str:
        """~E (from the language of the meanings to Latin) and ~L (Latin
        to it).  Returns a message."""
        code = code.upper()
        name = tr(self.language.name)
        if code == 'E':
            self.reverse = True
            return tr('{language} to Latin: type a word in {language}, and '
                      'optionally a part of speech (N, ADJ, V, PREP ...)',
                      language=name)
        if code == 'L':
            self.reverse = False
            return tr('Latin to {language}', language=name)
        return tr('Use ~E for {language} to Latin, ~L for Latin to '
                  '{language}', language=name)

    def lookup(self, line: str) -> str:
        """The text for a line of input, in the current direction (or,
        for ~V and a text, its vocabulary)."""
        if vocabulary.is_command(line):
            text = self.vocabulary(vocabulary.without_command(line))
            if self.colour and not self.settings.pearse_codes:
                text = colours.results(text)
            return text
        if self.reverse:
            text = self.lookup_reverse(line)
        elif self.other_source is not None:
            return self.other_source(line)      # (coloured by itself)
        else:
            text = self.lookup_latin(line)
        if self.colour and not self.settings.pearse_codes:
            text = colours.results(text)
        return text

    def lookup_latin(self, line: str) -> str:
        az = self.analyzer
        out = []
        chosen = self.meanings()
        for result in az.analyze_line(line, self.meanings_only):
            near = None
            spellings = []
            if chosen is not None and not result.unknown:
                # solo las entradas del diccionario elegido
                result = chosen.keep(result, self.language_code)
                if result.unknown:
                    out.append(f'{result.word}\n  '
                               f'{chosen.absent(result.word)}\n')
                    continue
            if result.unknown:
                if self.settings.near_entries:
                    near = self.lexicon.neighbours(result.word)
                spellings = self._near_spellings(result.word)
            out.append(self.renderer().word(result, near, spellings))
            for spelling in spellings:
                found = self.analyzer.analyze_word(
                    spelling, meanings_only=self.meanings_only)[0]
                if chosen is not None:
                    found = chosen.keep(found, self.language_code)
                    if found.unknown:
                        continue
                out.append(self.renderer().word(found))
        return '\n'.join(t for t in out if t)

    def vocabulary(self, text: str) -> str:
        """The vocabulary of TEXT, a Latin text of one or more lines: its
        lemmas, the most frequent first (see vocabulary.py)."""
        results = []
        for line in text.splitlines() or ['']:
            results += self.analyzer.analyze_line(line, True)
        if not results:
            return tr('(no Latin words)')
        return vocabulary.text(results, self.renderer())

    def _near_spellings(self, word: str) -> list[str]:
        """The near spellings of the unknown WORD, if the fuzzy search is
        on (not for names, if unknown names are ignored)."""
        s = self.settings
        if not s.fuzzy_search or (s.ignore_unknown_names and
                                  is_capitalized(word)):
            return []
        return self.analyzer.near_spellings(word)

    def lookup_reverse(self, line: str) -> str:
        """The Latin entries for a word of the language of the meanings
        (and, optionally, a part of speech after it)."""
        words = line.split()
        if not words:
            return ''
        pos = Pos.X
        if len(words) > 1 and words[1].upper() in Pos.__members__:
            pos = Pos[words[1].upper()]
        index = self.lexicon.reverse(self.language.code)
        chosen = self.meanings()

        def search(word):
            # solo las entradas del diccionario elegido
            found = index.search(word, pos)
            if chosen is None:
                return found
            return [h for h in found
                    if chosen.has(h.entry, self.language_code)]
        hits = search(words[0])
        if chosen is not None and not hits and index.search(words[0], pos):
            # las tiene, pero no ese diccionario
            return f'{words[0]}\n  {chosen.absent(words[0])}\n'.rstrip('\n')
        near = []
        noise = {reverse.fold(w) for w in self.language.data.noise}
        if not hits and self.settings.fuzzy_search and \
                reverse.fold(words[0]) not in noise:
            near = [self._spelled(w, found)
                    for w in index.near(words[0], pos)
                    if (found := search(w))]
        out = [self.renderer().reverse(words[0], hits, near)]
        out += [self.renderer().reverse(w, search(w)) for w in near]
        return '\n'.join(out)

    def _spelled(self, word: str, hits: list) -> str:
        """The indexed WORD as the meaning of its first hit writes it."""
        return reverse.spelled(word, self.language.translated(hits[0].entry)
                               or '')

    def process(self, line: str):
        """Looks up LINE and writes the result."""
        text = self.lookup(line)
        if text:
            self.write(text + '\n')

