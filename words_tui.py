#!/usr/bin/env python3
"""El diccionario en la terminal, a pantalla completa: python3 words_tui.py

Se escribe una palabra o una línea en latín (o, tras F2, una palabra en el
idioma de los significados) y Enter.  Las teclas y la ayuda que muestran F1 y
--help están en USAGE, en inglés: se traducen (interface.tr) donde se
muestran, con el resto de la interfaz.

Los resultados son los de words.py (en colores, si la terminal los tiene y
$NO_COLOR no está definida) o, con F8, las entradas de Logeion para los lemas
de las palabras (necesita internet).  Los ajustes, el archivo de
configuración y el historial de búsquedas se comparten con words.py y con la
ventana.  En Windows, curses necesita el paquete windows-curses.
"""

from version import check_python
check_python()          # (antes de los módulos que lo necesitan)

import argparse
import curses
import os
import sys
import textwrap

import clipboard
import colours
import commands
import dictionaries
import guide
import interface
import logeion
from config import ConfigError
from helptext import HELP
from history import History
from interface import N_, tr
from layout import kind_of
from lexicon import DICTIONARY, Lexicon, default_datadir
from logeion_render import Style
from logeion_text import char_width, styled_segments
from choices import Choices
from session import Session
from settings import (COMMAND_LINE, DEPENDS, DEV_MODES, MODES, Settings,
                      ensure_config, first_sentence, label, section_of)
from tui import ENTER, Field, Screen, ctrl
from version import NAME, VERSION, about
from xmldata import DataError

KEYS = {
    'help': (curses.KEY_F1,), 'language': (curses.KEY_F2, ctrl('l')),
    'settings': (curses.KEY_F3, ctrl('o')), 'edit': (curses.KEY_F4,
                                                     ctrl('e')),
    'meanings': (curses.KEY_F5, ctrl('g')), 'interface': (curses.KEY_F6,),
    'clipboard': (curses.KEY_F7,), 'source': (curses.KEY_F8,),
    'clear': (curses.KEY_F9,), 'quit': (curses.KEY_F10, ctrl('q'),
                                        ctrl('c')),
}
BAR = N_('F1 help  F2 direction  F3 settings  F4 edit  F5 meanings  '
         'F6 interface  F7 copy  F8 source  F9 clear  F10 quit')
#  (con Logeion, F5 elige su diccionario)
BAR_LOGEION = N_('F1 help  F2 direction  F3 settings  F4 edit  '
                 'F5 dictionary  F6 interface  F7 copy  F8 source  '
                 'F9 clear  F10 quit')

#  Lo que muestra la pantalla hasta la primera búsqueda
WELCOME = N_('Type a Latin word or line and Enter.  F1: help and credits.')

#  La ayuda (F1, --help), en inglés como el resto de la interfaz: sus dos
#  primeros párrafos, sin la sangría, son las teclas (HELP_TEXT); el
#  tercero, la nota de --help (HELP_NOTE).  Los textos son las claves de
#  sus traducciones en data/interface/, así que un cambio aquí pide el
#  mismo cambio allí.
USAGE = """\
    Type a Latin word or line (or, after F2, a word in the language of
    the meanings) and Enter.

    Up / Down       earlier searches (also of earlier sessions)
    PgUp / PgDn     scroll the results (Ctrl-Up / Ctrl-Down: a line)
    F2 / Ctrl-L     Latin to English (or the language of the meanings),
                    or back
    F3 / Ctrl-O     settings: every parameter and developer mode
    F4 / Ctrl-E     edit the dictionary
    F5 / Ctrl-G     the language of the meanings, and the dictionary
                    whose entries are shown (with Logeion: its
                    dictionary, or all)
    F6              the language of the interface
    F7              copy all the results
    F8              search in this dictionary or in Logeion
    F9              clear the history of the searches
    F1              this help
    F10 / Ctrl-Q    quit
    ~E ~L ~G ~D    as in interactive mode: the direction, the source,
    ~M ~V           Logeion's dictionary, the dictionary whose entries
                    are shown, the vocabulary of a text

The results are those of words.py (in colour, if the terminal has
colours and $NO_COLOR is not set), or with F8 the entries of Logeion
for the lemmas of the words (it needs the internet); the settings, the
configuration file and the history of the searches are shared with it
and the window.  (On
Windows, curses needs the windows-curses package.)
"""

HELP_TEXT = textwrap.dedent('\n\n'.join(USAGE.split('\n\n')[:2]))
HELP_NOTE = USAGE.split('\n\n')[2]

#  Ctrl-Up y Ctrl-Down, que no tienen nombre en curses
CTRL_UP = ('kUP5', 'kUP')
CTRL_DOWN = ('kDN5', 'kDN')

#  Los atributos de curses de los códigos ANSI de los resultados
#  (colours.py) y de las entradas de Logeion; los colores los añade
#  use_colours()
ATTRIBUTES = {1: curses.A_BOLD, 2: curses.A_DIM, 4: curses.A_UNDERLINE,
              3: getattr(curses, 'A_ITALIC', 0), 36: curses.A_BOLD}
#  The ANSI colours used, and those of curses
ANSI_COLOURS = {31: 'COLOR_RED', 32: 'COLOR_GREEN', 34: 'COLOR_BLUE',
                36: 'COLOR_CYAN'}


def use_colours() -> bool:
    """Gives the ANSI colours their curses attributes (on the terminal's
    own background), if it has colours and they are wanted; returns
    whether it does."""
    if not colours.enabled() or not curses.has_colors():
        return False
    try:
        for n, (code, name) in enumerate(ANSI_COLOURS.items(), 1):
            curses.init_pair(n, getattr(curses, name), -1)
            ATTRIBUTES[code] = curses.color_pair(n) | \
                (curses.A_BOLD if code == 36 else 0)
    except curses.error:
        return False
    return True


def key_bar(width: int, bar: str = BAR) -> str:
    """The keys of the last line, in WIDTH: when they do not fit, those
    before the last are left out, from the end, but the help (F1, which
    lists them all) and quitting stay."""
    keys = tr(bar).split('  ')
    while len('  '.join(keys)) > width and len(keys) > 2:
        del keys[-2]
    return '  '.join(keys)[:width]


class DictionaryTUI(Screen):
    def __init__(self, screen, datadir):
        super().__init__(screen)
        self.datadir = datadir
        settings = Settings()
        settings.load(datadir)
        #  los ajustes tal como se guardaron (se conservan para la línea de
        #  comandos), y los que se usan aquí, sin pausa: los resultados se
        #  desplazan
        self.saved = settings.copy()
        settings.pause_in_screen_output = False
        self.message = tr('Loading the dictionary…')
        self.draw()
        self.session = Session(Lexicon.load(datadir), settings)
        self.history = History()
        self.back = 0                   # how far back in the history
        self.query = Field('query', '', '')
        self.welcome = True             # (until the first search)
        self.lines: list[str] = [tr(WELCOME)]
        self.top = 0                    # primera línea de resultados mostrada
        self.message = self.session.notice
        #  dónde y cómo se buscan las palabras, según la última elección (que
        #  se guarda con cada cambio)
        self.choices = Choices.saved()
        self.session.reverse = self.choices.to_latin
        self.session.meanings_from = self.choices.meanings_from
        self.logeion = logeion.Logeion()    # (sus páginas, guardadas)
        self.words = None               # (the results of Logeion shown)
        self.colour = False             # (run() dice si hay colores)
        self.wrapped: tuple[int, list[str]] = (0, [])

    # El dibujo ------------------------------------------------------------

    def draw(self):
        scr = self.scr
        scr.erase()
        h, w = scr.getmaxyx()
        session = getattr(self, 'session', None)
        name = tr(session.language.name if session else 'English')
        language = tr('{language} → Latin', language=name) \
            if session and session.reverse else \
            tr('Latin → {language}', language=name)
        choices = getattr(self, 'choices', None)
        if choices is not None and choices.logeion:
            language = tr('Latin → Logeion') \
                if choices.dictionary == logeion.ALL else \
                tr('Latin → {dictionary}',
                   dictionary=logeion.dictionary_name(choices.dictionary))
        title = ' ' + tr('{name} {version}: A Latin Dictionary', name=NAME,
                         version=VERSION)
        #  a la derecha, el código del idioma de la interfaz (EN, ES, LA),
        #  como en la ventana y en la página web; F6 lo cambia
        code = ' ' + interface.code().upper() + ' '
        self.put(0, 0, (title + language.rjust(w - len(title) - 1 - len(code))
                        + ' ')[:w].ljust(w), curses.A_REVERSE)
        if w > len(title) + len(language) + len(code) + 2:
            self.put(0, w - len(code), code, curses.A_BOLD)
        if hasattr(self, 'query'):
            self.put(1, 0, '=> ' + self.query.value[self.offset(w - 4):])
            for i, line in enumerate(self.shown(w)[self.top:
                                                   self.top + self.rows()]):
                self.put_styled(2 + i, line)
            more = len(self.shown(w)) - self.top - self.rows()
            if more > 0:
                self.put(h - 3, w - 18,
                         (' ' + tr('{n} more', n=more) + ' ↓ ').rjust(16),
                         curses.A_DIM)
        self.put(h - 2, 0, self.message[:w - 1])
        bar = BAR_LOGEION if getattr(self, 'source', None) == \
            logeion.LOGEION else BAR
        self.put(h - 1, 0, key_bar(w - 1, bar).ljust(w - 1),
                 curses.A_REVERSE)
        if hasattr(self, 'query'):
            scr.move(1, min(3 + self.query.cursor - self.offset(w - 4),
                            w - 1))
            curses.curs_set(1)
        scr.refresh()

    def rows(self) -> int:
        return max(1, self.scr.getmaxyx()[0] - 4)

    def offset(self, width: int) -> int:
        """Where the visible part of the search line starts."""
        return max(0, self.query.cursor - width + 1)

    def put_styled(self, y: int, line: str):
        """A LINE of the results or of the entries of Logeion, in the
        attributes of its ANSI codes."""
        x = 0
        for piece, codes, _ in styled_segments(line):
            attr = 0
            for code in codes:
                attr |= ATTRIBUTES.get(code, 0)
            self.put(y, x, piece, attr)
            x += sum(char_width(c) for c in piece)

    def shown(self, width: int) -> list[str]:
        """The results, long lines wrapped to WIDTH."""
        if self.words is not None:      # (ajustado como los de Logeion)
            if self.wrapped[0] != width:
                self.wrapped = (width, [line for _, line in logeion.render(
                    self.words, Style(True), width - 1,
                    self.choices.dictionary,
                    colour=self.colour)])
            return self.wrapped[1]
        colour = self.colour and not self.welcome and \
            not self.session.settings.pearse_codes
        out = []
        for line in self.lines:
            if len(line) < width:
                out.append(colours.line(line) if colour else line)
                continue
            indent = ' ' * (len(line) - len(line.lstrip()) + 2)
            pieces = textwrap.wrap(line, width - 1,
                                   subsequent_indent=indent) or ['']
            if colour:                  # (the rest in the colour of the
                rest = colours.KINDS.get(kind_of(line), '')     # line)
                pieces = [colours.line(pieces[0])] + \
                    [colours.styled(p, rest) for p in pieces[1:]]
            out += pieces
        return out

    def scroll(self, step: int):
        w = self.scr.getmaxyx()[1]
        last = max(0, len(self.shown(w)) - self.rows())
        self.top = max(0, min(last, self.top + step))

    # Actions --------------------------------------------------------------

    def lookup(self):
        line = self.query.value.strip()
        if not line:
            return
        command = commands.parse(line)
        if command is not None and command.letter != commands.VOCABULARY:
            #  (una orden ~, como en el modo interactivo: no es una búsqueda)
            self.query = Field('query', '', '')
            self.tilde(command)
            return
        self.history.add(line)
        self.back = 0
        before = self.words
        self.words = None
        #  (~V TEXT is this dictionary's, also with Logeion chosen)
        if self.choices.logeion and command is None:
            self.message = tr('Asking Logeion…') + '  ' + tr('Esc: stop')
            self.draw()
            try:
                self.words = self.logeion.fetch(
                    logeion.queries(self.session, line),
                    self.logeion_progress, self.escape_pressed)
                self.wrapped = (0, [])
            except logeion.Cancelled:
                #  (los resultados de antes se quedan)
                self.words = before
                self.message = tr('Stopped.')
                return
            except Exception as e:      # show it, keep going
                self.lines = [tr('(error: {error})', error=e)]
            self.welcome = False
            self.top = 0
            self.message = ''
            self.query = Field('query', '', '')
            return
        try:
            text = self.session.lookup(line)
        except Exception as e:          # show it, keep going
            text = tr('(error: {error})', error=e)
        self.welcome = False
        self.lines = (text.rstrip('\n') or tr('(no results)')).split('\n')
        self.top = 0
        self.message = ''
        self.query = Field('query', '', '')

    def logeion_progress(self, done: int, total: int):
        """How many of Logeion's pages came, in the message line."""
        self.message = tr('Asking Logeion… {done} of {total}', done=done,
                          total=total) + '  ' + tr('Esc: stop')
        self.draw()

    def escape_pressed(self) -> bool:
        """Whether Esc was pressed (other keys are kept for later)."""
        self.scr.nodelay(True)
        try:
            ch = self.scr.getch()
        finally:
            self.scr.nodelay(False)
        if ch == 27:
            return True
        if ch != -1:
            curses.ungetch(ch)
        return False

    def tilde(self, command: commands.Command):
        """A ~ command typed in the search line: the same as its key
        (~E and ~L, F2; ~G, F8; ~D, F5 with Logeion; ~M, F5; ~H and ~A,
        F1)."""
        c = commands
        if command.letter in (c.TO_LATIN, c.FROM_LATIN):
            if self.session.reverse != (command.letter == c.TO_LATIN):
                self.language()
            else:
                #  (ya es esa: solo se dice cuál es)
                self.message = self.session.set_language(command.letter)
        elif command.letter == c.SOURCE:
            self.choose_source()
        elif command.letter == c.DICTIONARY:
            code = logeion.dictionary_code(command.argument) \
                if command.argument else None
            if command.argument and code is None:
                self.message = tr('There is no dictionary {name} in Logeion '
                                  '(~D lists them).', name=command.argument)
                return
            #  ~D busca en Logeion, como en el modo interactivo
            if not self.choices.logeion:
                self.choose_source()
            if code is None:
                self.choose_dictionary()
                return
            self.message = self.choices.set_dictionary(code) or \
                tr('Searching in Logeion: {dictionary}.',
                   dictionary=logeion.dictionary_name(code))
            self.wrapped = (0, [])
        elif command.letter == c.MEANINGS:
            code = dictionaries.code_of(command.argument) \
                if command.argument else None
            if command.argument and code is None:
                self.message = tr('There is no dictionary {name} in py-words '
                                  '(~M lists them).', name=command.argument)
            elif code is None:
                self.choose_language()
            elif code not in dictionaries.available(
                    self.session.language.code):
                self.message = dictionaries.not_in_language(
                    code, self.session.language.name)
            else:
                self.set_meanings_from(code)
        elif command.letter in (c.HELP, c.ABOUT):
            self.help()
        else:
            self.message = self.session.set_language(command.typed)

    def recall(self, step: int):
        """An earlier (STEP 1) or later (-1) search into the search line."""
        items = self.history.items
        back = max(0, min(len(items), self.back + step))
        if back == self.back:
            return
        if self.back == 0:
            self.draft = self.query.value       # (lo que se escribía)
        self.back = back
        value = items[-back] if back else getattr(self, 'draft', '')
        self.query = Field('query', '', value)

    def choose_source(self):
        """F8: this dictionary, or Logeion (kept for next time)."""
        problem = self.choices.toggle_source()
        self.session.reverse = self.choices.to_latin
        self.message = problem or (
            tr('Searching in Logeion: the entries of its dictionaries for '
               'the lemmas of the words (it needs the internet).')
            if self.choices.logeion else
            tr('Searching in this dictionary.'))

    def language(self):
        if self.choices.logeion:
            self.message = tr('Logeion is searched in Latin only (F8: '
                              'this dictionary).')
            return
        problem = self.choices.set_to_latin(not self.session.reverse)
        self.session.reverse = self.choices.to_latin
        name = tr(self.session.language.name)
        self.message = problem or (
            tr('{language} to Latin: type a word in {language}.',
               language=name) if self.session.reverse else
            tr('Latin to {language}.', language=name))

    def choose_meanings(self):
        """F5: the language of the meanings, or with Logeion its
        dictionary."""
        if self.choices.logeion:
            self.choose_dictionary()
        else:
            self.choose_language()

    def choose_dictionary(self):
        """A list of the dictionaries of Logeion; Enter chooses one (kept
        for next time), and the results are shown again with it."""
        codes = list(logeion.DICTIONARIES)
        lines = [f"{'*' if code == self.choices.dictionary else ' '} "
                 f"{logeion.dictionary_name(code)}" for code in codes]
        pos = self.popup(tr('Dictionary (Enter chooses)'), lines,
                         choose=True,
                         start=codes.index(self.choices.dictionary))
        if pos is None or codes[pos] == self.choices.dictionary:
            return
        problem = self.choices.set_dictionary(codes[pos])
        self.wrapped = (0, [])
        self.top = 0
        self.message = problem or \
            tr('Logeion: {dictionary}.',
               dictionary=logeion.dictionary_name(self.choices.dictionary))

    def choose_language(self):
        """A list of the languages of the meanings and, under them, of the
        dictionaries whose meanings can go first; Enter chooses one."""
        languages = self.session.lexicon.language_names()
        codes = list(languages)
        current = self.session.language.code
        lines = [f"{'*' if code == current else ' '} {tr(name)}  ({code})"
                 for code, name in languages.items()]
        # debajo, separados por una línea, los diccionarios
        # (solo los de ese idioma; uno de otro: todos, mientras tanto)
        chosen = dictionaries.effective(self.session.meanings_from, current)
        sources = dictionaries.available(current)
        lines += ['─' * 12] + [
            f"{'*' if code == chosen else ' '} " +
            tr('Dictionary: {dictionary}',
               dictionary=dictionaries.name(code))
            for code in sources]
        start = codes.index(current) if current in codes else 0
        pos = self.popup(tr('Meanings (Enter chooses)'), lines,
                         choose=True, start=start)
        if pos is None or pos == len(codes):
            return
        if pos > len(codes):
            self.set_meanings_from(sources[pos - len(codes) - 1])
            return
        if codes[pos] == current:
            return
        self.change('language', codes[pos])
        self.message = self.session.notice or \
            tr('The meanings are in {language}.',
               language=tr(self.session.language.name))

    def set_meanings_from(self, code: str):
        """The meanings of the dictionary CODE first (kept), from the next
        search on."""
        problem = self.choices.set_meanings_from(code)
        self.session.meanings_from = code
        self.message = problem or tr('Dictionary: {dictionary}.',
                                     dictionary=dictionaries.name(code))

    def choose_interface(self):
        """A list of the languages of the interface; Enter chooses one."""
        names = interface.names()
        codes = list(names)
        current = interface.code()
        lines = [f"{'*' if code == current else ' '} {name}  ({code})"
                 for code, name in names.items()]
        pos = self.popup(tr('Interface in (Enter chooses)'), lines,
                         choose=True, start=codes.index(current)
                         if current in codes else 0)
        if pos is None or codes[pos] == current:
            return
        interface.use(codes[pos])
        self.change('interface', codes[pos])
        if codes[pos] in self.session.lexicon.language_names():
            self.change('language', codes[pos])     # (the meanings too)
        if self.welcome:                # (en el idioma elegido)
            self.lines = [tr(WELCOME)]
        self.message = tr('The interface is in {language}.',
                          language=names[codes[pos]])

    def copy_results(self):
        """All the results, as they are (not wrapped), into the
        clipboard."""
        if self.welcome:
            self.message = tr('There are no results yet.')
            return
        lines = self.lines if self.words is None else \
            logeion.text(self.words,
                         dictionary=self.choices.dictionary).split('\n')
        self.message = tr('The results were copied.') \
            if clipboard.copy('\n'.join(lines) + '\n') else \
            tr('The results were copied, if the terminal lets programs '
               'use the clipboard.')

    def clear_history(self):
        if self.confirm(tr('Forget the earlier searches (also those of the '
                           'window and the command line)?')):
            self.history.clear()
            self.back = 0
            self.message = tr('The history of the searches is cleared.')

    def help(self):
        """The keys, then the help (see guide.py) and the credits."""
        _, w = self.scr.getmaxyx()
        blocks = guide.blocks(self.session, [('pre', tr(HELP_TEXT)),
                                             guide.configuration()])
        text = guide.text(blocks, max(30, min(76, w - 8)))
        self.popup(tr('Help'), text.split('\n') + [''] +
                   about().split('\n'))

    def edit_dictionary(self):
        """The dictionary editor, in this terminal; the dictionary is
        read again after it."""
        import words_edit
        from editor import read_only, read_only_message
        if self.choices.logeion:
            self.message = tr('The dictionary editor edits this dictionary, '
                              'not Logeion: F8 goes back to it.')
            return
        if read_only(self.datadir):
            h, w = self.scr.getmaxyx()
            self.popup(tr('Edit dictionary…').rstrip('…'), textwrap.wrap(
                read_only_message(self.datadir), max(30, min(70, w - 8))))
            return
        path = os.path.join(self.datadir, DICTIONARY)
        before = os.path.getmtime(path)
        curses.curs_set(1)
        words_edit.run(self.scr, self.datadir, self.session.language.code)
        if os.path.getmtime(path) != before:
            self.message = tr('Loading the dictionary again…')
            self.draw()
            old = self.session
            self.session = Session(Lexicon.load(self.datadir), old.settings)
            self.session.reverse = old.reverse
            self.message = tr('The dictionary was saved and read again.')

    # Los ajustes ----------------------------------------------------------

    def change(self, name: str, value):
        """Changes a setting, applies it, and keeps it in the
        configuration file (as the window does)."""
        setattr(self.saved, name, value)
        if name not in COMMAND_LINE:
            setattr(self.session.settings, name, value)
        self.session.settings_changed()
        try:
            self.saved.save(section_of(name), only=[name])
        except (OSError, ConfigError) as e:
            self.message = tr('The settings were not saved: {error}',
                              error=e)

    def settings(self):
        """A list of the settings: Space or Enter switches one."""
        names = [n for n in MODES + DEV_MODES if n not in COMMAND_LINE]
        h, w = self.scr.getmaxyx()
        bw, bh = min(w - 2, 100), h - 2
        win = curses.newwin(bh, bw, 1, (w - bw) // 2)
        win.keypad(True)
        pos = top = 0
        while True:
            rows = bh - 5
            top = min(max(top, pos - rows + 1), pos)
            win.erase()
            win.box()
            win.addnstr(0, 2, ' ' + tr('Settings (Space switches, Esc '
                                       'closes)') + ' ', bw - 4)
            for i, name in enumerate(names[top:top + rows]):
                k = top + i
                parent = DEPENDS.get(name)
                off = parent is not None and not getattr(self.saved,
                                                         parent)
                mark = '[x]' if getattr(self.saved, name) else '[ ]'
                kind = '' if name in MODES else '  ' + tr('(developer)')
                attr = curses.A_REVERSE if k == pos else \
                    (curses.A_DIM if off else 0)
                try:
                    win.addnstr(1 + i, 2, f'{mark} {label(name)}{kind}'
                                .ljust(bw - 4), bw - 4, attr)
                except curses.error:
                    pass
            name = names[pos]
            text = textwrap.wrap(first_sentence(tr(HELP.get(name, ''))),
                                 bw - 4)[:3]
            for i, line in enumerate(text):
                try:
                    win.addnstr(bh - 4 + i, 2, line, bw - 4, curses.A_DIM)
                except curses.error:
                    pass
            win.refresh()
            ch = win.get_wch()
            code = ord(ch) if isinstance(ch, str) and len(ch) == 1 else ch
            if ch in ('\x1b', 27) or code in KEYS['settings'] + \
                    KEYS['quit']:
                return
            if code == curses.KEY_UP:
                pos = max(0, pos - 1)
            elif code == curses.KEY_DOWN:
                pos = min(len(names) - 1, pos + 1)
            elif code == curses.KEY_PPAGE:
                pos = max(0, pos - rows)
            elif code == curses.KEY_NPAGE:
                pos = min(len(names) - 1, pos + rows)
            elif ch == ' ' or code in ENTER:
                parent = DEPENDS.get(name)
                if parent is not None and not getattr(self.saved, parent):
                    continue                    # (en gris)
                value = not getattr(self.saved, name)
                self.change(name, value)
                for child, of in DEPENDS.items():
                    if of == name and not value and \
                            getattr(self.saved, child):
                        self.change(child, False)

    # Keys -----------------------------------------------------------------

    def handle(self, ch) -> bool:
        """Acts on a key; returns False to quit."""
        code = ord(ch) if isinstance(ch, str) and len(ch) == 1 else ch
        if code in KEYS['quit']:
            return False
        actions = {'help': self.help, 'language': self.language,
                   'settings': self.settings, 'edit': self.edit_dictionary,
                   'meanings': self.choose_meanings,
                   'interface': self.choose_interface,
                   'clipboard': self.copy_results,
                   'source': self.choose_source,
                   'clear': self.clear_history}
        for name, action in actions.items():
            if code in KEYS[name]:
                action()
                return True
        if code in ENTER:
            self.lookup()
        elif code == curses.KEY_UP:
            self.recall(1)
        elif code == curses.KEY_DOWN:
            self.recall(-1)
        elif code == curses.KEY_PPAGE:
            self.scroll(-(self.rows() - 1))
        elif code == curses.KEY_NPAGE:
            self.scroll(self.rows() - 1)
        elif isinstance(code, int) and code > 255 and \
                curses.keyname(code).decode() in CTRL_UP:
            self.scroll(-1)
        elif isinstance(code, int) and code > 255 and \
                curses.keyname(code).decode() in CTRL_DOWN:
            self.scroll(1)
        else:
            self.query.key_press(ch)
        return True


def run(screen, datadir, query='', to_latin=None, source=None):
    """The program on SCREEN; QUERY looked up at the start, TO_LATIN and
    SOURCE (if given) for this run only, not kept."""
    curses.raw()
    curses.use_default_colors()
    screen.keypad(True)
    tui = DictionaryTUI(screen, datadir)
    tui.colour = use_colours()
    if source is not None:
        tui.choices.source = source
        if tui.choices.logeion:
            tui.choices.to_latin = False
    if to_latin is not None:
        tui.choices.to_latin = to_latin
    tui.session.reverse = tui.choices.to_latin
    if query.strip():
        tui.query = Field('query', '', query)
        tui.query.cursor = len(query)
        tui.lookup()
    while True:
        tui.draw()
        try:
            ch = screen.get_wch()
        except KeyboardInterrupt:
            ch = ctrl('c')
        if ch == curses.KEY_RESIZE:
            continue
        if not tui.handle(ch):
            return


def main(argv=None):
    ensure_config()                 # (se crea en el primer inicio)
    interface.use_configured()
    interface.translate_argparse()
    parser = argparse.ArgumentParser(
        prog='words_tui.py', description=tr('The WORDS dictionary in the '
                                            'terminal, full screen.'),
        epilog=tr(HELP_TEXT) + '\n\n' + tr(HELP_NOTE),
        formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--datadir', metavar=tr('DATADIR'),
                        help=tr('the folder with the data files (default: '
                                'as for words.py)'))
    #  como en words.py: para esta vez, sin guardarlas
    parser.add_argument('words', nargs='*', metavar=tr('WORD'),
                        help=tr('the words to look up at the start'))
    parser.add_argument('-e', '--english', action='store_true',
                        help=tr('look them up from the language of the '
                                'meanings to Latin'))
    where = parser.add_mutually_exclusive_group()
    where.add_argument('--logeion', action='store_true',
                       help=tr('Logeion (logeion.uchicago.edu), also if '
                               'this dictionary was the source last '
                               'chosen; this time only'))
    where.add_argument('--local', action='store_true',
                       help=tr('this dictionary, also if Logeion was the '
                               'source last chosen; this time only'))
    args = parser.parse_args(argv)
    if args.english and args.logeion:
        parser.error(tr('Logeion is searched in Latin only.'))
    source = logeion.LOGEION if args.logeion else \
        logeion.LOCAL if args.local else None
    datadir = args.datadir or default_datadir()
    if not os.path.isfile(os.path.join(datadir, DICTIONARY)):
        sys.exit('words_tui.py: ' + tr('there is no {file} in {folder}',
                                       file=DICTIONARY, folder=datadir))
    if not sys.stdin.isatty() or not sys.stdout.isatty():
        sys.exit('words_tui.py: ' + tr('this is a full-screen program; run '
                                       'it in a terminal (or use '
                                       'words.py)'))
    os.environ.setdefault('ESCDELAY', '25')
    try:
        curses.wrapper(run, datadir, ' '.join(args.words),
                       True if args.english else None, source)
    except DataError as e:
        sys.exit(f'words_tui.py: {e}')


if __name__ == '__main__':
    main()
