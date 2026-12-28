#!/usr/bin/env python3
"""py-words, un diccionario de latín: python3 words.py

    words                          interactivo
    words amicus est               busca palabras (una línea de latín)
    words -f in.txt [-o out.txt]   un archivo de líneas ('-': la entrada
                                   estándar); una línea ~E o ~L cambia el
                                   idioma
    words -e friend [--pos N]      del inglés al latín
    words -m ...                   solo formas de diccionario y
                                   significados
    words --language es ...        los significados en otro idioma
                                   (--languages las enumera)
    words --logeion arma           las entradas de Logeion para los lemas
                                   de las palabras (armum, armo), desde
                                   internet
    words --dictionary ls arma     lo mismo, en uno de sus diccionarios
                                   (--dictionaries los enumera)
    words --meanings-from ls amicus
                                   solo las entradas de uno de los
                                   diccionarios de py-words, en su idioma
                                   (ls, miguel, wiktionary ... o all)
    words --guide                  la ayuda: cómo buscar y leer los
                                   resultados

En el modo interactivo se busca cada línea, salvo que empiece por una de
estas:

    ~E / ~L     del inglés (el idioma de los significados) al latín / del
                latín al inglés
    ~G          Logeion o este diccionario (como --logeion)
    ~D [DICT]   el diccionario de Logeion (como --dictionary; solo, una
                lista)
    ~M [DICT]   solo las entradas de un diccionario de py-words (como
                --meanings-from; solo, una lista)
    ~V TEXTO    el vocabulario de TEXTO (como --vocabulary): sus lemas, los
                más frecuentes primero
    ~H          la ayuda: cómo buscar y leer los resultados
    ~A          acerca de: la versión y los créditos
    @FILE       busca las líneas de FILE
    #           cambia los parámetros
    !           cambia los modos de desarrollador
    ?           esta ayuda

La dirección (~E, ~L), la fuente (~G) y los diccionarios (~D, ~M)
elegidos por última vez se guardan para el próximo inicio, también el de
los otros programas; las palabras buscadas desde la línea de comandos usan
la fuente y los diccionarios guardados (--local, --logeion, --dictionary y
--meanings-from los cambian para una sola ejecución).

Dos líneas vacías seguidas, o el fin de la entrada, cierran el programa.
Ctrl-C detiene lo que se está haciendo (una lista larga de resultados, un
archivo, un diálogo), pero no lo cierra.

En una terminal, los resultados más largos que la pantalla se abren en el
paginador del sistema (less, o $PAGER): PgUp, PgDn y las flechas los
desplazan, / busca un texto y q vuelve.  El ajuste pause_in_screen_output
lo desactiva.  En una terminal los resultados salen también en color
(colours.py), salvo que $NO_COLOR esté definida.
"""

from __future__ import annotations

from version import check_python
check_python()          # (antes de los módulos que lo necesitan)

import argparse
import contextlib
import math
import os
import re
import shlex
import shutil
import signal
import subprocess
import sys
from collections.abc import Callable

from version import NAME, VERSION, about
import colours
import commands
import config
import dictionaries
import guide
import interface
import languages
from config import ConfigError
from helptext import HELP
from history import History
from interface import tr
from lexicon import Lexicon, default_datadir
from settings import (Settings, DEPENDS, DEV_MODES, GROUPS,
                      is_command_character)
from choices import Choices, config_store
from session import Session
from xmldata import DataError

SCREEN_LINES = 20

Ask = Callable[[str], str]


def load(datadir: str) -> Lexicon:
    try:
        return Lexicon.load(datadir)
    except (DataError, FileNotFoundError) as e:
        sys.exit(f'words: {e}')


# ---------------------------------------------------------------------------
#  Los diálogos de los parámetros

class _Skip(Exception):
    """A reply of spaces skips the rest of a dialogue."""


def _yes_no(settings: Settings, name: str, ask: Ask, say) -> None:
    current = getattr(settings, name)
    while True:
        reply = ask(f"{name.upper():<34} {'Y' if current else 'N'} => ")
        if reply == '':
            return
        if not reply.strip():
            raise _Skip()
        c = reply.strip()[0].upper()
        if c == '?':
            say(tr(HELP[name]) if name in HELP else tr('(no help)'))
        elif c in 'YNS':
            setattr(settings, name, c != 'N')
            return
        else:
            say(tr('Answer Y or N, ? for help, Enter to keep, a space to '
                   'stop.'))


def _character(settings: Settings, name: str, ask: Ask, say) -> None:
    others = {getattr(settings, n) for n in (
        'start_file_character', 'change_parameters_character',
        'change_developer_modes_character') if n != name} | {'~'}
    while True:
        reply = ask(f"{name.upper():<34} '{getattr(settings, name)}' => ")
        if reply == '':
            return
        if not reply.strip():
            raise _Skip()
        c = reply.strip()[0]
        if c == '?':
            say(tr(HELP['characters']))
        elif is_command_character(c) and c not in others:
            setattr(settings, name, c)
            return
        else:
            say(tr('Not an acceptable character: it may conflict with '
                   'another.'))


def _interface(settings: Settings, ask: Ask, say,
               languages=()) -> None:
    """The language of the interface: a code (en, es), used at once; the
    meanings follow it, if it is one of LANGUAGES (of the meanings)."""
    names = interface.names()
    while True:
        reply = ask(f"{'INTERFACE':<34} '{settings.interface}' (" +
                    ', '.join(names) + ') => ').strip()
        if reply == '':
            return
        if reply == '?':
            say(tr(HELP['interface']))
        elif reply.lower() in names:
            settings.interface = reply.lower()
            interface.use(settings.interface)
            if settings.interface in languages:
                settings.language = settings.interface
            return
        else:
            say(tr('Answer one of: {codes}; Enter keeps the current one.',
                   codes=', '.join(names)))


def _save(ask: Ask, say, settings: Settings, section: str) -> None:
    """Offers to save the parameters or developer modes (SECTION) in the
    configuration file."""
    while True:
        reply = ask(tr('Save these settings? (N)') + ' => ').strip()
        if reply[:1] == '?':
            say(tr(HELP['save']))
            continue
        if reply[:1].upper() in ('Y', 'S'):
            try:
                say(tr('Saved in {path}', path=settings.save(section)))
            except (OSError, ConfigError) as e:
                say(tr('Not saved: {error}', error=e))
        return


def _yes_nos(settings: Settings, names, ask: Ask, say) -> None:
    """Asks about the settings NAMES in turn, but for one that only makes
    sense with another that is off (see settings.DEPENDS)."""
    for name in names:
        parent = DEPENDS.get(name)
        if parent is None or getattr(settings, parent):
            _yes_no(settings, name, ask, say)


def change_parameters(session: Session, ask: Ask, say) -> None:
    """The # dialogue."""
    s = session.settings
    say(tr('Answer Y or N; Enter keeps the current value, ? gives help, '
           'a space skips the rest.'))
    try:
        for heading, names in GROUPS[:2]:
            say(tr(heading) + ':')
            _yes_nos(s, names, ask, say)
        _interface(s, ask, say, session.lexicon.language_names())
        _save(ask, say, s, 'parameters')
    except _Skip:
        pass
    session.settings_changed()


def change_developer_modes(session: Session, ask: Ask, say) -> None:
    """The ! dialogue."""
    s = session.settings
    say(tr('Answer Y or N; Enter keeps the current value, ? gives help, '
           'a space skips the rest.  Developer modes are for special '
           'purposes.'))
    try:
        _yes_nos(s, DEV_MODES, ask, say)
        for name in ('start_file_character', 'change_parameters_character',
                     'change_developer_modes_character'):
            _character(s, name, ask, say)
        _save(ask, say, s, 'developer')
    except _Skip:
        pass
    session.settings_changed()


# ---------------------------------------------------------------------------
#  El modo interactivo

def banner(session: Session) -> str:
    s = session.settings
    return '\n'.join([
        tr('{name} {version}: A Latin Dictionary', name=NAME,
           version=VERSION),
        tr('Type a Latin word or line and Enter.  ~E: {language} to Latin, '
           '~L: back to Latin.', language=tr(session.language.name)),
        tr('{file}FILE: look up a file   {parameters}: parameters   '
           '{developer}: developer modes   ?: commands   ~H: help   '
           '~A: about',
           file=s.start_file_character,
           parameters=s.change_parameters_character,
           developer=s.change_developer_modes_character),
        logeion_state(session),
        tr('An empty line twice quits.')])


#  less como lo usa git, salvo que $LESS diga otra cosa: sale enseguida
#  si el texto cabe en la pantalla (F), conserva los colores y los enlaces
#  (R) y deja en la pantalla lo que se mostró (X)
LESS = 'FRX'
#  Los códigos ANSI del texto con estilo (el de Logeion), que no ocupan
#  espacio
ANSI = re.compile(r'\033\[[0-9;]*m|\033\]8;[^\033\a]*(?:\033\\|\a)')


def system_pager() -> list[str] | None:
    """The command of the pager for long results: $PAGER, or else less;
    None if there is none (as usual on Windows), or if $PAGER is empty
    or cat."""
    wanted = os.environ.get('PAGER')
    if wanted is None:
        less = shutil.which('less')
        return [less] if less else None
    try:
        command = shlex.split(wanted)
    except ValueError:
        return None
    if not command or os.path.basename(command[0]) == 'cat' or \
            shutil.which(command[0]) is None:
        return None
    return command


def screen_lines(text: str, columns: int) -> int:
    """How many lines of the screen TEXT takes, COLUMNS wide."""
    return sum(max(1, math.ceil(len(ANSI.sub('', line)) / columns))
               for line in text.split('\n'))


class Pager:
    """Writes the results.  In a terminal (TERMINAL), a result longer than
    the screen goes to the system's pager (system_pager), where PgUp, PgDn
    and the arrows scroll it, / finds a text and q goes back; where there
    is none, in interactive mode (ASK given), the pause "-- more (Enter)
    --" after each screenful.  All this only while the setting
    pause_in_screen_output is on.  Within hold() (a file), the results
    are kept and paged together at its end."""

    def __init__(self, session: Session, ask: Ask | None, write,
                 terminal: bool = False):
        self.session = session
        self.ask = ask
        self._write = write
        self.pager = system_pager() if terminal else None
        self.count = 0
        self.held: list[str] | None = None

    def reset(self):
        self.count = 0

    @contextlib.contextmanager
    def hold(self):
        """Keeps what is written until the end, and then pages it."""
        self.held = []
        try:
            yield
        finally:
            text, self.held = ''.join(self.held), None
            if text:
                self.write(text)

    def write(self, text: str):
        if self.held is not None:
            self.held.append(text)
            return
        if not self.session.settings.pause_in_screen_output:
            self._write(text)
            return
        if self.pager is not None:
            size = shutil.get_terminal_size()
            if screen_lines(text.rstrip('\n'), size.columns) < \
                    size.lines - 1 or not self.page(text):
                self._write(text)
            return
        if self.ask is None:
            self._write(text)
            return
        for line in text.splitlines(keepends=True):
            if self.count >= SCREEN_LINES:
                try:
                    self.ask(tr('-- more (Enter) --'))
                except EOFError:
                    pass
                self.count = 0
            self._write(line)
            self.count += 1


    def page(self, text: str) -> bool:
        """Shows TEXT in the pager; False if it could not be started.
        (Ctrl-C is the pager's while it runs.)"""
        sys.stdout.flush()
        env = dict(os.environ)
        env.setdefault('LESS', LESS)
        env.setdefault('LESSCHARSET', 'utf-8')
        try:
            interrupt = signal.signal(signal.SIGINT, signal.SIG_IGN)
        except ValueError:              # (no es el hilo principal)
            interrupt = None
        try:
            subprocess.run(self.pager, input=text.encode('utf-8', 'replace'),
                           env=env, check=False)
            return True
        except OSError:
            return False
        finally:
            if interrupt is not None:
                signal.signal(signal.SIGINT, interrupt)


def holding(session: Session):
    """Pager.hold of the pager SESSION writes through, if it has one."""
    pager = getattr(session.write, '__self__', None)
    return pager.hold() if isinstance(pager, Pager) else \
        contextlib.nullcontext()

def repl(session: Session, ask: Ask = input,
         write: Callable[[str], None] = None,
         remember: Callable[[str], None] | None = None) -> None:
    """The interactive mode.  REMEMBER(line) is told each line typed at
    the prompt (for the history)."""
    terminal = write is None and sys.stdout.isatty()
    write = write or (lambda text: print(text, end='', flush=True))

    def say(text):
        write(text + '\n')
    pager = Pager(session, ask, write, terminal)
    session.write = pager.write
    say(banner(session))
    blank = 0
    while True:
        try:
            line = ask('=> ')
        except EOFError:
            write('\n')
            return
        except KeyboardInterrupt:       # (not to quit: the line is dropped)
            write('\n')
            say(tr('(Ctrl-C does not quit: an empty line twice, or Ctrl-D, '
                   'quits)'))
            blank = 0
            continue
        pager.reset()
        if remember and line.strip():
            remember(line)
        if not line.strip():
            blank += 1
            if blank >= 2:
                return
            say(tr('(another empty line quits)'))
            continue
        blank = 0
        try:
            command(session, line, ask, say)
        except KeyboardInterrupt:       # (se detiene lo que se hacía)
            write('\n')
            say(tr('(interrupted)'))
            session.settings_changed()  # (after a dialogue cut short)


def command(session: Session, line: str, ask: Ask, say) -> None:
    """Does what a line typed in interactive mode says."""
    s = session.settings
    first = line.lstrip()[0]
    command = commands.parse(line)
    if command is not None:
        tilde(session, command, line, ask, say, keep=True)
    elif first == s.start_file_character:
        run_file(session, line.lstrip()[1:].strip(), say)
    elif first == s.change_parameters_character:
        change_parameters(session, ask, say)
    elif first == s.change_developer_modes_character:
        change_developer_modes(session, ask, say)
    elif line.strip() == '?':
        say(interactive_help(s, session.language.name))
    else:
        session.process(line)


def line_history() -> Callable[[str], None]:
    """Line editing for input(), with the history of the searches (Up and
    Down bring them back, also those of earlier sessions and of the
    window).  Returns what remembers a search."""
    history = History()
    try:
        import readline
    except ImportError:                 # (no line editing: Windows)
        return history.add
    try:
        readline.set_auto_history(False)    # (not the answers to # and !)
    except AttributeError:
        pass
    readline.clear_history()
    for line in history.items:
        readline.add_history(line)

    def remember(line: str):
        history.add(line)
        readline.add_history(line.strip())
    return remember


def help_text(session: Session) -> str:
    """The help (see guide.py), for the command line."""
    using = [('pre', interactive_help(session.settings,
                                      session.language.name)),
             ('p', tr('words.py --help lists the options of the command '
                      'line.')),
             guide.configuration()]
    return guide.text(guide.blocks(session, using))


def interactive_help(s: Settings, language: str = 'English') -> str:
    language = tr(language)
    return '\n'.join([
        tr('Type a word or a line of Latin (or, after ~E, a word in '
           '{language}).', language=language),
        '  ~E / ~L    ' + tr('{language} to Latin / Latin to {language}',
                             language=language),
        '  ~G         ' + tr('Local ↔ Logeion (its entries for the lemmas '
                             'of the words)'),
        '  ~D ' + f'{tr("DICT"):<7} ' + tr("Logeion's dictionary (ls, "
                                           "gaffiot … or all; ~D alone "
                                           "lists them)"),
        '  ~M ' + f'{tr("DICT"):<7} ' + tr("only the entries of one "
                                           "dictionary (ls, miguel … or "
                                           "all; ~M alone lists them)"),
        '  ~V ' + f'{tr("TEXT"):<7} ' + tr('the vocabulary of TEXT: its '
                                           'lemmas, the most frequent '
                                           'first'),
        f'  {s.start_file_character}{tr("FILE"):<9} ' +
        tr('look up each line of FILE'),
        f'  {s.change_parameters_character}          ' +
        tr('change the parameters'),
        f'  {s.change_developer_modes_character}          ' +
        tr('change the developer modes'),
        '  ~H         ' + tr('the help: how to search and read the '
                             'results'),
        '  ~A         ' + tr('about: the version and the credits'),
        tr('In the parameter dialogues, ? explains each setting.'),
        tr('Up and Down bring back earlier searches (also those of earlier '
           'sessions).'),
        tr('Results longer than the screen open in the pager: PgUp and '
           'PgDn scroll them, / finds a text, q comes back here.'),
        tr('An empty line twice, or Ctrl-D, quits; Ctrl-C stops what is '
           'being done.')])


def tilde(session: Session, command: commands.Command, line: str,
          ask: Ask, say, keep: bool = False) -> None:
    """Does what a ~ COMMAND (of LINE) says.  With KEEP (interactive
    mode), the source, the dictionary and the direction chosen are kept
    for the next start; not those of a file."""
    c = commands
    if command.letter == c.ABOUT:
        say(about())
    elif command.letter == c.HELP:
        say(help_text(session).rstrip('\n'))
    elif command.letter == c.SOURCE:
        say(switch_logeion(session, keep=keep))
    elif command.letter == c.DICTIONARY:
        say(choose_dictionary(session, command.argument, ask, keep=keep))
    elif command.letter == c.MEANINGS:
        say(choose_meanings(session, command.argument, ask, keep=keep))
    elif command.letter == c.VOCABULARY:
        session.process(line)
    else:
        #  ~E y ~L; cualquier otra letra, el aviso de cómo se usan
        say(session.set_language(command.typed))
        if keep and command.letter in (c.TO_LATIN, c.FROM_LATIN):
            #  (solo la dirección: la fuente puede ser la de esta vez, de
            #  --logeion o --local)
            error = config_store('to_latin', session.reverse)
            if error:
                say(error)


def feed(session: Session, lines, say=None) -> None:
    """Looks up LINES; the ~ commands among them are done as in
    interactive mode (~V TEXT, the vocabulary of TEXT), but nothing is
    kept for the next start."""
    for line in lines:
        text = line.strip()
        if not text:
            continue
        command = commands.parse(text)
        if command is None:
            session.process(line)
        elif command.letter == commands.DICTIONARY and \
                not command.argument:
            #  (sin diccionario no se pregunta: un archivo no contesta)
            continue
        else:
            tilde(session, command, text, input,
                  say if say is not None else (lambda message: None))


def run_file(session: Session, name: str, say) -> None:
    try:
        with open(name, encoding='utf-8', errors='replace') as f, \
                holding(session):
            #  (sus mensajes, en su lugar entre los resultados retenidos)
            feed(session, f, lambda text: session.write(text + '\n'))
    except OSError as e:
        say(tr('Cannot read {path}: {error}', path=name, error=e.strerror))


# ---------------------------------------------------------------------------

class _Credits(argparse.Action):
    """--version: the credits, as written (argparse would rewrap them)."""

    def __call__(self, parser, namespace, values, option_string=None):
        print(about())
        parser.exit()


def main(argv: list[str] | None = None, meanings_only: bool = False):
    """The program; Ctrl-C (outside interactive mode, where it only stops
    what is being done) ends it quietly."""
    try:
        _main(argv, meanings_only)
    except KeyboardInterrupt:
        print(file=sys.stderr)
        sys.exit(130)


def _main(argv: list[str] | None, meanings_only: bool):
    interface.use(_interface_option(argv) or interface.use_configured())
    interface.translate_argparse()
    parser = argparse.ArgumentParser(
        prog='meanings' if meanings_only else 'words',
        description=tr("py-words: a Latin-English-Latin and Latin-Spanish-Latin "
                       "dictionary that analyses inflected Latin words "
                       "(its starting point was William Whitaker's WORDS).  "
                       "With no arguments it is interactive."),
        epilog=tr("In interactive mode, type ? for help."))
    parser.add_argument('words', nargs='*', metavar=tr('WORD'),
                        help=tr('Latin words (or, with -e, a word in the '
                                'language of the meanings)'))
    parser.add_argument('-f', '--file', metavar=tr('FILE'),
                        help=tr("look up each line of FILE ('-' for "
                                "standard input)"))
    parser.add_argument('-o', '--output', metavar=tr('OUTPUT'),
                        help=tr('write the results to OUTPUT'))
    parser.add_argument('-e', '--english', action='store_true',
                        help=tr('from the language of the meanings '
                                '(English, unless --language says '
                                'otherwise) to Latin'))
    parser.add_argument('--pos', help=tr('with -e: only this part of '
                                         'speech (N, V, ADJ, PREP ...)'))
    parser.add_argument('-V', '--vocabulary', action='store_true',
                        help=tr('list the vocabulary of the words (or of '
                                'the file) instead of analysing them: '
                                'their lemmas, the most frequent first'))
    parser.add_argument('-m', '--meanings-only', action='store_true',
                        default=meanings_only,
                        help=tr('show only dictionary forms and meanings'))
    parser.add_argument('--glosses', action=argparse.BooleanOptionalAction,
                        default=None,
                        help=tr('write the analyses in Leipzig glossing '
                                'abbreviations (GEN.PL), or with '
                                '--no-glosses in words (genitive plural); '
                                'this time only (the setting is '
                                'use_glosses)'))
    parser.add_argument('--fuzzy', action=argparse.BooleanOptionalAction,
                        default=None,
                        help=tr('for a word that finds nothing, show the '
                                'results of its near spellings (or not, '
                                'with --no-fuzzy); this time only (the '
                                'setting is fuzzy_search)'))
    parser.add_argument('--logeion', action='store_true',
                        help=tr('show the entries of Logeion '
                                '(logeion.uchicago.edu) for the lemmas of '
                                'the Latin words, instead of those of this '
                                'dictionary (it needs the internet)'))
    parser.add_argument('--local', action='store_true',
                        help=tr('this dictionary, also if Logeion was the '
                                'source last chosen; this time only'))
    parser.add_argument('--dictionary', metavar=tr('DICTIONARY'),
                        help=tr('with Logeion (and --logeion is then not '
                                'needed): only the entries of this '
                                'dictionary, by its code or name (ls, '
                                'gaffiot, "Du Cange" ...)'))
    parser.add_argument('--dictionaries', action='store_true',
                        help=tr("list Logeion's dictionaries that "
                                "--dictionary can choose, and exit"))
    parser.add_argument('--meanings-from', metavar=tr('DICTIONARY'),
                        help=tr('only the entries of this dictionary of '
                                'py-words, with its meanings: all, words, '
                                'latham, ls (English), miguel, echave '
                                '(Spanish) or wiktionary; this time only'))
    parser.add_argument('--language', metavar=tr('CODE'),
                        help=tr('the language of the meanings (en, es ...); '
                                'this time only (the setting is language)'))
    parser.add_argument('--languages', action='store_true',
                        help=tr('list the languages of the meanings, and '
                                'exit'))
    parser.add_argument('--interface', metavar=tr('CODE'),
                        help=tr('the language of the interface (en, es, la); '
                                'this time only (the setting is interface)'))
    parser.add_argument('--datadir', default=None, metavar=tr('DATADIR'),
                        help=tr('the folder with the data files (default: '
                                '$PY_WORDS_DATADIR, the folder in the '
                                'configuration file, or the data folder '
                                'next to the program)'))
    parser.add_argument('--config', action='store_true',
                        help=tr('show where the configuration file is'))
    parser.add_argument('--clear-history', action='store_true',
                        help=tr('forget the earlier searches, and exit'))
    parser.add_argument('--guide', action='store_true',
                        help=tr('show the help: how to search and read the '
                                'results, and exit'))
    parser.add_argument('--version', action=_Credits, nargs=0,
                        help=tr('show the version and credits, and exit'))
    args = parser.parse_args(argv)

    datadir = args.datadir or default_datadir()
    settings = Settings()
    messages = settings.load(datadir)
    if args.interface:
        settings.interface = args.interface
        if not args.language and \
                args.interface in languages.names(datadir):
            settings.language = args.interface      # (the meanings too)
    interface.use(settings.interface)
    if args.config:
        print(make_config(settings))
        return
    if args.clear_history:
        History().clear()
        print(tr('The history of the searches is cleared.'))
        return
    if args.languages:
        for code, name in languages.names(datadir).items():
            mark = '  ' + tr('(in use)') if code == settings.language \
                else ''
            print(f'{code:<8}{tr(name)}{mark}')
        return
    dictionary = None
    if args.dictionaries:
        import logeion
        for code in logeion.DICTIONARIES:
            print(f'{code:<10}{logeion.dictionary_name(code)}')
        return
    if args.dictionary:
        import logeion
        dictionary = logeion.dictionary_code(args.dictionary)
        if dictionary is None:
            sys.exit('words: ' + tr('there is no dictionary {name} in '
                                    'Logeion (--dictionaries lists them)',
                                    name=args.dictionary))
    meanings_from = None
    if args.meanings_from:
        meanings_from = dictionaries.code_of(args.meanings_from)
        if meanings_from is None:
            sys.exit('words: ' + tr('there is no dictionary {name} in '
                                    'py-words (all, words, latham, ls, '
                                    'miguel, echave, wiktionary)',
                                    name=args.meanings_from))
    interactive = not args.words and not args.file and \
        not args.vocabulary and sys.stdin.isatty()
    #  el archivo de palabras se abre antes de cargar el diccionario: si no
    #  está, se dice enseguida, en una línea
    source = sys.stdin
    if args.file not in (None, '-') and not (args.vocabulary and
                                             args.words):
        try:
            source = open(args.file, encoding='utf-8', errors='replace')
        except OSError as e:
            sys.exit('words: ' + tr('cannot read {path}: {error}',
                                    path=args.file,
                                    error=e.strerror or e))
    lexicon = load(datadir)

    out = sys.stdout
    if args.output:
        try:
            out = open(args.output, 'w', encoding='utf-8')
        except OSError as e:
            sys.exit('words: ' + tr('cannot write {path}: {error}',
                                    path=args.output, error=e.strerror))
    if args.glosses is not None:
        settings.use_glosses = args.glosses
    if args.fuzzy is not None:
        settings.fuzzy_search = args.fuzzy
    if args.language:
        settings.language = args.language
    session = Session(lexicon, settings, args.meanings_only, out.write)
    if out is sys.stdout and sys.stdout.isatty() and not interactive:
        #  (los resultados largos, en el paginador; el modo interactivo
        #  tiene el suyo)
        session.write = Pager(session, None, out.write, True).write
    #  (in colour in a terminal: colours.py)
    session.colour = out is sys.stdout and colours.enabled(out)
    if args.local and (args.logeion or dictionary):
        parser.error(tr('--local cannot go with --logeion or --dictionary'))
    if meanings_from and meanings_from not in dictionaries.available(
            session.language.code):
        sys.exit('words: ' + dictionaries.not_in_language(
            meanings_from, session.language.name))
    restore(session, out, interactive, args.local, args.logeion, dictionary,
            args.english, meanings_from)
    if session.notice:
        print(session.notice, file=sys.stderr)
    if args.guide:
        out.write(help_text(session))
        return
    try:
        if interactive:
            for m in messages:
                print(m)
            repl(session, remember=line_history())
        elif args.vocabulary:
            if args.words:
                text = ' '.join(args.words)
            else:
                with source:
                    text = source.read()
            out.write(session.vocabulary(text) + '\n')
        elif args.words:
            words = list(args.words)
            if args.english and args.pos:
                words = words[:1] + [args.pos]
            session.process(' '.join(words))
        else:
            with source, holding(session):
                feed(session, source)
    except BrokenPipeError:
        pass
    finally:
        if out is not sys.stdout:
            out.close()


class LogeionLookup:
    """The lookup of a line of Latin in Logeion (logeion.py), for
    Session.other_source: in the width of the terminal, and with its styles
    and links if OUT is one (and NO_COLOR is not set); of the dictionary
    whose code is DICTIONARY (None: the one kept, see logeion.py), which
    ~D changes.  The pages are kept while it lives."""

    def __init__(self, session: Session, out=None,
                 dictionary: str | None = None):
        import logeion
        self.logeion = logeion
        self.session = session
        self.pages = logeion.Logeion()
        self.dictionary = dictionary or logeion.saved_dictionary()
        out = out or sys.stdout
        terminal = out is sys.stdout and out.isatty()
        self.styled = terminal and colours.enabled()
        self.width = shutil.get_terminal_size().columns - 1 if terminal \
            else 78

    def __call__(self, line: str) -> str:
        return self.logeion.text(self.pages.look_up(self.session, line),
                                 max(40, self.width), self.styled,
                                 self.dictionary)


def logeion_state(session: Session) -> str:
    """Where the words are looked up, for the start of interactive mode."""
    import logeion
    local, other = tr(logeion.NAMES[logeion.LOCAL]), \
        tr(logeion.NAMES[logeion.LOGEION])
    if session.other_source is None:
        return tr('~G: {source} → {other}', source=local, other=other)
    return tr('~G: {source} → {other}', source=other, other=local) + \
        '   ' + tr('~D: the dictionary ({dictionary})',
                   dictionary=logeion.dictionary_name(
                       session.logeion.dictionary))


def restore(session: Session, out=None, interactive: bool = False,
            local: bool = False, logeion_on: bool = False,
            dictionary: str | None = None, english: bool = False,
            meanings_from: str | None = None) -> None:
    """The source, the dictionaries and the direction to start with: those
    of the options (LOCAL, LOGEION_ON, DICTIONARY, ENGLISH, MEANINGS_FROM:
    --local, --logeion, --dictionary, -e, --meanings-from), or else the
    ones last chosen, here or in the other programs (the direction only in
    INTERACTIVE mode: words given are Latin unless -e)."""
    saved = Choices.saved()
    session.meanings_from = meanings_from or saved.meanings_from
    on = not local and (logeion_on or bool(dictionary) or saved.logeion)
    if on:
        session.logeion = LogeionLookup(session, out, dictionary)
        session.other_source = session.logeion
    session.reverse = english or (interactive and not on and saved.to_latin)


def use_logeion(session: Session, on: bool) -> None:
    """Looks up in Logeion (ON) or in this dictionary."""
    if not on:
        session.other_source = None
        return
    if session.logeion is None:
        session.logeion = LogeionLookup(session)
    session.other_source = session.logeion
    session.reverse = False


def keep_source(session: Session) -> str:
    """Keeps the source, the dictionary and the direction for the next
    start; returns '' or why they could not be kept."""
    import logeion
    on = session.other_source is not None
    #  (el diccionario de Logeion, el elegido aquí o, si no, el guardado)
    dictionary = session.logeion.dictionary if session.logeion \
        else logeion.saved_dictionary()
    return Choices(logeion.LOGEION if on else logeion.LOCAL, dictionary,
                   session.reverse,
                   meanings_from=session.meanings_from).save()


def switch_logeion(session: Session, on: bool | None = None,
                   keep: bool = False) -> str:
    """~G: Logeion, or this dictionary again (ON: which one; None: the
    other); with KEEP, kept for the next start.  Returns a message."""
    import logeion
    use_logeion(session, session.other_source is None if on is None
                else on)
    error = keep_source(session) if keep else ''
    if session.other_source is None:
        return error or tr('Searching in this dictionary.')
    return error or tr('Searching in Logeion ({dictionary}): the entries of '
                       'its dictionaries for the lemmas of the words (it '
                       'needs the internet).', dictionary=logeion
                       .dictionary_name(session.logeion.dictionary))


def choose_dictionary(session: Session, wanted: str, ask: Ask,
                      keep: bool = False) -> str:
    """~D [DICT]: Logeion's dictionary (and Logeion, if it was not on):
    WANTED, by its code or name, or else one chosen from a list; with
    KEEP, kept for the next start.  Returns a message."""
    import logeion
    codes = list(logeion.DICTIONARIES)
    current = session.logeion.dictionary if session.logeion else \
        logeion.saved_dictionary()
    if not wanted:
        lines = [f"{'*' if code == current else ' '} {n:>2}  {code:<9} "
                 f"{logeion.dictionary_name(code)}"
                 for n, code in enumerate(codes, 1)]
        try:
            wanted = ask('\n'.join(lines) + '\n' + tr(
                'Dictionary (its number, code or name; Enter keeps '
                '{dictionary}): ', dictionary=logeion.dictionary_name(
                    current))).strip()
        except EOFError:
            wanted = ''
        if not wanted:
            return tr('Logeion: {dictionary}.',
                      dictionary=logeion.dictionary_name(current))
    if wanted.isdigit() and 1 <= int(wanted) <= len(codes):
        code = codes[int(wanted) - 1]
    else:
        code = logeion.dictionary_code(wanted)
    if code is None:
        return tr('There is no dictionary {name} in Logeion (~D lists '
                  'them).', name=wanted)
    use_logeion(session, True)
    session.logeion.dictionary = code
    return (keep and keep_source(session)) or tr(
        'Searching in Logeion: {dictionary}.',
        dictionary=logeion.dictionary_name(code))


def choose_meanings(session: Session, wanted: str, ask: Ask,
                    keep: bool = False) -> str:
    """~M [DICT]: the dictionary of py-words whose entries are shown:
    WANTED, by its code or name, or else one chosen from a list; with
    KEEP, kept for the next start.  Returns a message."""
    language = session.language.code
    # solo los diccionarios de ese idioma
    codes = dictionaries.available(language)
    current = dictionaries.effective(session.meanings_from, language)
    if not wanted:
        lines = [f"{'*' if code == current else ' '} {n:>2}  {code:<11} "
                 f"{dictionaries.name(code)}"
                 for n, code in enumerate(codes, 1)]
        try:
            wanted = ask('\n'.join(lines) + '\n' + tr(
                'Dictionary (its number, code or name; Enter keeps '
                '{dictionary}): ', dictionary=dictionaries.name(
                    current))).strip()
        except EOFError:
            wanted = ''
        if not wanted:
            return tr('Dictionary: {dictionary}.',
                      dictionary=dictionaries.name(current))
    if wanted.isdigit() and 1 <= int(wanted) <= len(codes):
        code = codes[int(wanted) - 1]
    else:
        code = dictionaries.code_of(wanted)
    if code is None:
        return tr('There is no dictionary {name} in py-words (~M lists '
                  'them).', name=wanted)
    if code not in codes:
        return dictionaries.not_in_language(code, session.language.name)
    session.meanings_from = code
    return (keep and dictionaries.save(code)) or tr(
        'Dictionary: {dictionary}.', dictionary=dictionaries.name(code))


def make_config(settings: Settings) -> str:
    """Says where the configuration file is (it is made at start-up, if it
    can be)."""
    path = config.config_path()
    if os.path.exists(path):
        return tr('The configuration file is {path}', path=path)
    sys.exit('words: ' + tr('cannot create {path}', path=path))


def _interface_option(argv: list[str] | None) -> str | None:
    """The language given with --interface, if any (it is needed before
    the arguments are read, for their help)."""
    argv = sys.argv[1:] if argv is None else argv
    for i, arg in enumerate(argv):
        if arg == '--interface' and i + 1 < len(argv):
            return argv[i + 1]
        if arg.startswith('--interface='):
            return arg.split('=', 1)[1]
    return None


def meanings(argv: list[str] | None = None):
    """`meanings`: WORDS showing only dictionary forms and meanings."""
    main(argv, meanings_only=True)


if __name__ == '__main__':
    main()
