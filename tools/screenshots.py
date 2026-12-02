#!/usr/bin/env python3
"""Toma las capturas de pantalla del README: los cuatro programas (la línea
de comandos, la ventana, la terminal en pantalla completa y la página web),
cada uno en inglés, en español y en latín, buscando la misma palabra.

    python3 tools/screenshots.py [-o FOLDER] [--only cli,gui,tui,web]
                                 [--langs en,es,la] [--word perspicio]
                                 [--scale 2]

Escribe FOLDER/KIND_LANG.png (por omisión en docs/img/, de donde las toman
los README), a SCALE veces el tamaño de la pantalla (2 por omisión, nítidas
en pantallas de alta resolución).  Cada programa corre con ajustes propios,
en una carpeta temporal, para no tocar los ajustes ni el historial del
usuario:

* la ventana (words_gui.py) en modo oscuro, como en el README, abierta
  fuera de la vista (la plataforma "offscreen" de Qt, a la escala pedida)
  y tomada por Qt mismo: nunca se toma la pantalla;
* la página web (words_web.py) desde su servidor, en modo claro, tomada
  por Chrome sin ventana (--headless --screenshot);
* la línea de comandos (words.py, interactiva) y la terminal en pantalla
  completa (words_tui.py) en una terminal tmux oculta de tamaño fijo; lo
  que muestra, con sus colores, se escribe como una página web con aspecto
  de terminal, y Chrome la toma como la otra.

Requiere Linux con PySide6, ImageMagick, tmux y Google Chrome (o
Chromium); el programa mismo no necesita más que PySide6.
"""

import argparse
import html
import math
import os
import re
import shutil
import socket
import subprocess
import sys
import tempfile
import time
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, 'data')
KINDS = ('cli', 'gui', 'tui', 'web')

#  El tamaño de las terminales ocultas (columnas, líneas), de la ventana y
#  de la página web (píxeles, antes de la escala)
TERMINAL = {'cli': (110, 22), 'tui': (100, 30)}
WINDOW = (1000, 620)
PAGE = (1000, 840)                      # (down to the footer)
SCALE = 2

#  Los colores de la terminal dibujada: los de Breeze de Konsole, su
#  esquema habitual (fondo, texto y luego los 16 colores de los códigos
#  ANSI)
BACKGROUND, FOREGROUND = '#232627', '#fcfcfc'
ANSI = ['#232627', '#ed1515', '#11d116', '#f67400', '#1d99f3', '#9b59b6',
        '#1abc9c', '#fcfcfc', '#7f8c8d', '#c0392b', '#1cdc9a', '#fdbc4b',
        '#3daee9', '#8e44ad', '#16a085', '#ffffff']
FONTS = ('Hack', 'DejaVu Sans Mono', 'Liberation Mono', 'monospace')
#  Las letras de la terminal (píxeles, antes de la escala), el ancho de
#  una (el de estas fuentes, un poco más) y el espacio alrededor del texto
FONT_SIZE, CHAR_WIDTH, LINE_HEIGHT, MARGIN = 15, 0.61, 1.3, 12


def say(text: str):
    print(text, flush=True)


# ---------------------------------------------------------------------------
#  Ajustes propios para cada programa

def settings_folder(lang: str, dark: bool) -> str:
    """A temporary folder with a configuration file: the interface and the
    meanings in LANG (the meanings in English if there are none in LANG,
    as in Latin), dark or light."""
    folder = tempfile.mkdtemp(prefix=f'py-words-shot-{lang}-')
    #  los significados solo existen en los idiomas de data/languages/
    meanings = lang if os.path.exists(os.path.join(
        ROOT, 'data', 'languages', f'{lang}.xml')) else 'en'
    with open(os.path.join(folder, 'config.toml'), 'w',
              encoding='utf-8') as f:
        f.write(f'[parameters]\nlanguage = "{meanings}"\n'
                f'interface = "{lang}"\n'
                f'\n[appearance]\ndark_mode = {str(dark).lower()}\n')
    return folder


def environment(folder: str) -> dict:
    env = dict(os.environ)
    env['PY_WORDS_CONFIG'] = folder
    env['PY_WORDS_HISTORY'] = os.path.join(folder, 'history')
    env['PYTHONDONTWRITEBYTECODE'] = '1'
    return env


# ---------------------------------------------------------------------------
#  La ventana

def gui(lang: str, word: str, out: str, scale: float):
    """The window, in a process of its own (with its settings), out of
    sight."""
    folder = settings_folder(lang, dark=True)
    env = environment(folder)
    env['QT_QPA_PLATFORM'] = 'offscreen'
    env['QT_SCALE_FACTOR'] = f'{scale:g}'
    #  (sin los PySide6 de pip en ~/.local, que pueden tapar los del sistema)
    env['PYTHONNOUSERSITE'] = '1'
    subprocess.run([sys.executable, os.path.abspath(__file__), '--child-gui',
                    word, out], env=env, check=True)
    shutil.rmtree(folder, ignore_errors=True)


def gui_child(word: str, out: str):
    sys.path.insert(0, ROOT)
    import interface
    interface.use_configured()
    import words_gui
    from gui_theme import application
    from PySide6.QtWidgets import QApplication
    app = application(sys.argv[:1])
    words_gui.translate_qt(interface.code())
    window = words_gui.App(DATA)
    window.resize(*WINDOW)
    window.show()

    def wait(ready, seconds=60):
        end = time.time() + seconds
        while time.time() < end:
            app.processEvents()
            if ready():
                return
            time.sleep(0.03)
        raise SystemExit('the window did not get ready')
    wait(lambda: window.session is not None and not window.busy)
    window.look_up(word)
    wait(lambda: not window.busy and
         window.results.plain_text().split('\n', 1)[0].strip() == word)
    window.results.setFocus()
    for _ in range(20):                 # (all drawn)
        app.processEvents()
        time.sleep(0.03)
    #  (sin la palabra seleccionada en el cuadro de búsqueda)
    line = window.entry.lineEdit()
    line.deselect()
    line.setCursorPosition(len(line.text()))
    app.processEvents()
    #  (with the menu bar: it is part of the window in Qt)
    if not window.grab().save(out):
        raise SystemExit(f'could not write {out}')
    window.close()
    QApplication.processEvents()


def magick() -> str:
    """ImageMagick's command for putting images together."""
    return 'magick' if shutil.which('magick') else 'convert'


# ---------------------------------------------------------------------------
#  La página web

def free_port() -> int:
    with socket.socket() as s:
        s.bind(('127.0.0.1', 0))
        return s.getsockname()[1]


def chrome() -> str:
    for name in ('google-chrome', 'chromium-browser', 'chromium'):
        if shutil.which(name):
            return name
    raise SystemExit('Chrome or Chromium is needed for the web page')


def shoot(url: str, size: tuple[int, int], out: str, scale: float,
          folder: str):
    """The page at URL, of SIZE (pixels before the scale), as an image."""
    width, height = size
    subprocess.run(
        [chrome(), '--headless=new', '--disable-gpu', '--hide-scrollbars',
         f'--window-size={width},{height}', f'--screenshot={out}',
         f'--force-device-scale-factor={scale:g}',
         f'--user-data-dir={os.path.join(folder, "chrome")}',
         '--force-prefers-reduced-motion', url],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        timeout=120)


def web(lang: str, word: str, out: str, scale: float):
    folder = settings_folder(lang, dark=False)
    port = free_port()
    server = subprocess.Popen(
        [sys.executable, os.path.join(ROOT, 'words_web.py'), '--no-browser',
         '--port', str(port)], env=environment(folder),
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        url = f'http://127.0.0.1:{port}/'
        end = time.time() + 60
        while True:
            try:
                urllib.request.urlopen(url, timeout=2).read()
                break
            except OSError:
                if time.time() > end or server.poll() is not None:
                    raise SystemExit('the web server did not start')
                time.sleep(0.3)
        shoot(f'{url}?{urllib.parse.urlencode({"q": word})}', PAGE, out,
              scale, folder)
    finally:
        server.terminate()
        server.wait()
        shutil.rmtree(folder, ignore_errors=True)


# ---------------------------------------------------------------------------
#  Las terminales: tmux, y luego la pantalla como página web

class Tmux:
    """A hidden terminal of a size of its own, on a server of its own."""

    def __init__(self, columns: int, lines: int, command: list[str],
                 env: dict):
        self.socket = f'py-words-shots-{os.getpid()}'
        settings = {k: env[k] for k in ('PY_WORDS_CONFIG',
                                         'PY_WORDS_HISTORY',
                                         'PYTHONDONTWRITEBYTECODE')}
        self.run('-f', '/dev/null', 'new-session', '-d', '-s', 'shot',
                 '-x', str(columns), '-y', str(lines),
                 *[a for k, v in settings.items() for a in ('-e', f'{k}={v}')],
                 ' '.join(map(_quoted, command)))
        self.run('set-option', '-g', 'status', 'off')

    def run(self, *args) -> str:
        return subprocess.run(['tmux', '-L', self.socket, *args],
                              capture_output=True, text=True,
                              check=True).stdout

    def keys(self, *keys):
        self.run('send-keys', '-t', 'shot', *keys)

    def screen(self, colours: bool = False) -> str:
        return self.run('capture-pane', '-p', '-t', 'shot',
                        *(['-e'] if colours else []))

    def wait_for(self, text: str, seconds: float = 60):
        end = time.time() + seconds
        while text not in self.screen():
            if time.time() > end:
                raise SystemExit(f'did not see "{text}" in the terminal')
            time.sleep(0.2)
        time.sleep(0.5)                 # (the rest drawn too)

    def close(self):
        subprocess.run(['tmux', '-L', self.socket, 'kill-server'],
                       capture_output=True)


def _quoted(arg: str) -> str:
    return "'" + arg.replace("'", "'\\''") + "'"


def cli(lang: str, word: str, out: str, scale: float):
    folder = settings_folder(lang, dark=False)
    columns, lines = TERMINAL['cli']
    term = Tmux(columns, lines, [sys.executable,
                                 os.path.join(ROOT, 'words.py')],
                environment(folder))
    try:
        term.wait_for('=>')             # (tmux omite el último espacio)
        term.keys(word, 'Enter')
        end = time.time() + 60
        while not (term.screen().rstrip().endswith('\n=>') and
                   term.screen().count('=>') >= 2):     # (all shown)
            if time.time() > end:
                raise SystemExit('the results did not come')
            time.sleep(0.2)
        #  (from the welcome text on: the lines before it only say which
        #  settings are used, here a temporary folder)
        lines = term.screen(colours=True).split('\n')
        start = next((i for i, line in enumerate(lines) if '~E' in line), 0)
        draw('\n'.join(lines[start:]), columns, out, scale, folder)
    finally:
        term.close()
        shutil.rmtree(folder, ignore_errors=True)


def tui(lang: str, word: str, out: str, scale: float):
    folder = settings_folder(lang, dark=False)
    columns, lines = TERMINAL['tui']
    term = Tmux(columns, lines, [sys.executable,
                                 os.path.join(ROOT, 'words_tui.py')],
                environment(folder))
    try:
        term.wait_for('F10')            # (las teclas, en la última línea)
        term.keys(word, 'Enter')
        term.wait_for('-')              # (stem-ending, in the results)
        time.sleep(1)
        draw(term.screen(colours=True), columns, out, scale, folder)
    finally:
        term.close()
        shutil.rmtree(folder, ignore_errors=True)


SGR = re.compile(r'\x1b\[([0-9;]*)m')


def styled(text: str) -> list[tuple[str, tuple]]:
    """TEXT (with ANSI codes) as (piece, (foreground, background, bold))."""
    out = []
    fg, bg, bold, reverse = None, None, False, False
    at = 0
    for m in SGR.finditer(text):
        if m.start() > at:
            out.append((text[at:m.start()], _style(fg, bg, bold, reverse)))
        at = m.end()
        codes = [int(c) if c else 0 for c in m.group(1).split(';')]
        i = 0
        while i < len(codes):
            c = codes[i]
            if c == 0:
                fg, bg, bold, reverse = None, None, False, False
            elif c == 1:
                bold = True
            elif c == 22:
                bold = False
            elif c == 7:
                reverse = True
            elif c == 27:
                reverse = False
            elif 30 <= c <= 37 or 90 <= c <= 97:
                fg = ANSI[c - 30 if c < 90 else c - 82]
            elif 40 <= c <= 47 or 100 <= c <= 107:
                bg = ANSI[c - 40 if c < 100 else c - 92]
            elif c == 39:
                fg = None
            elif c == 49:
                bg = None
            elif c in (38, 48) and i + 2 < len(codes) and codes[i + 1] == 5:
                colour = _colour256(codes[i + 2])
                fg, bg = (colour, bg) if c == 38 else (fg, colour)
                i += 2
            elif c in (38, 48) and i + 4 < len(codes) and codes[i + 1] == 2:
                r, g, b = codes[i + 2:i + 5]
                colour = f'#{r:02x}{g:02x}{b:02x}'
                fg, bg = (colour, bg) if c == 38 else (fg, colour)
                i += 4
            i += 1
    out.append((text[at:], _style(fg, bg, bold, reverse)))
    return out


def _style(fg, bg, bold, reverse) -> tuple:
    fg, bg = fg or FOREGROUND, bg or BACKGROUND
    if reverse:
        fg, bg = bg, fg
    return fg, bg, bold


def _colour256(n: int) -> str:
    if n < 16:
        return ANSI[n]
    if n >= 232:
        v = 8 + (n - 232) * 10
        return f'#{v:02x}{v:02x}{v:02x}'
    n -= 16
    steps = [0, 95, 135, 175, 215, 255]
    r, g, b = steps[n // 36], steps[n // 6 % 6], steps[n % 6]
    return f'#{r:02x}{g:02x}{b:02x}'


def draw(screen: str, columns: int, out: str, scale: float, folder: str):
    """The screen of a terminal (with its colours) as an image: written as
    a web page, which Chrome takes."""
    lines = screen.rstrip('\n').split('\n')
    body = []
    for line in lines:
        for piece, (fg, bg, bold) in styled(line):
            weight = 'font-weight:bold;' if bold else ''
            body.append(f'<span style="color:{fg};background:{bg};{weight}">'
                        f'{html.escape(piece)}</span>')
        body.append('\n')
    family = ', '.join(f"'{f}'" if f != 'monospace' else f for f in FONTS)
    page = os.path.join(folder, 'terminal.html')
    with open(page, 'w', encoding='utf-8') as f:
        f.write(f'''<!doctype html><meta charset="utf-8"><style>
html, body {{ margin: 0; background: {BACKGROUND}; }}
pre {{ margin: 0; padding: {MARGIN}px; color: {FOREGROUND};
      font: {FONT_SIZE}px/{LINE_HEIGHT} {family}; }}
</style><pre>{''.join(body).rstrip()}</pre>''')
    size = (math.ceil(columns * FONT_SIZE * CHAR_WIDTH) + 2 * MARGIN,
            math.ceil(len(lines) * FONT_SIZE * LINE_HEIGHT) + 2 * MARGIN)
    shoot('file://' + page, size, out, scale, folder)
    #  (el ancho de las letras es solo aproximado: se recorta el espacio que
    #  sobra y se pone el mismo margen alrededor)
    subprocess.run([magick(), out, '-trim', '+repage', '-bordercolor',
                    BACKGROUND, '-border', str(round(MARGIN * scale)), out],
                   check=True)


# ---------------------------------------------------------------------------

TAKE = {'cli': cli, 'gui': gui, 'tui': tui, 'web': web}


def main(argv=None):
    parser = argparse.ArgumentParser(
        description='Take the screenshots of the four programs, in English, '
                    'Spanish and Latin (for the READMEs).')
    parser.add_argument('-o', '--output',
                        default=os.path.join(ROOT, 'docs', 'img'),
                        help='the folder of the images (default: docs/img)')
    parser.add_argument('--only', default=','.join(KINDS),
                        help='which programs: cli,gui,tui,web')
    parser.add_argument('--langs', default='en,es,la',
                        help='which languages (default: en,es,la)')
    parser.add_argument('--word', default='perspicio',
                        help='the word looked up (default: perspicio)')
    parser.add_argument('--scale', type=float, default=SCALE,
                        help='times the size on the screen (default: 2)')
    parser.add_argument('--child-gui', nargs=2, help=argparse.SUPPRESS)
    args = parser.parse_args(argv)
    if args.child_gui:
        gui_child(*args.child_gui)
        return
    kinds = [k for k in args.only.split(',') if k]
    for kind in kinds:
        if kind not in TAKE:
            raise SystemExit(f'unknown program: {kind}')
        if kind in ('cli', 'tui') and not shutil.which('tmux'):
            raise SystemExit('tmux is needed for cli and tui')
    if args.scale <= 0:
        raise SystemExit('the scale must be more than 0')
    os.makedirs(args.output, exist_ok=True)
    for lang in args.langs.split(','):
        for kind in kinds:
            out = os.path.join(args.output, f'{kind}_{lang}.png')
            say(f'{kind} ({lang}) -> {out}')
            TAKE[kind](lang, args.word, out, args.scale)


if __name__ == '__main__':
    main()
