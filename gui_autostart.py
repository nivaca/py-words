"""Empezar con la sesión (Ajustes de la ventana): py-words arranca cuando
el usuario entra en la sesión, en la bandeja y sin ventana (words_gui.py
--background), de modo que la primera búsqueda del día se abre al
instante, como las demás mientras corre en segundo plano (véase
gui_tray.py).  Como en py-pdftools, es la manera del propio escritorio de
arrancar un programa con la sesión: un archivo .desktop en la carpeta
autostart (Linux y similares, XDG), un valor en la clave Run del registro
del usuario (Windows), un agente de launchd (macOS).
"""

from __future__ import annotations

import os
import shlex
import subprocess
import sys
from pathlib import Path

APP = 'py-words'
#  The user's own key of the registry: HKEY_CURRENT_USER (the tests use
#  another one)
RUN_KEY = r'Software\Microsoft\Windows\CurrentVersion\Run'
AGENT = 'io.github.nivaca.py-words'
HERE = Path(__file__).resolve().parent


def _windows() -> bool:
    return os.name == 'nt'


def _python() -> list[str]:
    """This Python, with the options it was started with that keep other
    packages out (-s of the RPM and the .deb: a PySide6 of pip --user in
    ~/.local makes the window crash)."""
    #  -I lo incluye todo; si no, -s, -P y -E una a una
    if sys.flags.isolated:
        return [sys.executable, '-I']
    options = ''.join(flag for flag, on in (
        ('s', sys.flags.no_user_site), ('P', sys.flags.safe_path),
        ('E', sys.flags.ignore_environment)) if on)
    python = Path(sys.executable)
    if _windows() and (python.parent / 'pythonw.exe').is_file():
        python = python.parent / 'pythonw.exe'  # (sin consola abierta)
    return [str(python)] + ([f'-{options}'] if options else [])


def command() -> list[str]:
    """What starts the window: the Flatpak or the AppImage that runs now,
    if it is one, or else this Python with words_gui.py."""
    from gui_tray import flatpak
    #  Desde la sesión, fuera de la caja del Flatpak: flatpak run
    if flatpak():
        return ['flatpak', 'run', flatpak(), 'gui']
    if os.environ.get('APPIMAGE'):
        return [os.environ['APPIMAGE'], 'gui']
    return _python() + [str(HERE / 'words_gui.py')]


def entry() -> Path:
    """The file that makes the desktop start py-words at login (not on
    Windows: see RUN_KEY)."""
    if sys.platform == 'darwin':
        return Path.home() / 'Library' / 'LaunchAgents' / f'{AGENT}.plist'
    from gui_tray import flatpak
    #  (en el Flatpak, XDG_CONFIG_HOME es la carpeta de la caja: la del
    #  escritorio es ~/.config, que el manifiesto deja escribir)
    base = None if flatpak() else os.environ.get('XDG_CONFIG_HOME')
    return Path(base or Path.home() / '.config') / 'autostart' / \
        f'{APP}.desktop'


def _run_value() -> str | None:
    """What the key Run says to start, for py-words; None if nothing."""
    import winreg
    try:
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, RUN_KEY) as key:
            return str(winreg.QueryValueEx(key, APP)[0])
    except OSError:             # (ni la clave ni el valor)
        return None


def enabled() -> bool:
    """Whether py-words starts at login."""
    if _windows():
        return _run_value() is not None
    return entry().is_file()


def contents(args: list[str]) -> str:
    """The file of entry() that starts ARGS."""
    if sys.platform == 'darwin':
        from xml.sax.saxutils import escape
        #  (una ruta con & o < rompería el XML)
        items = ''.join(f'\n    <string>{escape(a)}</string>' for a in args)
        return ('<?xml version="1.0" encoding="UTF-8"?>\n'
                '<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" '
                '"http://www.apple.com/DTDs/PropertyList-1.0.dtd">\n'
                '<plist version="1.0">\n<dict>\n  <key>Label</key>\n'
                f'  <string>{AGENT}</string>\n'
                f'  <key>ProgramArguments</key>\n  <array>{items}\n'
                '  </array>\n  <key>RunAtLoad</key>\n  <true/>\n</dict>\n'
                '</plist>\n')
    from gui_tray import flatpak
    #  (el icono del Flatpak lleva su ID)
    icon = flatpak() or APP
    return ('[Desktop Entry]\nType=Application\nName=py-words\n'
            'Comment=py-words in the background, to open its window at '
            'once\n'
            f'Exec={shlex.join(args)}\nIcon={icon}\nTerminal=false\n'
            'NoDisplay=true\nX-GNOME-Autostart-enabled=true\n')


def enable(on: bool) -> str:
    """Starts py-words at login (ON), or not.  Returns the file written or
    removed (on Windows, the value of the registry); OSError if it
    cannot."""
    args = command() + ['--background']
    if _windows():
        import winreg
        if on:
            with winreg.CreateKey(winreg.HKEY_CURRENT_USER, RUN_KEY) as key:
                winreg.SetValueEx(key, APP, 0, winreg.REG_SZ,
                                  subprocess.list2cmdline(args))
        elif _run_value() is not None:
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, RUN_KEY, 0,
                                winreg.KEY_SET_VALUE) as key:
                winreg.DeleteValue(key, APP)
        return f'HKEY_CURRENT_USER\\{RUN_KEY}\\{APP}'
    path = entry()
    if on:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(contents(args), encoding='utf-8')
    else:
        path.unlink(missing_ok=True)
    return str(path)
