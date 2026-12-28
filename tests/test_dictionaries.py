"""Pruebas del diccionario de py-words cuyas entradas se muestran
(dictionaries.py): cada uno solo en su idioma, solo sus entradas, con su
significado, lo que se dice de una palabra que no tiene, la elección
guardada y la opción --meanings-from de words.py."""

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


def results(word: str, code: str, language: str = 'en',
            to_latin: bool = False) -> str:
    """The results for WORD with the dictionary CODE, in LANGUAGE."""
    settings = Settings()
    settings.language = language
    session = Session(lexicon(), settings, meanings_only=True,
                      write=lambda text: None)
    session.meanings_from = code
    session.reverse = to_latin
    return session.lookup(word)


def meaning(word: str, code: str, language: str = 'en') -> str:
    """The meaning of the first entry that reads WORD, with the dictionary
    CODE, in LANGUAGE."""
    return results(word, code, language).splitlines()[2].strip()


class MeaningsTests(unittest.TestCase):

    def test_each_in_its_language(self):
        self.assertEqual(dictionaries.available('en'),
                         ['all', 'words', 'latham', 'ls', 'wiktionary'])
        self.assertEqual(dictionaries.available('es'),
                         ['all', 'miguel', 'echave', 'wiktionary'])
        self.assertEqual(dictionaries.available('la'), ['all'])

    def test_another_language_is_all(self):
        # De Miguel wrote in Spanish: with English meanings, all, as usual
        self.assertEqual(dictionaries.effective('miguel', 'en'), 'all')
        self.assertEqual(results('bredum', 'miguel'),
                         results('bredum', 'all'))
        self.assertEqual(results('bredum', 'ls', 'es'),
                         results('bredum', 'all', 'es'))

    def test_only_its_entries(self):
        # quia: of its two entries, only that of Lewis and Short
        quia = results('quia', 'ls')
        self.assertIn('because; that; (Lewis and Short)', quia)
        self.assertNotIn('medieval', quia)
        self.assertIn('medieval', results('quia', 'all'))
        self.assertIn('(Echave-Sustaeta)', results('hausit', 'echave', 'es'))

    def test_a_word_it_lacks_as_usual(self):
        # Lewis and Short lacks the medieval bredum; Wiktionary, quia
        self.assertEqual(results('bredum', 'ls'), results('bredum', 'all'))
        self.assertEqual(results('quia', 'wiktionary'),
                         results('quia', 'all'))
        self.assertNotIn('has no entry', results('amicus', 'echave', 'es'))

    def test_irregular_forms_stay(self):
        # sum (esse, of the program itself) is no dictionary's: with WORDS,
        # beside edo; with Wiktionary, which has neither, est as usual
        est = results('est', 'words')
        self.assertIn('sum, esse, fui, futurus', est)
        self.assertIn('edo, esse', est)
        self.assertEqual(results('est', 'wiktionary'), results('est', 'all'))

    def test_to_latin(self):
        self.assertEqual(results('amigo', 'echave', 'es', to_latin=True),
                         results('amigo', 'all', 'es', to_latin=True))
        self.assertIn('amicus', results('friend', 'ls', to_latin=True))

    def test_words(self):
        # las acepciones breves de WORDS, en lugar de las de Lewis y Short
        self.assertEqual(meaning('amicus', 'all')[:16], 'A friend, patron')
        text = meaning('amicus', 'words')
        self.assertTrue(text.startswith('friend, ally, disciple'), text)
        self.assertTrue(text.endswith('(WORDS)'), text)

    def test_a_dictionary_in_two_languages(self):
        # el Wiktionary inglés dio bredum: también con los significados
        # en español, con su traducción
        self.assertEqual(meaning('bredum', 'wiktionary'),
                         'a flat frying pan; (Wiktionary)')
        self.assertEqual(meaning('bredum', 'wiktionary', 'es'),
                         meaning('bredum', 'all', 'es'))

    def test_all_is_the_usual(self):
        meanings = dictionaries.Meanings('all', lexicon().language)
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
        out = self.run_words('--meanings-from', 'words', '-m', 'amicus')
        self.assertIn('friend, ally, disciple', out)
        # solo esta vez: no se guarda
        self.assertEqual(dictionaries.saved(), 'all')

    def test_no_such_dictionary(self):
        with self.assertRaises(SystemExit) as e:
            self.run_words('--meanings-from', 'gaffiot', 'amicus')
        self.assertIn('there is no dictionary gaffiot in py-words',
                      str(e.exception.code))

    def test_not_in_this_language(self):
        with self.assertRaises(SystemExit) as e:
            self.run_words('--meanings-from', 'miguel', 'amicus')
        self.assertIn('De Miguel has no meanings in English',
                      str(e.exception.code))


if __name__ == '__main__':
    unittest.main()
