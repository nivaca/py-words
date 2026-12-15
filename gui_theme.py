"""El aspecto claro u oscuro de las ventanas (el diccionario, sus
diálogos y el editor), y lo que comparten: el icono, las preguntas con
botones traducidos y el paso de un hilo de trabajo a la ventana.

Los dos aspectos usan el estilo Fusion de Qt en los colores de la página
web, con los bordes redondeados y un botón principal en el color de
acento; en Windows y macOS el modo claro conserva el estilo propio del
sistema.  La elección se guarda en la sección [appearance] del archivo
de configuración (dark_mode = true o false), la misma que usa la página
web, y cambia a la vez todas las ventanas abiertas: Qt repinta cada widget con la paleta
nueva, y lo que tiene colores propios (los resultados) escucha la señal
`changed`.

Algunos widgets llevan un nombre de objeto que la hoja de estilo usa:
"accent" (el botón principal), "flat" (un botón sin borde), "muted" y
"error" (etiquetas en gris y en rojo) y "results" (los resultados).
"""

from __future__ import annotations

import os
import sys
import tempfile
import threading

from PySide6.QtCore import QObject, QPointF, Qt, Signal
from PySide6.QtGui import QColor, QIcon, QImage, QPainter, QPalette, QPen
from PySide6.QtWidgets import QApplication, QMessageBox, QStyleFactory

import config
from interface import tr

SECTION = 'appearance'

#  Los colores de los dos aspectos, como los de la página web: la ventana
#  es sus paneles, y lo que se escribe o se muestra está en su página
DARK = {
    'background': '#242428', 'foreground': '#e8e6e1',
    'field': '#1b1b1d', 'select': '#8a2c1f', 'select_fg': '#ffffff',
    'muted': '#9a9890', 'error': '#ff8a80', 'border': '#3a3a3e',
    'active': '#34343a', 'disabled': '#6b6a66', 'link': '#e8957f',
    'accent': '#e8957f', 'accent_fg': '#1b1b1d', 'accent_active': '#f0a58f',
    'focus': '#f0a58f',
}
LIGHT = {
    'background': '#f1efe9', 'foreground': '#1d1d1b',
    'field': '#fbfaf7', 'select': '#8a2c1f', 'select_fg': '#ffffff',
    'muted': '#6b6a66', 'error': '#b00020', 'border': '#cfcbc2',
    'active': '#e4e1d9', 'disabled': '#a3a19b', 'link': '#8a2c1f',
    'accent': '#8a2c1f', 'accent_fg': '#fbfaf7', 'accent_active': '#a23a2a',
    'focus': '#c0573f',
}

#  The style sheet of our own look (the colours go in by name)
SHEET = '''
QLineEdit, QComboBox, QSpinBox, QFontComboBox, QPlainTextEdit {
    border: 1px solid %(border)s; border-radius: 6px;
    padding: 4px 8px; background: %(field)s;
    selection-background-color: %(select)s;
    selection-color: %(select_fg)s;
}
QLineEdit:focus, QComboBox:focus, QSpinBox:focus, QPlainTextEdit:focus {
    border-color: %(focus)s;
}
QComboBox QAbstractItemView {
    border: 1px solid %(border)s; background: %(field)s;
    selection-background-color: %(select)s;
    selection-color: %(select_fg)s;
}
QPushButton {
    border: 1px solid %(border)s; border-radius: 6px;
    padding: 5px 14px; background: %(active)s;
}
QPushButton:hover { background: %(border)s; }
QPushButton:focus { border-color: %(focus)s; }
QPushButton:disabled { color: %(disabled)s; }
QPushButton#accent {
    background: %(accent)s; color: %(accent_fg)s;
    border-color: %(accent)s; font-weight: bold; padding: 5px 20px;
}
QPushButton#accent:hover { background: %(accent_active)s; }
QPushButton#accent:disabled {
    background: %(active)s; color: %(disabled)s; border-color: %(border)s;
}
QToolButton#flat {
    border: none; border-radius: 6px; padding: 2px 8px;
    background: transparent;
}
QToolButton#flat:hover { background: %(active)s; }
QToolButton#flat::menu-indicator { image: none; width: 0; }
QTextBrowser, QListWidget {
    border: 1px solid %(border)s; border-radius: 8px;
    background: %(field)s;
}
QTabWidget::pane { border: 1px solid %(border)s; border-radius: 8px; }
QTabBar::tab {
    padding: 6px 14px; border: none; background: transparent;
}
QTabBar::tab:selected {
    background: %(active)s; border-radius: 6px;
}
QCheckBox::indicator, QRadioButton::indicator {
    width: 14px; height: 14px; border: 1px solid %(muted)s;
    background: %(field)s;
}
QCheckBox::indicator { border-radius: 4px; }
QRadioButton::indicator { border-radius: 8px; }
QCheckBox::indicator:checked {
    background: %(accent)s; border-color: %(accent)s; image: url(%(tick)s);
}
QRadioButton::indicator:checked {
    border-color: %(accent)s;
    background: qradialgradient(cx: 0.5, cy: 0.5, radius: 0.5,
        fx: 0.5, fy: 0.5, stop: 0 %(accent)s, stop: 0.45 %(accent)s,
        stop: 0.55 %(field)s, stop: 1 %(field)s);
}
QCheckBox::indicator:disabled, QRadioButton::indicator:disabled {
    border-color: %(border)s; background: %(active)s;
}
QListWidget::item { padding: 3px 4px; }
QListWidget::item:selected {
    background: %(select)s; color: %(select_fg)s;
}
QScrollArea { border: none; background: transparent; }
QScrollArea > QWidget > QWidget { background: transparent; }
QStatusBar { border-top: 1px solid %(border)s; }
QStatusBar::item { border: none; }
QToolTip {
    background: %(field)s; color: %(foreground)s;
    border: 1px solid %(border)s; padding: 4px;
}
'''
#  (also in the system's own look: only the labels' colours)
LABELS = '''
QLabel#muted { color: %(muted)s; }
QLabel#error { color: %(error)s; }
'''


class Theme(QObject):
    """The look of the application.  Use `Theme.of()`, which makes it once
    (and applies the saved choice)."""

    changed = Signal()

    _theme: 'Theme | None' = None

    @classmethod
    def of(cls) -> 'Theme':
        if cls._theme is None:
            cls._theme = cls()
        return cls._theme

    def __init__(self):
        super().__init__()
        app = QApplication.instance()
        self.app = app
        #  (Windows y macOS conservan su estilo propio en el modo claro)
        self.native_style = app.style().name()
        self.native = sys.platform in ('win32', 'darwin')
        self.usual_palette = QPalette(app.palette())
        self.dark = config.section(SECTION).get('dark_mode') is True
        self.apply()

    @property
    def palette(self) -> dict:
        return DARK if self.dark else LIGHT

    def set(self, dark: bool):
        """Changes the look, and keeps the choice."""
        self.dark = bool(dark)
        self.apply()
        try:
            #  (con las demás claves de la sección, como windows)
            config.update(SECTION, {**config.section(SECTION),
                                    'dark_mode': self.dark})
        except (OSError, config.ConfigError):
            pass                        # (then it lasts this session)

    def apply(self):
        p = self.palette
        app = self.app
        if self.native and not self.dark:
            app.setStyle(QStyleFactory.create(self.native_style))
            app.setPalette(self.usual_palette)
            app.setStyleSheet(LABELS % p)
        else:
            app.setStyle(QStyleFactory.create('Fusion'))
            app.setPalette(_palette(p))
            app.setStyleSheet((SHEET + LABELS) % dict(p, tick=_tick(
                p['accent_fg'])))
        self.changed.emit()


def _palette(p: dict) -> QPalette:
    """The palette of Qt in the colours P."""
    pal = QPalette()
    c = {k: QColor(v) for k, v in p.items()}
    for role, colour in (
            (QPalette.Window, c['background']),
            (QPalette.WindowText, c['foreground']),
            (QPalette.Base, c['field']),
            (QPalette.AlternateBase, c['active']),
            (QPalette.Text, c['foreground']),
            (QPalette.Button, c['active']),
            (QPalette.ButtonText, c['foreground']),
            (QPalette.BrightText, c['error']),
            (QPalette.Highlight, c['select']),
            (QPalette.HighlightedText, c['select_fg']),
            (QPalette.Link, c['link']),
            (QPalette.LinkVisited, c['link']),
            (QPalette.PlaceholderText, c['muted']),
            (QPalette.ToolTipBase, c['field']),
            (QPalette.ToolTipText, c['foreground']),
            (QPalette.Light, c['active']),
            (QPalette.Midlight, c['active']),
            (QPalette.Mid, c['border']),
            (QPalette.Dark, c['border']),
            (QPalette.Shadow, c['border'])):
        pal.setColor(role, colour)
    #  (lo seleccionado se ve igual sin el foco: la lista del editor)
    for role in (QPalette.Highlight, QPalette.HighlightedText):
        pal.setColor(QPalette.Inactive, role, pal.color(QPalette.Active,
                                                        role))
    #  lo que no se puede usar, en gris
    for role in (QPalette.WindowText, QPalette.Text, QPalette.ButtonText):
        pal.setColor(QPalette.Disabled, role, c['disabled'])
    return pal


def _tick(colour: str) -> str:
    """The file of the tick of the check boxes, in COLOUR: a PNG drawn
    once in the cache folder (the style sheet can only take a file), with
    one twice as large beside it for screens with scaling (@2x)."""
    from lexicon import cache_dir
    folder = cache_dir() or tempfile.gettempdir()
    path = os.path.join(folder, f'tick-{colour.lstrip("#")}.png')
    for scale, name in ((1, path), (2, path[:-4] + '@2x.png')):
        if os.path.isfile(name):
            continue
        size = 14 * scale
        image = QImage(size, size, QImage.Format_ARGB32)
        image.fill(Qt.transparent)
        painter = QPainter(image)
        painter.setRenderHint(QPainter.Antialiasing)
        pen = QPen(QColor(colour), 2 * scale)
        pen.setCapStyle(Qt.RoundCap)
        pen.setJoinStyle(Qt.RoundJoin)
        painter.setPen(pen)
        #  dos trazos: de la izquierda abajo, y arriba a la derecha
        painter.drawPolyline([QPointF(3 * scale, 7.4 * scale),
                              QPointF(5.6 * scale, 10 * scale),
                              QPointF(11 * scale, 4.4 * scale)])
        painter.end()
        try:
            os.makedirs(folder, exist_ok=True)
        except OSError:
            return ''                   # (then a box filled, without a tick)
        if not image.save(name):
            return ''
    return path.replace(os.sep, '/')


# El icono ---------------------------------------------------------------

#  La clase de la ventana, que los archivos .desktop nombran en
#  StartupWMClass, y la carpeta de sus iconos
WM_CLASS = 'py-words'
ICON_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'icons',
                        'linux', 'icons', 'hicolor')


def icon() -> QIcon:
    """The program's icon, in every size there is (empty if the icons are
    not there)."""
    out = QIcon()
    for size in (16, 32, 48, 128, 256):
        path = os.path.join(ICON_DIR, f'{size}x{size}', 'apps',
                            WM_CLASS + '.png')
        if os.path.isfile(path):
            out.addFile(path)
    return out


def application(argv: list[str] | None = None) -> QApplication:
    """The application of Qt (made once), with the program's name and
    icon."""
    app = QApplication.instance()
    if app is None:
        if sys.platform == 'win32':
            #  para que la barra de tareas muestre el icono de la ventana,
            #  no el de Python
            try:
                import ctypes
                ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(
                    WM_CLASS)
            except (AttributeError, OSError):
                pass
        app = QApplication([sys.argv[0]] + list(argv or []))
        app.setApplicationName(WM_CLASS)
        app.setDesktopFileName(WM_CLASS)
        app.setWindowIcon(icon())
    return app


# Las preguntas ------------------------------------------------------------

def ask(parent, title: str, text: str, cancel: bool = False) -> bool | None:
    """Asks TEXT with the buttons Yes and No (and Cancel, if CANCEL), in
    the language of the interface: True, False, or None for Cancel (or
    Escape)."""
    box = QMessageBox(QMessageBox.Question, title, text, parent=parent)
    yes = box.addButton(tr('Yes'), QMessageBox.YesRole)
    no = box.addButton(tr('No'), QMessageBox.NoRole)
    stay = box.addButton(tr('Cancel'), QMessageBox.RejectRole) \
        if cancel else None
    box.setDefaultButton(yes)
    box.setEscapeButton(stay or no)
    box.exec()
    clicked = box.clickedButton()
    if clicked is yes:
        return True
    if clicked is no:
        return False
    return None


def error(parent, title: str, text: str):
    """TEXT, a problem, with a button to close it."""
    box = QMessageBox(QMessageBox.Critical, title, text, parent=parent)
    box.addButton(tr('Close'), QMessageBox.AcceptRole)
    box.exec()


# Los hilos --------------------------------------------------------------

class Bridge(QObject):
    """Passes calls from a thread of work to the window's own: `later(f,
    *args)` calls F(*ARGS) there (Qt can only be used from its thread)."""

    _call = Signal(object, object)

    def __init__(self):
        super().__init__()
        self._call.connect(lambda f, args: f(*args), Qt.QueuedConnection)

    def later(self, function, *args):
        try:
            self._call.emit(function, args)
        except RuntimeError:
            #  la ventana se cerró mientras el hilo trabajaba: no hay a quién
            #  dárselo
            pass

    def run(self, work):
        """Runs WORK in a thread of its own."""
        threading.Thread(target=work, daemon=True).start()
