#!/usr/bin/env python3
"""Hace un AppImage del programa, para Linux:
python3 tools/bundle-appimage.py

El AppImage es build/release/py-words-v.VERSION-x86_64.AppImage (la
versión de version.py; build/release se crea en la carpeta del programa si
hace falta, y --output da otra carpeta).  Lleva un Python propio (un Python reubicable
del proyecto python-appimage, https://github.com/niess/python-appimage),
PySide6 para las ventanas (las mismas ruedas fijas que los instaladores,
véase bundle-installer.py) y el programa tal como bundle-zip.py lo pone
en el zip, así que corre sin instalar nada en cualquier Linux con glibc
2.28 o posterior (el mínimo de esas ruedas: de 2018 en adelante).

Abre la ventana (words_gui.py); un primer argumento elige otro de los
programas:

    py-words.AppImage [gui|cli|tui|web|edit|edit-gui|check|convert] ...

y lo mismo hace el nombre con que se le llama, si es un enlace llamado
words, words_tui, words_web ... (como los programas, sin .py).  "help" los
lista.  En el AppImage no se puede escribir: para editar el diccionario,
hay que copiar la carpeta de datos a otro lugar y darla como carpeta de
datos (en los ajustes, o con --datadir o $PY_WORDS_DATADIR).

Lo que necesita se descarga la primera vez y se guarda en la carpeta de
caché del usuario (~/.cache/py-words-build): el Python y appimagetool
(https://github.com/AppImage/appimagetool).  --python y --appimagetool
los dan en su lugar, y --python-version elige otra versión de Python para
descargar.
"""

import os
import sys

#  La carpeta del programa (este script está en su tools/)
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from version import check_python  # noqa: E402
check_python()          # (before the modules that need it)

import argparse
import glob
import importlib.util
import json
import re
import shutil
import stat
import subprocess
import tempfile
import urllib.request

import interface
from interface import tr
from version import COMMIT_FILE, NAME, VERSION

#  Adónde va el AppImage, salvo que --output diga otra cosa (no a dist/, que
#  solo guarda el RPM)
DIST = os.path.join(ROOT, 'build', 'release')
APP_ID = 'py-words'
ARCH = 'x86_64'

#  El Python que se pone en el AppImage (python-appimage tiene una
#  publicación por versión, con un AppImage por manylinux; cuanto más
#  viejo el manylinux, más viejos los sistemas en que corre)
PYTHON = '3.13'
PYTHON_RELEASES = 'https://api.github.com/repos/niess/python-appimage/' \
    'releases/tags/python{version}'
MANYLINUX = ('manylinux2014', 'manylinux_2_28')
APPIMAGETOOL = 'https://github.com/AppImage/appimagetool/releases/' \
    f'download/continuous/appimagetool-{ARCH}.AppImage'

#  Las terminales cuyas descripciones van en el AppImage.  Su Python tiene
#  el ncurses 5 de manylinux, que no puede leer las descripciones que los
#  sistemas más nuevos (Fedora, Debian 12...) compilan en el formato de
#  ncurses 6.1 para toda terminal de 256 colores, y entonces curses no
#  arranca.  Por eso el AppImage las lleva en el formato viejo, hechas a
#  partir de las del sistema que lo construye (las que este no conoce
#  quedan fuera).
#  Las bibliotecas de X11 que Qt pide y que muchos sistemas no traen (véase
#  packaging/appimage/x11_libs.py): de Debian 10, de glibc 2.28 como el resto del AppImage
#  (libxcb-util.so.1 no está en Debian 10: viene de Debian 11, y solo pide
#  símbolos viejos de glibc).  Cada paquete con su suma SHA256.
DEBIAN = 'https://archive.debian.org/debian/'
X11_DEBS = (
    ('pool/main/x/xcb-util/libxcb-util0_0.3.8-3+b2_amd64.deb',
     '175287e26cf38c72c8bbdb3fb1ce8bbea6bd8d5663b6c1cd24795df09da68f5d'),
    ('pool/main/x/xcb-util/libxcb-util1_0.4.0-1+b1_amd64.deb',
     '4c48af51fb2ac1be0490067e7450aeda27bf6c6c395165de02199eee4835336f'),
    ('pool/main/x/xcb-util-renderutil/libxcb-render-util0_0.3.9-1+b1_amd64.deb',
     'be4b38a63e65c84e2f1322f044d05a9baa677e0f3dc68b742a0a109a3ff40ae9'),
    ('pool/main/x/xcb-util-image/libxcb-image0_0.4.0-1+b2_amd64.deb',
     'ba84ffa64521f1cb49d672f8fb6d8761097239500b17cd7ce591c952f0529ec3'),
    ('pool/main/x/xcb-util-cursor/libxcb-cursor0_0.1.1-4_amd64.deb',
     'bab731cd0143303f77461dd0a03ad20807bd3d767d5d6af6a11ff99c3b7aeac3'),
    ('pool/main/x/xcb-util-wm/libxcb-icccm4_0.4.1-1.1_amd64.deb',
     'f323194cb04cd4e5ae064fafec39db6dcf8a431cbd65a0bc53fa6c359862d8ff'),
    ('pool/main/x/xcb-util-keysyms/libxcb-keysyms1_0.4.0-1+b2_amd64.deb',
     'aed1436db9a3e63b10d00c4ed16248b5c82b5dd2963a83a761f406af65eb4b49'),
    ('pool/main/libx/libxcb/libxcb-xkb1_1.13.1-2_amd64.deb',
     '9e5d709c0644ec44b4d73a7fcb48f87e3d0885fc1adaeb419dc6cc2394934754'),
    #  (libxkbcommon con su x11: van juntas, de la misma versión)
    ('pool/main/libx/libxkbcommon/libxkbcommon0_0.8.2-1_amd64.deb',
     'a93729f1d325598ad9c6a7ffe00c464fbe276181a3a124855041c1e303175f0c'),
    ('pool/main/libx/libxkbcommon/libxkbcommon-x11-0_0.8.2-1_amd64.deb',
     'ba870cd0d5960ca62afa72e41b43ef24aec0f48f33f3f48e64dda6109e150f61'),
)
#  Su carpeta en el AppImage (AppRun la da en $PY_WORDS_X11_LIBS), y lo que
#  las carga al arrancar Python, que va al final de su sitecustomize.py
X11_FOLDER = 'opt/x11-libs'
X11_HOOK = os.path.join(ROOT, 'packaging', 'appimage', 'x11_libs.py')

TERMINALS = (
    'xterm', 'xterm-color', 'xterm-256color', 'xterm-direct', 'xterm-kitty',
    'screen', 'screen-256color', 'tmux', 'tmux-256color', 'linux', 'vt100',
    'vt220', 'rxvt', 'rxvt-unicode', 'rxvt-unicode-256color', 'konsole',
    'konsole-256color', 'gnome', 'gnome-256color', 'vte', 'vte-256color',
    'putty', 'putty-256color', 'alacritty', 'foot', 'foot-direct', 'wezterm',
    'st', 'st-256color', 'dumb', 'ansi', 'cygwin', 'ms-terminal', 'contour',
    'ghostty',
)
#  (the biggest number the old format holds)
SHORT_MAX = 32767

#  Lo que no es para el AppImage: el instalador de entradas de menú (estas
#  apuntarían dentro del AppImage, que se monta cada vez en otro lugar).
#  (Lo que hace los paquetes, en tools/, tampoco está en el zip.)
NOT_IN_IMAGE = ('words_install.py',)

#  The programs: (command, program)
COMMANDS = (('gui', 'words_gui.py'),
            ('cli', 'words.py'),
            ('tui', 'words_tui.py'),
            ('web', 'words_web.py'),
            ('edit', 'words_edit.py'),
            ('edit-gui', 'words_edit_gui.py'),
            ('check', 'words_check.py'),
            ('convert', 'words_convert.py'))

DESKTOP = f"""[Desktop Entry]
Type=Application
Name={NAME}
Comment=A Latin Dictionary
Comment[es]=Diccionario latino
Keywords=dictionary;Latin;
Categories=Education;
Icon={APP_ID}
Exec={APP_ID}
Terminal=false
StartupNotify=true
StartupWMClass={APP_ID}
"""

#  {python}: the interpreter, relative to the AppDir
APPRUN = r"""#!/bin/bash
#  Starts py-words in the AppImage (made by tools/bundle-appimage.py).
ROOT="$(dirname "$(readlink -f -- "$0")")"
export APPDIR="${APPDIR:-$ROOT}"
PROGRAM="$APPDIR/opt/py-words"
SELF="${ARGV0:-$0}"

#  The terminal descriptions and certificates of the Python of the AppImage
[ -d "$APPDIR/usr/share/terminfo" ] && \
    export TERMINFO_DIRS="${TERMINFO_DIRS:+$TERMINFO_DIRS:}$APPDIR/usr/share/terminfo:/usr/share/terminfo:/lib/terminfo:/etc/terminfo"
for f in "$APPDIR"/opt/python*/lib/python*/site-packages/certifi/cacert.pem; do
    [ -f "$f" ] && export SSL_CERT_FILE="${SSL_CERT_FILE:-$f}"
done
#  (the AppImage cannot be written to)
export PYTHONDONTWRITEBYTECODE=1
#  The X11 libraries Qt needs, for systems without them (loaded by the
#  end of the Python's sitecustomize.py)
[ -d "$APPDIR/%(x11)s" ] && export PY_WORDS_X11_LIBS="$APPDIR/%(x11)s"

usage() {
    echo "Usage: ${SELF##*/} [COMMAND] [ARGUMENTS ...]"
    echo
    echo "Commands (gui if none is given):"
%(usage)s
    echo
    echo "\"${SELF##*/} COMMAND --help\" tells what each one takes."
}

program() {
    case "$1" in
%(cases)s
        *) return 1 ;;
    esac
}

#  A link named after a program runs it; otherwise the first argument says
#  which, or the window
name="$(basename -- "$SELF")"
name="${name%%.py}"
if script="$(program "$name")"; then
    :
elif [ "$1" = help ]; then
    usage
    exit 0
elif script="$(program "$1")"; then
    shift
else
    script=words_gui.py
fi
exec "$APPDIR/%(python)s" "$PROGRAM/$script" "$@"
"""


def name() -> str:
    """The name of the AppImage: py-words-v.3.47-x86_64.AppImage."""
    return f'py-words-v.{VERSION}-{ARCH}.AppImage'


def bundle_zip():
    """The module bundle-zip.py, whose list of files is used."""
    spec = importlib.util.spec_from_file_location(
        'bundle_zip', os.path.join(ROOT, 'tools', 'bundle-zip.py'))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def bundle_installer():
    """The module bundle-installer.py, whose PySide6 wheels are used."""
    spec = importlib.util.spec_from_file_location(
        'bundle_installer', os.path.join(ROOT, 'tools',
                                         'bundle-installer.py'))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def files() -> list[str]:
    """The files of the program in the AppImage, relative to its folder."""
    return [f for f in bundle_zip().files() if f not in NOT_IN_IMAGE]


def cache_dir() -> str:
    """Where the downloads are kept."""
    base = os.environ.get('XDG_CACHE_HOME') or \
        os.path.join(os.path.expanduser('~'), '.cache')
    path = os.path.join(base, 'py-words-build')
    os.makedirs(path, exist_ok=True)
    return path


def download(url: str, path: str) -> str:
    """Downloads URL into PATH (unless it is there already); returns
    PATH."""
    if not os.path.isfile(path):
        print(tr('Downloading {url} ...', url=url), file=sys.stderr)
        tmp = path + '.tmp'
        with urllib.request.urlopen(url, timeout=60) as r, \
                open(tmp, 'wb') as f:
            shutil.copyfileobj(r, f)
        os.replace(tmp, path)
    os.chmod(path, os.stat(path).st_mode | stat.S_IXUSR)
    return path


def python_url(version: str) -> str:
    """The URL of the Python AppImage of VERSION (3.13 ...), for the
    oldest manylinux there is one for."""
    url = PYTHON_RELEASES.format(version=version)
    request = urllib.request.Request(
        url, headers={'Accept': 'application/vnd.github+json'})
    with urllib.request.urlopen(request, timeout=60) as r:
        assets = json.load(r)['assets']
    tag = 'cp' + version.replace('.', '')
    for manylinux in MANYLINUX:
        #  (no los del Python sin GIL, cp313t)
        end = f'-{tag}-{tag}-{manylinux}_{ARCH}.AppImage'
        found = [a['browser_download_url'] for a in assets
                 if a['name'].endswith(end)]
        if found:
            return found[0]
    raise OSError(tr('there is no Python {version} AppImage at {url}',
                     version=version, url=url))


def python_appimage(version: str) -> str:
    """The Python AppImage of VERSION, downloaded if need be."""
    url = python_url(version)
    return download(url, os.path.join(cache_dir(), url.rsplit('/', 1)[1]))


def deb_files(deb: bytes) -> dict[str, bytes]:
    """{path: contents} of the files and links (as 'link:TARGET') of
    the data of the Debian package DEB."""
    import io
    import tarfile
    if not deb.startswith(b'!<arch>\n'):
        raise OSError(tr('not a Debian package'))
    at, data = 8, None
    #  (un archivo ar: cabeceras de 60 bytes, cada miembro par)
    while at + 60 <= len(deb):
        name = deb[at:at + 16].decode('ascii').strip().rstrip('/')
        size = int(deb[at + 48:at + 58].decode('ascii').strip())
        if name.startswith('data.tar'):
            data = deb[at + 60:at + 60 + size]
        at += 60 + size + (size % 2)
    if data is None:
        raise OSError(tr('not a Debian package'))
    out = {}
    with tarfile.open(fileobj=io.BytesIO(data)) as t:
        for m in t.getmembers():
            path = m.name.lstrip('./')
            if m.issym():
                out[path] = b'link:' + m.linkname.encode()
            elif m.isfile():
                out[path] = t.extractfile(m).read()
    return out


def x11_libs(folder: str):
    """The libraries of X11_DEBS in FOLDER, each under its soname
    (libxcb-cursor.so.0), and the copyright notice of each package in
    FOLDER/copyright/; downloaded if need be and checked against their
    sums."""
    import hashlib
    os.makedirs(folder, exist_ok=True)
    for path, sha256 in X11_DEBS:
        deb = download(DEBIAN + path,
                       os.path.join(cache_dir(), path.rsplit('/', 1)[1]))
        with open(deb, 'rb') as f:
            data = f.read()
        if hashlib.sha256(data).hexdigest() != sha256:
            os.remove(deb)              # (que la próxima vez se baje otra vez)
            raise OSError(tr('{path} does not have the expected SHA256 sum',
                             path=deb))
        files = deb_files(data)
        #  su aviso de copyright y licencia, que debe ir con las copias
        package = os.path.basename(path).split('_')[0]
        notice = files.get(f'usr/share/doc/{package}/copyright')
        if notice is not None and not notice.startswith(b'link:'):
            os.makedirs(os.path.join(folder, 'copyright'), exist_ok=True)
            with open(os.path.join(folder, 'copyright', package), 'wb') as f:
                f.write(notice)
        for name, contents in files.items():
            #  el soname es un enlace (libxcb-cursor.so.0 ->
            #  libxcb-cursor.so.0.0.0): se copia el archivo, con ese nombre
            base = name.rsplit('/', 1)[-1]
            if not re.fullmatch(r'lib[\w+-]+\.so\.\d+', base):
                continue
            target = contents
            if target.startswith(b'link:'):
                linked = os.path.join(os.path.dirname(name),
                                      target[5:].decode())
                target = files.get(os.path.normpath(linked))
            if target is None:
                continue
            with open(os.path.join(folder, base), 'wb') as f:
                f.write(target)


def extract(appimage: str, folder: str) -> str:
    """Extracts APPIMAGE into FOLDER; returns its AppDir."""
    subprocess.run([os.path.abspath(appimage), '--appimage-extract'],
                   cwd=folder, check=True, stdout=subprocess.DEVNULL)
    return os.path.join(folder, 'squashfs-root')


def make_appdir(appdir: str, commit: str | None):
    """Turns the AppDir of the Python into that of py-words."""
    pythons = sorted(glob.glob(os.path.join(
        appdir, 'opt', 'python3*', 'bin', 'python3.*')))
    pythons = [p for p in pythons if not p.endswith('-config')]
    if not pythons:
        raise OSError(tr('there is no Python in {path}', path=appdir))
    python = os.path.relpath(pythons[0], appdir)
    #  Fuera lo que lo hace el AppImage de Python (y su Tcl/Tk, que ya no
    #  usan las ventanas)
    for pattern in ('AppRun', '*.desktop', '*.png', '*.svg', '.DirIcon',
                    'usr/share/applications', 'usr/share/metainfo',
                    'usr/share/tcltk'):
        for path in glob.glob(os.path.join(appdir, pattern)):
            if os.path.isdir(path) and not os.path.islink(path):
                shutil.rmtree(path)
            else:
                os.remove(path)
    #  PySide6, en el site-packages de ese Python
    installer = bundle_installer()
    installer.add_wheels(os.path.dirname(os.path.dirname(pythons[0])),
                         'linux', list(installer.PYSIDE_WHEELS['linux', ARCH]))
    #  Las bibliotecas de X11 que pueden faltar en el sistema, y quien las
    #  carga: el sitecustomize.py de ese Python (el suyo, con lo nuestro al
    #  final), que corre antes que nada del programa
    x11_libs(os.path.join(appdir, *X11_FOLDER.split('/')))
    site = glob.glob(os.path.join(os.path.dirname(os.path.dirname(
        pythons[0])), 'lib', 'python3*', 'site-packages'))[0]
    with open(X11_HOOK, encoding='utf-8') as f:
        hook = f.read()
    with open(os.path.join(site, 'sitecustomize.py'), 'a',
              encoding='utf-8') as f:
        f.write('\n\n' + hook)
    #  El programa
    program = os.path.join(appdir, 'opt', APP_ID)
    for f in files():
        target = os.path.join(program, f)
        os.makedirs(os.path.dirname(target), exist_ok=True)
        shutil.copy2(os.path.join(ROOT, f), target)
    if commit:
        with open(os.path.join(program, COMMIT_FILE), 'w',
                  encoding='ascii') as f:
            f.write(commit + '\n')
    #  How to start it, its menu entry and its icon
    width = max(len(c) for c, _ in COMMANDS)
    usage = '\n'.join(f'    echo "  {c.ljust(width)}  {p}"'
                      for c, p in COMMANDS)
    cases = '\n'.join(f'        {c}|{p[:-3]}) echo {p} ;;'
                      for c, p in COMMANDS)
    apprun = os.path.join(appdir, 'AppRun')
    with open(apprun, 'w', encoding='utf-8', newline='\n') as f:
        f.write(APPRUN % {'usage': usage, 'cases': cases, 'python': python,
                          'x11': X11_FOLDER})
    os.chmod(apprun, 0o755)
    with open(os.path.join(appdir, APP_ID + '.desktop'), 'w',
              encoding='utf-8', newline='\n') as f:
        f.write(DESKTOP)
    #  (a PNG: appimagetool wants one for .DirIcon, as file managers do)
    shutil.copy2(os.path.join(ROOT, 'icons', 'linux', 'icons', 'hicolor',
                              '256x256', 'apps', APP_ID + '.png'),
                 os.path.join(appdir, APP_ID + '.png'))
    os.symlink(APP_ID + '.png', os.path.join(appdir, '.DirIcon'))
    hicolor = os.path.join(ROOT, 'icons', 'linux', 'icons', 'hicolor')
    if os.path.isdir(hicolor):
        shutil.copytree(hicolor,
                        os.path.join(appdir, 'usr', 'share', 'icons',
                                     'hicolor'), dirs_exist_ok=True)
    terminfo(os.path.join(appdir, 'usr', 'share', 'terminfo'))


def short_numbers(source: str) -> str:
    """SOURCE (a description, as infocmp gives it) with its numbers above
    SHORT_MAX made SHORT_MAX (pairs#0x10000 of 256 colours, say), so that tic
    writes it in the old format."""
    def cap(m):
        number = m.group(2)
        value = int(number, 16) if number[:2].lower() == '0x' else int(number)
        return m.group(1) + (str(SHORT_MAX) if value > SHORT_MAX else number)
    return re.sub(r'(\b[\w.]+#)(0x[0-9a-fA-F]+|\d+)\b', cap, source)


def terminfo(folder: str):
    """Writes into FOLDER the descriptions of TERMINALS, in the format of
    ncurses 5, as the AppRun looks for them there first."""
    if not (shutil.which('infocmp') and shutil.which('tic')):
        print('Warning: without infocmp and tic (ncurses), the AppImage has no '
              'terminal descriptions, and words_tui.py may not start in it',
              file=sys.stderr)
        return
    os.makedirs(folder, exist_ok=True)
    done = []
    for term in TERMINALS:
        source = subprocess.run(['infocmp', '-x', '-1', term],
                                capture_output=True, text=True)
        if source.returncode != 0:
            continue
        made = subprocess.run(['tic', '-x', '-o', folder, '-'],
                              input=short_numbers(source.stdout),
                              capture_output=True, text=True)
        if made.returncode == 0:
            done.append(term)
        else:
            print(f'Warning: tic {term}: {made.stderr.strip()}', file=sys.stderr)
    print(f'Terminal descriptions: {len(done)} of {len(TERMINALS)}',
          file=sys.stderr)


def open_to_all(appdir: str):
    """Lets everyone read the AppDir: folders 0755, files 0644, or 0755 if
    they can be run.  (Folders of the Python come out 0700, and whoever
    runs the AppImage could not read them.)"""
    def fix(path, mode):
        if not os.path.islink(path):
            os.chmod(path, mode)
    fix(appdir, 0o755)
    for folder, dirs, names in os.walk(appdir):
        for d in dirs:
            fix(os.path.join(folder, d), 0o755)
        for n in names:
            path = os.path.join(folder, n)
            if not os.path.islink(path):
                runs = os.stat(path).st_mode & stat.S_IXUSR
                fix(path, 0o755 if runs else 0o644)


def bundle(output: str, python: str | None = None,
           appimagetool: str | None = None,
           version: str = PYTHON) -> str:
    """Writes the AppImage into OUTPUT; returns its path."""
    python = python or python_appimage(version)
    appimagetool = appimagetool or download(
        APPIMAGETOOL, os.path.join(cache_dir(), os.path.basename(
            APPIMAGETOOL)))
    path = os.path.join(output, name())
    with tempfile.TemporaryDirectory() as tmp:
        appdir = extract(python, tmp)
        make_appdir(appdir, bundle_zip().built_from())
        open_to_all(appdir)
        #  (sin FUSE, como en un contenedor, la herramienta corre extraída)
        env = dict(os.environ, ARCH=ARCH, APPIMAGE_EXTRACT_AND_RUN='1')
        subprocess.run([os.path.abspath(appimagetool), '--no-appstream',
                        appdir, path + '.tmp'], check=True, env=env)
    os.replace(path + '.tmp', path)
    return path


def main(argv=None):
    interface.use_configured()
    interface.translate_argparse()
    parser = argparse.ArgumentParser(
        prog='tools/bundle-appimage.py',
        description=tr('Make an AppImage of the program, for Linux: '
                       '{name}, with a Python of its own.', name=name()))
    parser.add_argument('-o', '--output', metavar=tr('FOLDER'),
                        default=None,
                        help=tr('the folder to write it in (default: build/release, '
                                "in the program's folder)"))
    parser.add_argument('--python', metavar=tr('APPIMAGE'),
                        help=tr('the Python AppImage to use (default: one '
                                'of python-appimage, downloaded)'))
    parser.add_argument('--python-version', metavar=tr('VERSION'),
                        default=PYTHON,
                        help=tr('the version of Python to download '
                                '(default: {version})', version=PYTHON))
    parser.add_argument('--appimagetool', metavar=tr('APPIMAGE'),
                        help=tr('the appimagetool to use (default: '
                                'downloaded)'))
    args = parser.parse_args(argv)
    if not sys.platform.startswith('linux'):
        sys.exit('bundle-appimage.py: ' + tr('AppImages are made on Linux'))
    if args.output is None:
        args.output = DIST
        os.makedirs(DIST, exist_ok=True)
    elif not os.path.isdir(args.output):
        sys.exit('bundle-appimage.py: ' + tr('there is no folder {folder}',
                                             folder=args.output))
    try:
        path = bundle(args.output, args.python, args.appimagetool,
                      args.python_version)
    except (OSError, subprocess.CalledProcessError, ValueError,
            KeyError) as e:
        sys.exit(f'bundle-appimage.py: {e}')
    print(tr('Wrote {path} ({size:.1f} MB).', path=path,
             size=os.path.getsize(path) / 1e6))


if __name__ == '__main__':
    main()
