"""Pruebas del diccionario de py-words cuyos significados van primero
(dictionaries.py): el significado de ese diccionario en su idioma, marcado
cuando no es el de los significados, el de siempre donde no tiene uno, la
elección guardada y la opción --meanings-from de words.py."""

import contextlib
import io
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(
    __file__))))                        # el programa, desde cualquier carpeta
import isolate  # noqa: F401,E402  (before anything that reads settings)

import dictionaries  # noqa: E402
import interface  # noqa: E402
from lexicon import Lexicon  # noqa: E402
from session import Session  # noqa: E402
from settings import Settings  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, 'data')
LEXICON = None


def lexicon():
    global LEXICON
    if LEXICON is None:
        LEXICON = Lexicon.load(DATA)
    return LEXICON


def meaning(word: str, code: str, language: str = 'en') -> str:
    """The meaning of the first entry that reads WORD, with the meanings
    of the dictionary CODE first, in LANGUAGE."""
    settings = Settings()
    settings.language = language
    session = Session(lexicon(), settings, meanings_only=True,
                      write=lambda text: None)
    session.meanings_from = code
    return session.lookup(word).splitlines()[2].strip()


class MeaningsTests(unittest.TestCase):

    def test_spanish_dictionary_in_english(self):
        # De Miguel writes in Spanish: so marked in the English results
        text = meaning('amicus', 'miguel')
        self.assertTrue(text.startswith('[es] El amigo'), text)
        self.assertTrue(text.endswith('(De Miguel)'), text)

    def test_english_dictionary_in_spanish(self):
        text = meaning('amicus', 'ls', 'es')
        self.assertTrue(text.startswith('[en] A friend, patron'), text)
        self.assertTrue(text.endswith('(Lewis and Short)'), text)

    def test_words(self):
        # las acepciones breves de WORDS, en lugar de las de Lewis y Short
        self.assertEqual(meaning('amicus', 'all')[:16], 'A friend, patron')
        text = meaning('amicus', 'words')
        self.assertTrue(text.startswith('friend, ally, disciple'), text)
        self.assertTrue(text.endswith('(WORDS)'), text)

    def test_the_usual_meaning_where_it_has_none(self):
        # bredum is not in De Miguel
        self.assertEqual(meaning('bredum', 'miguel'),
                         meaning('bredum', 'all'))

    def test_a_dictionary_in_two_languages(self):
        # el Wiktionary inglés dio bredum; su español es una traducción
        self.assertEqual(meaning('bredum', 'wiktionary', 'es'),
                         '[en] a flat frying pan; (Wiktionary)')
        self.assertEqual(meaning('bredum', 'wiktionary'),
                         'a flat frying pan; (Wiktionary)')

    def test_all_is_the_usual(self):
        meanings = dictionaries.Meanings('all', lexicon().language,
                                         lexicon().language_names())
        entry = lexicon().entries[0]
        self.assertIsNone(meanings.meaning(entry))


class ChoiceTests(unittest.TestCase):

    def tearDown(self):
        interface.use('en')

    def test_codes_and_names(self):
        self.assertEqual(dictionaries.code_of('De Miguel'), 'miguel')
        self.assertEqual(dictionaries.code_of('lewis'), 'ls')
        self.assertEqual(dictionaries.code_of('WIKT'), 'wiktionary')
        self.assertIsNone(dictionaries.code_of('Gaffiot'))
        # "All dictionaries" in the language of the interface
        interface.use('es')
        self.assertEqual(dictionaries.name('all'), 'Todos los diccionarios')
        self.assertEqual(dictionaries.code_of('todos'), 'all')

    def test_kept(self):
        self.assertEqual(dictionaries.save('miguel'), '')
        self.assertEqual(dictionaries.saved(), 'miguel')
        # un código que no existe no se guarda
        self.assertEqual(dictionaries.save('nonesuch'), '')
        self.assertEqual(dictionaries.saved(), 'miguel')
        dictionaries.save('all')
        self.assertEqual(dictionaries.saved(), 'all')


class CommandLineTests(unittest.TestCase):

    def run_words(self, *argv) -> str:
        import words
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            words.main(['--datadir', DATA, *argv])
        return out.getvalue()

    def test_meanings_from(self):
        out = self.run_words('--meanings-from', 'miguel', '-m', 'amicus')
        self.assertIn('[es] El amigo', out)
        # solo esta vez: no se guarda
        self.assertEqual(dictionaries.saved(), 'all')

    def test_no_such_dictionary(self):
        with self.assertRaises(SystemExit) as e:
            self.run_words('--meanings-from', 'gaffiot', 'amicus')
        self.assertIn('there is no dictionary gaffiot in py-words',
                      str(e.exception.code))


if __name__ == '__main__':
    unittest.main()
