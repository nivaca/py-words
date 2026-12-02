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
#  packaging/py-words.spec (rpmdev-bumpspec).
VERSION = '3.37'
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
    'Collatinus, by Yves Ouvrard and Philippe Verkerk (long vowels; the\n'
    'counts of the texts of the LASLA, Liège).\n'
    'Code © 2026 Nicolas Vaughan (nicolasvaughan@proton.me), under the GNU '
    'General\n'
    'Public License, version 3 or later (see LICENCE.txt).  The data of '
    'WORDS,\n'
    'by William Whitaker, are free for any use.\n'
    'The Spanish meanings come from De Miguel and Echave-Sustaeta; for the\n'
    'words that neither has, they were translated from the English.  The\n'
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


def _git_commit(folder):
    """HEAD of the git repository whose top is FOLDER (not of one that
    only contains it), or None."""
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


def check_pyside():
    """Stops with a clear message if PySide6 is not installed (or does not
    load).  The windows (words_gui.py, words_edit_gui.py) call this before
    importing it."""
    try:
        import PySide6.QtWidgets  # noqa: F401
    except ImportError as e:
        #  (en el idioma de la interfaz, si se puede)
        try:
            import interface
            interface.use_configured()
            text = interface.tr(PYSIDE_MISSING, name=NAME, error=e)
        except Exception:
            text = PYSIDE_MISSING.format(name=NAME, error=e)
        sys.exit(text)
