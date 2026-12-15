"""Pruebas de las ventanas (words_gui.py, words_edit_gui.py y sus
módulos gui_*.py), hechas con Qt.  Corren sin pantalla (la plataforma
"offscreen" de Qt), y se omiten si PySide6 no está instalado."""

import os
import sys
import time
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(
    __file__))))                        # el programa, desde cualquier carpeta
import isolate  # noqa: E402,F401  (before anything that reads settings)

os.environ['QT_QPA_PLATFORM'] = 'offscreen'
try:
    from PySide6.QtCore import QUrl
    from PySide6.QtWidgets import QApplication, QMenu, QPushButton
    HAVE_QT = True
except ImportError:
    HAVE_QT = False

from test_gui_settings import DATA  # noqa: E402

#  Lo que muestra words.py para amicorum (una entrada, sus códigos, su
#  significado y una forma con su análisis)
SAMPLE = '\n'.join([
    'amicorum',
    '  amicus, amici  noun, 2nd declension, masculine  [XXXBO]',
    '    friend, ally;',
    '    amīc-ōrum      GEN.PL',
    '  (a note)'])


def app():
    """The application of Qt, made once."""
    import interface
    interface.use('en')
    from gui_theme import application
    return application()


def wait(ready, seconds=60):
    """Lets Qt work until READY() is true."""
    end = time.time() + seconds
    while time.time() < end:
        QApplication.processEvents()
        if ready():
            return
        time.sleep(0.01)
    raise AssertionError('timed out')


@unittest.skipUnless(HAVE_QT, 'needs PySide6')
class ResultsTests(unittest.TestCase):
    """The results: styles, links, tooltips, the double click and the
    find bar."""

    def setUp(self):
        app()
        from gui_fonts import Fonts
        from gui_results import Results
        from gui_theme import Theme
        self.looked_up = []
        self.results = Results(
            Fonts.of(), Theme.of(),
            lambda query, to_latin: self.looked_up.append((query, to_latin)),
            explain_codes=lambda codes: f'codes {codes}',
            explain_analysis=lambda analysis: f'analysis {analysis}')
        self.results.resize(800, 500)
        self.results.show()

    def tearDown(self):
        self.results.deleteLater()

    def test_text_links_and_tooltips(self):
        r = self.results
        r.show_text(SAMPLE)
        self.assertEqual(r.plain_text(), SAMPLE)
        self.assertEqual(r.anchors(), [('amicus', 'look:0')])
        self.assertEqual(r.tooltip_at('[XXXBO]'), 'codes XXXBO')
        self.assertEqual(r.tooltip_at('GEN.PL'), 'analysis GEN.PL')
        r._follow(QUrl('look:0'))
        self.assertEqual(self.looked_up, [('amicus', False)])

    def test_double_click(self):
        r = self.results
        r.show_text(SAMPLE)
        text = r.plain_text()
        #  una forma, entera; una palabra de los significados, al latín
        self.assertEqual(r.word_at(text.index('ōrum')), ('amīcōrum', False))
        self.assertEqual(r.word_at(text.index('ally')), ('ally', True))
        self.assertTrue(r.double_click(text.index('friend')))
        self.assertEqual(self.looked_up, [('friend', True)])

    def test_find(self):
        r = self.results
        r.show_text(SAMPLE)
        r.show_find()
        r.find_entry.setText('amic')
        r._search()
        self.assertEqual(len(r.matches), 3)
        self.assertIn('3', r.find_count.text())
        r.step(1)
        self.assertEqual(r.match, 1)
        r.hide_find()
        self.assertEqual(r.matches, [])
        self.assertEqual(r.text.extraSelections(), [])

    def test_welcome_and_plain(self):
        r = self.results
        r.show_welcome('Welcome.', [('amo', 'amo', False),
                                    ('love', 'love', True)])
        self.assertIn('Welcome.', r.plain_text())
        self.assertEqual([t for t, _ in r.anchors()], ['amo', 'love'])
        r._follow(QUrl('look:1'))
        self.assertEqual(self.looked_up, [('love', True)])
        r.show_text(SAMPLE, styled=False)
        self.assertEqual(r.anchors(), [])
        self.assertEqual(r.plain_text(), SAMPLE)

    def test_redrawn_with_the_look(self):
        from gui_theme import Theme
        r = self.results
        r.show_text(SAMPLE)
        theme = Theme.of()
        before = theme.dark
        try:
            theme.set(not before)
            self.assertEqual(r.plain_text(), SAMPLE)
            self.assertEqual(r.anchors(), [('amicus', 'look:0')])
        finally:
            theme.set(before)


@unittest.skipUnless(HAVE_QT, 'needs PySide6')
class EditorKeysTests(unittest.TestCase):
    """The editor has the keys of words_edit.py (F2 to F6)."""

    def test_keys(self):
        import tempfile
        import shutil
        import words_edit_gui
        from test_editor import DATA_FILES, DATA as EDITOR_DATA
        app()
        with tempfile.TemporaryDirectory() as tmp:
            for name in DATA_FILES:
                shutil.copy(os.path.join(EDITOR_DATA, name), tmp)
            w = words_edit_gui.EditorWindow(tmp)
            try:
                keys = {k.toString() for a in w.actions()
                        for k in a.shortcuts()}
                for key in ('F2', 'Ctrl+S', 'F3', 'F4', 'Ctrl+N', 'F5',
                            'F6', 'Ctrl+F'):
                    self.assertIn(key, keys)
                saved = []
                w.save = lambda: saved.append(1)
                [save] = [a for a in w.actions()
                          if 'F2' in [k.toString() for k in a.shortcuts()]]
                #  (the action presses the button, whose slot was bound
                #  before: it is pressed, and the button says its keys)
                button = [b for b in w.findChildren(QPushButton)
                          if b.toolTip() == 'F2  Ctrl+S']
                self.assertEqual(len(button), 1)
            finally:
                w.editor.dirty = False
                w.close()
                w.deleteLater()


@unittest.skipUnless(HAVE_QT, 'needs PySide6')
class EditorCloseTests(unittest.TestCase):
    """Closing the editor when its save fails keeps it open."""

    def test_failed_save_keeps_window(self):
        import tempfile
        import shutil
        import words_edit_gui
        from test_editor import DATA_FILES, DATA as EDITOR_DATA
        app()
        with tempfile.TemporaryDirectory() as tmp:
            for name in DATA_FILES:
                shutil.copy(os.path.join(EDITOR_DATA, name), tmp)
            w = words_edit_gui.EditorWindow(tmp)
            w.show()
            w.editor.dirty = True

            def fail(values):
                raise OSError('disk full')
            w.editing.save = fail
            old_ask, old_error = words_edit_gui.ask, words_edit_gui.error
            words_edit_gui.ask = lambda *a, **k: True       # "Save"
            words_edit_gui.error = lambda *a, **k: None
            try:
                w.close()
                QApplication.processEvents()
                self.assertTrue(w.isVisible())
                self.assertTrue(w.editor.dirty)
                #  (sin guardar, "No": se cierra)
                words_edit_gui.ask = lambda *a, **k: False
                w.close()
                QApplication.processEvents()
                self.assertFalse(w.isVisible())
            finally:
                words_edit_gui.ask = old_ask
                words_edit_gui.error = old_error
                w.deleteLater()


@unittest.skipUnless(HAVE_QT, 'needs PySide6')
class WindowTests(unittest.TestCase):
    """The main window, with the test data."""

    def setUp(self):
        app()
        import words_gui
        self.window = words_gui.App(DATA)
        self.window.show()
        wait(lambda: self.window.session is not None and
             not self.window.busy)

    def tearDown(self):
        import interface
        self.window.close()
        self.window.deleteLater()
        QApplication.processEvents()
        interface.use('en')

    def look_up(self, query, to_latin=False):
        w = self.window
        w.look_up(query, to_latin)
        wait(lambda: not w.busy and query in w.results.plain_text())

    def test_look_up(self):
        w = self.window
        self.look_up('amicorum')
        self.assertIn('amicus, amici', w.results.plain_text())
        self.assertIn('amicorum', w.history.recent())
        self.assertEqual(w.entry.currentText(), 'amicorum')
        #  la forma de diccionario, un enlace a su búsqueda
        self.assertIn(('amicus', 'look:0'), w.results.anchors())

    def test_keys_of_the_terminal(self):
        """F2, F7 and F8 do what they do in words_tui.py."""
        from PySide6.QtGui import QKeySequence
        w = self.window
        keys = {a.shortcut().toString(): a.text()
                for menu in w.menuBar().findChildren(QMenu)
                for a in menu.actions()}
        for key in ('F2', 'F3', 'F4', 'F5', 'F6', 'F7', 'F8', 'F9'):
            self.assertIn(key, keys)
        self.assertNotIn(QKeySequence('F10').toString(), keys)
        before = w.choices.to_latin
        w.other_direction()
        self.assertEqual(w.choices.to_latin, not before)
        w.other_direction()
        self.look_up('amicorum')
        w.copy_results()
        self.assertIn('amicus, amici',
                      QApplication.clipboard().text())
        w.other_source()
        self.assertTrue(w.choices.logeion)
        w.other_direction()                 # (Latin only)
        self.assertIn('Latin only', w.status.text())
        w.set_busy(False)
        w.other_source()
        self.assertFalse(w.choices.logeion)

    def test_back_and_forward(self):
        w = self.window
        self.assertFalse(w.back_action.isEnabled())
        self.look_up('amicorum')
        self.look_up('arma')
        self.assertTrue(w.back_action.isEnabled())
        self.assertFalse(w.forward_action.isEnabled())
        w.go(-1)
        self.assertIn('amicus, amici', w.results.plain_text())
        self.assertEqual(w.entry.currentText(), 'amicorum')
        self.assertTrue(w.forward_action.isEnabled())
        w.go(1)
        self.assertIn('armum', w.results.plain_text())
        #  (a new search forgets what was ahead)
        w.go(-1)
        self.look_up('rem')
        self.assertFalse(w.forward_action.isEnabled())
        self.assertEqual([v[0] for v in w.visited],
                         ['amicorum', 'rem'])

    def test_size_kept(self):
        """The size at closing comes back at the next start."""
        import config
        import words_gui
        w = self.window
        w.resize(700, 500)
        w.close()
        kept = config.section('window')
        self.assertEqual((kept['width'], kept['height'], kept['maximized']),
                         (700, 500, False))
        other = words_gui.App(DATA)
        try:
            self.assertEqual((other.width(), other.height()), (700, 500))
        finally:
            other.close()
            other.deleteLater()
        #  (a value written by hand that makes no sense: the usual one)
        config.update('window', {**kept, 'width': 5, 'height': 'big'})
        other = words_gui.App(DATA)
        try:
            self.assertEqual((other.width(), other.height()),
                             words_gui.App.SIZE)
        finally:
            config.update('window', {})
            other.close()
            other.deleteLater()

    def test_failed_reload(self):
        """A reload that fails keeps the window, and the dictionary."""
        from unittest import mock
        w = self.window
        before = w.session
        with mock.patch('words_gui.error'), \
                mock.patch('words_gui.Lexicon.load',
                           side_effect=OSError('gone')):
            w.reload()
            wait(lambda: 'not loaded again' in w.status.text())
        self.assertIs(w.session, before)
        self.assertTrue(w.isVisible())
        self.assertFalse(w.busy)

    def test_to_latin_and_vocabulary(self):
        w = self.window
        self.look_up('friend', to_latin=True)
        self.assertTrue(w.to_latin.isChecked())
        self.assertIn('amicus', w.results.plain_text())
        w.set_direction(False)
        w.entry.setEditText('amicus amicum amat')
        w.vocabulary()
        wait(lambda: not w.busy and 'Vocabulary' in
             w.results.plain_text())
        self.assertIn('amicus', w.results.plain_text())

    def test_menus(self):
        names = [a.text() for a in self.window.menuBar().actions()]
        self.assertEqual(names, ['&Dictionary', '&Edit', '&View', '&Help'])

    def test_dark_mode_is_kept(self):
        import config
        from gui_theme import SECTION, Theme
        w = self.window
        before = Theme.of().dark
        try:
            w.choose_dark(not before)
            self.assertEqual(config.section(SECTION).get('dark_mode'),
                             not before)
            self.assertEqual(w.dark_action.isChecked(), not before)
        finally:
            w.choose_dark(before)

    def test_settings_dialog(self):
        w = self.window
        w.settings_dialog()
        dialog = w.settings_window
        before = w.setting('show_codes')
        dialog.boxes['show_codes'].setChecked(not before)
        self.assertEqual(w.setting('show_codes'), not before)
        dialog.boxes['show_codes'].setChecked(before)
        #  un ajuste que depende de otro, en gris sin él
        from settings import DEPENDS
        child, parent = next(iter(DEPENDS.items()))
        self.assertEqual(dialog.boxes[child].isEnabled(),
                         bool(w.setting(parent)))
        dialog.close()

    def test_interface_language(self):
        w = self.window
        w.change_setting('interface', 'es')
        self.assertEqual(w.button.text(), 'Buscar')
        self.assertEqual(w.interface_button.text(), 'ES')
        self.assertEqual(w.menuBar().actions()[0].text(), '&Diccionario')
        w.change_setting('interface', 'en')
        self.assertEqual(w.button.text(), 'Look up')

    def test_about_and_help(self):
        w = self.window
        w.about()
        self.assertTrue(w.about_window.isVisible())
        w.about_window.close()
        w.help()
        from PySide6.QtWidgets import QTextBrowser
        self.assertIn('Latin', w.help_window.findChild(
            QTextBrowser).toPlainText())
        w.help_window.close()

    def test_whats_new(self):
        from PySide6.QtWidgets import QTextBrowser
        from version import VERSION
        w = self.window
        helping = w.menuBar().actions()[-1].menu()
        self.assertIn("What's new…", [a.text() for a in helping.actions()])
        w.whats_new()
        text = w.news_window.findChild(QTextBrowser).toPlainText()
        self.assertTrue(text.startswith(VERSION), text[:40])
        w.news_window.close()
        #  en el idioma de la interfaz
        w.change_setting('interface', 'es')
        try:
            w.whats_new()
            self.assertIn('Las órdenes con ~', w.news_window.findChild(
                QTextBrowser).toPlainText())
            w.news_window.close()
        finally:
            w.change_setting('interface', 'en')


class UserPySideTests(unittest.TestCase):
    """A PySide6 of pip in ~/.local that makes Python abort: the windows
    start again without the user's packages (python -s)."""

    def test_started_again_without_the_user_packages(self):
        from unittest import mock
        import version
        tried = []

        def imports(python, *options):
            tried.append(options)
            return options == ('-s',)       # (dies without -s)
        with mock.patch.object(version, '_user_pyside', return_value=True), \
                mock.patch.object(version, '_imports_pyside', imports), \
                mock.patch('os.execv') as execv:
            version.check_pyside()
        self.assertEqual(tried, [(), ('-s',)])
        python, argv = execv.call_args.args
        self.assertEqual(argv[:2], [python, '-s'])

    def test_nothing_when_it_loads(self):
        from unittest import mock
        import version
        with mock.patch.object(version, '_user_pyside', return_value=True), \
                mock.patch.object(version, '_imports_pyside',
                                  return_value=True), \
                mock.patch('os.execv') as execv:
            try:
                version.check_pyside()
            except SystemExit:
                pass                        # (no PySide6 here at all)
        execv.assert_not_called()

    def test_tk_without_pyside(self):
        """Without PySide6, the windows of Tk if Tk is there (False), and
        a message on the terminal; without either, the program stops."""
        import contextlib
        import io
        from unittest import mock
        import version
        gone = {'PySide6': None, 'PySide6.QtWidgets': None}
        with mock.patch.object(version, '_user_pyside', return_value=False), \
                mock.patch.dict(sys.modules, gone):
            with mock.patch.object(version, '_have_tk', return_value=True), \
                    contextlib.redirect_stderr(io.StringIO()) as said:
                self.assertFalse(version.check_pyside())
            self.assertIn('windows of Tk', said.getvalue())
            with mock.patch.object(version, '_have_tk',
                                   return_value=False), \
                    self.assertRaises(SystemExit) as stop:
                version.check_pyside()
            self.assertIn('python3-pyside6', str(stop.exception.code))
            #  (fallback=False: the message, even with Tk)
            with self.assertRaises(SystemExit):
                version.check_pyside(fallback=False)


class WindowsChoiceTests(unittest.TestCase):
    """The choice of the windows, Qt or Tk, in config.toml."""

    def setUp(self):
        import tempfile
        self.tmp = tempfile.TemporaryDirectory()
        self.old = os.environ['PY_WORDS_CONFIG']
        os.environ['PY_WORDS_CONFIG'] = self.tmp.name

    def tearDown(self):
        os.environ['PY_WORDS_CONFIG'] = self.old
        self.tmp.cleanup()

    def test_kept_with_the_dark_mode(self):
        import config
        import version
        self.assertEqual(version.chosen_windows(), 'qt')    # (the usual)
        config.update('appearance', {'dark_mode': True})
        version.choose_windows('tk')
        self.assertEqual(version.chosen_windows(), 'tk')
        self.assertIs(config.section('appearance')['dark_mode'], True)
        config.update('appearance', {'windows': 'gtk'})     # (nonsense)
        self.assertEqual(version.chosen_windows(), 'qt')

    def test_the_moon_keeps_the_choice(self):
        """The dark mode, changed in the window, leaves windows alone."""
        from unittest import mock
        import config
        import version
        version.choose_windows('tk')
        theme = mock.Mock(dark=False)
        if isolate.display():
            import gui_theme
            gui_theme.Theme.set(theme, True)
        self.assertEqual(version.chosen_windows(), 'tk')
        if isolate.display():
            self.assertIs(config.section('appearance')['dark_mode'], True)

    def test_tk_when_chosen(self):
        from unittest import mock
        import version
        version.choose_windows('tk')
        with mock.patch.object(version, '_have_tk', return_value=True):
            self.assertFalse(version.check_pyside())
        #  (sin Tk: Qt, como siempre)
        with mock.patch.object(version, '_have_tk', return_value=False), \
                mock.patch.object(version, '_user_pyside',
                                  return_value=False):
            try:
                self.assertTrue(version.check_pyside())
            except SystemExit:
                pass                        # (no PySide6 here at all)

    def test_started_again(self):
        """The same options and arguments; words_gui_tk.py starts again
        as words_gui.py, which chooses."""
        from unittest import mock
        import version
        with mock.patch.object(sys, 'argv', ['/p/words_gui_tk.py', 'amo']), \
                mock.patch.object(sys, 'orig_argv',
                                  ['python3', '-s', '/p/words_gui_tk.py',
                                   'amo']), \
                mock.patch('os.execv') as execv:
            version.restart()
        python, argv = execv.call_args.args
        self.assertEqual(argv, [python, '-s', '/p/words_gui.py', 'amo'])


if __name__ == '__main__':
    unittest.main()
