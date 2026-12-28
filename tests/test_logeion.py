"""Pruebas de la segunda fuente, Logeion (logeion.py): los lemas que se
piden, las páginas que se traen y se muestran, la fuente que se guarda, y
la línea de comandos, la ventana y la interfaz de terminal con ella.  A
Logeion no se le pregunta nada: aquí lo reemplaza un cliente de sus
páginas."""

import contextlib
import io
import os
import ssl
import sys
import time
import unittest
import urllib.error
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(
    __file__))))                        # el programa, desde cualquier carpeta
import isolate  # noqa: E402  (before anything that reads settings)

import logeion  # noqa: E402
import logeion_api as api  # noqa: E402
from lexicon import Lexicon  # noqa: E402
from logeion_render import Style  # noqa: E402
from session import Session  # noqa: E402
from settings import Settings  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, 'data')


def page(word: str, entry: str, short: str = '', gaffiot: str = '') -> dict:
    """A page as api.fetch_page gives it, with a Lewis and Short ENTRY (and
    one of Gaffiot)."""
    dicos = [{'dname': 'LewisShort', 'es': [entry]}]
    if gaffiot:
        dicos.append({'dname': 'Gaffiot 2016', 'es': [gaffiot]})
    return {'query': word, 'word': word, 'info': {},
            'detail': {'dicos': dicos,
                       'shortdef': [short] if short else []},
            'parses': [{'lemma': word}], 'lemmas': [word]}


PAGES = {
    'arma': page('arma', '<b>arma</b>, ōrum, n., <i>arms</i>; see '
                 '<a href="https://logeion.uchicago.edu/armo">armo</a> and '
                 '<a href="https://example.org/arms">more</a>.',
                 'arma, weapons', 'arma, ōrum, n., ustensiles, armes'),
    'armo': page('armo', 'armo, āvi, ātum, 1, <i>to arm</i>.',
                 'armo, to arm'),
}


class Client:
    """Logeion's pages, from PAGES (others are not found; armum's nearest
    headword is armus).  With DOWN, Logeion cannot be reached."""

    def __init__(self, pages=None, down=False, blocked=False):
        self.pages = PAGES if pages is None else pages
        self.down = down
        #  (BLOCKED: el proxy de la red no deja llegar a Logeion)
        self.blocked = blocked
        self.asked: list[str] = []

    def page(self, word):
        self.asked.append(word)
        if self.down:
            raise urllib.error.URLError('no network')
        if self.blocked:
            #  as http.client says it, behind PythonAnywhere's proxy
            raise urllib.error.URLError(
                OSError('Tunnel connection failed: 403 Forbidden'))
        if word in self.pages:
            return self.pages[word]
        raise api.NotFound(word, 'armus' if word == 'armum' else None)


class SlowClient(Client):
    """A Client whose pages come only when GATE is set (at most 10 s)."""

    def __init__(self, *args, **kwargs):
        import threading
        super().__init__(*args, **kwargs)
        self.gate = threading.Event()

    def page(self, word):
        self.gate.wait(10)
        return super().page(word)


def forget_choices(test: unittest.TestCase):
    """The source, dictionary and direction kept are forgotten after TEST
    (the tests share one configuration file)."""
    import config
    from session import SEARCH
    for section in (logeion.SECTION, SEARCH):
        test.addCleanup(config.update, section, {})


def session() -> Session:
    if not hasattr(session, 'made'):
        session.made = Session(Lexicon.load(DATA), Settings())
    return session.made


class LemmaTests(unittest.TestCase):
    def lemmas(self, word):
        [found] = logeion.queries(session(), word)
        self.assertEqual(found.word, word)
        return found.lemmas

    def test_lemmas_of_the_analysis(self):
        self.assertEqual(self.lemmas('arma'), ['armum', 'armo'])
        self.assertEqual(self.lemmas('dixit'), ['dico'])
        # (rosa, más usual, primero)
        self.assertEqual(self.lemmas('rosarum'), ['rosa', 'rodo'])
        self.assertEqual(self.lemmas('Romae'), ['Roma'])

    def test_i_for_j(self):
        self.assertIn('iuvo', self.lemmas('juvat'))

    def test_pronouns(self):
        self.assertEqual(self.lemmas('quae'), ['qui', 'quis'])
        self.assertEqual(self.lemmas('mihi'), ['ego'])
        self.assertEqual(self.lemmas('nobis'), ['nos'])
        self.assertEqual(self.lemmas('sibi'), ['sui'])
        self.assertEqual(self.lemmas('illa'), ['ille'])

    def test_a_word_not_found_is_asked_as_it_is(self):
        self.assertEqual(self.lemmas('xyzzyq'), ['xyzzyq'])

    def test_one_query_per_word(self):
        found = logeion.queries(session(), 'arma virumque cano')
        self.assertEqual([w.word for w in found],
                         ['arma', 'virumque', 'cano'])


class AnalysisTests(unittest.TestCase):
    """The analysis shown before Logeion's entries."""

    def test_forms_without_meanings(self):
        [word] = logeion.queries(session(), 'dixi')
        text = '\n'.join(word.analysis)
        self.assertIn('  dico, dicere, dixi, dictus  verb, 3rd conjugation',
                      text)
        self.assertRegex(text, r'\n    dix-ī +1SG\.PRF\.ACT\.IND')
        self.assertNotIn('to say', text)        # (de Logeion, no nuestro)
        #  (entradas de dico que solo distinguen los significados: una vez)
        self.assertEqual(len(word.analysis), len(set(word.analysis)))
        self.assertNotIn('dixi', word.analysis[0].split()[:1])

    def test_alike_entries_together(self):
        #  (quae: ocho entradas de qui y quis, cuatro clases de pronombre;
        #  algunas sin formas propias en los resultados de este programa,
        #  así que quedan con la siguiente que tenga las mismas)
        [word] = logeion.queries(session(), 'quae')
        heads = [line for line in word.analysis if line.startswith('  p')]
        self.assertEqual(heads, ['  pronoun, relative',
                                 '  pronoun, interrogative',
                                 '  pronoun, indefinite',
                                 '  pronoun, adjectival'])
        indefinite = word.analysis[word.analysis.index(heads[2]) + 1:
                                   word.analysis.index(heads[3])]
        self.assertEqual(len(indefinite), len(set(indefinite)))
        self.assertTrue(any('ACC.PL.N' in f for f in indefinite))

    def test_no_codes_or_flags(self):
        #  (dico: cuatro entradas, una de ellas medieval, una línea)
        settings = Settings(show_codes=True, show_entry_source=True)
        [word] = logeion.queries(Session(Lexicon.load(DATA), settings),
                                 'dixi')
        self.assertEqual(word.analysis[0],
                         '  dico, dicere, dixi, dictus  verb, 3rd '
                         'conjugation')
        self.assertEqual(len(word.analysis), 2)

    def test_unknown(self):
        [word] = logeion.queries(session(), 'xyzzyq')
        self.assertEqual(word.analysis, ['  (unknown)'])

    def test_shown_first(self):
        words = logeion.Logeion(Client()).look_up(session(), 'arma')
        lines = logeion.text(words).split('\n')
        self.assertEqual(lines[:3], [
            'arma  →  armum, armo',
            '  armum, armi  noun, 2nd declension, neuter',
            '    arm-a          NOM.PL'])
        self.assertLess(lines.index('    arm-ā          2SG.PRS.ACT.IMP'),
                        lines.index('Lewis & Short'))

    def test_wrapped(self):
        words = logeion.queries(session(), 'arma')
        for _, line in logeion.render(words, Style(False), 30):
            self.assertLessEqual(len(line), 30, line)
        long = [line for kind, line in logeion.render(
            words, Style(False), 30, wrap_analysis=False)
            if kind == logeion.ANALYSIS]
        self.assertGreater(max(map(len, long)), 30)


class FetchTests(unittest.TestCase):
    def test_the_form_its_lemmas_and_what_is_missing(self):
        client = Client()
        [word] = logeion.Logeion(client).look_up(session(), 'arma')
        #  arma es una entrada de Logeion: primero su página, luego las de
        #  los lemas (armum no tiene); pedidas a la vez, en cualquier orden
        self.assertEqual(sorted(client.asked), ['arma', 'armo', 'armum'])
        self.assertEqual([p.lemma for p in word.pages],
                         ['arma', 'armum', 'armo'])
        self.assertEqual(word.pages[1].entry, None)
        self.assertEqual(word.pages[1].problem, 'Logeion has no entry for '
                         'armum (the nearest: armus).')
        #  (Logeion's own analysis of the lemma, which the page has, is
        #  not shown)
        self.assertEqual([s.code for s in word.pages[2].entry.sections],
                         ['short', 'ls'])

    def test_a_form_without_lewis_and_short_is_left_out(self):
        #  (dixi: Gaffiot la tiene, solo para remitir a dico)
        pages = {'dixi': {**page('dixi', ''), 'detail': {'dicos': [{
                     'dname': 'Gaffiot 2016',
                     'es': ['dīxī, parf. de dico.']}]}},
                 'dico': page('dico', 'dīco, dixi, dictum, 3, to say.')}
        client = Client(pages)
        [word] = logeion.Logeion(client).look_up(session(), 'dixi')
        self.assertEqual(client.asked, ['dixi', 'dico'])
        self.assertEqual([p.lemma for p in word.pages], ['dico'])

    def test_a_form_that_is_not_a_headword_is_left_out(self):
        pages = {'armo': PAGES['armo'],
                 'armat': {**PAGES['armo'], 'query': 'armat'}}
        [word] = logeion.Logeion(Client(pages)).look_up(session(), 'armat')
        self.assertEqual([p.lemma for p in word.pages], ['armo'])

    def test_a_page_once(self):
        pages = {'a': PAGES['armo'], 'b': PAGES['armo']}
        words = [logeion.Word('a', ['a', 'b'])]
        logeion.Logeion(Client(pages)).fetch(words)
        self.assertEqual([p.lemma for p in words[0].pages], ['a'])

    def test_no_network(self):
        client = Client(down=True)
        words = logeion.Logeion(client).look_up(session(),
                                                  'arma amo virumque cano')
        #  (the first ones go together; after the failure, no more)
        names = logeion.Logeion.names(words)
        self.assertGreater(len(names), logeion.PARALLEL)
        self.assertLessEqual(set(client.asked),
                             set(names[:logeion.PARALLEL]))
        self.assertEqual(len(words[0].pages), 1)
        self.assertEqual(words[0].pages[0].problem,
                         'Logeion could not be reached: no network')
        self.assertEqual(words[1].pages, [])


    def test_progress_and_stop(self):
        done = []
        words = logeion.queries(session(), 'arma')
        logeion.Logeion(Client()).fetch(
            words, progress=lambda n, total: done.append((n, total)))
        self.assertEqual(done[-1], (3, 3))
        words = logeion.queries(session(), 'arma')
        with self.assertRaises(logeion.Cancelled):
            logeion.Logeion(Client()).fetch(words, cancelled=lambda: True)


class ReferenceTests(unittest.TestCase):
    def test_references_followed(self):
        """A dictionary that only refers to other pages (DMLBS: "See:
        indicare<br>See: indicere") shows their entries instead; one
        that cannot be had stays a reference."""
        def dmlbs(word, text):
            p = page(word, f'{word} (L&S)')
            p['detail']['dicos'].append({'dname': 'DMLBS', 'es': [text]})
            return p
        pages = {'indico': dmlbs('indico',
                                 'See: indicare<br>See: indicere<br>'
                                 'See: nusquam'),
                 'indicare': dmlbs('indicare', 'to point to'),
                 'indicere': dmlbs('indicere', 'to proclaim')}
        words = [logeion.Word('indicat', ['indico'])]
        logeion.Logeion(Client(pages)).fetch(words)
        entry = words[0].pages[0].entry
        self.assertEqual([s.html.strip() for s in entry.dictionaries
                          if s.code == 'dmlbs'],
                         ['to point to', 'to proclaim', 'See: nusquam'])
        #  (the Lewis and Short of indico itself is still there, once)
        self.assertEqual(len([s for s in entry.dictionaries
                              if s.code == 'ls']), 1)

    def test_what_is_a_reference(self):
        self.assertEqual(logeion.references('See: a<br />See: b c'),
                         ['a', 'b c'])
        self.assertEqual(logeion.references('to see: a'), [])
        self.assertEqual(logeion.references('See: a<br>and more'), [])


class RenderTests(unittest.TestCase):
    def setUp(self):
        self.words = logeion.Logeion(Client()).look_up(session(), 'arma')

    def test_text(self):
        lines = logeion.text(self.words).split('\n')
        self.assertEqual(lines[0], 'arma  →  armum, armo')
        text = '\n'.join(lines)
        self.assertIn('Lewis & Short', text)
        self.assertIn('arma, weapons', text)
        self.assertIn('Logeion has no entry for armum', text)
        self.assertNotIn('\033', text)

    def test_kinds_and_styles(self):
        lines = logeion.render(self.words, Style(True), 60)
        kinds = [kind for kind, _ in lines]
        self.assertEqual(kinds[0], logeion.HEAD)
        #  (el análisis, luego las páginas)
        n = kinds.index(logeion.PAGE)
        self.assertGreater(n, 1)
        self.assertEqual(set(kinds[1:n]), {logeion.ANALYSIS})
        self.assertEqual(set(kinds[n:]), {logeion.PAGE})
        self.assertNotIn('\033', ''.join(line for _, line in lines[1:n]))
        text = '\n'.join(line for _, line in lines)
        self.assertIn('\033]8;;https://logeion.uchicago.edu/armo', text)
        self.assertIn('\033[1;36mLewis & Short', text)

    def test_width(self):
        long = page('arma', ' '.join(['arms'] * 100))
        words = logeion.Logeion(Client({'arma': long})).look_up(session(),
                                                                'arma')
        for width in (40, 70):
            text = logeion.text(words, width)
            self.assertLessEqual(max(map(len, text.split('\n'))), width)


#  Una entrada del DMLBS como la manda Logeion (dos sentidos; el primero
#  con dos grupos de citas, separados por espacios de cuadratín)
DMLBS_ENTRY = (
    '<?xml version="1.0" encoding="utf-8"?>\n<entry xml:space="preserve">'
    '<ls><lm><l>amicus</l>\n[<et>CL</et>]</lm></ls>\n'
    '<s1 snum="1"><span class="label">1</span> <s2><def>friendly</def>.'
    '</s2> <s2><span class="label">b</span> <def let="b">(of things) '
    'congenial</def>.</s2>\n<q1><q2><qt><q>filia mox matrem</q> <ref>Aldh.'
    '</ref></qt>; <qt><q>gaudet amica cohors</q> <ref>Bede</ref></qt></q2>'
    '.  <span class="label">b</span> <q2 let="b"><qt><q>est '
    'inimica mihi</q> <ref>Adel. QN 43</ref></qt></q2>.</q1>\n</s1> '
    '<s1 snum="2"><span class="label">2</span> <s2><def>(sb. m.) friend'
    '</def>.</s2>\n<q1><q2><qt><q>audite vos</q> <ref>DB</ref></qt></q2>'
    '.</q1>\n</s1></entry>')
#  Dos artículos de Du Cange: sus saltos de línea solo cortan el texto
DUCANGE_ENTRY = (
    '<entry rend="ducange">\n<dictScrap>REX, Imperator. Ut omnes pro Rege\n'
    '            Deum orent.</dictScrap>\n<dictScrap><form>Reges</form>, '
    'Filii regum dicti.</dictScrap></entry>')


class LayoutTests(unittest.TestCase):
    """Las líneas de las entradas de Logeion: los saltos del XML del DMLBS
    (espacios), sus sentidos y sus citas, y los artículos de Du Cange."""

    @staticmethod
    def lines(html: str, style: bool = False) -> list[str]:
        from logeion_dom import parse_html
        from logeion_render import Renderer
        r = Renderer(Style(style), 100)
        r.block(parse_html(html), '')
        return r.lines

    def test_dmlbs(self):
        self.assertEqual(self.lines(DMLBS_ENTRY), [
            'amicus [CL]', '',
            '1 friendly. b (of things) congenial.',
            '  filia mox matrem Aldh.; gaudet amica cohors Bede.',
            '  b est inimica mihi Adel. QN 43.', '',
            '2 (sb. m.) friend.',
            '  audite vos DB.', ''])

    def test_dmlbs_styles(self):
        #  las definiciones en negrita, las citas en cursiva
        text = '\n'.join(self.lines(DMLBS_ENTRY, style=True))
        self.assertIn('\033[1mfriendly\033[22m', text)
        self.assertIn('\033[3mest inimica mihi\033[23m', text)

    def test_breaks_are_spaces(self):
        #  un salto de línea es un espacio, también con xml:space="preserve"
        #  (el DMLBS: "affaitare, ~iare\n[OF afaitier]\n, to train")
        self.assertEqual(self.lines('<div>arma,\n  armorum</div>'),
                         ['arma, armorum'])
        self.assertEqual(self.lines(
            '<div xml:space="preserve">arma,\n  armorum</div>'),
            ['arma, armorum'])

    def test_ducange(self):
        self.assertEqual(self.lines(DUCANGE_ENTRY), [
            'REX, Imperator. Ut omnes pro Rege Deum orent.', '',
            'Reges, Filii regum dicti.', ''])


class DictionaryTests(unittest.TestCase):
    def setUp(self):
        self.words = logeion.Logeion(Client()).look_up(session(), 'arma')

    def test_codes_and_names(self):
        code = logeion.dictionary_code
        self.assertEqual(code('ls'), 'ls')
        self.assertEqual(code('Lewis & Short'), 'ls')
        self.assertEqual(code('lewis'), 'lewis')       # (not ls)
        self.assertEqual(code('Gaffiot 2016'), 'gaffiot')
        self.assertEqual(code('du cange'), 'ducange')
        self.assertEqual(code('geo'), 'georges')
        self.assertEqual(code('all'), logeion.ALL)
        self.assertIsNone(code('lsj'))
        self.assertEqual(list(logeion.DICTIONARIES)[:3],
                         [logeion.ALL, 'ls', 'lewis'])

    def test_one_dictionary(self):
        text = logeion.text(self.words, dictionary='gaffiot')
        self.assertIn('Gaffiot 2016', text)
        self.assertIn('ustensiles', text)
        self.assertNotIn('\nLewis & Short\n', text)    # (its section)
        self.assertIn('arma, weapons', text)    # (la definición corta)
        self.assertIn('Gaffiot 2016 has no entry for armo (it is in: Lewis '
                      '& Short).', text)
        everything = logeion.text(self.words)
        self.assertIn('Lewis & Short', everything)
        self.assertIn('Gaffiot 2016', everything)

    def test_a_dictionary_without_the_lemma(self):
        text = logeion.text(self.words, dictionary='georges')
        self.assertIn('Georges has no entry for arma (it is in: Lewis & '
                      'Short, Gaffiot 2016).', text)
        self.assertIn('Georges has no entry for armo (it is in: Lewis & '
                      'Short).', text)
        self.assertNotIn('ustensiles', text)

    def test_kept(self):
        import config
        self.addCleanup(config.update, logeion.SECTION, {})
        #  (el DMLBS, hasta que se elija otro)
        self.assertEqual(logeion.saved_dictionary(), 'dmlbs')
        logeion.save_source(logeion.LOGEION)
        self.assertEqual(logeion.save_dictionary('gaffiot'), '')
        self.assertEqual(logeion.saved_dictionary(), 'gaffiot')
        self.assertEqual(logeion.saved_source(), logeion.LOGEION)
        config.update(logeion.SECTION, {'dictionary': 'lsj'})
        self.assertEqual(logeion.saved_dictionary(), 'dmlbs')


class SourceTests(unittest.TestCase):
    def setUp(self):
        forget_choices(self)

    def test_kept(self):
        import config
        self.assertEqual(logeion.saved_source(), logeion.LOCAL)
        self.assertEqual(logeion.save_source(logeion.LOGEION), '')
        self.assertEqual(logeion.saved_source(), logeion.LOGEION)
        config.update(logeion.SECTION, {'source': 'elsewhere'})
        self.assertEqual(logeion.saved_source(), logeion.LOCAL)

    def test_the_configuration_file_says_what_it_is(self):
        import config
        logeion.save_source(logeion.LOGEION)
        with open(config.config_path(), encoding='utf-8') as f:
            text = f.read()
        self.assertIn('[logeion]\n# Where the programs look words up', text)
        self.assertIn('source = "logeion"', text)
        from session import save_to_latin
        save_to_latin(True)
        with open(config.config_path(), encoding='utf-8') as f:
            text = f.read()
        self.assertIn('[search]\n# The direction of the last search', text)
        self.assertIn('to_latin = true', text)


class CommandLineTests(unittest.TestCase):
    def setUp(self):
        forget_choices(self)

    def run_words(self, *args):
        import words
        out = io.StringIO()
        with mock.patch.object(api, 'Client', lambda: Client()), \
                contextlib.redirect_stdout(out):
            words.main(['--datadir', DATA, *args])
        return out.getvalue()

    def test_logeion(self):
        out = self.run_words('--logeion', 'arma')
        self.assertTrue(out.startswith('arma  →  armum, armo\n'), out)
        self.assertIn('Lewis & Short', out)
        self.assertNotIn('\033', out)           # (no es una terminal)

    def test_local_still(self):
        out = self.run_words('arma')
        self.assertIn('armum, armi  noun', out)
        self.assertNotIn('Lewis & Short', out)

    def test_dictionary(self):
        out = self.run_words('--dictionary', 'Gaffiot', 'arma')
        self.assertTrue(out.startswith('arma  →  armum, armo\n'), out)
        self.assertIn('\nGaffiot 2016\n', out)
        self.assertNotIn('\nLewis & Short\n', out)

    def test_dictionaries(self):
        out = self.run_words('--dictionaries')
        self.assertIn('ls        Lewis & Short', out)
        self.assertIn('ducange   Du Cange', out)

    def test_no_such_dictionary(self):
        with self.assertRaises(SystemExit) as e:
            self.run_words('--dictionary', 'lsj', 'arma')
        self.assertIn('there is no dictionary lsj', str(e.exception.code))

    def test_to_latin_is_local(self):
        out = self.run_words('--logeion', '-e', 'friend')
        self.assertIn('amicus', out)


class InteractiveTests(unittest.TestCase):
    """~G and ~D in interactive mode and in files (words.py)."""

    def setUp(self):
        import config
        forget_choices(self)
        #  (todos los diccionarios: las páginas falsas no tienen DMLBS)
        config.update(logeion.SECTION, {'dictionary': logeion.ALL})
        self.session = Session(Lexicon.load(DATA), Settings())
        self.session.settings.pause_in_screen_output = False
        patch = mock.patch.object(api, 'Client', lambda: Client())
        patch.start()
        self.addCleanup(patch.stop)

    def run_lines(self, *lines):
        import words
        answers = iter(lines + ('', ''))
        out = []
        words.repl(self.session, ask=lambda prompt: (
            out.append(prompt), next(answers))[1], write=out.append)
        return ''.join(out)

    def test_switch(self):
        out = self.run_lines('arma', '~G', 'arma', '~G', 'arma')
        first, rest = out.split('Searching in Logeion (All dictionaries)', 1)
        self.assertIn('~G: Local → Logeion\n', first)
        self.assertIn('armum, armi  noun', first)        # (this dictionary)
        on, off = rest.split('Searching in this dictionary.', 1)
        self.assertIn('arma  →  armum, armo', on)
        self.assertIn('Lewis & Short', on)
        self.assertIn('armum, armi  noun', off)
        self.assertNotIn('Lewis & Short', off)

    def test_dictionary(self):
        out = self.run_lines('~D gaffiot', 'arma', '~D', '2', 'arma',
                             '~D lsj', '~D', '')
        self.assertIn('Searching in Logeion: Gaffiot 2016.', out)
        first, rest = out.split('Searching in Logeion: Lewis & Short.', 1)
        self.assertIn('\nGaffiot 2016\n', first)
        self.assertNotIn('\nLewis & Short\n', first)
        self.assertIn('   2  ls        Lewis & Short', first)
        self.assertIn('\nLewis & Short\n', rest)
        self.assertNotIn('\nGaffiot 2016\n', rest)
        self.assertIn('There is no dictionary lsj in Logeion', rest)
        #  (Enter conserva el actual: marcado en la lista)
        self.assertIn('*  2  ls', rest)
        self.assertIn('Logeion: Lewis & Short.', rest.rsplit('*  2', 1)[1])

    def test_starting_with_logeion(self):
        import words
        self.session.logeion = words.LogeionLookup(self.session,
                                                   io.StringIO(), 'ls')
        self.session.other_source = self.session.logeion
        out = self.run_lines()
        self.assertIn('~G: Logeion → Local   ~D: the dictionary (Lewis & '
                      'Short)', out)

    def test_file(self):
        import words
        out = []
        self.session.write = out.append
        words.feed(self.session, ['arma', '~G', 'arma', '~D gaffiot',
                                  'arma', '~G', 'arma'], out.append)
        text = ''.join(out)
        parts = text.split('Searching in')
        #  (local, Logeion, its Gaffiot, local again)
        self.assertEqual(len(parts), 4)
        self.assertIn('armum, armi  noun', parts[0])
        self.assertIn('\nLewis & Short\n', parts[1])
        self.assertIn('\nGaffiot 2016\n', parts[2])
        self.assertNotIn('\nLewis & Short\n', parts[2])
        self.assertTrue(parts[3].startswith(' this dictionary.'))
        self.assertIn('armum, armi  noun', parts[3])



class KeptTests(InteractiveTests):
    """The source, dictionary and direction last chosen, for the next
    start (words.py: restore)."""

    def started(self) -> Session:
        """A session as interactive mode starts it."""
        import words
        new = Session(Lexicon.load(DATA), Settings())
        words.restore(new, io.StringIO(), interactive=True)
        return new

    def test_interactive_commands(self):
        import words
        from session import saved_to_latin
        self.run_lines('~D gaffiot')
        self.assertEqual((logeion.saved_source(), logeion.saved_dictionary()),
                         (logeion.LOGEION, 'gaffiot'))
        new = self.started()
        self.assertIs(new.other_source, new.logeion)
        self.assertEqual(new.logeion.dictionary, 'gaffiot')
        self.assertIn('~G: Logeion → Local   ~D: the dictionary (Gaffiot '
                      '2016)', words.banner(new))
        self.run_lines('~G', '~E')
        self.assertEqual(logeion.saved_source(), logeion.LOCAL)
        self.assertTrue(saved_to_latin())
        new = self.started()
        self.assertIsNone(new.other_source)
        self.assertTrue(new.reverse)
        self.run_lines('~L')
        self.assertFalse(self.started().reverse)

    def test_files_change_them_only_while_read(self):
        import words
        from session import saved_to_latin
        words.feed(self.session, ['~G', '~D ls', '~E'], lambda text: None)
        self.assertEqual(logeion.saved_source(), logeion.LOCAL)
        self.assertEqual(logeion.saved_dictionary(), logeion.ALL)
        self.assertFalse(saved_to_latin())

    def test_words_given_use_the_source_kept(self):
        import contextlib
        import words
        from session import save_to_latin

        def run(*args):
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                words.main(['--datadir', DATA, *args])
            return out.getvalue()
        logeion.save_source(logeion.LOGEION)
        logeion.save_dictionary('gaffiot')
        save_to_latin(True)             # (not for words given: Latin)
        out = run('arma')
        self.assertIn('\nGaffiot 2016\n', out)
        self.assertNotIn('\nLewis & Short\n', out)
        self.assertIn('armum, armi  noun', run('--local', 'arma'))
        self.assertIn('\nLewis & Short\n', run('--dictionary', 'ls', 'arma'))
        self.assertEqual(logeion.saved_dictionary(), 'gaffiot')  # (kept)
        with self.assertRaises(SystemExit), \
                contextlib.redirect_stderr(io.StringIO()):
            run('--local', '--logeion', 'arma')


@unittest.skipUnless(isolate.display(), 'needs PySide6')
class WindowTests(unittest.TestCase):

    def setUp(self):
        import config
        import interface
        interface.use('en')
        from gui_theme import application
        import words_gui
        self.qt = application()
        forget_choices(self)
        #  (todos los diccionarios: las páginas falsas no tienen DMLBS)
        config.update(logeion.SECTION, {'dictionary': logeion.ALL})
        self.app = words_gui.App(DATA)
        self.app.logeion = logeion.Logeion(Client())
        self.addCleanup(self.close, self.app)
        self.wait(lambda: self.app.session is not None and
                  not self.app.busy)

    def close(self, window):
        window.close()
        window.deleteLater()
        self.qt.processEvents()

    def wait(self, ready, seconds=60):
        end = time.time() + seconds
        while time.time() < end:
            self.qt.processEvents()
            if ready():
                return
            time.sleep(0.01)
        self.fail('timed out')

    def choose(self, source):
        self.app.set_source(source)
        self.app.choose_source(source)

    def text(self):
        return self.app.results.plain_text()

    def test_progress_and_stop(self):
        """While Logeion is asked the button stops it, and the status
        line counts the pages."""
        app = self.app
        self.choose(logeion.LOGEION)
        slow = SlowClient()
        app.logeion = logeion.Logeion(slow)
        app.entry.setEditText('arma')
        app.look_up_or_stop()
        self.assertEqual(app.button.text(), 'Stop')
        self.assertTrue(app.button.isEnabled())
        app.look_up_or_stop()               # (Stop)
        self.wait(lambda: not app.busy)
        slow.gate.set()
        self.assertEqual(app.status.text(), 'Stopped.')
        self.assertEqual(app.button.text(), 'Look up')
        #  y otra vez, hasta el final: 3 páginas
        app.logeion = logeion.Logeion(Client())
        seen = []
        old = app.logeion_progress
        app.logeion_progress = lambda d, t: (seen.append((d, t)), old(d, t))
        app.look_up_or_stop()
        self.wait(lambda: not app.busy)
        self.assertEqual(seen[-1], (3, 3))
        self.assertIn('arma', self.text())

    def test_selector(self):
        app = self.app
        self.assertEqual(app.choices.source, logeion.LOCAL)
        self.assertTrue(app.to_latin.isEnabled())
        app.set_direction(True)
        self.choose(logeion.LOGEION)
        self.assertFalse(app.choices.to_latin)
        for widget in (app.to_latin, app.fuzzy_box, app.language):
            self.assertFalse(widget.isEnabled())
        #  (el editor edita este diccionario, no el de Logeion)
        self.assertEqual(app.edit_action.text(), 'Edit dictionary…')
        self.assertFalse(app.edit_action.isEnabled())
        with mock.patch('words_edit_gui.EditorWindow') as editor:
            app.edit_dictionary()
        editor.assert_not_called()
        self.assertEqual(logeion.saved_source(), logeion.LOGEION)
        self.choose(logeion.LOCAL)
        self.assertTrue(app.to_latin.isEnabled())
        self.assertTrue(app.language.isEnabled())
        self.assertTrue(app.edit_action.isEnabled())

    def test_results(self):
        app = self.app
        self.choose(logeion.LOGEION)
        app.look_up('arma')
        self.wait(lambda: app.shown_words is not None and not app.busy)
        lines = self.text().split('\n')
        self.assertEqual(lines[0], 'arma  →  armum, armo')
        #  (the analysis, styled like this program's results)
        self.assertEqual(lines[1],
                         '  armum, armi  noun, 2nd declension, neuter')
        text = self.text()
        self.assertIn('Lewis & Short', text)
        self.assertIn('Logeion has no entry for armum', text)
        self.assertIn('• arma, weapons', text)
        self.assertNotIn('\033', text)
        #  un enlace a una palabra de Logeion la busca; otro, el navegador
        self.assertIn(('armo', False), app.results.links)
        self.assertEqual(app.results.urls, ['https://example.org/arms'])
        #  un doble clic en una palabra la busca, en latín
        self.assertEqual(app.results.word_at(text.index('weapons') + 2),
                         ('weapons', False))
        #  back to this dictionary
        self.choose(logeion.LOCAL)
        self.wait(lambda: not app.busy and
                  'armum, armi  noun' in self.text())
        self.assertIsNone(app.results.logeion_words)

    def test_dictionary(self):
        app = self.app
        def names():
            return [app.dictionaries.itemText(i)
                    for i in range(app.dictionaries.count())]
        # en py-words, sus propios diccionarios; en Logeion, los de este
        self.assertEqual(names()[:2], ['All dictionaries', 'WORDS'])
        self.choose(logeion.LOGEION)
        self.assertEqual(names()[:2], ['All dictionaries', 'Lewis & Short'])
        app.look_up('arma')
        self.wait(lambda: app.shown_words is not None and not app.busy)
        self.assertIn('Lewis & Short', self.text())
        asked = list(app.logeion.client.asked)
        app.dictionaries.setCurrentText('Gaffiot 2016')
        app.choose_dictionary()
        text = self.text()
        self.assertIn('ustensiles', text)
        self.assertNotIn('\nLewis & Short\n', text)
        self.assertIn('Gaffiot 2016 has no entry for armo', text)
        self.assertEqual(app.logeion.client.asked, asked)   # (not again)
        self.assertEqual(logeion.saved_dictionary(), 'gaffiot')
        self.choose(logeion.LOCAL)
        self.assertEqual(names()[:2], ['All dictionaries', 'WORDS'])

    def test_meanings_from(self):
        """With py-words chosen, a dictionary of the list shows only its
        entries (kept), and the words are looked up again."""
        import dictionaries
        app = self.app
        app.look_up('bredum')
        self.wait(lambda: app.shown is not None and not app.busy)
        absent = 'Lewis and Short has no entry for bredum.'
        self.assertNotIn(absent, self.text())
        # (only the dictionaries of English)
        names = [app.dictionaries.itemText(i)
                 for i in range(app.dictionaries.count())]
        self.assertNotIn('De Miguel', names)
        app.dictionaries.setCurrentText('Lewis and Short')
        app.choose_dictionary()
        self.wait(lambda: absent in self.text() and not app.busy)
        self.assertEqual(dictionaries.saved(), 'ls')

    def test_direction_kept(self):
        import words_gui
        from session import saved_to_latin
        self.app.to_latin.click()
        self.assertTrue(saved_to_latin())
        other = words_gui.App(DATA)
        self.addCleanup(self.close, other)
        self.assertTrue(other.choices.to_latin)
        #  (words given to look up have their own direction, not kept)
        given = words_gui.App(DATA, 'amicus')
        self.addCleanup(self.close, given)
        self.assertFalse(given.choices.to_latin)
        self.app.to_language.click()
        self.assertFalse(saved_to_latin())

    def test_wrapped_to_the_width(self):
        app = self.app
        app.resize(900, 600)
        app.show()
        long = page('arma', ' '.join(['arms'] * 100))
        app.logeion = logeion.Logeion(Client({'arma': long}))
        self.choose(logeion.LOGEION)
        app.look_up('arma')
        self.wait(lambda: app.shown_words is not None and not app.busy)
        width = app.results.logeion_width
        lines = self.text().split('\n')
        self.assertLessEqual(max(map(len, lines)), width)
        self.assertGreater(width, 30)


class CertificateTests(unittest.TestCase):
    """The roots that the system's store may lack (on Windows, Logeion's
    SSL.com TLS RSA Root CA 2022) come from certifi."""

    def setUp(self):
        api._context = None
        self.addCleanup(setattr, api, '_context', None)

    def test_certifi_is_added(self):
        try:
            import certifi
        except ImportError:
            self.skipTest('no certifi')
        with mock.patch('ssl.SSLContext.load_verify_locations') as load:
            context = api.ssl_context()
        load.assert_called_once_with(certifi.where())
        self.assertIs(api.ssl_context(), context)       # una sola vez
        self.assertEqual(context.verify_mode, ssl.CERT_REQUIRED)
        self.assertTrue(context.check_hostname)

    def test_without_certifi(self):
        with mock.patch.dict(sys.modules, {'certifi': None}):
            context = api.ssl_context()
        self.assertEqual(context.verify_mode, ssl.CERT_REQUIRED)

    def test_the_requests_use_it(self):
        response = mock.MagicMock()
        response.__enter__.return_value.read.return_value = b'{}'
        with mock.patch('urllib.request.urlopen',
                        return_value=response) as urlopen:
            api._get('detail', {'w': 'amo'})
        self.assertIs(urlopen.call_args.kwargs['context'], api.ssl_context())


if __name__ == '__main__':
    unittest.main()
