"""Pruebas de las órdenes ~ (commands.py), y de lo que hacen en un archivo
de palabras (-f, @ARCHIVO) y en la terminal a pantalla completa."""

import io
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(
    __file__))))                        # el programa, desde cualquier carpeta
import isolate  # noqa: E402,F401  (before anything that reads settings)

import commands  # noqa: E402
from test_tui import F10, _pty_available  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)


class ParseTests(unittest.TestCase):

    def test_not_a_command(self):
        for line in ('amicus', '', '  arma ~V', '#'):
            self.assertIsNone(commands.parse(line))

    def test_letters(self):
        self.assertEqual(commands.parse('~e'),
                         commands.Command('E', '', 'E'))
        self.assertEqual(commands.parse('  ~V arma virumque  '),
                         commands.Command('V', 'arma virumque', 'V'))
        self.assertEqual(commands.parse('~D Lewis & Short').argument,
                         'Lewis & Short')
        #  (~H and ~A go alone; anything else is not known)
        self.assertEqual(commands.parse('~h').letter, 'H')
        self.assertEqual(commands.parse('~H x').letter, '')
        self.assertEqual(commands.parse('~Q'),
                         commands.Command('', '', 'Q'))
        self.assertEqual(commands.parse('~').letter, '')

    def test_vocabulary(self):
        import vocabulary
        self.assertTrue(commands.is_vocabulary('~v arma'))
        self.assertFalse(commands.is_vocabulary('~E'))
        self.assertTrue(vocabulary.is_command(' ~V arma'))
        self.assertEqual(vocabulary.without_command('~V  arma cano '),
                         'arma cano')


class FileTests(unittest.TestCase):
    """The ~ commands in the lines of a file (words.feed)."""

    def test_feed(self):
        import words
        from test_cli import lexicon
        from session import Session
        from settings import Settings
        out, said = io.StringIO(), []
        session = Session(lexicon(), Settings(pause_in_screen_output=False),
                          write=out.write)
        words.feed(session, ['~E', 'friend', '~L', '~V arma virumque',
                             '~Q', '~D'], said.append)
        text = out.getvalue()
        self.assertIn('amicus, amici  noun', text)      # (to Latin)
        self.assertIn('Vocabulary: 2 words', text)      # (~V)
        self.assertFalse(session.reverse)
        #  (~Q: how ~E and ~L are used; ~D with no dictionary: nothing)
        self.assertEqual(len(said), 3)
        self.assertIn('~E', said[-1])


@unittest.skipUnless(_pty_available(), 'needs a POSIX terminal')
class TerminalTests(unittest.TestCase):
    """The ~ commands typed in words_tui.py."""

    def test_commands(self):
        import terminal
        with tempfile.TemporaryDirectory() as tmp:
            status, out = terminal.run(
                self, [sys.executable, os.path.join(ROOT, 'words_tui.py')],
                [('~E\r', 1), ('friend\r', 1.5), ('~L\r', 1),
                 ('~V arma virumque\r', 1.5), ('~Q\r', 1), (F10, 1)],
                {'TERM': 'xterm', 'ESCDELAY': '25', 'NO_COLOR': '1',
                 'PY_WORDS_HISTORY': os.path.join(tmp, 'history'),
                 'PY_WORDS_CONFIG': os.path.join(tmp, 'config')},
                ready=b'Type a Latin word', name='words_tui.py')
            with open(os.path.join(tmp, 'history'), encoding='utf-8') as f:
                history = f.read().split('\n')
        out = out.decode(errors='replace')
        self.assertEqual(status, 0)
        self.assertIn('English to Latin: type a word', out)
        self.assertIn('amicus, amici', out)
        self.assertIn('Vocabulary: 2 words', out)
        self.assertIn('Use ~E for English to Latin', out)
        #  (the commands are not searches: not in the history)
        self.assertNotIn('~E', history)
        self.assertIn('friend', history)


if __name__ == '__main__':
    unittest.main()
