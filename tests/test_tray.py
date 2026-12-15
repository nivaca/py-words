"""Pruebas del programa en segundo plano, con su icono en la bandeja
(gui_tray.py), de empezar con la sesión (gui_autostart.py), y de la
ventana con ellos: words_gui.py --background y --no-tray, Diccionario >
Salir y los ajustes.  El socket es el de las pruebas (isolate.py), y el
archivo de autostart va a una carpeta temporal."""

import os
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(
    __file__))))                        # el programa, desde cualquier carpeta
import isolate  # noqa: E402  (before anything that reads settings)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, 'data')


def have_pyside() -> bool:
    try:
        import PySide6  # noqa: F401
        return True
    except ImportError:
        return False


@unittest.skipUnless(have_pyside(), 'needs PySide6')
class ServerNameTests(unittest.TestCase):
    """Where the program in the background listens."""

    def test_the_tests_own(self):
        import gui_tray
        self.assertEqual(gui_tray.server_name(),
                         os.environ['PY_WORDS_SOCKET'])

    def test_runtime_folder(self):
        import gui_tray
        with tempfile.TemporaryDirectory() as runtime, mock.patch.dict(
                os.environ, {'XDG_RUNTIME_DIR': runtime}), \
                mock.patch.object(gui_tray, 'flatpak', return_value=''):
            os.environ.pop('PY_WORDS_SOCKET', None)
            try:
                self.assertEqual(gui_tray.server_name(),
                                 os.path.join(runtime, 'py-words.socket'))
            finally:
                os.environ['PY_WORDS_SOCKET'] = os.path.join(
                    isolate.CONFIG, 'py-words.socket')

    def test_flatpak(self):
        #  en el Flatpak, la carpeta que comparten todos sus arranques
        import gui_tray
        with tempfile.TemporaryDirectory() as runtime, mock.patch.dict(
                os.environ, {'XDG_RUNTIME_DIR': runtime}), \
                mock.patch.object(gui_tray, 'flatpak',
                                  return_value='io.github.nivaca.py-words'):
            shared = os.path.join(runtime, 'app', 'io.github.nivaca.py-words')
            os.makedirs(shared)
            saved = os.environ.pop('PY_WORDS_SOCKET')
            try:
                self.assertEqual(gui_tray.server_name(),
                                 os.path.join(shared, 'py-words.socket'))
            finally:
                os.environ['PY_WORDS_SOCKET'] = saved


@unittest.skipUnless(have_pyside(), 'needs PySide6')
class SettingsFileTests(unittest.TestCase):
    """The settings, in [window] of config.toml."""

    def setUp(self):
        import config
        config.update('window', {})

    def test_off_at_first(self):
        import gui_tray
        self.assertFalse(gui_tray.enabled())
        self.assertFalse(gui_tray.quit_ends_all())

    def test_saved(self):
        import config
        import gui_tray
        gui_tray.save(gui_tray.BACKGROUND, True)
        gui_tray.save(gui_tray.QUIT_ENDS_ALL, True)
        self.assertTrue(gui_tray.enabled())
        self.assertTrue(gui_tray.quit_ends_all())
        self.assertEqual(config.section('window'),
                         {'background': True, 'quit_ends_all': True})
        #  (con su explicación en el archivo)
        with open(config.config_path(), encoding='utf-8') as f:
            text = f.read()
        self.assertIn('[window]', text)
        self.assertIn('# The window of Qt in the background', text)


class AutostartTests(unittest.TestCase):
    """Starting at login: the file of the autostart folder."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        import gui_autostart
        self.entry = Path(self.tmp.name) / 'autostart' / 'py-words.desktop'
        patcher = mock.patch.object(gui_autostart, 'entry',
                                    return_value=self.entry)
        patcher.start()
        self.addCleanup(patcher.stop)

    @unittest.skipIf(os.name == 'nt' or sys.platform == 'darwin',
                     'the autostart folder of XDG')
    def test_enable_and_disable(self):
        import gui_autostart
        self.assertFalse(gui_autostart.enabled())
        self.assertEqual(gui_autostart.enable(True), str(self.entry))
        self.assertTrue(gui_autostart.enabled())
        text = self.entry.read_text(encoding='utf-8')
        self.assertIn('words_gui.py --background', text)
        self.assertIn('Icon=py-words', text)
        gui_autostart.enable(False)
        self.assertFalse(gui_autostart.enabled())

    def test_command(self):
        import gui_autostart
        import gui_tray
        with mock.patch.dict(os.environ, {}, clear=False):
            os.environ.pop('APPIMAGE', None)
            with mock.patch.object(gui_tray, 'flatpak', return_value=''):
                command = gui_autostart.command()
        self.assertEqual(command[-1], os.path.join(ROOT, 'words_gui.py'))
        #  la AppImage y el Flatpak se arrancan a sí mismos
        with mock.patch.dict(os.environ, {'APPIMAGE': '/x/py.AppImage'}), \
                mock.patch.object(gui_tray, 'flatpak', return_value=''):
            self.assertEqual(gui_autostart.command(),
                             ['/x/py.AppImage', 'gui'])
        with mock.patch.object(gui_tray, 'flatpak',
                               return_value='io.github.nivaca.py-words'):
            self.assertEqual(gui_autostart.command(),
                             ['flatpak', 'run', 'io.github.nivaca.py-words',
                              'gui'])

    def test_keeps_the_options_of_python(self):
        #  (-s del RPM: sin los paquetes de ~/.local)
        import gui_autostart
        with mock.patch.object(sys, 'flags', mock.Mock(
                isolated=False, no_user_site=True, safe_path=True,
                ignore_environment=False)):
            self.assertEqual(gui_autostart._python()[1:], ['-sP'])


class OptionsTests(unittest.TestCase):

    def test_both_options(self):
        import io
        import contextlib
        sys.modules.pop('words_gui', None)
        if not have_pyside():
            self.skipTest('needs PySide6')
        import words_gui
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            self.assertEqual(words_gui.main(['--background', '--no-tray']),
                             2)
        self.assertIn('cannot go together', err.getvalue())


@unittest.skipUnless(isolate.display(), 'needs PySide6')
class BackgroundTests(unittest.TestCase):
    """The window in the background: shown again, from another start,
    and Dictionary > Quit."""

    @classmethod
    def setUpClass(cls):
        import interface
        interface.use('en')
        from gui_theme import application
        cls.qt = application()

    def setUp(self):
        import config
        import words_gui
        config.update('window', {})
        self.app = words_gui.App(DATA)
        self.wait(lambda: self.app.session is not None and
                  not self.app.busy)    # (el diccionario se carga en un hilo)

    def tearDown(self):
        import words_gui
        words_gui.background(self.app, False)
        words_gui._INSTANCE = None
        self.app.close()
        self.app.deleteLater()
        self.qt.processEvents()

    def wait(self, ready, seconds=60):
        end = time.time() + seconds
        while not ready():
            self.qt.processEvents()
            if time.time() > end:
                self.fail('timed out')
            time.sleep(0.01)

    def test_another_start_looks_up(self):
        #  otro arranque (aquí, otro proceso) le pasa su búsqueda
        import gui_tray
        import words_gui
        self.assertTrue(words_gui.background(self.app, True))
        self.assertTrue(words_gui.background_active())
        code = ('import sys; sys.path.insert(0, sys.argv[1]); '
                'import gui_tray; '
                'print(gui_tray.running(), gui_tray.send("amicus"))')
        other = subprocess.Popen([sys.executable, '-c', code, ROOT],
                                 stdout=subprocess.PIPE, text=True)
        self.wait(lambda: other.poll() is not None)
        self.assertEqual(other.stdout.read().split(), ['True', 'True'])
        other.stdout.close()
        self.wait(lambda: 'amīc' in self.app.results.plain_text())
        self.assertTrue(self.app.isVisible())
        self.assertEqual(self.app.entry.currentText(), 'amicus')

    def test_nothing_running(self):
        import gui_tray
        self.assertFalse(gui_tray.running())
        self.assertFalse(gui_tray.send('amicus'))

    def test_quit_closes_only_the_window(self):
        import gui_tray
        import words_gui
        words_gui.background(self.app, True)
        self.app.show()
        self.app.quit_program()
        self.assertFalse(self.app.isVisible())
        #  el programa sigue, y la ventana vuelve
        self.assertTrue(words_gui.background_active())
        self.app.show_window()
        self.assertTrue(self.app.isVisible())
        #  con quit_ends_all, Salir lo termina todo
        gui_tray.save(gui_tray.QUIT_ENDS_ALL, True)
        self.app.quit_program()
        self.assertFalse(words_gui.background_active())

    def test_no_tray(self):
        """With no tray, closing the window ends the program; a tray that
        comes later is used; a start with no window and no tray ends."""
        import gui_tray
        import words_gui
        from PySide6.QtWidgets import QSystemTrayIcon
        tray = 'PySide6.QtWidgets.QSystemTrayIcon.isSystemTrayAvailable'
        with mock.patch(tray, return_value=False):
            self.assertTrue(words_gui.background(self.app, True))
            instance = words_gui._INSTANCE
            self.assertIsNone(instance.tray)
            self.assertTrue(self.qt.quitOnLastWindowClosed())
            self.assertIsNotNone(instance._waiting)
        #  (the tray comes: the program can go on without its window)
        with mock.patch(tray, return_value=True):
            instance._check_tray()
        self.assertIsInstance(instance.tray, QSystemTrayIcon)
        self.assertIsNone(instance._waiting)
        self.assertFalse(self.qt.quitOnLastWindowClosed())
        words_gui.background(self.app, False)
        #  no tray at all, and no window: it ends when the wait is over
        ended = []
        with mock.patch(tray, return_value=False):
            other = gui_tray.Instance(lambda *a: None,
                                      lambda: ended.append(1))
            other._wait_for_tray()
            self.app.hide()
            other._deadline = 0
            other._check_tray()
        self.assertEqual(ended, [1])
        self.assertIsNone(other._waiting)

    def test_menu_follows_the_interface(self):
        import interface
        import words_gui
        tray = 'PySide6.QtWidgets.QSystemTrayIcon.isSystemTrayAvailable'
        with mock.patch(tray, return_value=True):
            words_gui.background(self.app, True)
        instance = words_gui._INSTANCE
        texts = [a.text() for a in instance._menu.actions() if a.text()]
        self.assertEqual(texts, ['Open the window', 'Quit py-words'])
        try:
            interface.use('es')
            instance.retranslate()
            texts = [a.text() for a in instance._menu.actions()
                     if a.text()]
            self.assertNotIn('Open the window', texts)
            self.assertEqual(len(texts), 2)
        finally:
            interface.use('en')

    def test_settings(self):
        import gui_autostart
        import gui_tray
        entry = Path(tempfile.mkdtemp(dir=isolate.CONFIG)) / 'py-words.desktop'
        with mock.patch.object(gui_autostart, 'entry', return_value=entry):
            self.app.settings_dialog()
            dialog = self.app.settings_window
            try:
                self.assertFalse(dialog.quit_box.isEnabled())
                dialog.background_box.setChecked(True)
                self.assertTrue(gui_tray.enabled())
                self.assertTrue(dialog.quit_box.isEnabled())
                import words_gui
                self.assertTrue(words_gui.background_active())
                dialog.quit_box.setChecked(True)
                self.assertTrue(gui_tray.quit_ends_all())
                #  empezar con la sesión, y sin segundo plano, tampoco eso
                dialog.login_box.setChecked(True)
                self.assertTrue(entry.is_file())
                dialog.background_box.setChecked(False)
                self.assertFalse(dialog.login_box.isChecked())
                self.assertFalse(entry.exists())
                self.assertFalse(gui_tray.enabled())
                self.assertFalse(words_gui.background_active())
            finally:
                dialog.close()


if __name__ == '__main__':
    unittest.main()
