"""Pruebas de las ventanas de reserva, con Tk (words_gui_tk.py y
words_edit_gui_tk.py), que se abren cuando PySide6 no está instalado: las
mismas que tenían antes de la 3.37 el editor, el historial, el idioma de
la interfaz y Logeion.  Se omiten sin Tk o sin pantalla."""

import gc
import os
import sys
import tempfile
import time
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(
    __file__))))                        # el programa, desde cualquier carpeta
import isolate  # noqa: E402  (before anything that reads settings)

import interface  # noqa: E402
import logeion  # noqa: E402
import test_interface  # noqa: E402
from history import History  # noqa: E402
import test_editor  # noqa: E402  (its classes are not run again here)
from test_logeion import Client, DATA, forget_choices, page  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


@unittest.skipUnless(isolate.tk_display(), 'needs a display')
class WindowEditorTests(test_editor.WithData):

    def test_find_change_add_save(self):
        from words_edit_gui_tk import EditorWindow
        saved = []
        w = EditorWindow(None, self.dir, on_save=lambda: saved.append(1))
        try:
            w.query.insert(0, 'amicorum')
            w.find()
            self.assertTrue(w.listbox.get(0).startswith('amicus, amici'))
            w.vars['meaning'].set('friend (corrected);')
            w.apply()
            w.new()
            for key, value in (('stem0', 'blogg'), ('stem1', 'blogg'),
                               ('decl', '2 1'), ('gender', 'M'),
                               ('meaning', 'blog;')):
                w.vars[key].set(value)
            w.vars['decl'].set('2')
            self.assertIn('declension', w.problems.cget('text'))
            self.assertTrue(w.apply_button.instate(['disabled']))
            w.vars['decl'].set('2 1')
            w.apply()
            w.word.insert(0, 'bloggorum')
            w.try_word()
            self.assertIn('GEN.PL', w.output.get('1.0', 'end'))
            w.save()
        finally:
            w.win.destroy()
        text = self.read()
        self.assertIn('friend (corrected);', text)
        self.assertIn('<stem>blogg</stem>', text)
        self.assertEqual(saved, [1])

    def test_a_changed_entry_is_listed_once(self):
        from words_edit_gui_tk import EditorWindow
        w = EditorWindow(None, self.dir)
        try:
            w.query.insert(0, 'amicorum')
            w.find()
            n = w.listbox.size()
            w.vars['meaning'].set('friend (once);')
            w.apply()
            self.assertEqual(w.listbox.size(), n)
            self.assertIn('friend (once);', w.listbox.get(0))
            self.assertEqual(w.apply_button.cget('text'), 'Apply changes')
            w.new()
            self.assertEqual(w.apply_button.cget('text'),
                             'Add to the dictionary')
        finally:
            w.win.destroy()

    def test_failed_save_keeps_window(self):
        """Closing when the save fails keeps the editor open."""
        from unittest import mock
        from words_edit_gui_tk import EditorWindow
        w = EditorWindow(None, self.dir)
        w.editor.dirty = True

        def fail(values):
            raise OSError('disk full')
        w.editing.save = fail
        with mock.patch('words_edit_gui_tk.messagebox') as box:
            box.askyesnocancel.return_value = True
            w.close()
            self.assertTrue(w.win.winfo_exists())
            box.askyesnocancel.return_value = False
            w.close()
        self.assertRaises(Exception, w.win.winfo_exists)

    def test_save_applies_the_entry_shown(self):
        """Changing an entry and saving without "Apply changes" keeps the
        change."""
        from words_edit_gui_tk import EditorWindow
        w = EditorWindow(None, self.dir)
        try:
            w.query.insert(0, 'amicorum')
            w.find()
            w.vars['meaning'].set('friend (saved directly);')
            self.assertTrue(w.pending())
            w.save()
            self.assertFalse(w.pending())
            self.assertFalse(w.editor.dirty)
        finally:
            w.win.destroy()
        self.assertIn('<meaning>friend (saved directly);</meaning>',
                      self.read())

    def test_leaving_an_entry_asks(self):
        import words_edit_gui_tk
        from words_edit_gui_tk import EditorWindow
        answers, asked = [], []

        def ask(title, message, **kw):
            asked.append(message)
            return answers.pop(0)
        old = words_edit_gui_tk.messagebox.askyesnocancel
        words_edit_gui_tk.messagebox.askyesnocancel = ask
        w = EditorWindow(None, self.dir)
        try:
            w.query.insert(0, 'amicorum')
            w.find()
            amicus = w.current
            w.vars['meaning'].set('friend (kept);')
            # otra entrada, cancelada: el formulario queda como está
            answers.append(None)
            w.listbox.selection_clear(0, 'end')
            w.listbox.selection_set(1)
            w.select()
            self.assertIs(w.current, amicus)
            self.assertEqual(w.vars['meaning'].get(), 'friend (kept);')
            self.assertIn('Apply the changes to “amicus, amici” first?',
                          asked[0])
            # New, answered yes: the change is applied first
            answers.append(True)
            w.new()
            self.assertIsNone(w.current)
            self.assertTrue(any(e.meaning == 'friend (kept);'
                                for e in w.editor.entries))
            # una entrada nueva sin terminar, respuesta no: no se añade nada
            n = len(w.editor.entries)
            w.vars['meaning'].set('something;')
            answers.append(False)
            w.new()
            self.assertEqual(len(w.editor.entries), n)
            # an untouched form asks nothing
            w.new()
            self.assertEqual(len(asked), 3)
        finally:
            words_edit_gui_tk.messagebox.askyesnocancel = old
            w.win.destroy()


@unittest.skipUnless(isolate.tk_display(), 'needs a display')
class WindowTranslationTests(test_editor.TranslationTests):
    """The window editor with the meanings in Spanish too."""

    test_language = test_change_add_delete_and_save = \
        test_an_empty_translation_is_taken_out = test_update_language = \
        test_terminal = None

    def test_window(self):
        from words_edit_gui_tk import EditorWindow
        w = EditorWindow(None, self.dir, language='es')
        try:
            self.assertEqual(w.language_box.get(), 'Spanish')
            w.query.insert(0, 'amigo')
            w.find()
            self.assertEqual(w.current.uid, self.amicus.uid)
            self.assertEqual(w.vars['translation'].get(), 'amigo, aliado;')
            w.vars['translation'].set('amigo (en la ventana);')
            w.save()
            self.assertIn('amigo (en la ventana);', self.es_text())
            w.language_box.set('English')
            w.choose_language()
            self.assertNotIn('translation', w.vars)
            self.assertFalse(w.editor.translating)
        finally:
            w.win.destroy()


@unittest.skipUnless(isolate.tk_display(), 'needs a display')
class LogeionWindowTests(unittest.TestCase):

    def setUp(self):
        import gc
        import tkinter as tk
        import config
        import words_gui_tk
        self.root = tk.Tk()
        forget_choices(self)
        #  (todos los diccionarios: las páginas falsas no tienen DMLBS)
        config.update(logeion.SECTION, {'dictionary': logeion.ALL})
        self.app = words_gui_tk.App(self.root, DATA)
        self.app.logeion = logeion.Logeion(Client())

        def close():
            self.root.destroy()
            del self.root, self.app
            gc.collect()        # (Tk debe liberarse aquí)
        self.addCleanup(close)
        self.wait(lambda: self.app.session is not None)

    def wait(self, ready, times=800):
        for _ in range(times):
            if ready():
                return
            self.root.update()
            self.root.after(25)
        self.fail('timed out')

    def test_whats_new(self):
        from version import VERSION
        self.app.whats_new()
        text = self.app.news_window.winfo_children()[0].winfo_children()
        body = next(t for t in text if t.winfo_class() == 'Text')
        self.assertTrue(body.get('1.0', 'end').startswith(VERSION + '\n'))
        self.assertNotIn('`', body.get('1.0', 'end'))
        self.app.news_window.destroy()

    def test_keys_of_the_terminal(self):
        app = self.app
        before = app.reverse.get()
        app.other_direction()
        self.assertEqual(app.choices.to_latin, not before)
        app.other_direction()
        app.other_source()
        self.assertTrue(app.choices.logeion)
        app.other_direction()               # (Latin only)
        self.assertIn('Latin only', app.status.cget('text'))
        app.source.set(logeion.LOCAL)
        app.choices.set_source(logeion.LOCAL)
        labels = [app.dictionary_menu.entrycget(i, 'accelerator')
                  for i in range(app.dictionary_menu.index('end') + 1)
                  if app.dictionary_menu.type(i) == 'command']
        for key in ('F2', 'F3', 'F4', 'F5', 'F6', 'F8', 'F9'):
            self.assertIn(key, labels)

    def test_back_and_forward(self):
        app = self.app
        for query in ('amicorum', 'arma'):
            app.entry.delete(0, 'end')
            app.entry.insert(0, query)
            app.lookup()
            self.wait(lambda: str(app.button['state']) != 'disabled')
        app.go(-1)
        self.assertEqual(app.entry.get(), 'amicorum')
        self.assertEqual(app.shown[0].split('\n')[0], 'amicorum')
        app.go(1)
        self.assertEqual(app.entry.get(), 'arma')

    def test_progress_and_stop(self):
        from test_logeion import SlowClient
        app = self.app
        self.choose(logeion.LOGEION)
        slow = SlowClient()
        app.logeion = logeion.Logeion(slow)
        app.entry.delete(0, 'end')
        app.entry.insert(0, 'arma')
        app.look_up_or_stop()
        self.assertEqual(str(app.button.cget('text')), 'Stop')
        app.look_up_or_stop()               # (Stop)
        self.wait(lambda: app.stopping is None)
        slow.gate.set()
        self.assertEqual(app.status.cget('text'), 'Stopped.')
        self.assertEqual(str(app.button.cget('text')), 'Look up')

    def test_failed_reload(self):
        """A reload that fails keeps the window, and the dictionary."""
        from unittest import mock
        app = self.app
        before = app.session
        with mock.patch('words_gui_tk.messagebox'), \
                mock.patch('words_gui_tk.Lexicon.load',
                           side_effect=OSError('gone')):
            app.reload()
            self.wait(lambda: 'not loaded again' in app.status.cget('text'))
        self.assertIs(app.session, before)
        self.assertTrue(self.root.winfo_exists())

    def choose(self, source):
        self.app.source.set(source)
        self.app.choose_source()

    def test_selector(self):
        app = self.app
        self.assertEqual(app.source.get(), logeion.LOCAL)
        self.assertEqual(str(app.to_latin['state']), 'normal')
        app.reverse.set(True)
        self.choose(logeion.LOGEION)
        self.assertFalse(app.reverse.get())
        for widget in (app.to_latin, app.fuzzy_box, app.language):
            self.assertEqual(str(widget['state']), 'disabled')
        #  (el editor edita este diccionario, no el de Logeion)
        edit = app.dictionary_menu
        self.assertEqual(edit.entrycget(0, 'label'), 'Edit dictionary…')
        self.assertEqual(str(edit.entrycget(0, 'state')), 'disabled')
        with mock.patch('words_edit_gui_tk.EditorWindow') as editor:
            app.edit_dictionary()
        editor.assert_not_called()
        self.assertEqual(logeion.saved_source(), logeion.LOGEION)
        self.choose(logeion.LOCAL)
        self.assertEqual(str(app.to_latin['state']), 'normal')
        self.assertEqual(str(app.language['state']), 'readonly')
        self.assertEqual(str(edit.entrycget(0, 'state')), 'normal')

    def test_results(self):
        app, t = self.app, self.app.text
        self.choose(logeion.LOGEION)
        app.look_up('arma')
        self.wait(lambda: app.shown_words is not None and
                  str(app.button['state']) == 'normal')
        self.assertEqual(t.get('1.0', '1.end'), 'arma  →  armum, armo')
        self.assertIn('word', t.tag_names('1.0'))
        #  (the analysis, styled like this program's results)
        self.assertEqual(t.get('2.0', '2.end'),
                         '  armum, armi  noun, 2nd declension, neuter')
        self.assertIn('headword', t.tag_names('2.3'))
        self.assertIn('analysis', t.tag_names('3.end-2c'))
        text = t.get('1.0', 'end')
        self.assertIn('Lewis & Short', text)
        self.assertIn('Logeion has no entry for armum', text)
        self.assertIn('• arma, weapons', text)
        self.assertNotIn('\033', text)
        #  un enlace a una palabra de Logeion la busca; otro, el navegador
        self.assertIn(('armo', False), app.results.links.values())
        self.assertEqual(list(app.results.urls.values()),
                         ['https://example.org/arms'])
        self.assertTrue(t.tag_ranges('lg_section'))
        self.assertTrue(t.tag_ranges('lg_italic'))
        #  un doble clic en una palabra la busca, en latín
        index = t.search('weapons', '1.0')
        self.assertEqual(app.results._word_at(f'{index}+2c'),
                         ('weapons', False))
        #  back to this dictionary
        self.choose(logeion.LOCAL)
        self.wait(lambda: app.shown is not None and
                  str(app.button['state']) == 'normal')
        self.assertIn('armum, armi  noun', t.get('1.0', 'end'))
        self.assertIsNone(app.results.logeion_words)

    def test_dictionary(self):
        app, t = self.app, self.app.text
        def names():
            return list(app.dictionaries['values'])
        # en py-words, sus propios diccionarios; en Logeion, los de este
        self.assertEqual(names()[:2], ['All dictionaries', 'WORDS'])
        self.choose(logeion.LOGEION)
        self.assertEqual(names()[:2], ['All dictionaries', 'Lewis & Short'])
        app.look_up('arma')
        self.wait(lambda: app.shown_words is not None and
                  str(app.button['state']) == 'normal')
        self.assertIn('Lewis & Short', t.get('1.0', 'end'))
        asked = list(app.logeion.client.asked)
        app.dictionaries.set('Gaffiot 2016')
        app.choose_dictionary()
        text = t.get('1.0', 'end')
        self.assertIn('ustensiles', text)
        self.assertNotIn('\nLewis & Short\n', text)
        self.assertIn('Gaffiot 2016 has no entry for armo', text)
        self.assertEqual(app.logeion.client.asked, asked)   # (not again)
        self.assertEqual(logeion.saved_dictionary(), 'gaffiot')
        self.choose(logeion.LOCAL)
        self.assertEqual(names()[:2], ['All dictionaries', 'WORDS'])

    def test_direction_kept(self):
        import words_gui_tk
        from session import saved_to_latin
        self.app.to_latin.invoke()              # (a click)
        self.assertTrue(saved_to_latin())
        other = words_gui_tk.App(self.root, DATA)
        self.assertTrue(other.reverse.get())
        #  (words given to look up have their own direction, not kept)
        given = words_gui_tk.App(self.root, DATA, 'amicus')
        self.assertFalse(given.reverse.get())
        given.look_up('friend', True)
        self.app.to_language.invoke()
        self.assertFalse(saved_to_latin())

    def test_wrapped_to_the_width(self):
        app = self.app
        long = page('arma', ' '.join(['arms'] * 100))
        app.logeion = logeion.Logeion(Client({'arma': long}))
        self.choose(logeion.LOGEION)
        app.look_up('arma')
        self.wait(lambda: app.shown_words is not None and
                  str(app.button['state']) == 'normal')
        width = app.results.logeion_width
        lines = app.text.get('1.0', 'end').split('\n')
        self.assertLessEqual(max(map(len, lines)), width)
        self.assertGreater(width, 30)


class WindowHistoryTests(unittest.TestCase):

    def setUp(self):
        try:
            import tkinter
            tkinter.Tk().destroy()
        except Exception:
            self.skipTest('needs a display')
        self.tmp = tempfile.TemporaryDirectory()
        self.old = os.environ['PY_WORDS_HISTORY']
        os.environ['PY_WORDS_HISTORY'] = os.path.join(self.tmp.name,
                                                             'history')

    def tearDown(self):
        os.environ['PY_WORDS_HISTORY'] = self.old
        self.tmp.cleanup()

    def test_searches_are_listed(self):
        import gc
        import tkinter as tk
        import words_gui_tk
        History().add('rem acu tetigisti')      # (from the command line)
        root = tk.Tk()
        app = words_gui_tk.App(root, os.path.join(ROOT, 'data'))
        try:
            self.assertEqual(list(app.entry.cget('values')),
                             ['rem acu tetigisti'])
            for _ in range(800):
                if app.session is not None:
                    break
                root.update()
                root.after(25)
            app.entry.insert(0, 'amicorum')
            app.lookup()
            for _ in range(800):
                if 'amīc-ōrum' in app.text.get('1.0', 'end'):
                    break
                root.update()
                root.after(25)
            self.assertEqual(list(app.entry.cget('values')),
                             ['amicorum', 'rem acu tetigisti'])
            self.assertEqual(History().items,
                             ['rem acu tetigisti', 'amicorum'])
            app.clear_history()
            self.assertEqual(list(app.entry.cget('values') or ()), [])
            self.assertEqual(History().items, [])
        finally:
            root.destroy()
            del root, app
            gc.collect()


class KeptWindowTests(test_interface.KeptTests):
    """The language of the interface, chosen in the window of Tk."""

    #  (only the tests of the window here; the others are in test_interface)
    test_command_line = \
        test_other_settings_keep_it = \
        test_web_page = None

    @unittest.skipUnless(isolate.tk_display(), 'needs a display')
    def test_window(self):
        import tkinter as tk
        import words_gui_tk
        root = tk.Tk()
        try:
            app = words_gui_tk.App(root, os.path.join(ROOT, 'data'))
            for _ in range(600):
                if app.session is not None:
                    break
                root.update()
                time.sleep(0.05)
            app.change_setting('interface', 'es')
            from version import VERSION
            self.assertEqual(root.title(),
                             f'py-words {VERSION}: Un diccionario de latín')
            self.assertTrue(app.text.get('1.0', 'end').startswith(
                'Escriba una palabra'))     # (the welcome, in Spanish)
            self.assertEqual(app.session.language.code, 'es')
            self.assertEqual(app.language.get(), 'español')
        finally:
            root.destroy()
        self.assertEqual(self.kept(), 'es')

    @unittest.skipUnless(isolate.tk_display(), 'needs a display')
    def test_window_back_and_forth(self):
        """The language changes every time it is chosen in the settings,
        without errors from the parts of the window built before; and a
        language whose file is wrong is not used, and the window says
        so."""
        import tkinter as tk
        from unittest import mock
        import words_gui_tk
        root = tk.Tk()
        errors = []
        root.report_callback_exception = \
            lambda kind, value, tb: errors.append(repr(value))
        try:
            app = words_gui_tk.App(root, os.path.join(ROOT, 'data'))
            for _ in range(600):
                if app.session is not None:
                    break
                root.update()
                time.sleep(0.05)
            for code, button in (('es', 'Buscar'), ('en', 'Look up'),
                                 ('es', 'Buscar')):
                app.settings_dialog()
                root.update()
                box = app.settings_window.interface_box
                box.set(interface.names()[code])
                box.event_generate('<<ComboboxSelected>>')
                root.update()
                self.assertEqual(app.button.cget('text'), button)
                self.assertEqual(app.saved.interface, code)
                root.event_generate('<<ThemeChanged>>')
                root.update()
            self.assertEqual(errors, [])
            app.change_setting('interface', 'en')
            root.update()
            with mock.patch.object(interface, 'read', side_effect=
                                   interface.InterfaceError('es.xml: bad')):
                app.settings_window.interface_box.set('Español')
                app.settings_window.interface_box.event_generate(
                    '<<ComboboxSelected>>')
                root.update()
            self.assertEqual(app.button.cget('text'), 'Look up')
            self.assertEqual(app.saved.interface, 'en')
            self.assertIn('es.xml: bad', app.status.cget('text'))
            self.assertEqual(app.settings_window.interface_box.get(),
                             'English')
            self.assertEqual(errors, [])
        finally:
            root.destroy()


if __name__ == '__main__':
    unittest.main()
