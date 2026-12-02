"""Pruebas del diálogo de ajustes de la ventana (gui_settings.py)."""

import os
import sys
import tempfile
import time
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(
    __file__))))                        # el programa, desde cualquier carpeta
import isolate  # noqa: E402  (before anything that reads settings)

DATA = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(
    __file__))), 'data')


@unittest.skipUnless(isolate.display(), 'needs PySide6')
class SettingsDialogTests(unittest.TestCase):

    def setUp(self):
        import interface
        interface.use('en')
        import words_gui
        from gui_theme import application
        self.qt = application()
        self.tmp = tempfile.TemporaryDirectory()
        self.old = os.environ['PY_WORDS_CONFIG']
        os.environ['PY_WORDS_CONFIG'] = self.tmp.name
        self.app = words_gui.App(DATA)
        self.wait(lambda: self.app.session is not None and
                  not self.app.busy)    # (el diccionario se carga en un hilo)
        self.app.settings_dialog()
        self.dialog = self.app.settings_window

    def tearDown(self):
        self.dialog.close()
        self.app.close()
        self.app.deleteLater()
        self.qt.processEvents()
        os.environ['PY_WORDS_CONFIG'] = self.old
        self.tmp.cleanup()

    def wait(self, ready, seconds=60):
        end = time.time() + seconds
        while not ready():
            self.qt.processEvents()
            if time.time() > end:
                self.fail('timed out')
            time.sleep(0.01)

    def test_language_of_the_meanings(self):
        import spanish
        app = self.app
        data = spanish.datadir(tempfile.mkdtemp(dir=self.tmp.name))
        app.datadir = data
        app.reload()                        # (la carpeta con español)

        def names():
            return [app.language.itemText(i)
                    for i in range(app.language.count())]
        self.wait(lambda: 'Spanish' in names() and not app.busy)
        self.assertEqual(app.language.currentText(), 'English')
        app.language.setCurrentText('Spanish')
        app.choose_language()
        self.assertEqual(app.saved.language, 'es')
        self.assertEqual(app.session.language.code, 'es')
        self.assertEqual(app.to_latin.text(), 'Spanish → Latin')

    def toggle(self, name):
        box = self.dialog.boxes[name]
        box.setChecked(not box.isChecked())     # (calls toggled)

    def test_every_setting_is_offered(self):
        from settings import MODES, DEV_MODES, CHARACTERS, ON_SCREEN
        names = set(MODES) | set(DEV_MODES)
        self.assertEqual(set(self.dialog.boxes), names - set(ON_SCREEN))
        self.assertEqual(set(self.dialog.entries),
                         {n for _, n in CHARACTERS})

    def test_a_change_applies_and_is_saved(self):
        import config
        self.toggle('explain_codes')
        self.assertTrue(self.app.session.settings.explain_codes)
        self.assertIs(config.section('parameters')['explain_codes'], True)
        # un cambio hecho por otra vía aparece en el diálogo
        self.app.change_setting('explain_codes', False)
        self.assertFalse(self.dialog.boxes['explain_codes'].isChecked())
        self.toggle('show_entry_source')
        self.assertIs(config.section('developer')['show_entry_source'],
                      True)

    def test_glosses(self):
        """Use glosses, in the dialogue, switches the analyses."""
        app = self.app
        self.assertTrue(self.dialog.boxes['use_glosses'].isChecked())
        self.assertIn('GEN.PL', app.session.lookup('amicorum'))
        self.toggle('use_glosses')
        self.assertIn('genitive plural', app.session.lookup('amicorum'))

    def test_dark_mode_button(self):
        """The window has the dark mode button: a moon, and a sun while
        the window is dark."""
        import words_gui
        app = self.app
        before = app.theme.dark
        try:
            app.choose_dark(False)
            self.assertEqual(app.dark_button.text(), words_gui.MOON)
            app.choose_dark(True)
            self.assertEqual(app.dark_button.text(), words_gui.SUN)
        finally:
            app.choose_dark(before)

    def test_interface_button(self):
        """Beside the moon, the code of the language of the interface;
        choosing another language there changes the interface, and the
        rebuilt window shows its code."""
        import interface
        app = self.app
        self.assertEqual(app.interface_button.text(), 'EN')
        try:
            app.choose_interface('es')
            self.assertEqual(app.saved.interface, 'es')
            self.assertEqual(app.interface_button.text(), 'ES')
            self.assertEqual(app.button.text(), 'Buscar')
        finally:
            app.choose_interface('en')
            interface.use('en')
        self.assertEqual(app.interface_button.text(), 'EN')

    def test_fuzzy_search(self):
        """The "Fuzzy search" box, in the window, changes the setting, and
        keeps it."""
        import config
        app = self.app
        self.assertTrue(app.fuzzy_box.isChecked())
        self.assertIn('(near spellings: amicus)',
                      app.session.lookup('amicuss'))
        app.fuzzy_box.click()
        self.assertFalse(app.session.settings.fuzzy_search)
        self.assertIs(config.section('parameters')['fuzzy_search'], False)
        self.assertNotIn('near spellings', app.session.lookup('amicuss'))
        app.change_setting('fuzzy_search', True)    # (as from elsewhere)
        self.assertTrue(app.fuzzy_box.isChecked())

    def test_dependent_settings(self):
        box = self.dialog.boxes['medieval_spellings']
        self.assertTrue(box.isEnabled())
        self.toggle('use_tricks')
        self.assertFalse(box.isEnabled())
        self.toggle('use_tricks')
        self.assertTrue(box.isEnabled())

    def test_pause_is_kept_for_the_command_line(self):
        import config
        self.assertFalse(self.app.session.settings.pause_in_screen_output)
        self.assertTrue(self.app.setting('pause_in_screen_output'))
        self.toggle('explain_codes')              # saves the parameters
        self.toggle('show_entry_source')          # and the developer modes
        self.assertIs(config.section('developer')['pause_in_screen_output'],
                      True)                     # (not the window's False)
        self.toggle('pause_in_screen_output')
        self.assertIs(config.section('developer')['pause_in_screen_output'],
                      False)
        self.assertFalse(self.app.session.settings.pause_in_screen_output)

    def test_characters(self):
        from unittest import mock
        errors = []
        entry = self.dialog.entries['start_file_character']
        with mock.patch('gui_settings.error',
                        lambda parent, title, text: errors.append(text)):
            entry.setText('%')
            self.dialog.character('start_file_character')
            self.assertEqual(self.app.setting('start_file_character'), '%')
            entry.setText('#')                  # (el de los parámetros)
            self.dialog.character('start_file_character')
        self.assertEqual(self.app.setting('start_file_character'), '%')
        self.assertEqual(entry.text(), '%')
        self.assertEqual(len(errors), 1)

    def test_usual_settings(self):
        from unittest import mock
        self.toggle('explain_codes')
        self.toggle('trim_output')
        with mock.patch('gui_settings.ask', lambda *a, **kw: True):
            self.dialog.usual()
        self.assertFalse(self.app.setting('explain_codes'))
        self.assertTrue(self.app.setting('trim_output'))
        self.assertTrue(self.dialog.boxes['trim_output'].isChecked())

    def test_windows_of_tk(self):
        """Choosing Tk keeps it in [appearance], with dark_mode, and asks
        whether to start again; without Tk, it says so and keeps Qt."""
        from unittest import mock
        import config
        import gui_settings
        import version
        config.update('appearance', {'dark_mode': True})
        box = self.dialog.windows_box
        self.assertEqual(box.currentText(), 'Qt (PySide6)')
        tk_index = version.WINDOWS.index('tk')
        with mock.patch.object(version, 'windows_available',
                               return_value=False), \
                mock.patch.object(gui_settings, 'error') as error:
            box.setCurrentIndex(tk_index)
            self.dialog.choose_windows(box)
        error.assert_called_once()
        self.assertEqual(box.currentText(), 'Qt (PySide6)')
        self.assertNotIn('windows', config.section('appearance'))
        with mock.patch.object(version, 'windows_available',
                               return_value=True), \
                mock.patch.object(gui_settings, 'ask',
                                  return_value=False) as ask, \
                mock.patch.object(version, 'restart') as restart:
            box.setCurrentIndex(tk_index)
            self.dialog.choose_windows(box)
        ask.assert_called_once()
        restart.assert_not_called()
        self.assertEqual(config.section('appearance'),
                         {'dark_mode': True, 'windows': 'tk'})
        self.assertEqual(version.chosen_windows(), 'tk')


if __name__ == '__main__':
    unittest.main()
