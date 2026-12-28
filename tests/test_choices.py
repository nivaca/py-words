"""Pruebas de las elecciones que comparten los programas (choices.py):
dónde se busca, el diccionario de Logeion y la dirección."""

import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(
    __file__))))                        # el programa, desde cualquier carpeta
import isolate  # noqa: E402,F401  (before anything that reads settings)

import config  # noqa: E402
import logeion  # noqa: E402
from choices import Choices  # noqa: E402
from session import saved_to_latin  # noqa: E402


class ChoicesTests(unittest.TestCase):

    def setUp(self):
        #  (sin nada guardado)
        for section in (logeion.SECTION, 'search'):
            config.update(section, {})
        self.kept = []

    def store(self, name, value):
        self.kept.append((name, value))
        return ''

    def test_saved(self):
        choices = Choices.saved()
        self.assertEqual((choices.source, choices.dictionary,
                          choices.to_latin),
                         (logeion.LOCAL, logeion.DEFAULT_DICTIONARY, False))
        Choices.saved().set_source(logeion.LOGEION)
        Choices.saved().set_dictionary('gaffiot')
        choices = Choices.saved()
        self.assertTrue(choices.logeion)
        self.assertEqual(choices.dictionary, 'gaffiot')
        #  (words given: their own direction, not the one kept)
        self.assertTrue(Choices(to_latin=True).to_latin)

    def test_logeion_only_from_latin(self):
        """Logeion searches in Latin only: choosing it keeps that
        direction too, and asking for the other one does nothing."""
        choices = Choices.saved()
        choices.set_to_latin(True)
        self.assertTrue(saved_to_latin())
        choices.set_source(logeion.LOGEION)
        self.assertFalse(choices.to_latin)
        self.assertFalse(saved_to_latin())
        choices.set_to_latin(True)
        self.assertFalse(choices.to_latin)
        self.assertFalse(Choices(logeion.LOGEION, to_latin=True).to_latin)

    def test_toggle_and_store(self):
        choices = Choices(store=self.store)
        choices.toggle_source()
        self.assertEqual(self.kept, [('source', logeion.LOGEION)])
        choices.toggle_source()
        self.assertEqual(choices.source, logeion.LOCAL)
        #  (unknown codes and sources are not taken)
        del self.kept[:]
        self.assertEqual(choices.set_dictionary('nonesuch'), '')
        self.assertEqual(self.kept, [])
        self.assertEqual(Choices('nowhere', 'nonesuch').source,
                         logeion.LOCAL)
        choices.save()
        self.assertEqual([name for name, _ in self.kept],
                         ['source', 'dictionary', 'to_latin',
                          'meanings_from'])

    def test_problem(self):
        """The first problem of the store is returned."""
        choices = Choices(store=lambda name, value: f'no {name}')
        self.assertEqual(choices.set_source(logeion.LOGEION), 'no source')
        self.assertEqual(choices.save(), 'no source')



class MnemonicTests(unittest.TestCase):
    def test_each_its_own_letter(self):
        import interface
        self.assertEqual(interface.mnemonics(
            ['Dictionarium', 'Emendatio', 'Aspectus', 'Auxilium']),
            [0, 0, 0, 1])
        self.assertEqual(interface.mnemonics(['ab', 'AB', '1']), [0, 1, -1])

if __name__ == '__main__':
    unittest.main()
