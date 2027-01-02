"""El nombre, la versión y los créditos de este programa, y el Python que
necesita.

Este archivo se lee antes que el resto del programa, así que debe poder
leerse con versiones antiguas de Python.
"""

import os
import re
import subprocess
import sys

NAME = 'py-words'
#  Al subir la versión: también el nombre del zip y del RPM en los dos
#  README, el título de docs/DESCRIPCIÓN_es.md, las notas de
#  "Version"/"Versiones", y Version: y %changelog de
#  packaging/py-words.spec (rpmdev-bumpspec), y version en pyproject.toml
#  (con "uv lock" después).  Escritas las notas, python3 tools/news.py
#  las copia en data/news/ (Ayuda > Novedades).
VERSION = '3.52'
URL = 'https://github.com/nivaca/py-words'

HERE = os.path.dirname(os.path.abspath(__file__))
#  El commit del que se hizo el programa, que tools/bundle-zip.py escribe
#  en el zip (un clon se lo pregunta a git)
COMMIT_FILE = 'COMMIT'

#  Los créditos, con {name}, {version} y {url} por los de arriba
CREDITS_TEXT = (
    '{name} {version}, a Latin dictionary by Nicolas Vaughan\n'
    '{url}\n'
    'Started from WORDS by William Whitaker (1936-2010), in the Ada version\n'
    'at https://github.com/mk270/whitakers-words; code and data redesigned,\n'
    'with a new English dictionary (Lewis and Short) and two new Spanish\n'
    'ones (Echave-Sustaeta and De Miguel).\n'
    'Sources of the dictionary: WORDS, by William Whitaker; R. E. Latham,\n'
    'Revised Medieval Latin Word-List (medieval words, senses and '
    'spellings);\n'
    'J. Echave-Sustaeta, Lengua latina. Vocabulario básico (Latin-'
    'Spanish);\n'
    'C. T. Lewis and C. Short, A Latin Dictionary (rare words and names,\n'
    'English definitions; text of the Perseus Digital Library, CC BY-SA '
    '4.0);\n'
    'R. de Miguel and the Marqués de Morante, Nuevo diccionario latino-\n'
    'español etimológico, 1867 (rare words and proper names, Latin-'
    'Spanish);\n'
    'Wiktionary, in English and in Spanish (rare, medieval and modern '
    'words;\n'
    'Spanish meanings; CC BY-SA 4.0, in the data of kaikki.org, by '
    'wiktextract);\n'
    'Collatinus, by Yves Ouvrard and Philippe Verkerk (long vowels; the\n'
    'counts of the texts of the LASLA, Liège).\n'
    'Code © 2026 Nicolas Vaughan (nicolasvaughan@proton.me), under the GNU '
    'General\n'
    'Public License, version 3 or later (see LICENCE.txt).  The data of '
    'WORDS,\n'
    'by William Whitaker, are free for any use.\n'
    'The Spanish meanings come from De Miguel, Echave-Sustaeta and the\n'
    'Spanish Wiktionary; for the words that none of them has, they were\n'
    'translated from the English.  The\n'
    'English meanings of the words taken from De Miguel were translated\n'
    'from his Spanish.')
CREDITS = CREDITS_TEXT.format(name=NAME, version=VERSION, url=URL)

#  A word about the author
AUTHOR = ('Nicolas Vaughan is Associate Professor of Literature at the '
          'School of\nArts and Humanities of the Universidad de los Andes, '
          'Bogotá, Colombia.')

#  The credits with a word about the author, in English
ABOUT = CREDITS + '\n\n' + AUTHOR


def commit(folder=HERE):
    """The commit (its full hash) of the program in FOLDER: that of its
    COMMIT_FILE or, in a clone, git's; None if neither says."""
    try:
        with open(os.path.join(folder, COMMIT_FILE), encoding='ascii') as f:
            text = f.read().strip()
    except (OSError, ValueError):
        text = _git_commit(folder)
    return text if text and re.fullmatch('[0-9a-f]{40}', text) else None


#  git's answer for each folder, kept while the program runs (the web
#  page asks for it on every page; its code changes only with a restart)
_GIT_COMMITS: dict = {}


def _git_commit(folder):
    """HEAD of the git repository whose top is FOLDER (not of one that
    only contains it), or None; asked once."""
    if folder not in _GIT_COMMITS:
        _GIT_COMMITS[folder] = _ask_git(folder)
    return _GIT_COMMITS[folder]


def _ask_git(folder):
    try:
        out = subprocess.run(
            ['git', '-C', folder, 'rev-parse', '--show-toplevel', 'HEAD'],
            capture_output=True, text=True, timeout=5,
            creationflags=getattr(subprocess, 'CREATE_NO_WINDOW', 0))
    except Exception:           # (no git, or no processes)
        return None
    lines = out.stdout.split('\n')
    if out.returncode != 0 or len(lines) < 2:
        return None
    if os.path.normcase(os.path.realpath(lines[0])) != \
            os.path.normcase(os.path.realpath(folder)):
        return None
    return lines[1].strip()


def about():
    """The credits with a word about the author (the About box,
    --version), in the language of the interface, with the commit after
    the address of the project when it is known."""
    from interface import tr
    lines = tr(CREDITS_TEXT, name=NAME, version=VERSION, url=URL).split('\n')
    hash = commit()
    if hash:
        lines.insert(2, f'Commit: {URL}/commit/{hash}')
    return '\n'.join(lines) + '\n\n' + tr(AUTHOR)


#  El Python más antiguo en que corre el programa
MIN_PYTHON = (3, 13)


def check_python():
    """Stops with a clear message if this Python is too old.  The programs
    (words.py, words_gui.py ...) call this before importing anything that
    needs a recent Python."""
    if sys.version_info < MIN_PYTHON:
        need = '.'.join(map(str, MIN_PYTHON))
        sys.exit(f'{NAME} needs Python {need} or later; this is Python '
                 f'{sys.version.split()[0]}.')


#  The windows' library, and the packages that give it on each system
PYSIDE_MISSING = ('The windows of {name} need PySide6 (Qt for Python): '
                  'install python3-pyside6 (Fedora), '
                  'python3-pyside6.qtwidgets (Debian, Ubuntu) or, with pip, '
                  'PySide6-Essentials.  ({error})')
#  (said on the terminal when the windows of Tk are used instead)
TK_FALLBACK = ('PySide6 (Qt for Python) is not installed: using the older '
               'windows of Tk.  ({error})')


def check_pyside(fallback: bool = True) -> bool:
    """Whether the windows of Qt can be used: True if PySide6 loads.  If it
    does not, and FALLBACK and Tk are there, False (the windows of Tk are
    used instead, words_gui_tk.py ...); otherwise it stops with a clear
    message.  The windows (words_gui.py, words_edit_gui.py) call this
    before importing PySide6.

    A PySide6 installed with pip in the user's own site-packages (~/.local)
    can be mixed with the system's one and make Python abort while loading
    it, which no except catches.  So, if there is one there, the import is
    first tried in another process; if that one dies and the same import
    works without the user's packages (python -s), the program starts
    again that way; if it dies in both, PySide6 counts as missing."""
    #  (Tk, if chosen in the settings of the window and there)
    if fallback and chosen_windows() == 'tk' and _have_tk():
        return False
    error = None
    if _user_pyside() and not _imports_pyside(sys.executable):
        if _imports_pyside(sys.executable, '-s'):
            os.execv(sys.executable,
                     [sys.executable, '-s', *sys.orig_argv[1:]])
        error = 'PySide6 does not load'
    if error is None:
        try:
            import PySide6.QtWidgets  # noqa: F401
            return True
        except ImportError as e:
            error = e
    #  (en el idioma de la interfaz, si se puede)
    try:
        import interface
        interface.use_configured()
        tr = interface.tr
    except Exception:
        def tr(text, **kw):
            return text.format(**kw)
    if fallback and _have_tk():
        print(tr(TK_FALLBACK, error=error), file=sys.stderr)
        return False
    sys.exit(tr(PYSIDE_MISSING, name=NAME, error=error))


#  What the windows are made with: Qt (PySide6, the usual) or Tk, chosen in
#  the settings of the window and kept in [appearance] of config.toml
WINDOWS = ('qt', 'tk')
WINDOWS_NAMES = {'qt': 'Qt (PySide6)', 'tk': 'Tk'}
WINDOWS_SECTION = 'appearance'


def chosen_windows() -> str:
    """'qt' or 'tk', as the configuration says ('qt' if it says nothing)."""
    try:
        import config
        value = config.section(WINDOWS_SECTION).get('windows')
    except Exception:               # (an unreadable file: the usual)
        value = None
    return value if value in WINDOWS else 'qt'


def choose_windows(value: str) -> None:
    """Keeps VALUE ('qt' or 'tk') for the next start, with the other keys
    of the section.  Raises OSError or config.ConfigError if it cannot."""
    import config
    config.update(WINDOWS_SECTION, {**config.section(WINDOWS_SECTION),
                                    'windows': value})


def windows_available(value: str) -> bool:
    """Whether the windows of VALUE can be opened here: PySide6 loads (in a
    process of its own, with or without the user's packages), or Tk is
    there."""
    if value == 'tk':
        return _have_tk()
    return _imports_pyside(sys.executable) or \
        _imports_pyside(sys.executable, '-s')


def restart() -> None:
    """Starts the program again, with the same options and arguments, so
    that the choice of windows is read anew.  A window of Tk opened
    directly (words_gui_tk.py) starts again as words_gui.py, which
    chooses."""
    script = sys.argv[0]
    #  las opciones de Python, antes del script (-s ...)
    try:
        options = sys.orig_argv[1:sys.orig_argv.index(script)]
    except ValueError:
        options = []
    #  words_gui_tk.py -> words_gui.py
    if script.endswith('_tk.py'):
        script = script[:-len('_tk.py')] + '.py'
    os.execv(sys.executable,
             [sys.executable, *options, script, *sys.argv[1:]])


def _have_tk() -> bool:
    """Whether Python has Tk (tkinter), for the windows of reserve."""
    try:
        import tkinter  # noqa: F401
        return True
    except ImportError:
        return False


def _user_pyside() -> bool:
    """Whether the user's own site-packages, in use, has PySide6 or
    shiboken6 (pip install --user)."""
    if sys.flags.no_user_site:
        return False
    try:
        import site
        folder = site.getusersitepackages()
    except Exception:
        return False
    return any(os.path.exists(os.path.join(folder, name))
               for name in ('PySide6', 'shiboken6'))


def _imports_pyside(python: str, *options: str) -> bool:
    """Whether PYTHON (with OPTIONS) imports PySide6's widgets without
    dying, in a process of its own."""
    try:
        return subprocess.run(
            [python, *options, '-c', 'import PySide6.QtWidgets'],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
            timeout=60).returncode == 0
    except (OSError, subprocess.SubprocessError):
        return False
