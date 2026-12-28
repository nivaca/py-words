"""Pruebas del diccionario a pantalla completa en la terminal
(words_tui.py), corrido en una pseudoterminal como lo usaría una
persona."""

import os
import sys
import tempfile
import time
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(
    __file__))))                        # el programa, desde cualquier carpeta
import isolate  # noqa: F401,E402  (before anything that reads settings)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UP, DOWN, PGDN = '\x1bOA', '\x1bOB', '\x1b[6~'
F5, F8 = '\x1b[15~', '\x1b[19~'
F1, F2, F3, F4, F9, F10 = ('\x1bOP', '\x1bOQ', '\x1bOR', '\x1bOS',
                           '\x1b[20~', '\x1b[21~')


def _pty_available():
    try:
        import pty  # noqa: F401
        import curses  # noqa: F401
        return sys.platform != 'win32'
    except ImportError:
        return False


@unittest.skipUnless(_pty_available(), 'needs a POSIX terminal')
class TerminalDictionaryTests(unittest.TestCase):

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.history = os.path.join(self.tmp.name, 'history')
        self.config = os.path.join(self.tmp.name, 'config')

    def tearDown(self):
        self.tmp.cleanup()

    def run_keys(self, keys, args=(), env=None):
        """Runs words_tui.py with KEYS (see terminal.py): its exit status
        and what it wrote, from when it is ready (its welcome line)."""
        import terminal
        status, out = terminal.run(
            self, [sys.executable, os.path.join(ROOT, 'words_tui.py'),
                   *args],
            keys, {'TERM': 'xterm', 'ESCDELAY': '25',
                   'PY_WORDS_HISTORY': self.history,
                   'PY_WORDS_CONFIG': self.config, 'NO_COLOR': '',
                   **(env or {})},
            ready=b'Type a Latin word', name='words_tui.py')
        return status, out.decode(errors='replace')

    def test_look_up_and_scroll(self):
        status, out = self.run_keys([
            ('amicorum\r', 1.5),
            ('arma virumque cano Troiae qui primus ab oris\r', 2),
            (PGDN, 0.5), (F10, 1)])
        self.assertEqual(status, 0)
        self.assertIn('amīc-ōrum', out)
        self.assertIn('GEN.PL', out)
        self.assertIn('more ↓', out)            # (si es largo, se desplaza)

    def test_stop_logeion(self):
        """Esc stops a search in Logeion (here one that would take 30 s:
        sitecustomize.py makes it so), and the program quits at once."""
        site = os.path.join(self.tmp.name, 'site')
        os.mkdir(site)
        with open(os.path.join(site, 'sitecustomize.py'), 'w') as f:
            f.write(f'import sys, time\nsys.path.insert(0, {ROOT!r})\n'
                    'import logeion_api\n'
                    'def slow(word):\n'
                    '    time.sleep(30)\n'
                    '    raise logeion_api.NotFound(word)\n'
                    'logeion_api.fetch_page = slow\n')
        start = time.time()
        status, out = self.run_keys(
            [('\x1b[19~', 1), ('arma\r', 1.5), ('\x1b', 2), (F10, 1)],
            env={'PYTHONPATH': site})
        self.assertEqual(status, 0)
        self.assertIn('Esc: stop', out)
        self.assertIn('Stopped.', out)
        self.assertLess(time.time() - start, 25)

    def test_words_at_start(self):
        """words_tui.py -e friend: looked up at once, to Latin, and the
        direction is not kept; -e with --logeion is an error."""
        import terminal
        status, out = terminal.run(
            self, [sys.executable, os.path.join(ROOT, 'words_tui.py'), '-e',
                   'friend'], [(F10, 1)],
            {'TERM': 'xterm', 'ESCDELAY': '25', 'NO_COLOR': '1',
             'PY_WORDS_HISTORY': self.history,
             'PY_WORDS_CONFIG': self.config},
            ready=b'amicus', name='words_tui.py')
        out = out.decode(errors='replace')
        self.assertEqual(status, 0)
        self.assertIn('amicus, amici', out)
        #  (PY_WORDS_CONFIG is a folder: its config.toml)
        kept = os.path.join(self.config, 'config.toml')
        if os.path.exists(kept):
            with open(kept, encoding='utf-8') as f:
                self.assertNotIn('to_latin = true', f.read())
        import subprocess
        result = subprocess.run(
            [sys.executable, os.path.join(ROOT, 'words_tui.py'), '-e',
             '--logeion', 'friend'], capture_output=True, text=True,
            env={**os.environ, 'PY_WORDS_CONFIG': self.config})
        self.assertEqual(result.returncode, 2)
        self.assertIn('Latin only', result.stderr)

    def test_resize(self):
        """A box follows the terminal's size, and one that no longer fits
        is closed (no crash): the help at 3 x 6, then at 2 x 4."""
        status, out = self.run_keys([
            ('\x1bOP', 1), ((12, 40), 1), ('\x1b', 0.5),
            ((3, 6), 1), ('\x1bOP', 1), ('\x1b', 0.5),
            ((30, 100), 1), ('\x1bOP', 1), ((2, 4), 1),
            ((30, 100), 1), (F10, 1)])
        self.assertEqual(status, 0)
        self.assertNotIn('Traceback', out)

    def test_colours(self):
        """The results in colour (the headword red: SGR 31), unless
        $NO_COLOR."""
        status, out = self.run_keys([('amicus\r', 1.5), (F10, 1)])
        self.assertEqual(status, 0)
        self.assertIn('\x1b[31m', out)
        status, out = self.run_keys([('amicus\r', 1.5), (F10, 1)],
                                    env={'NO_COLOR': '1'})
        self.assertIn('amic', out)
        self.assertNotIn('\x1b[31m', out)

    def test_history(self):
        with open(self.history, 'w') as f:
            f.write('laudatus\n')
        status, out = self.run_keys([
            ('amicorum\r', 1.5), (UP + UP + '\r', 1.5), (F10, 1)])
        self.assertEqual(status, 0)
        self.assertIn('laudāt-us', out)         # (de una sesión anterior)
        with open(self.history) as f:
            self.assertEqual(f.read().split(),
                             ['laudatus', 'amicorum', 'laudatus'])

    def test_clear_history(self):
        with open(self.history, 'w') as f:
            f.write('laudatus\n')
        status, out = self.run_keys([(F9, 0.8), ('y\r', 0.8), (F10, 1)])
        self.assertEqual(status, 0)
        self.assertFalse(os.path.exists(self.history))

    def test_english(self):
        status, out = self.run_keys([(F2, 0.5), ('friend\r', 2), (F10, 1)])
        self.assertEqual(status, 0)
        self.assertIn('English → Latin', out)
        self.assertIn('amicus', out)

    def test_source(self):
        """F8 changes the source to Logeion and back, and keeps it; F2 says
        that Logeion is searched in Latin only, and F4 that the editor is
        not for it.  (Logeion is not asked: see test_logeion.py.)"""
        import tomllib
        status, out = self.run_keys([(F8, 0.8), (F2, 0.8), (F4, 0.8),
                                     (F10, 1)])
        self.assertEqual(status, 0)
        self.assertIn('Searching in Logeion', out)
        self.assertIn('Logeion is searched in Latin only', out)
        self.assertIn('The dictionary editor edits this dictionary, not '
                      'Logeion', out)
        with open(os.path.join(self.config, 'config.toml'), 'rb') as f:
            self.assertEqual(tomllib.load(f)['logeion']['source'],
                             'logeion')
        status, out = self.run_keys([(F8, 0.8), (F10, 1)])
        self.assertIn('Searching in this dictionary.', out)
        with open(os.path.join(self.config, 'config.toml'), 'rb') as f:
            self.assertEqual(tomllib.load(f)['logeion']['source'], 'local')

    def test_direction_kept(self):
        """F2 is kept for the next start."""
        import tomllib
        status, out = self.run_keys([(F2, 0.8), (F10, 1)])
        with open(os.path.join(self.config, 'config.toml'), 'rb') as f:
            self.assertIs(tomllib.load(f)['search']['to_latin'], True)
        status, out = self.run_keys([(F10, 1)])
        self.assertEqual(status, 0)
        self.assertIn('English → Latin', out)

    def test_dictionary_of_logeion(self):
        """With Logeion, F5 chooses its dictionary (kept), not the
        language of the meanings."""
        import tomllib
        status, out = self.run_keys([(F8, 0.8), (F5, 0.8),
                                     (DOWN + '\r', 0.8), (F10, 1)])
        self.assertEqual(status, 0)
        self.assertIn('Dictionary (Enter chooses)', out)
        #  (primero el DMLBS; luego el siguiente)
        self.assertIn('Logeion: LaNe.', out)
        with open(os.path.join(self.config, 'config.toml'), 'rb') as f:
            data = tomllib.load(f)['logeion']
        self.assertEqual((data['source'], data['dictionary']),
                         ('logeion', 'lane'))

    def test_language_of_the_meanings(self):
        import tomllib
        import spanish
        data = spanish.datadir(tempfile.mkdtemp(dir=self.tmp.name))
        status, out = self.run_keys([(F5, 1), (DOWN + '\r', 1),
                                     ('est\r', 1.5), (F10, 1)],
                                    ['--datadir', data])
        self.assertEqual(status, 0)
        self.assertIn('Meanings (Enter chooses)', out)
        # debajo de los idiomas, los diccionarios del inglés
        self.assertIn('Dictionary: Lewis and Short', out)
        self.assertIn('The meanings are in Spanish.', out)
        self.assertIn('ser; existir;', out)
        with open(os.path.join(self.config, 'config.toml'), 'rb') as f:
            self.assertEqual(tomllib.load(f)['parameters']['language'], 'es')

    def test_settings(self):
        import tomllib
        # Show dictionary forms is the first setting: Space switches it
        # off
        status, out = self.run_keys([(F3, 1), (' ', 0.5), ('\x1b', 0.5),
                                     (F10, 1)])
        self.assertEqual(status, 0)
        self.assertIn('Settings', out)
        with open(os.path.join(self.config, 'config.toml'), 'rb') as f:
            data = tomllib.load(f)
        self.assertIs(data['parameters']['show_dictionary_forms'], False)
        # (the pause stays as saved, for the command line)
        self.assertIs(data['developer']['pause_in_screen_output'], True)

    def test_help_and_editor(self):
        status, out = self.run_keys([(F1, 0.8), ('\x1b', 0.5),
                                     (F4, 2), (F10, 1),     # the editor
                                     (F10, 1)])
        self.assertEqual(status, 0)
        self.assertIn('Help', out)
        self.assertIn('dictionary editor', out)


@unittest.skipUnless(_pty_available(), 'needs curses')
class KeyBarTests(unittest.TestCase):
    def test_help_and_quit_always_shown(self):
        """However narrow the terminal, the last line shows F1 (the help,
        which lists every key) and F10 (quit); the keys between them are
        dropped from the end."""
        import interface
        import words_tui
        before = interface.code()
        self.addCleanup(interface.use, before)
        for code in ('en', 'es'):
            interface.use(code)
            for keys in (words_tui.BAR, words_tui.BAR_LOGEION):
                full = words_tui.key_bar(200, keys)
                self.assertNotIn('F10', full[:-12])
                for width in (40, 60, 79, 99):
                    bar = words_tui.key_bar(width, keys)
                    self.assertLessEqual(len(bar), width)
                    self.assertTrue(bar.startswith('F1 '), bar)
                    self.assertIn('F10 ', bar)
                    self.assertTrue(full.startswith(bar.rsplit('  ', 1)[0]))
        interface.use('en')
        self.assertIn('F5 dictionary',
                      words_tui.key_bar(200, words_tui.BAR_LOGEION))


if __name__ == '__main__':
    unittest.main()
