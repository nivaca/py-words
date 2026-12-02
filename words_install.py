#!/usr/bin/env python3
"""Añade py-words al menú de aplicaciones: python3 words_install.py
[--only-gui | --uninstall]

Añade cuatro entradas que inician el programa desde esta carpeta, con el
icono del programa: la ventana (words_gui.py), la línea de comandos
(words.py, en una terminal), la versión de pantalla completa en la
terminal (words_tui.py) y la versión web (words_web.py, cuyo servidor
corre en una terminal y abre el navegador).  Con --only-gui, solo la de
la ventana (y las otras, si ya estaban de antes, se quitan):

* Linux y otros sistemas freedesktop: archivos .desktop y los iconos en la
  carpeta de datos del usuario ($XDG_DATA_HOME, por lo general
  ~/.local/share);
* Windows: accesos directos en el menú Inicio del usuario (creados con
  PowerShell);
* macOS: cuatro aplicaciones pequeñas en ~/Applications.

Todo va en las carpetas propias del usuario, así que no hacen falta
permisos de administrador.  Hay que ejecutarlo de nuevo tras mover esta
carpeta; --uninstall quita todo lo que añadió.
"""

from version import check_python
check_python()          # (antes de los módulos que lo necesitan)

import argparse
import os
import plistlib
import shlex
import shutil
import struct
import subprocess
import sys
from typing import NamedTuple

import interface
from interface import N_, tr
from version import NAME, VERSION

APP_ID = 'py-words'                      # the names of the entries and icons
BUNDLE_ID = 'io.github.nivaca.py-words'

#  Los nombres que se usaron antes (se quita lo que se instaló con ellos)
OLD_APP_IDS = ('py-whitaker-words',)
OLD_BUNDLE_IDS = ('io.github.nivaca.py-whitaker-words',)
OLD_NAME = 'Py-Whitaker-Words'
COMMENT = N_('A Latin Dictionary')
HERE = os.path.dirname(os.path.abspath(__file__))
ICON_DIR = os.path.join(HERE, 'icons')

def display_name(kind):
    """The name shown for the entry of KIND (GUI, CLI, TUI or Web)."""
    return f'{NAME} ({kind})'


#  (tipo, programa, si corre en una terminal)
PROGRAMS = (('GUI', 'words_gui.py', False),
            ('CLI', 'words.py', True),
            ('TUI', 'words_tui.py', True),
            ('Web', 'words_web.py', True))


def programs(only_gui: bool = False):
    """The PROGRAMS to install: all, or only the window."""
    return tuple(p for p in PROGRAMS if not only_gui or p[0] == 'GUI')


def left_out(only_gui: bool = False):
    """The PROGRAMS not to install, whose entries are removed if they are
    there."""
    chosen = programs(only_gui)
    return tuple(p for p in PROGRAMS if p not in chosen)


# ---------------------------------------------------------------------------
#  Linux y otros sistemas freedesktop

HICOLOR = os.path.join(ICON_DIR, 'linux', 'icons', 'hicolor')

ENTRY = """[Desktop Entry]
Type=Application
Version=1.0
Name={name}
Comment={comment}
Keywords=dictionary;Latin;
Categories=Education;
Icon={app_id}
Exec={exec}
"""

#  Las líneas que cambian, según el tipo
ENTRY_REST = {
    'GUI': f'Terminal=false\nStartupNotify=true\nStartupWMClass={APP_ID}\n',
    'CLI': 'Terminal=true\n',
    'TUI': 'Terminal=true\n',
    'Web': 'Terminal=true\n',
}

#  The file names of the entries, by kind
ENTRY_FILES = {'GUI': APP_ID + '.desktop', 'CLI': APP_ID + '.cli.desktop',
               'TUI': APP_ID + '.tui.desktop',
               'Web': APP_ID + '.web.desktop'}


def data_home():
    return os.environ.get('XDG_DATA_HOME') or \
        os.path.join(os.path.expanduser('~'), '.local', 'share')


def entry_path(kind):
    return os.path.join(data_home(), 'applications', ENTRY_FILES[kind])


def exec_arg(arg):
    """ARG quoted for an Exec line, as the desktop entry specification
    requires when it has spaces or special characters."""
    if arg and not any(c in arg for c in ' \t\n"\'\\><~|&;$*?#()`'):
        return arg
    for c in '\\"`$':
        arg = arg.replace(c, '\\' + c)
    return f'"{arg}"'


def icon_files():
    """(source, path relative to the hicolor theme) for each icon."""
    if not os.path.isdir(HICOLOR):
        return []
    found = []
    for size in sorted(os.listdir(HICOLOR)):
        apps = os.path.join(HICOLOR, size, 'apps')
        for name in (APP_ID + '.png', APP_ID + '.svg'):
            if os.path.isfile(os.path.join(apps, name)):
                found.append((os.path.join(apps, name),
                              os.path.join(size, 'apps', name)))
    return found


def refresh_linux():
    """Tells the desktop about the change (each tool only if present)."""
    for command in (['update-desktop-database',
                     os.path.join(data_home(), 'applications')],
                    ['gtk-update-icon-cache', '-f', '-t', '-q',
                     os.path.join(data_home(), 'icons', 'hicolor')],
                    ['kbuildsycoca6'], ['kbuildsycoca5']):
        if shutil.which(command[0]):
            subprocess.run(command, stdout=subprocess.DEVNULL,
                           stderr=subprocess.DEVNULL, check=False)
            if command[0] == 'kbuildsycoca6':
                break


def installed_icons(app_id: str) -> list[str]:
    """The icons of APP_ID in the user's hicolor theme: only the files
    <size>/apps/<app_id>.png and .svg, in any size."""
    theme = os.path.join(data_home(), 'icons', 'hicolor')
    if not os.path.isdir(theme):
        return []
    found = []
    for size in sorted(os.listdir(theme)):
        for ext in ('.png', '.svg'):
            found.append(os.path.join(theme, size, 'apps', app_id + ext))
    return [path for path in found if os.path.isfile(path)]


def old_linux_files() -> list[str]:
    """What was installed under an old name (entries and icons)."""
    found = []
    for old in OLD_APP_IDS:
        entries = [os.path.join(data_home(), 'applications', name)
                   for name in (old + '.desktop', old + '.cli.desktop')]
        found += [path for path in entries if os.path.isfile(path)]
        found += installed_icons(old)
    return found


def remove(paths: list[str]) -> list[str]:
    for path in paths:
        os.remove(path)
    return paths


def install_linux(only_gui: bool = False) -> list[str]:
    remove(old_linux_files())
    remove([entry_path(kind) for kind, _, _ in left_out(only_gui)
            if os.path.isfile(entry_path(kind))])
    theme = os.path.join(data_home(), 'icons', 'hicolor')
    for source, rel in icon_files():
        dest = os.path.join(theme, rel)
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        if os.path.lexists(dest):
            os.remove(dest)             # (puede ser de solo lectura)
        shutil.copyfile(source, dest)
    paths = []
    for kind, program, _ in programs(only_gui):
        command = [sys.executable, os.path.join(HERE, program)]
        path = entry_path(kind)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, 'w', encoding='utf-8', newline='\n') as f:
            f.write(ENTRY.format(name=display_name(kind), comment=tr(COMMENT),
                                 app_id=APP_ID, exec=' '.join(
                                     exec_arg(a) for a in command)))
            f.write(ENTRY_REST[kind])
        os.chmod(path, 0o755)
        paths.append(path)
    refresh_linux()
    return paths


def uninstall_linux() -> list[str]:
    """Removes the .desktop entries and the icons, and nothing else (no
    folders, not even empty ones)."""
    entries = [entry_path(kind) for kind, _, _ in PROGRAMS]
    removed = remove([path for path in entries if os.path.isfile(path)]
                     + installed_icons(APP_ID) + old_linux_files())
    refresh_linux()
    return removed


# ---------------------------------------------------------------------------
#  Windows

ICO = os.path.join(ICON_DIR, 'windows', APP_ID + '.ico')

#  Crea un acceso directo con Windows Script Host, a partir de los
#  valores del entorno (así no hay que entrecomillarlos en el script).
SHORTCUT_SCRIPT = (
    '$s = (New-Object -ComObject WScript.Shell).CreateShortcut($env:PYW_LNK);'
    ' $s.TargetPath = $env:PYW_TARGET;'
    ' $s.Arguments = $env:PYW_ARGS;'
    ' $s.WorkingDirectory = $env:PYW_DIR;'
    ' $s.Description = $env:PYW_COMMENT;'
    ' if ($env:PYW_ICON) { $s.IconLocation = $env:PYW_ICON };'
    ' $s.Save()')


class Shortcut(NamedTuple):
    path: str               # the .lnk file
    target: str             # el Python que ejecuta el programa
    arguments: str
    folder: str             # dónde se ejecuta
    icon: str               # "file,index", or ''


def start_menu():
    appdata = os.environ.get('APPDATA') or \
        os.path.join(os.path.expanduser('~'), 'AppData', 'Roaming')
    return os.path.join(appdata, 'Microsoft', 'Windows', 'Start Menu',
                        'Programs')


def windows_shortcuts(chosen=PROGRAMS) -> list[Shortcut]:
    """The shortcuts of CHOSEN (some of PROGRAMS): the window runs with
    pythonw.exe, which opens no console; the command line with python.exe,
    which opens one."""
    folder = os.path.dirname(sys.executable)
    pythonw = os.path.join(folder, 'pythonw.exe')
    icon = ICO + ',0' if os.path.isfile(ICO) else ''
    shortcuts = []
    for kind, program, terminal in chosen:
        target = sys.executable if terminal or not os.path.isfile(pythonw) \
            else pythonw
        shortcuts.append(Shortcut(
            os.path.join(start_menu(), display_name(kind) + '.lnk'), target,
            f'"{os.path.join(HERE, program)}"', HERE, icon))
    return shortcuts


def old_shortcuts() -> list[str]:
    """Shortcuts made under the old name."""
    paths = [os.path.join(start_menu(), f'{OLD_NAME} ({kind}).lnk')
             for kind, _, _ in PROGRAMS]
    return [path for path in paths if os.path.isfile(path)]


def install_windows(only_gui: bool = False) -> list[str]:
    remove(old_shortcuts())
    remove([s.path for s in windows_shortcuts(left_out(only_gui))
            if os.path.isfile(s.path)])
    paths = []
    for s in windows_shortcuts(programs(only_gui)):
        os.makedirs(os.path.dirname(s.path), exist_ok=True)
        env = dict(os.environ, PYW_LNK=s.path, PYW_TARGET=s.target,
                   PYW_ARGS=s.arguments, PYW_DIR=s.folder, PYW_ICON=s.icon,
                   PYW_COMMENT=tr(COMMENT))
        result = subprocess.run(
            ['powershell', '-NoProfile', '-NonInteractive', '-Command',
             SHORTCUT_SCRIPT], env=env, stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT, check=False)
        if result.returncode != 0 or not os.path.isfile(s.path):
            output = result.stdout.decode(errors='replace').strip()
            raise OSError(f'could not make the shortcut {s.path}: {output}')
        paths.append(s.path)
    return paths


def uninstall_windows() -> list[str]:
    removed = []
    for s in windows_shortcuts():
        if os.path.isfile(s.path):
            os.remove(s.path)
            removed.append(s.path)
    return removed + remove(old_shortcuts())


# ---------------------------------------------------------------------------
#  macOS

ICONSET = os.path.join(ICON_DIR, 'macos', APP_ID + '.iconset')

#  Los tipos de icono de un archivo .icns, por el nombre de la imagen
#  del iconset
ICNS_TYPES = (('icp4', '16x16'), ('ic11', '16x16@2x'),
              ('icp5', '32x32'), ('ic12', '32x32@2x'),
              ('ic07', '128x128'), ('ic13', '128x128@2x'),
              ('ic08', '256x256'), ('ic14', '256x256@2x'),
              ('ic09', '512x512'), ('ic10', '512x512@2x'))


def make_icns(iconset: str) -> bytes:
    """An .icns file holding the PNG images of ICONSET (a folder of
    icon_16x16.png, icon_16x16@2x.png ...), as iconutil would make it;
    b'' if there are none."""
    chunks = b''
    for kind, size in ICNS_TYPES:
        path = os.path.join(iconset, f'icon_{size}.png')
        if os.path.isfile(path):
            with open(path, 'rb') as f:
                png = f.read()
            chunks += kind.encode('ascii') + struct.pack('>I', len(png) + 8) \
                + png
    if not chunks:
        return b''
    return b'icns' + struct.pack('>I', len(chunks) + 8) + chunks


def applications_dir():
    return os.path.join(os.path.expanduser('~'), 'Applications')


def app_path(kind):
    return os.path.join(applications_dir(), display_name(kind) + '.app')


def is_ours(app: str) -> bool:
    """Whether APP is an application this script made."""
    try:
        with open(os.path.join(app, 'Contents', 'Info.plist'), 'rb') as f:
            info = plistlib.load(f)
    except (OSError, ValueError, plistlib.InvalidFileException):
        return False
    bundle = str(info.get('CFBundleIdentifier', ''))
    return any(bundle.startswith(b) for b in (BUNDLE_ID,) + OLD_BUNDLE_IDS)


def old_apps() -> list[str]:
    """Applications made under the old name."""
    apps = [os.path.join(applications_dir(), f'{OLD_NAME} ({kind}).app')
            for kind, _, _ in PROGRAMS]
    return [app for app in apps if os.path.isdir(app) and is_ours(app)]


def write_script(path: str, text: str):
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)
    os.chmod(path, 0o755)


def make_app(kind: str, program: str, terminal: bool, icns: bytes) -> str:
    """APP.app/Contents/{Info.plist, MacOS/<launcher>, Resources/...}.  The
    launcher runs the program, or, for the command line, opens it in
    Terminal (with a .command file)."""
    app = app_path(kind)
    if os.path.exists(app):
        if not is_ours(app):
            raise OSError(f'{app} exists and was not made by '
                          'words_install.py; move it away first')
        shutil.rmtree(app)
    contents = os.path.join(app, 'Contents')
    macos = os.path.join(contents, 'MacOS')
    resources = os.path.join(contents, 'Resources')
    os.makedirs(macos)
    os.makedirs(resources)
    python = shlex.quote(sys.executable)
    script = shlex.quote(os.path.join(HERE, program))
    run = f'exec {python} {script}\n'
    launcher = os.path.join(macos, APP_ID)
    if terminal:
        write_script(os.path.join(resources, 'run.command'),
                     f'#!/bin/sh\ncd {shlex.quote(HERE)}\nclear\n{run}')
        write_script(launcher, '#!/bin/sh\nexec open -a Terminal '
                               '"$(dirname "$0")/../Resources/run.command"\n')
    else:
        write_script(launcher, f'#!/bin/sh\ncd {shlex.quote(HERE)}\n{run}')
    info = {
        'CFBundleName': display_name(kind),
        'CFBundleDisplayName': display_name(kind),
        'CFBundleIdentifier': BUNDLE_ID + '.' + kind.lower(),
        'CFBundleExecutable': APP_ID,
        'CFBundlePackageType': 'APPL',
        'CFBundleShortVersionString': VERSION,
        'CFBundleVersion': VERSION,
        'CFBundleInfoDictionaryVersion': '6.0',
        'LSApplicationCategoryType': 'public.app-category.education',
        'NSHighResolutionCapable': True,
    }
    if icns:
        with open(os.path.join(resources, APP_ID + '.icns'), 'wb') as f:
            f.write(icns)
        info['CFBundleIconFile'] = APP_ID
    with open(os.path.join(contents, 'Info.plist'), 'wb') as f:
        plistlib.dump(info, f)
    return app


def install_macos(only_gui: bool = False) -> list[str]:
    for app in old_apps():
        shutil.rmtree(app)
    for kind, _, _ in left_out(only_gui):
        if os.path.isdir(app_path(kind)) and is_ours(app_path(kind)):
            shutil.rmtree(app_path(kind))
    icns = make_icns(ICONSET)
    os.makedirs(applications_dir(), exist_ok=True)
    apps = [make_app(kind, program, terminal, icns)
            for kind, program, terminal in programs(only_gui)]
    for app in apps:
        os.utime(app)                   # (para que Finder muestre el icono)
    return apps


def uninstall_macos() -> list[str]:
    removed = []
    for kind, _, _ in PROGRAMS:
        app = app_path(kind)
        if os.path.isdir(app) and is_ours(app):
            shutil.rmtree(app)
            removed.append(app)
    for app in old_apps():
        shutil.rmtree(app)
        removed.append(app)
    return removed


# ---------------------------------------------------------------------------

def system(platform=None) -> str:
    platform = platform or sys.platform
    if platform == 'win32':
        return 'windows'
    if platform == 'darwin':
        return 'macos'
    return 'linux'


def install(only_gui: bool = False) -> list[str]:
    return {'linux': install_linux, 'windows': install_windows,
            'macos': install_macos}[system()](only_gui)


def uninstall() -> list[str]:
    return {'linux': uninstall_linux, 'windows': uninstall_windows,
            'macos': uninstall_macos}[system()]()


WHERE = {'linux': N_('the applications menu'),
         'windows': N_('the Start menu'),
         'macos': N_('Applications (in your home folder)')}


def main(argv=None):
    interface.use_configured()
    interface.translate_argparse()
    parser = argparse.ArgumentParser(
        prog='words_install.py',
        description=tr('Add py-words to the applications menu, or remove '
                       'it.'))
    group = parser.add_mutually_exclusive_group()
    group.add_argument('--only-gui', action='store_true',
                       help=tr('add only the entry of the window (and '
                               'remove the others, if they are there)'))
    group.add_argument('--uninstall', action='store_true',
                       help=tr('remove what was added'))
    args = parser.parse_args(argv)
    where = tr(WHERE[system()])
    try:
        if args.uninstall:
            removed = uninstall()
            print(tr('Removed py-words from {where}.', where=where)
                  if removed else tr('There was nothing to remove.'))
            return
        paths = install(args.only_gui)
    except OSError as e:
        sys.exit(f'words_install.py: {e}')
    print(tr('Added py-words to {where}:', where=where))
    for path in paths:
        print('  ' + path)
    print(tr('If you move this folder, run this again.'))


if __name__ == '__main__':
    main()
