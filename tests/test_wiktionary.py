"""Pruebas de lo que vino del Wiktionary: las palabras de la edición
inglesa (código de fuente w), con su significado entero en en.xml cuando
el corto no cabía, y los significados en español de la edición española,
que los resultados nombran."""

import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(
    __file__))))                        # el programa, desde cualquier carpeta
import isolate  # noqa: F401,E402  (before anything that reads settings)

from analyzer import Analyzer  # noqa: E402
from lexicon import Lexicon  # noqa: E402
from model import Age, Pos, Source  # noqa: E402
from settings import Settings  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, 'data')
LEXICON = None


def lexicon():
    global LEXICON
    if LEXICON is None:
        LEXICON = Lexicon.load(DATA)
    return LEXICON


class WiktionaryTests(unittest.TestCase):

    def setUp(self):
        self.az = Analyzer(lexicon(), Settings())

    def entries(self, word):
        """The entries that read WORD."""
        result, _ = self.az.analyze_word(word)
        return [p.entry for r in result.readings for p in r.forms
                if p.entry is not None]

    def from_wiktionary(self, word):
        """The entries from Wiktionary that read WORD."""
        return [e for e in self.entries(word) if Source.w in e.codes.sources]

    def entry(self, word, pos):
        found = [e for e in self.from_wiktionary(word) if e.part.pos == pos]
        self.assertTrue(found, word)
        return found[0]

    def test_new_words_are_read(self):
        # un sustantivo, un adjetivo neolatino y uno medieval, en varias
        # de sus formas
        self.assertEqual(self.entry('bredum', Pos.N).meaning,
                         'a flat frying pan;')
        self.entry('bredorum', Pos.N)
        self.assertEqual(self.entry('ohioensis', Pos.ADJ).codes.age, Age.G)
        self.entry('ohioensium', Pos.ADJ)
        self.assertEqual(self.entry('vaccaricius', Pos.ADJ).codes.age, Age.F)

    def test_frequent_words_get_no_new_reading(self):
        # A word whose forms are also forms of a frequent word was left
        # out: umbra is not "Umbrian", ultro not ulter.
        for word in ('umbra', 'umbris', 'ultro', 'equi', 'rumpe', 'axem'):
            self.assertEqual(self.from_wiktionary(word), [], word)

    def test_spanish_meanings(self):
        es = lexicon().language('es')
        # la traducción de un significado nuevo, sin fuente
        self.assertEqual(es.meaning(self.entry('bredum', Pos.N)),
                         'sartén plana;')
        # un significado del Wiktionary en español dice de dónde viene
        subter = [e for e in self.entries('subter')
                  if e.part.pos == Pos.ADV]
        self.assertTrue(subter)
        self.assertEqual(es.meaning(subter[0]), 'Debajo; (Wiktionary)')

    def test_long_english_meanings(self):
        # The short meaning fits the 80 letters of dictionary.xml; the
        # whole one is in en.xml, and the results name Wiktionary.
        en = lexicon().language()
        abacino = self.entry('abacino', Pos.V)
        self.assertLessEqual(len(abacino.meaning), 80)
        self.assertTrue(abacino.meaning.endswith('…;'))
        whole = en.meaning(abacino)
        self.assertTrue(whole.startswith('to make blind, blind,'))
        self.assertTrue(whole.endswith('(Wiktionary)'))


if __name__ == '__main__':
    unittest.main()
