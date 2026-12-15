"""Las entradas de Logeion (https://logeion.uchicago.edu), los diccionarios
de latín y griego de la Universidad de Chicago, para las palabras
buscadas: la segunda fuente de la ventana, la interfaz de terminal, la
línea de comandos y la página web, junto al diccionario propio del programa
("local").

Logeion tiene las entradas de muchos diccionarios (Lewis and Short,
Georges, Gaffiot, DMLBS, Du Cange …), pero no analiza una forma
flexionada; por eso las palabras se analizan primero aquí y a Logeion se
le piden sus lemas: la primera de las partes principales de cada entrada
hallada (arma: armum y armo; dixit: dico).  El análisis se muestra antes
de las entradas de Logeion, como lo muestra este programa pero sin sus
significados: las entradas y las formas (dixi: dico, dicere, dixi, dictus;
dix-ī  1SG.PRF.ACT.IND).  Una palabra sin lema aquí (una que no se
encuentra, una forma irregular o un pronombre) se pide tal como está
escrita, y Logeion encuentra lo que puede para ella.

Las entradas pueden ser las de todos los diccionarios de Logeion o las de
uno solo (DICTIONARIES; por omisión, el DMLBS): los demás quedan fuera,
pero no la definición breve, la frecuencia ni los ejemplos del corpus.  La
fuente y el diccionario elegidos se guardan en la sección [logeion] del
archivo de configuración (source = "local" o "logeion", dictionary =
"all" o un código de DICTIONARIES), para el próximo arranque de cualquiera
de los programas.  Consultar Logeion requiere internet; sus páginas se
guardan en memoria mientras el programa corre.  El motor que consulta
Logeion y presenta sus entradas (logeion_api.py, logeion_entry.py,
logeion_render.py, logeion_dom.py, logeion_text.py) es el de py-logeion.
"""

from __future__ import annotations

import re
import textwrap
from dataclasses import dataclass, field

import colours
import config
import logeion_api as api
from config import ConfigError
from forms import describe_part, principal_parts
from interface import N_, tr
from logeion_entry import DICTIONARIES as NAMES_OF, DICTIONARY, Entry, \
    Options, Section, page_entry, slug
from logeion_render import Style, render_entry
from layout import kind_of
from model import Pos, PronounKind
from render import MEANING_CODE, Renderer
from results import Origin, WordResult

LOCAL, LOGEION = 'local', 'logeion'
SOURCES = (LOCAL, LOGEION)
#  Los nombres de las fuentes, en los selectores
NAMES = {LOCAL: N_('Local'), LOGEION: N_('Logeion')}
SECTION = 'logeion'

#  Los diccionarios entre los que se elige: todos, o uno de los latinos de
#  Logeion, por sus códigos (los de py-logeion: -d ls), con sus nombres
ALL = 'all'
LEWIS_SHORT = 'ls'
#  The dictionary shown until another one is chosen: the DMLBS (the
#  Dictionary of Medieval Latin from British Sources)
DEFAULT_DICTIONARY = 'dmlbs'
DICTIONARIES = {ALL: N_('All dictionaries')} | {
    code: name for code, name in (NAMES_OF[dname] for dname in (
        'LewisShort', 'Lewis', 'Georges', 'Gaffiot 2016', 'DMLBS', 'LaNe',
        'DuCange', 'Lana-Michelone', 'FriezeDennisonVergil',
        'Latino-Sinicum'))}


def dictionary_name(code: str) -> str:
    """The name of the dictionary CODE, as the selectors show it."""
    return tr(DICTIONARIES[code]) if code == ALL else DICTIONARIES[code]


def dictionary_code(wanted: str) -> str | None:
    """The code of the dictionary WANTED (its code or name, as typed:
    'ls', 'Lewis & Short', 'gaffiot'), or None."""
    w = slug(wanted)
    for code, name in DICTIONARIES.items():
        if w in (slug(code), slug(name)):
            return code
    for code, name in DICTIONARIES.items():     # (the start of a name)
        if code != ALL and len(w) > 2 and slug(name).startswith(w):
            return code
    return None


def saved_source() -> str:
    """The source kept in the configuration file (local if none)."""
    source = config.section(SECTION).get('source')
    return source if source in SOURCES else LOCAL


def saved_dictionary() -> str:
    """The dictionary kept in the configuration file (the DMLBS if
    none)."""
    code = config.section(SECTION).get('dictionary')
    return code if code in DICTIONARIES else DEFAULT_DICTIONARY


def save_source(source: str) -> str:
    """Keeps SOURCE in the configuration file; returns '' or why it could
    not be kept."""
    return _save('source', source)


def save_dictionary(code: str) -> str:
    """Keeps the dictionary CODE, like save_source."""
    return _save('dictionary', code)


def _save(key: str, value: str) -> str:
    try:
        config.update(SECTION, {**config.section(SECTION), key: value})
    except (OSError, ConfigError) as e:
        return tr('The settings were not saved: {error}', error=e)
    return ''


# Lemmas -------------------------------------------------------------------

#  Los lemas de los pronombres que no tienen partes principales: los
#  personales por su primera raíz, los de qui y aliqui por su clase (los
#  sustantivos son quis y aliquis)
PERSONAL = {'ego': 'ego', 'tu': 'tu', 'n': 'nos', 'v': 'vos', 'zzz': 'sui'}
SUBSTANTIVE = (PronounKind.INTERR, PronounKind.INDEF)


def lemma(entry) -> str:
    """The lemma of a dictionary ENTRY, as Logeion writes it: the first of
    its principal parts, with i for j (juvo: iuvo); for the pronouns that
    have none, their nominative (qui, quis, ego, nos, sui …), or ''."""
    first = principal_parts(entry).split(',')[0].strip()
    if not first and entry.part.pos == Pos.PRON:
        stem = entry.stems[0]
        if entry.part.decl[0] == 5:
            first = PERSONAL.get(stem, '')
        elif stem.endswith('qu'):
            first = stem + ('is' if entry.part.kind in SUBSTANTIVE else 'i')
    return first.replace('j', 'i').replace('J', 'I')


def lemmas(result: WordResult) -> list[str]:
    """The lemmas to ask Logeion for, for the analysis RESULT of a word,
    each once; the word itself for a reading without one (an irregular
    form, a pronoun), and if nothing is found."""
    out: list[str] = []
    for reading in result.readings:
        entries = [p.entry for p in reading.forms if p.entry is not None]
        if not entries and reading.forms and \
                reading.forms[0].origin != Origin.UNIQUE:
            continue                    # (un prefijo o un truco: su palabra
                                        # tiene su propia lectura)
        name = lemma(entries[0]) if entries else ''
        name = name or result.word
        if name not in out:
            out.append(name)
    return out or [result.word]


# Asking Logeion -----------------------------------------------------------

@dataclass
class Page:
    """What Logeion has for one LEMMA: its ENTRY, or PROBLEM (why there is
    none)."""
    lemma: str
    entry: Entry | None = None
    problem: str = ''
    #  (Logeion no se alcanzó porque el proxy de la red lo prohíbe, como
    #  en PythonAnywhere: véase blocked())
    blocked: bool = False


@dataclass
class Word:
    """A word looked up, its analysis (the lines of analysis()) and the
    pages of its lemmas."""
    word: str
    lemmas: list[str]
    pages: list[Page] = field(default_factory=list)
    analysis: list[str] = field(default_factory=list)


class AnalysisRenderer(Renderer):
    """The results of this program without their meanings (those of
    Logeion come after them), and with each entry only as its dictionary
    form and its part of speech: its codes, flags (medieval, rare …) and
    number belong to this program's meaning, which is not shown, and
    would only tell apart entries that are, here, the same word (the four
    entries of dico)."""

    def line(self, text: str, indent: int = 0, code: int | None = None):
        if code != MEANING_CODE:
            super().line(text, indent, code)

    def entry_header(self, entry) -> str:
        if not self.s.show_dictionary_forms:
            return ''
        return '  '.join(w for w in (principal_parts(entry, self.t),
                                     describe_part(entry.part, self.t))
                         if w)


def analysis(session, result: WordResult) -> list[str]:
    """The lines of the analysis RESULT, as this program shows them but
    without the line of the word (the line of the results of Logeion
    shows it) nor the meanings (see AnalysisRenderer); an entry once where
    several of them are alike (dico: four entries; quae: eight of qui and
    quis, four kinds of pronoun), with all their forms."""
    text = session.renderer(AnalysisRenderer).word(result)
    lines = text.rstrip('\n').split('\n')[1:]
    if session.settings.pearse_codes:   # (no indentation to go by)
        return [line for n, line in enumerate(lines)
                if n == 0 or line != lines[n - 1]]
    #  una entrada (dos espacios adentro) y sus formas debajo: las de una
    #  misma línea de entrada juntas, cada forma una vez, en su orden
    blocks: dict[str, list[str]] = {}
    current: list[str] = []
    for line in lines:
        if len(line) - len(line.lstrip(' ')) <= 2:
            current = blocks.setdefault(line, [])
        elif line not in current:
            current.append(line)
    return [line for head, forms in blocks.items()
            for line in [head] + forms]


def queries(session, line: str) -> list[Word]:
    """The words of LINE (Latin), their analysis and their lemmas, from
    SESSION (without asking Logeion yet)."""
    return [Word(r.word, lemmas(r), analysis=analysis(session, r))
            for r in session.analyzer.analyze_line(line)]


#  Cuántas páginas se piden a Logeion a la vez
PARALLEL = 4


#  Una sección que solo remite a otras páginas: "See: indicare<br>See:
#  indicere" (el DMLBS pone los verbos en el infinitivo, y la página del
#  lema, indico, solo remite a ellas)
REFERENCE = re.compile(r'\s*See:\s*([^<>]+?)\s*(?:<br\s*/?>|$)', re.I)


def references(html: str) -> list[str]:
    """The pages a section HTML only refers to ([] if it has more)."""
    found, end = [], 0
    for m in REFERENCE.finditer(html):
        if m.start() != end:
            return []
        found.append(m.group(1))
        end = m.end()
    return found if found and not html[end:].strip() else []


class Cancelled(Exception):
    """The search in Logeion was stopped (see Logeion.fetch)."""


class Logeion:
    """Asks Logeion for pages, keeping them while the program runs."""

    def __init__(self, client: api.Client | None = None):
        self.client = client or api.Client()

    @staticmethod
    def names(words: list[Word]) -> list[str]:
        """The pages that fetch asks for, in order, each once."""
        out: dict[str, None] = {}
        for word in words:
            if word.word not in word.lemmas:
                out[word.word] = None
            for name in word.lemmas:
                out[name] = None
        return list(out)

    def prefetch(self, names: list[str], progress=None,
                 cancelled=None) -> dict:
        """Asks for the pages of NAMES, PARALLEL at a time: for each
        name, its page or the exception raised.  PROGRESS(done, total)
        after each one; Cancelled if CANCELLED() turns true.  After a
        network failure, the pages not asked for yet are not asked."""
        import queue
        import threading
        found: dict = {}
        if not names:
            return found
        offline = threading.Event()
        stop = threading.Event()
        todo: queue.Queue = queue.Queue()
        came: queue.Queue = queue.Queue()
        for name in names:
            todo.put(name)

        def one(name):
            if offline.is_set():
                return None                 # (not asked: see fetch)
            try:
                return self.client.page(name)
            except api.NetworkError as e:
                #  sin red, las demás tampoco llegarían
                offline.set()
                return e
            except Exception as e:          # (kept: fetch decides)
                return e

        def worker():
            while not stop.is_set():
                try:
                    name = todo.get_nowait()
                except queue.Empty:
                    return
                came.put((name, one(name)))
        #  hilos "daemon": uno que espera a Logeion no retiene al programa
        #  que termina tras un Stop
        for _ in range(min(PARALLEL, len(names))):
            threading.Thread(target=worker, daemon=True).start()
        try:
            while len(found) < len(names):
                try:
                    #  (a short wait, so that a Stop is seen soon)
                    name, got = came.get(timeout=0.2)
                except queue.Empty:
                    name = None
                if cancelled is not None and cancelled():
                    raise Cancelled()
                if name is not None:
                    found[name] = got
                    if progress is not None:
                        progress(len(found), len(names))
        finally:
            stop.set()
        return found

        import threading
        offline = threading.Event()

        def one(name):
            if offline.is_set():
                return None                 # (not asked: see fetch)
            try:
                return self.client.page(name)
            except api.NetworkError as e:
                #  sin red, las demás tampoco llegarían
                offline.set()
                return e
            except Exception as e:          # (kept: fetch decides)
                return e
        pool = ThreadPoolExecutor(min(PARALLEL, len(names)))
        try:
            pending = {pool.submit(one, name): name for name in names}
            while pending:
                #  (a short wait, so that a Stop is seen soon)
                done, _ = wait(pending, timeout=0.2,
                               return_when=FIRST_COMPLETED)
                if cancelled is not None and cancelled():
                    raise Cancelled()
                for future in done:
                    name = pending.pop(future)
                    found[name] = future.result()
                if progress is not None:
                    progress(len(found), len(names))
        finally:
            pool.shutdown(wait=False, cancel_futures=True)
        return found

    def fetch(self, words: list[Word], progress=None,
              cancelled=None) -> list[Word]:
        """The pages of the lemmas of WORDS (filled in, and returned); first,
        that of the word as written, if it is a headword of Lewis and
        Short's (arma, whose lemma here is armum; not dixi or est, which
        other dictionaries have only to refer to dico and sum).  If Logeion
        cannot be reached, a page says why, and the rest are not asked
        for.  The pages are asked for at once (see prefetch, and its
        PROGRESS and CANCELLED)."""
        found = self.prefetch(self.names(words), progress, cancelled)

        def page_of(name):
            #  la página ya pedida (o su error); si no se pidió, ahora
            got = found.get(name)
            if got is None:
                return self.client.page(name)
            if isinstance(got, Exception):
                raise got
            return got
        shown: set[str] = set()         # (dos lemas, una página: volo)
        for word in words:
            if word.word not in word.lemmas:
                try:
                    page = page_of(word.word)
                except api.NotFound:
                    page = None
                except api.NetworkError as e:
                    word.pages.append(unreachable(word.word, e))
                    return words
                if page is not None and \
                        page['word'] == api.normal_word(word.word) and \
                        LEWIS_SHORT in (s.code for s in
                                        page_entry(page).dictionaries):
                    self._add(word, word.word, page, shown)
            for name in word.lemmas:
                try:
                    page = page_of(name)
                except api.NotFound as e:
                    word.pages.append(Page(name, problem=not_found(e)))
                    continue
                except api.NetworkError as e:
                    word.pages.append(unreachable(name, e))
                    return words
                self._add(word, name, page, shown)
        self.follow(words, progress, cancelled)
        return words

    def follow(self, words: list[Word], progress=None, cancelled=None):
        """In place of a dictionary's section that only refers to other
        pages (see references), the sections of that dictionary there:
        indico's DMLBS, which is "See: indicare, See: indicere", becomes
        the entries of indicare and indicere.  A page that cannot be had
        leaves its reference as it was."""
        wanted: list[str] = []
        for word in words:
            for page in word.pages:
                for section in page.entry.dictionaries if page.entry else ():
                    for name in references(section.html):
                        if name not in wanted:
                            wanted.append(name)
        if not wanted:
            return
        found = self.prefetch(wanted, progress, cancelled)
        for word in words:
            for page in word.pages:
                if page.entry is None:
                    continue
                sections = []
                for section in page.entry.sections:
                    names = references(section.html) \
                        if section.kind == DICTIONARY else []
                    if not names:
                        sections.append(section)
                        continue
                    for name in names:
                        got = found.get(name)
                        there = [s for s in page_entry(got).dictionaries
                                 if s.code == section.code and
                                 not references(s.html)] \
                            if isinstance(got, dict) else []
                        #  (sin ella, queda la remisión)
                        sections.extend(there or [Section(
                            section.name, section.code, section.kind,
                            f'See: {name}', section.aliases)])
                page.entry.sections = sections

    @staticmethod
    def _add(word: Word, name: str, page: dict, shown: set[str]):
        """PAGE (of NAME) among those of WORD, unless it is shown already."""
        if page['word'] in shown:
            return
        shown.add(page['word'])
        #  (el análisis que Logeion hace del lema, como forma de sí mismo, no
        #  es lo que se buscó)
        page = {**page, 'parses': [], 'lemmas': []}
        word.pages.append(Page(name, page_entry(page)))

    def look_up(self, session, line: str) -> list[Word]:
        return self.fetch(queries(session, line))


def not_found(e: api.NotFound) -> str:
    if e.closest:
        return tr('Logeion has no entry for {word} (the nearest: '
                  '{closest}).', word=e.word, closest=e.closest)
    return tr('Logeion has no entry for {word}.', word=e.word)


def unreachable(name: str, e: BaseException) -> Page:
    return Page(name, problem=tr('Logeion could not be reached: {error}',
                                 error=reason(e)), blocked=blocked(e))


def blocked(e: BaseException) -> bool:
    """Whether the proxy of the network refused to connect to Logeion
    (a server that may reach only some sites, as PythonAnywhere's free
    accounts)."""
    #  http.client lo dice así: "Tunnel connection failed: 403 Forbidden"
    return 'Tunnel connection failed' in reason(e)


def reason(e: BaseException) -> str:
    """Why a request failed, briefly."""
    return str(getattr(e, 'reason', None) or e)


# Showing ------------------------------------------------------------------

#  Las clases de líneas de render(): la línea de una palabra buscada, las
#  de su análisis (como este programa muestra sus resultados) y, después,
#  las de las páginas (y de los problemas)
HEAD, ANALYSIS, PAGE = 'head', 'analysis', 'page'


def render(words: list[Word], style: Style, width: int,
           dictionary: str = ALL, wrap_analysis: bool = True,
           colour: bool = False) -> list[tuple[str, str]]:
    """The lines of WORDS, WIDTH wide, as (kind, line): for each word, a
    line with it and its lemmas (HEAD), its analysis (ANALYSIS: plain
    text, like this program's results; wrapped to WIDTH unless not
    WRAP_ANALYSIS, for the window, which styles them like those), then the
    pages (PAGE), with the ANSI codes and links of STYLE, which the
    terminal interface and the window turn into their own; with COLOUR,
    the analysis too, as colours.py colours this program's results.
    DICTIONARY: all of them, or the code of the only one shown."""
    lines: list[tuple[str, str]] = []
    for word in words:
        if lines:
            lines.append((PAGE, ''))
        head = style.headword(word.word)
        if word.lemmas != [word.word]:
            head += style.dim('  →  ' + ', '.join(word.lemmas))
        lines.append((HEAD, head))
        for line in word.analysis:
            pieces = wrapped(line, width, wrap_analysis)
            if colour:
                rest = colours.KINDS.get(kind_of(line), '')
                pieces = [colours.line(pieces[0])] + \
                    [colours.styled(p, rest) for p in pieces[1:]]
            lines += [(ANALYSIS, piece) for piece in pieces]
        for page in word.pages:
            lines.append((PAGE, ''))
            if page.entry is None:
                lines += [(PAGE, style.dim(line)) for line in
                          textwrap.wrap(page.problem, width)]
                continue
            missing = missing_from(page.entry, dictionary)
            rendered = render_entry(page.entry, dictionary, style, width,
                                    Options()).lines
            if missing:                 # (el título, y luego por qué)
                rendered[1:1] = [''] + [style.dim(line) for line in
                                        textwrap.wrap(missing, width)]
            lines += [(PAGE, line) for line in rendered]
    return lines


def wrapped(line: str, width: int, wrap: bool = True) -> list[str]:
    """LINE of the analysis in lines of WIDTH (if WRAP), the next ones
    indented two spaces more, as words_tui.py wraps the results."""
    if not wrap or len(line) <= width:
        return [line]
    indent = ' ' * (len(line) - len(line.lstrip()) + 2)
    return textwrap.wrap(line, width, subsequent_indent=indent) or [line]


def missing_from(entry: Entry, dictionary: str) -> str:
    """'' if ENTRY has an entry of DICTIONARY (or it is all); else, that it
    has none, and which dictionaries have one."""
    if dictionary == ALL or any(s.code == dictionary
                                for s in entry.dictionaries):
        return ''
    others = ', '.join(s.name for s in entry.sections
                       if s.kind == DICTIONARY)
    name = dictionary_name(dictionary)
    if not others:
        return tr('{dictionary} has no entry for {word}.',
                  dictionary=name, word=entry.word)
    return tr('{dictionary} has no entry for {word} (it is in: '
              '{dictionaries}).', dictionary=name, word=entry.word,
              dictionaries=others)


def text(words: list[Word], width: int = 78, styled: bool = False,
         dictionary: str = ALL) -> str:
    """WORDS as text (STYLED: with the colours and links of a terminal)."""
    return '\n'.join(line for _, line in
                     render(words, Style(styled), width, dictionary,
                            colour=styled))

