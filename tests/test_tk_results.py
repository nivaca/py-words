"""Pruebas de los resultados en la ventana (tk_results.py) y de sus
menús."""

import gc
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(
    __file__))))                        # el programa, desde cualquier carpeta
import isolate  # noqa: E402  (before anything that reads settings)

from tk_results import kind_of  # noqa: E402
from test_gui_settings import DATA  # noqa: E402


class KindTests(unittest.TestCase):
    """The kind of each line, from the layout of the results."""

    def test_kinds(self):
        for line, kind in (
                ('arma', 'word'),
                ('  armum, armi  noun, 2nd declension, neuter  [XWXAO]',
                 'entry'),
                ('  -que  enclitic', 'entry'),
                ('  (unknown)', 'note'),
                ('  (near spellings: amicus)', 'note'),
                ('  spelling: Word mod l -> ll', 'note'),
                ('    arms (pl.), weapons, armor, shield;', 'meaning'),
                ('    arm-a          NOM.PL', 'form'),
                ('    amicius        CMPR', 'form'),
                ('      PERF PASSIVE PPL + verb TO_BE', 'detail'),
                ('', 'blank')):
            self.assertEqual(kind_of(line), kind, line)


@unittest.skipUnless(isolate.tk_display(), 'needs a display')
class WindowTests(unittest.TestCase):

    def setUp(self):
        import tkinter as tk
        import words_gui_tk
        self.tmp = tempfile.TemporaryDirectory()
        self.old = os.environ['PY_WORDS_CONFIG']
        os.environ['PY_WORDS_CONFIG'] = self.tmp.name
        self.root = tk.Tk()
        self.app = words_gui_tk.App(self.root, DATA)
        self.wait(lambda: self.app.session is not None)

    def tearDown(self):
        self.root.destroy()
        del self.root, self.app
        gc.collect()        # (Tk debe liberarse aquí, no en otro hilo)
        os.environ['PY_WORDS_CONFIG'] = self.old
        self.tmp.cleanup()

    def wait(self, ready, times=800):
        for _ in range(times):
            if ready():
                return
            self.root.update()
            self.root.after(25)
        self.fail('timed out')

    def look_up(self, query, to_latin=False):
        self.app.look_up(query, to_latin)
        self.wait(lambda: query in self.app.text.get('1.0', '2.0') and
                  str(self.app.button['state']) == 'normal')

    def test_menus(self):
        bar = self.app.menu_bar
        labels = [bar.entrycget(i, 'label')
                  for i in range(bar.index('end') + 1)]
        self.assertEqual(labels, ['Dictionary', 'Edit', 'View', 'Help'])

    def test_vocabulary(self):
        """Dictionary > Vocabulary of the words (F5): the lemmas of what is
        in the search box, an entry line for each."""
        self.app.entry.insert(0, 'arma virumque cano')
        self.app.vocabulary()
        self.wait(lambda: 'Vocabulary:' in self.app.text.get('1.0', '2.0')
                  and str(self.app.button['state']) == 'normal')
        t = self.app.text
        self.assertIn('word', t.tag_names('1.0'))
        self.assertIn('vir, viri', t.get('1.0', 'end'))

    def test_styled_results(self):
        self.look_up('arma')
        t = self.app.text
        self.assertIn('word', t.tag_names('1.0'))
        self.assertIn('headword', t.tag_names('2.3'))
        codes = t.tag_ranges('codes')
        self.assertEqual(t.get(codes[0], codes[1]), '[XWXAO]')
        analysis = t.tag_ranges('analysis')
        self.assertEqual(t.get(analysis[0], analysis[1]), 'NOM.PL')
        #  (el texto es el de la línea de comandos)
        self.assertEqual(t.get('1.0', 'end-1c'),
                         self.app.shown[0])

    def test_selection_is_over_the_colours(self):
        #  (si no, el texto seleccionado conserva su color, y un lema, en el
        #  color propio de la selección en modo claro, no se ve)
        self.look_up('arma')
        t = self.app.text
        t.tag_add('sel', '1.0', 'end')
        coloured = [tag for tag in t.tag_names()
                    if tag != 'sel' and (t.tag_cget(tag, 'foreground') or
                                         t.tag_cget(tag, 'background'))]
        self.assertIn('headword', coloured)
        for index in ('2.3', t.tag_ranges('codes')[0],
                      t.tag_ranges('analysis')[0]):
            here = [tag for tag in t.tag_names(index)
                    if tag in coloured or tag == 'sel']
            self.assertEqual(here[-1], 'sel', index)
            self.assertGreater(len(here), 1, index)
        names = t.tag_names()           # (lowest priority first)
        for tag in coloured:
            self.assertLess(names.index(tag), names.index('sel'), tag)

    def test_links_and_double_clicks(self):
        self.look_up('arma')
        links = list(self.app.results.links.values())
        self.assertIn(('armum', False), links)
        asked = []
        self.app.results.on_lookup = lambda q, r: asked.append((q, r))
        t = self.app.text
        lines = t.get('1.0', 'end').split('\n')
        meaning = lines.index(next(x for x in lines if x.startswith(
            '    arms'))) + 1
        form = lines.index(next(x for x in lines if x.startswith(
            '    arm-a'))) + 1
        self.assertEqual(self.app.results._word_at(f'{meaning}.6'),
                         ('arms', True))         # (a meaning: to Latin)
        self.assertEqual(self.app.results._word_at(f'{form}.5'),
                         ('arma', False))        # (the whole form)

    def test_explanations(self):
        self.assertIn('frequency: frequent',
                      self.app.explain_codes('XXXBO'))
        self.assertIn('GEN  genitive',
                      self.app.explain_analysis('GEN.PL'))

    def test_find(self):
        self.look_up('arma')
        self.app.find()
        r = self.app.results
        r.find_entry.insert(0, 'arm-a')
        r._search()
        self.assertTrue(r.matches)
        self.assertTrue(self.app.text.tag_ranges('found_now'))
        r.hide_find()
        self.assertFalse(self.app.text.tag_ranges('found'))

    def test_welcome_examples(self):
        examples = list(self.app.results.links.values())
        self.assertIn(('amicorum', False), examples)
        self.assertIn(('friend', True), examples)

    def test_pearse_codes_are_shown_as_they_are(self):
        self.app.change_setting('pearse_codes', True)
        self.look_up('arma')
        self.assertFalse(self.app.text.tag_ranges('headword'))
