"""Pruebas de los archivos de ajustes, la línea de comandos, el modo
interactivo, el convertidor y el paginador."""

import contextlib
import io
import os
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(
    __file__))))                        # el paquete, desde cualquier carpeta
import isolate  # noqa: F401,E402  (before anything that reads settings)

import config
import words as cli, words_convert as convert, xmldata
from lexicon import Lexicon
from session import Session
from settings import Settings, MODES

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DATA = os.path.join(ROOT, 'data')

LEXICON = None


def lexicon():
    global LEXICON
    if LEXICON is None:
        LEXICON = Lexicon.load(DATA)
    return LEXICON


class InTempDir(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.old_cwd = os.getcwd()
        os.chdir(self.tmp.name)

    def tearDown(self):
        os.chdir(self.old_cwd)
        self.tmp.cleanup()


class SettingsTests(InTempDir):

    def setUp(self):
        super().setUp()
        self.old_config = os.environ['PY_WORDS_CONFIG']
        os.environ['PY_WORDS_CONFIG'] = os.path.join(self.tmp.name,
                                                            'config')

    def tearDown(self):
        os.environ['PY_WORDS_CONFIG'] = self.old_config
        super().tearDown()

    def test_round_trip(self):
        s = Settings(trim_output=False, explain_codes=True, trim_medieval=True,
                     start_file_character='%')
        path = s.save('parameters')
        self.assertEqual(s.save('developer'), path)
        t = Settings()
        messages = t.load('/nonexistent')
        self.assertEqual(messages, [f'Using the settings in {path}'])
        self.assertEqual(t, s)

    def test_config_comes_first(self):
        """An old WORD.MOD is read, but the configuration file wins."""
        with open('WORD.MOD', 'w') as f:
            f.write('TRIM_OUTPUT   N\nDO_FIXES   N\n')
        Settings(trim_output=True, use_affixes=True,
                 explain_codes=True).save('parameters')
        s = Settings()
        messages = s.load('/nonexistent')
        # se leyeron los dos, y se añadió [developer] al archivo
        self.assertEqual(len(messages), 3)
        self.assertTrue(any(m.startswith('Completed the configuration')
                            for m in messages))
        self.assertTrue(s.trim_output and s.use_affixes and s.explain_codes)

    def test_bad_config(self):
        os.makedirs(os.environ['PY_WORDS_CONFIG'])
        path = os.path.join(os.environ['PY_WORDS_CONFIG'],
                            'config.toml')
        with open(path, 'w') as f:
            f.write('[parameters]\ntrim_output = "no"\ndo_fixes = false\n'
                    'colour = true\n[developer]\n'
                    'start_file_character = "a"\n')
        s = Settings()
        [message] = s.load('/nonexistent')
        self.assertIn('trim_output: must be true or false', message)
        self.assertIn('[parameters] colour: unknown setting', message)
        self.assertIn('start_file_character: must be one punctuation',
                      message)
        self.assertTrue(s.trim_output)
        self.assertFalse(s.use_affixes)
        self.assertEqual(s.start_file_character, '@')
        with open(path, 'w') as f:
            f.write('[parameters\n')
        [message] = Settings().load('/nonexistent')
        self.assertIn('its settings are not used', message)

    def test_old_files(self):
        """Files written by the Ada program, with modes that no longer
        exist."""
        with open(os.path.join(HERE, 'regression', 'WORD.MDV_template')) as f:
            text = f.read()
        with open('WORD.MDV', 'w') as f:
            f.write(text.replace('PAUSE_IN_SCREEN_OUTPUT            N',
                                 'PAUSE_IN_SCREEN_OUTPUT            Y'))
        s = Settings(pause_in_screen_output=False)
        self.assertEqual(s.read('WORD.MDV'), [])
        self.assertTrue(s.pause_in_screen_output)

    def test_removed_settings(self):
        """The settings of the files WORD.OUT, WORD.UNK and WORD.STA,
        which no longer exist, are passed over in silence, and dropped
        when the section is saved again."""
        import config
        os.makedirs(os.environ['PY_WORDS_CONFIG'])
        with open(config.config_path(), 'w') as f:
            f.write('[parameters]\nhave_output_file = true\n'
                    'trim_output = false\n[developer]\n'
                    'write_statistics_file = true\n')
        s = Settings()
        self.assertEqual(s.load('/nonexistent'),
                         [f'Using the settings in {config.config_path()}'])
        self.assertFalse(s.trim_output)
        s.save('parameters', only=['trim_output'])
        self.assertNotIn('have_output_file', config.section('parameters'))

    def test_renamed_settings(self):
        """The names of earlier versions are read as the new ones (two
        made one: on if either is; the new name wins), and the file is
        written again with the new names."""
        import config
        os.makedirs(os.environ['PY_WORDS_CONFIG'])
        with open(config.config_path(), 'w') as f:
            f.write('[parameters]\ndo_fixes = false\nshow_age = false\n'
                    'show_frequency = true\ndo_tricks = false\n'
                    'use_tricks = true\n[developer]\n'
                    'show_dictionary_codes = false\nomit_archaic = false\n')
        s = Settings()
        self.assertEqual(s.load('/nonexistent'),
                         [f'Using the settings in {config.config_path()}'])
        self.assertFalse(s.use_affixes)
        self.assertTrue(s.explain_codes)
        self.assertTrue(s.use_tricks)
        self.assertFalse(s.show_codes)      # (ahora es un parámetro)
        saved = config.read()               # (escrito con los nombres nuevos)
        self.assertEqual(saved['parameters'], {
            'use_tricks': True, 'use_affixes': False, 'explain_codes': True,
            'show_codes': False})
        self.assertEqual(saved['developer'], {})
        t = Settings()
        t.load('/nonexistent')
        self.assertEqual(t, s)

    def test_bad_line(self):
        with open('WORD.MOD', 'w') as f:
            f.write('TRIM_OUTPUT   maybe\nDO_FIXES   N\n')
        s = Settings()
        problems = s.read('WORD.MOD')
        self.assertEqual(len(problems), 1)
        self.assertTrue(s.trim_output)
        self.assertFalse(s.use_affixes)


def run(*args, stdin=''):
    return subprocess.run([sys.executable, os.path.join(ROOT, 'words.py'),
                           '--datadir', DATA] + list(args),
                          input=stdin.encode(), capture_output=True,
                          check=False)


class CommandLineTests(InTempDir):

    def test_words(self):
        out = run('amicus').stdout.decode()
        self.assertIn('amicus, amici  noun, 2nd declension', out)
        self.assertIn('amīc-us', out)

    def test_vocabulary(self):
        out = run('--vocabulary', 'Gallia', 'est', 'omnis', 'divisa', 'in',
                  'partes', 'tres', 'xyzzy').stdout.decode()
        self.assertIn('Vocabulary: 8 words, 7 lemmas', out)
        self.assertIn('  Gallia, Galliae  noun, 1st declension', out)
        self.assertIn('(unknown: xyzzy)', out)
        out = run('-V', '-f', '-', stdin='rosa rosae\nrosam\n').stdout
        self.assertIn('rosa, rosae  noun, 1st declension, feminine  ×3',
                      out.decode())

    def test_meanings_only(self):
        out = run('-m', 'amicus').stdout.decode()
        self.assertIn('A friend, patron', out)
        self.assertNotIn('amīc-us', out)

    def test_config_is_made_at_the_first_start(self):
        folder = tempfile.mkdtemp()
        path = os.path.join(folder, 'py-words', 'config.toml')
        env = dict(os.environ, PY_WORDS_CONFIG=os.path.dirname(path))
        command = [sys.executable, os.path.join(ROOT, 'words.py')]
        result = subprocess.run(command + ['amo'], env=env,
                                capture_output=True)
        self.assertEqual(result.returncode, 0)
        self.assertTrue(os.path.isfile(path))       # (y su carpeta)
        with open(path) as f:
            text = f.read()
        self.assertIn('[parameters]\n', text)
        self.assertIn('trim_output = true', text)
        # --config lo muestra; un segundo arranque lo deja como está
        result = subprocess.run(command + ['--config'], env=env,
                                capture_output=True)
        self.assertEqual(result.stdout.decode(),
                         f'The configuration file is {path}\n')
        os.utime(path, (0, 0))
        subprocess.run(command + ['amo'], env=env, capture_output=True)
        self.assertEqual(os.path.getmtime(path), 0)
        # ahí se puede dar la carpeta de datos
        os.environ['PY_WORDS_CONFIG'], old = os.path.dirname(path), \
            os.environ['PY_WORDS_CONFIG']
        try:
            data = config.read()
            data['data']['folder'] = '/nonexistent/py-words-data'
            config.write(data)
        finally:
            os.environ['PY_WORDS_CONFIG'] = old
        result = subprocess.run(command + ['amo'], env=env,
                                capture_output=True)
        self.assertIn(b'/nonexistent/py-words-data', result.stderr)

    def test_interactive_start_says_so(self):
        folder = tempfile.mkdtemp()
        os.environ['PY_WORDS_CONFIG'], old = folder, \
            os.environ['PY_WORDS_CONFIG']
        try:
            messages = Settings().load('/nonexistent')
            path = os.path.join(folder, 'config.toml')
            self.assertEqual(messages, [
                f'Created the configuration file {path}, with the settings '
                'in use'])
            self.assertEqual(Settings().load('/nonexistent'),
                             [f'Using the settings in {path}'])
            # a file with only the fonts (made by "Font…") is completed,
            # keeping them
            with open(path, 'w') as f:
                f.write('[fonts]\ntext_size = 12\n')
            messages = Settings(trim_output=False).load('/nonexistent')
            self.assertEqual(messages, [
                f'Completed the configuration file {path}, with the '
                'settings in use'])
            self.assertEqual(config.section('fonts'), {'text_size': 12})
            self.assertIs(config.section('parameters')['trim_output'],
                          False)
            self.assertIn('pearse_codes', config.section('developer'))
        finally:
            os.environ['PY_WORDS_CONFIG'] = old

    def test_glosses_or_words(self):
        """use_glosses (on by default) and --glosses / --no-glosses."""
        self.assertIn('amāv-istī      2SG.PRF.ACT.IND',
                      run('amavisti').stdout.decode())
        self.assertIn('amāv-istī      2nd person singular perfect active '
                      'indicative', run('--no-glosses', 'amavisti')
                      .stdout.decode())
        config_dir = os.path.join(self.tmp.name, 'config')
        os.makedirs(config_dir)
        with open(os.path.join(config_dir, 'config.toml'), 'w') as f:
            f.write('[parameters]\nuse_glosses = false\n')
        old = os.environ['PY_WORDS_CONFIG']
        os.environ['PY_WORDS_CONFIG'] = config_dir
        try:
            self.assertIn('genitive plural', run('amicorum').stdout.decode())
            self.assertIn('GEN.PL', run('--glosses', 'amicorum')
                          .stdout.decode())
        finally:
            os.environ['PY_WORDS_CONFIG'] = old

    def test_english(self):
        out = run('-e', 'friend', '--pos', 'ADJ').stdout.decode()
        self.assertIn('adjective', out)
        self.assertNotIn('noun', out)

    def test_file_and_output(self):
        with open('in.txt', 'w') as f:
            f.write('rem acu\n~E\nfriend\n')
        result = run('-f', 'in.txt', '-o', 'out.txt')
        self.assertEqual(result.stdout, b'')
        with open('out.txt') as f:
            out = f.read()
        self.assertIn('res, rei', out)
        self.assertIn('amicus, amici', out)

    def test_standard_input(self):
        out = run(stdin='rem\n').stdout.decode()
        self.assertIn('res, rei', out)

    def test_version(self):
        out = run('--version').stdout.decode()
        self.assertIn('py-words', out)
        self.assertIn('William Whitaker', out)
        self.assertIn('nicolasvaughan@proton.me', out)
        self.assertIn('https://github.com/nivaca/py-words', out)
        self.assertIn('Associate Professor of Literature', out)
        self.assertIn('Universidad de los Andes, Bogotá, Colombia', out)

    def test_window_arguments(self):
        """The windows: their words, -e, their options; -que is a word,
        --help the usage, and an unknown --option an error."""
        import contextlib
        import arguments
        self.assertEqual(arguments.window(['-e', 'friend', 'N'], 'w'),
                         ('friend N', True, set()))
        self.assertEqual(arguments.window(['-que', '--bg'], 'w',
                                          {'--bg': 'x'}),
                         ('-que', False, {'--bg'}))
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), self.assertRaises(SystemExit) \
                as done:
            arguments.window(['--help'], 'w', {'--bg': 'in the tray'})
        self.assertEqual(done.exception.code, 0)
        self.assertIn('--bg', out.getvalue())
        with contextlib.redirect_stderr(err), self.assertRaises(SystemExit) \
                as done:
            arguments.window(['--nonsense'], 'w')
        self.assertEqual(done.exception.code, 2)
        self.assertIn('unknown option: --nonsense', err.getvalue())

    def test_missing_file(self):
        """-f with a file that is not there: one line, and status 1."""
        missing = os.path.join(self.tmp.name, 'none.txt')
        for args in (('-f', missing), ('-V', '-f', missing)):
            result = run(*args)
            self.assertEqual(result.returncode, 1)
            self.assertIn(b'cannot read', result.stderr)
            self.assertNotIn(b'Traceback', result.stderr)

    def test_bad_data_directory(self):
        result = run('--datadir', self.tmp.name, 'rem')
        self.assertEqual(result.returncode, 1)
        self.assertIn(b'dictionary.xml', result.stderr)


class InteractiveTests(InTempDir):

    def session(self):
        out = io.StringIO()
        return Session(lexicon(), Settings(pause_in_screen_output=False),
                       write=out.write), out

    def test_dictionary_line(self):
        """show_entry_source gives each entry's number in its
        dictionary file (not in the golden files: it changes whenever a
        word is added)."""
        session, out = self.session()
        session.settings.show_entry_source = True
        session.process('amicorum')
        amicus = next(e for e in lexicon().entries
                      if e.meaning.startswith('friend, ally, disciple'))
        self.assertIn(f'amicus, amici  noun, 2nd declension, masculine  '
                      f'[XXXBO]  (general dictionary)  (entry {amicus.id})',
                      out.getvalue())

    def repl(self, *lines):
        #  (~E y ~L conservan la dirección: se olvida tras la prueba)
        self.addCleanup(config.update, 'search', {})
        session, out = self.session()
        replies = iter(lines)

        def ask(prompt):
            """The next reply (KeyboardInterrupt: as if Ctrl-C was
            pressed)."""
            out.write(prompt)
            try:
                reply = next(replies)
            except StopIteration:
                raise EOFError
            if reply is KeyboardInterrupt:
                raise KeyboardInterrupt
            return reply
        cli.repl(session, ask, out.write)
        return session, out.getvalue()

    def test_about(self):
        _, out = self.repl('~a')
        self.assertIn('William Whitaker', out)
        self.assertIn('Associate Professor of Literature', out)

    def test_ctrl_c_at_the_prompt_does_not_quit(self):
        _, out = self.repl(KeyboardInterrupt, 'amicus')
        self.assertIn('Ctrl-C does not quit', out)
        self.assertIn('amicus, amici', out)         # (and it goes on)

    def test_ctrl_c_stops_a_dialogue(self):
        session, out = self.repl('#', 'n', KeyboardInterrupt, 'amicus')
        self.assertIn('(interrupted)', out)
        self.assertIn('A friend, patron', out)      # (without dictionary forms)
        self.assertFalse(session.settings.show_dictionary_forms)  # (done)
        self.assertNotEqual(config.section('parameters').get(
            'show_dictionary_forms'), False)        # (no se guarda)

    def test_ctrl_c_outside_interactive_mode(self):
        """Ctrl-C ends the program quietly (no traceback)."""
        from unittest import mock
        with mock.patch.object(cli, 'load', side_effect=KeyboardInterrupt), \
                self.assertRaises(SystemExit) as e, \
                contextlib.redirect_stderr(io.StringIO()):
            cli.main(['amicus'])
        self.assertEqual(e.exception.code, 130)

    def test_lookup_and_quit(self):
        _, out = self.repl('amicus', '', '', 'never read')
        #  (el nombre y la versión, pero no los créditos)
        from version import VERSION
        self.assertTrue(out.startswith(
            f'py-words {VERSION}: A Latin Dictionary\nType a Latin word'))
        self.assertIn('amicus, amici', out)
        self.assertIn('another empty line quits', out)

    def test_language(self):
        _, out = self.repl('~E', 'friend', '~L', 'amicus')
        self.assertIn('English to Latin', out)
        self.assertIn('amīc-us', out)

    def test_file(self):
        with open('words.txt', 'w') as f:
            f.write('rem\n')
        _, out = self.repl('@words.txt', '@missing.txt')
        self.assertIn('res, rei', out)
        self.assertIn('Cannot read missing.txt', out)

    def test_parameters_dialogue(self):
        # show_dictionary_forms: N; show_only_meanings: Enter; then a space
        # skips the rest
        session, out = self.repl('#', 'n', '', ' ')
        self.assertIn('What the results show:', out)
        self.assertFalse(session.settings.show_dictionary_forms)
        # (no se guarda: saltarse el resto se salta también la pregunta)
        self.assertNotEqual(config.section('parameters').get(
            'show_dictionary_forms'), False)

    def test_parameters_help_and_save(self):
        # show_dictionary_forms (after ?), then the others, the interface
        # (Enter keeps it), and save
        replies = ['#', '?', 'y'] + [''] * (len(MODES) - 1) + ['', 'y']
        session, out = self.repl(*replies)
        self.assertIn('Show each entry with its principal parts', out)
        self.assertIn('How words are looked up:', out)
        self.assertIn(f'Saved in {config.config_path()}', out)
        self.assertIs(config.section('parameters')['show_dictionary_forms'],
                      True)
        os.remove(config.config_path())

    def test_developer_modes(self):
        # show_entry_source: Y, then stop
        session, out = self.repl('!', 'y', ' ', 'rem')
        self.assertTrue(session.settings.show_entry_source)
        self.assertFalse(os.path.exists('WORD.STA'))


class ConvertTests(InTempDir):
    DICTLINE = ('amic               amic                                   '
                '                    N      2 1 M P          X X X B O '
                'friend, ally;\r\n')
    INFLECTS = ('-- nouns\r\nN      2 1 NOM S M  1 2 us  X A   -- note\r\n')
    UNIQUES = 'memento\r\nV      0 0 FUTP ACTIVE  IMP 2 S TRANS     ' \
        'X X X B X\r\nremember!;\r\n'
    ADDONS = ('TACKON que\r\nX\r\n-que = and;\r\n'
              'PREFIX ad\r\nX X\r\n- to, towards;\r\n'
              'SUFFIX ic\r\nN 1 ADJ 1 1 POS 2\r\n-ic; of;\r\n')

    def test_convert(self):
        for name, text in (('DICTLINE.GEN', self.DICTLINE),
                           ('INFLECTS.LAT', self.INFLECTS),
                           ('UNIQUES.LAT', self.UNIQUES),
                           ('ADDONS.LAT', self.ADDONS)):
            with open(name, 'w', encoding='latin-1', newline='') as f:
                f.write(text)
        written = list(convert.convert('.', '.'))
        self.assertEqual(written, ['dictionary.xml', 'inflections.xml',
                                   'uniques.xml', 'addons.xml'])
        [(entry, _)] = xmldata.read_dictionary('dictionary.xml')
        self.assertEqual(entry.stems, ('amic', 'amic', '', ''))
        self.assertEqual(entry.meaning, 'friend, ally;')
        [(infl, _)] = xmldata.read_inflections('inflections.xml')
        self.assertEqual((infl.ending, infl.key), ('us', 1))
        with open('inflections.xml') as f:
            self.assertIn('<!-- note-->', f.read())
        [(u, _)] = xmldata.read_uniques('uniques.xml')
        self.assertEqual(u.word, 'memento')
        addons = [a for a, _ in xmldata.read_addons('addons.xml')]
        self.assertEqual([a.fix for a in addons], ['que', 'ad', 'ic'])
        self.assertEqual(addons[2].target.pos.name, 'ADJ')

    def test_error(self):
        with open('DICTLINE.GEN', 'w') as f:
            f.write(self.DICTLINE.replace('N      2 1', 'Q      2 1'))
        with self.assertRaises(convert.ConvertError):
            convert.convert_dictline('DICTLINE.GEN')



#  Un paginador para las pruebas: añade lo que recibe, y $LESS, al
#  archivo $FAKE_PAGER_OUT
FAKE_PAGER = """import os, sys
data = sys.stdin.buffer.read()
with open(os.environ['FAKE_PAGER_OUT'], 'ab') as f:
    f.write(('<' + os.environ.get('LESS', '') + '>').encode() + data)
"""


class PagerTests(InTempDir):
    """Long results in the system's pager (words.Pager)."""

    def setUp(self):
        super().setUp()
        script = os.path.join(self.tmp.name, 'pager.py')
        with open(script, 'w') as f:
            f.write(FAKE_PAGER)
        self.paged = os.path.join(self.tmp.name, 'paged')
        env = {'PAGER': f'{sys.executable} {script}',
               'FAKE_PAGER_OUT': self.paged, 'COLUMNS': '40', 'LINES': '10'}
        patch = mock.patch.dict(os.environ, env)
        patch.start()
        self.addCleanup(patch.stop)
        self.session = Session(lexicon(), Settings())
        self.written = []

    def pager(self, ask=None, terminal=True):
        return cli.Pager(self.session, ask, self.written.append, terminal)

    def shown(self) -> str:
        if not os.path.exists(self.paged):
            return ''
        with open(self.paged, encoding='utf-8') as f:
            return f.read()

    def test_long_results_are_paged(self):
        text = ''.join(f'line {n}\n' for n in range(20))
        self.pager().write(text)
        self.assertEqual(self.shown(), '<FRX>' + text)
        self.assertEqual(self.written, [])

    def test_short_results_are_not(self):
        self.pager().write('amo\n  amo, amare\n')
        self.assertEqual(self.written, ['amo\n  amo, amare\n'])
        self.assertEqual(self.shown(), '')

    def test_wrapped_and_styled_lines(self):
        #  (una línea de 100 letras ocupa tres de 40; los códigos, ninguna)
        self.assertEqual(cli.screen_lines('x' * 100 + '\nab', 40), 4)
        self.assertEqual(cli.screen_lines('\033[1mab\033[0m', 2), 1)
        self.assertEqual(cli.screen_lines(
            '\033]8;;https://example.org\033\\ab\033]8;;\033\\', 2), 1)
        self.pager().write('x' * 400 + '\n')
        self.assertTrue(self.shown())

    def test_less_options_of_the_user(self):
        os.environ['LESS'] = 'R'
        self.pager().write('x\n' * 30)
        self.assertTrue(self.shown().startswith('<R>'))

    def test_not_a_terminal_or_turned_off(self):
        self.pager(terminal=False).write('x\n' * 30)
        self.session.settings.pause_in_screen_output = False
        self.pager().write('y\n' * 30)
        self.assertEqual(self.shown(), '')
        self.assertEqual(self.written, ['x\n' * 30, 'y\n' * 30])

    def test_no_pager(self):
        os.environ['PAGER'] = 'cat'
        self.assertIsNone(cli.system_pager())
        os.environ['PAGER'] = 'no-such-pager-here'
        self.assertIsNone(cli.system_pager())
        #  (interactive mode pauses instead after each screenful)
        asked = []
        self.pager(ask=asked.append).write('x\n' * 30)
        self.assertEqual(asked, ['-- more (Enter) --'])
        self.assertEqual(self.shown(), '')

    def test_held_results_are_paged_together(self):
        pager = self.pager()
        with pager.hold():
            pager.write('a\n' * 6)
            pager.write('b\n' * 6)
            self.assertEqual(self.shown(), '')
        self.assertEqual(self.shown(), '<FRX>' + 'a\n' * 6 + 'b\n' * 6)

    def test_a_file_is_paged_once(self):
        self.session.write = self.pager().write
        path = os.path.join(self.tmp.name, 'lines.txt')
        with open(path, 'w') as f:
            f.write('arma virumque cano\nTroiae qui primus\n')
        cli.run_file(self.session, path, self.written.append)
        self.assertEqual(self.shown().count('<FRX>'), 1)
        self.assertIn('primus', self.shown())

    def test_never_into_a_pipe(self):
        out = run('arma', 'virumque', 'cano', 'Troiae').stdout.decode()
        self.assertIn('arm-a', out)
        self.assertEqual(self.shown(), '')


if __name__ == '__main__':
    unittest.main()
