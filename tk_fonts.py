"""(Tk, para las ventanas de reserva: words_gui_tk.py y
words_edit_gui_tk.py.) Las fuentes de las ventanas, que el usuario puede
cambiar.

Ctrl y + o - agrandan o achican todo el texto, Ctrl y 0 vuelve a las
fuentes habituales (Command en lugar de Ctrl en macOS), y el diálogo
"Fuente…" ("Font…") elige las fuentes y sus tamaños.  La elección se
guarda para la próxima vez en la sección [fonts] del archivo de
configuración (véase config.py).

Cada widget usa una fuente con nombre de Tk, así que un cambio llega a la
vez a todas las ventanas abiertas.  Hay tres clases de texto:

* los resultados (y la salida de "probar una palabra" del editor), en
  TEXT, que debe ser una fuente de ancho fijo, pues las formas se
  disponen en columnas;
* el texto propio de las ventanas (etiquetas, botones, listas, cuadros),
  en las fuentes estándar de Tk (TkDefaultFont ...), cuya familia y
  tamaño cambian juntos;
* el cuadro donde se escriben las palabras, en ENTRY, un poco más grande
  que el resto.
"""

import os
import re
import subprocess
import sys
import tkinter as tk
from tkinter import font, ttk
from xml.sax.saxutils import escape

import config
from interface import tr

#  La fuente de ancho fijo habitual: la primera de estas que esté
#  instalada
MONOSPACE = ('DejaVu Sans Mono', 'Liberation Mono', 'Noto Sans Mono',
             'Menlo', 'Consolas', 'Courier New', 'Courier')
TEXT_SIZE = 11
ENTRY_EXTRA = 2         # el cuadro de escritura, tantos puntos más grande
MIN_SIZE, MAX_SIZE = 6, 40

#  Tk's standard fonts, which ttk widgets, lists and menus use
UI_FONTS = ('TkDefaultFont', 'TkTextFont', 'TkMenuFont', 'TkHeadingFont',
            'TkCaptionFont', 'TkSmallCaptionFont', 'TkIconFont',
            'TkTooltipFont')

KEYS = ('text_family', 'text_size', 'ui_family', 'ui_size')


def _size(font_name: str) -> int:
    """The size in points of a named font (Tk gives pixels as negative
    numbers; they are close enough)."""
    return abs(font.nametofont(font_name).actual()['size']) or 10


def _clamp(size: int) -> int:
    return max(MIN_SIZE, min(MAX_SIZE, size))


#  La escala de Tk (píxeles por punto) a 96 DPI, para la que están
#  hechos los tamaños por omisión de las ventanas, en píxeles
BASE_SCALING = 96 / 72


def _x_resources(root) -> str:
    '''The X resources of ROOT's display (what xrdb -query shows), read
    with libX11 or else xrdb; empty if neither works.  ROOT may also be
    the name of the display, before Tk is started.'''
    display_name = root if isinstance(root, str) else root.winfo_screen()
    try:
        import ctypes
        import ctypes.util
        x11 = ctypes.CDLL(ctypes.util.find_library('X11') or 'libX11.so.6')
        x11.XOpenDisplay.argtypes = [ctypes.c_char_p]
        x11.XOpenDisplay.restype = ctypes.c_void_p
        x11.XResourceManagerString.argtypes = [ctypes.c_void_p]
        x11.XResourceManagerString.restype = ctypes.c_char_p
        x11.XCloseDisplay.argtypes = [ctypes.c_void_p]
        display = x11.XOpenDisplay(display_name.encode())
        if display:
            try:
                return (x11.XResourceManagerString(display)
                        or b'').decode('latin-1')
            finally:
                x11.XCloseDisplay(display)
    except (OSError, AttributeError, ValueError):
        pass
    try:
        return subprocess.run(['xrdb', '-query'], capture_output=True,
                              text=True, timeout=2).stdout
    except (OSError, subprocess.SubprocessError):
        return ''


def _xft_dpi(resources: str) -> float | None:
    '''The DPI the desktop asks for in the resource Xft.dpi (192 at
    200%).'''
    m = re.search(r'^Xft\.dpi:\s*([0-9]+(?:\.[0-9]+)?)\s*$', resources, re.M)
    return float(m[1]) if m and 48 <= float(m[1]) <= 960 else None


def fit_fontconfig():
    '''Makes fontconfig draw the fonts at the desktop's DPI, before Tk is
    started.  Tk 9 gives its sizes in points to fontconfig, which turns
    them into pixels at its own DPI: that of Xft.dpi, unless a rule in the
    configuration of fontconfig fixes one (as <edit name="dpi"> 96 in
    ~/.config/fontconfig/fonts.conf, which some desktop settings write).
    On a hi-res display at 200% the text was then drawn at 100%, half as
    large as everything else.  So fontconfig is given a configuration that
    loads the usual one, the user's rules included, and then sets the DPI
    to Xft.dpi; without such a rule this changes nothing.  Returns a
    function that undoes the change of the environment, to be called once
    Tk has started (so that a browser started later gets the usual one).'''
    def nothing():
        pass
    display = os.environ.get('DISPLAY')
    if sys.platform in ('win32', 'darwin') or not display:
        return nothing
    dpi = _xft_dpi(_x_resources(display))
    if dpi is None:
        return nothing
    old = os.environ.get('FONTCONFIG_FILE')
    #  (un archivo relativo se busca donde fontconfig guarda los suyos)
    usual = escape(old or 'fonts.conf')
    text = ('<?xml version="1.0"?>\n'
            '<!DOCTYPE fontconfig SYSTEM "urn:fontconfig:fonts.dtd">\n'
            '<!-- Written by py-words: the usual configuration, with the DPI\n'
            '     of the desktop (Xft.dpi). -->\n'
            '<fontconfig>\n'
            f'  <include ignore_missing="no">{usual}</include>\n'
            '  <match target="pattern">\n'
            f'    <edit name="dpi" mode="assign"><double>{dpi:g}</double></edit>\n'
            '  </match>\n'
            '</fontconfig>\n')
    base = os.environ.get('XDG_CACHE_HOME') or os.path.expanduser('~/.cache')
    path = os.path.join(base, 'py-words', 'fonts.conf')
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        try:
            with open(path, encoding='utf-8') as f:
                same = f.read() == text
        except OSError:
            same = False
        if not same:
            with open(path, 'w', encoding='utf-8') as f:
                f.write(text)
    except OSError:
        return nothing
    os.environ['FONTCONFIG_FILE'] = path

    def undo():
        if old is None:
            os.environ.pop('FONTCONFIG_FILE', None)
        else:
            os.environ['FONTCONFIG_FILE'] = old
    return undo


def start_tk(**options) -> tk.Tk:
    '''A new Tk, with fontconfig at the desktop's DPI (fit_fontconfig).'''
    undo = fit_fontconfig()
    try:
        root = tk.Tk(**options)
        font.nametofont('TkDefaultFont', root).metrics('linespace')  # (fontconfig is read)
        return root
    finally:
        undo()


def fit_scaling(root):
    '''Makes Tk's points as large as the desktop asks.  On X11 (and
    XWayland) Tk 8.6 works its scaling out from the size the X server gives
    the screen, which ignores the desktop's own scaling: Plasma, GNOME and
    others say it in the resource Xft.dpi (192 at 200%), so on a hi-res
    display, with scaling, everything came out very small (the AppImage's
    Tk is 8.6; Tk 9 reads Xft.dpi itself, and this changes nothing).  Done
    once for each Tk (ROOT may be any of its widgets).'''
    root = root._root()             # (una escala por cada Tk)
    if getattr(root, '_py_words_scaled', False):
        return
    root._py_words_scaled = True
    if root.tk.call('tk', 'windowingsystem') != 'x11':
        return
    dpi = _xft_dpi(_x_resources(root))
    if dpi is None:
        return
    scaling = dpi / 72
    if abs(scaling - float(root.tk.call('tk', 'scaling'))) < 0.01:
        return
    root.tk.call('tk', 'scaling', scaling)
    #  Tk 8.6 da sus fuentes estándar en píxeles (-12), que no siguen la
    #  escala: se dan de nuevo en puntos, como a 96 DPI (9)
    for name in font.names(root):
        if name.startswith('Tk'):
            f = font.nametofont(name, root)
            if int(f.cget('size')) < 0:
                f.configure(size=max(1, round(-int(f.cget('size')) / BASE_SCALING)))


def scaled(root, geometry: str) -> str:
    '''GEOMETRY ('WIDTHxHEIGHT', in pixels at 96 DPI) for ROOT's
    scaling.'''
    fit_scaling(root)
    factor = max(1.0, float(root.tk.call('tk', 'scaling')) / BASE_SCALING)
    w, h = (int(n) for n in geometry.split('x'))
    return f'{round(w * factor)}x{round(h * factor)}'


class Fonts:
    """The fonts of one Tk application.  Use `Fonts.of(widget)`, which
    makes them once."""

    @classmethod
    def of(cls, widget) -> 'Fonts':
        root = widget._root()
        fonts = getattr(root, '_py_words_fonts', None)
        if fonts is None:
            fonts = root._py_words_fonts = cls(root)
        return fonts

    def __init__(self, root):
        fit_scaling(root)               # (before any font is measured)
        self.root = root
        installed = set(font.families(root))
        text_family = next((f for f in MONOSPACE if f in installed),
                           font.nametofont('TkFixedFont').actual()['family'])
        ui_size = _size('TkDefaultFont')
        self.defaults = {
            'text_family': text_family, 'text_size': TEXT_SIZE,
            'ui_family': font.nametofont('TkDefaultFont').actual()['family'],
            'ui_size': ui_size}
        #  cuánto más grande o más pequeña que TkDefaultFont es cada fuente
        #  estándar, lo que se conserva cuando cambia el tamaño
        self.ui_offsets = {name: _size(name) - ui_size for name in UI_FONTS}
        self.values = dict(self.defaults)
        self.values.update(self.load())
        self.text = font.Font(root, name='PyWordsText', exists=False)
        self.entry = font.Font(root, name='PyWordsEntry', exists=False)
        self.bold = font.Font(root, name='PyWordsBold', exists=False,
                              weight='bold')
        self._fixed_families = None
        self.apply()
        mod = 'Command' if sys.platform == 'darwin' else 'Control'
        for keys, step in ((('plus', 'equal', 'KP_Add'), 1),
                           (('minus', 'KP_Subtract'), -1),
                           (('0', 'KP_0'), 0)):
            for key in keys:
                root.bind_all(f'<{mod}-{key}>',
                              lambda e, step=step: self.key(step))

    # Ajustes ------------------------------------------------------------

    def load(self) -> dict:
        """The saved choices that are still usable."""
        saved = config.section('fonts')
        out = {}
        for key in KEYS:
            value = saved.get(key)
            if key.endswith('size') and isinstance(value, int) and \
                    not isinstance(value, bool):
                out[key] = _clamp(value)
            elif key.endswith('family') and isinstance(value, str) and value:
                out[key] = value
        return out

    def save(self):
        """Keeps the choices that differ from the usual ones."""
        changed = {k: v for k, v in self.values.items()
                   if v != self.defaults[k]}
        if not changed and not config.section('fonts'):
            return                      # (nothing to write, or to remove)
        try:
            config.update('fonts', changed)
        except (OSError, config.ConfigError):
            pass                        # (entonces duran esta sesión)

    # Cambios --------------------------------------------------------------

    def apply(self):
        v = self.values
        self.text.configure(family=v['text_family'], size=v['text_size'])
        self.entry.configure(family=v['ui_family'],
                             size=_clamp(v['ui_size'] + ENTRY_EXTRA))
        self.bold.configure(family=v['ui_family'],
                            size=_clamp(v['ui_size'] + 1))
        for name, offset in self.ui_offsets.items():
            font.nametofont(name).configure(
                family=v['ui_family'], size=_clamp(v['ui_size'] + offset))
        #  (para las ventanas que se ajustan a su texto)
        self.root.event_generate('<<FontsChanged>>', when='tail')

    def set(self, **values):
        """Changes some of the fonts (the keys of KEYS), and keeps it."""
        for key, value in values.items():
            self.values[key] = _clamp(value) if key.endswith('size') \
                else value
        self.apply()
        self.save()

    def zoom(self, step: int):
        """All the text STEP points larger (or smaller)."""
        self.set(text_size=self.values['text_size'] + step,
                 ui_size=self.values['ui_size'] + step)

    def reset(self):
        self.set(**self.defaults)

    def key(self, step: int):
        if step:
            self.zoom(step)
        else:
            self.reset()
        return 'break'

    def fixed_families(self) -> list[str]:
        """The installed fixed-width fonts (found once: it takes a moment)."""
        if self._fixed_families is None:
            found = set()
            for family in font.families(self.root):
                if family.startswith('@'):      # (Windows: vertical text)
                    continue
                f = font.Font(self.root, family=family, size=10)
                if f.metrics('fixed'):
                    found.add(family)
            found.add(self.values['text_family'])
            self._fixed_families = sorted(found, key=str.casefold)
        return self._fixed_families

    def all_families(self) -> list[str]:
        return sorted({f for f in font.families(self.root)
                       if not f.startswith('@')}, key=str.casefold)

    # El diálogo -----------------------------------------------------------

    def dialog(self, parent):
        """A window to choose the fonts; changes show at once."""
        top = parent.winfo_toplevel()
        top.config(cursor='watch')
        top.update_idletasks()
        fixed = self.fixed_families()
        top.config(cursor='')
        win = tk.Toplevel(parent)
        win.title(tr('Fonts'))
        win.transient(top)
        frame = ttk.Frame(win, padding=14)
        frame.pack(fill='both', expand=True)
        rows = ((tr('Results (fixed-width)'), 'text_family', 'text_size',
                 fixed),
                (tr('Window'), 'ui_family', 'ui_size', self.all_families()))
        variables = {}
        for row, (label, family_key, size_key, families) in enumerate(rows):
            ttk.Label(frame, text=label).grid(row=row, column=0, sticky='w',
                                              padx=(0, 10), pady=4)
            family = tk.StringVar(value=self.values[family_key])
            ttk.Combobox(frame, textvariable=family, values=families,
                         state='readonly', width=28).grid(
                             row=row, column=1, sticky='w', pady=4)
            size = tk.StringVar(value=str(self.values[size_key]))
            ttk.Spinbox(frame, textvariable=size, from_=MIN_SIZE,
                        to=MAX_SIZE, width=4).grid(row=row, column=2,
                                                   sticky='w', padx=(8, 0))
            variables[family_key] = family
            variables[size_key] = size

        sample = tk.Text(frame, height=3, width=44, font=self.text,
                         relief='flat', background=frame.winfo_toplevel()
                         .cget('background'))
        sample.insert('1.0', 'amicus, amici  ' + tr('noun, 2nd declension')
                      + '\n  amic-orum      ' + tr('genitive plural'))
        sample.config(state='disabled')
        sample.grid(row=2, column=0, columnspan=3, sticky='we', pady=(10, 0))
        mod = 'Command' if sys.platform == 'darwin' else 'Ctrl'
        ttk.Label(frame, text=tr('{key} and + or − change all the sizes; '
                                 '{key} and 0 brings back the usual fonts.',
                                 key=mod),
                  style='Muted.TLabel').grid(row=3, column=0, columnspan=3,
                                          sticky='w', pady=(8, 0))

        updating = []

        def changed(*_):
            if updating:
                return
            new = {}
            for key, var in variables.items():
                value = var.get().strip()
                if key.endswith('size'):
                    if not value.isdigit():
                        return
                    new[key] = int(value)
                elif value:
                    new[key] = value
            self.set(**new)

        def refresh():
            """Shows the current values (after a reset or a zoom)."""
            updating.append(1)
            for key, var in variables.items():
                var.set(str(self.values[key]))
            updating.clear()

        for var in variables.values():
            var.trace_add('write', changed)

        buttons = ttk.Frame(frame, padding=(0, 12, 0, 0))
        buttons.grid(row=4, column=0, columnspan=3, sticky='we')
        close = ttk.Button(buttons, text=tr('Close'), command=win.destroy)
        close.pack(side='right')
        ttk.Button(buttons, text=tr('Usual fonts'),
                   command=lambda: (self.reset(), refresh())).pack(
                       side='right', padx=(0, 6))
        win.bind('<Escape>', lambda e: win.destroy())
        close.focus_set()
        win.resizable(False, False)     # (once its contents are in)
        win.refresh = refresh           # (para las pruebas)
        win.variables = variables
        return win
