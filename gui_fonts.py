"""Las fuentes de las ventanas, que el usuario puede cambiar.

Ctrl y + o - agrandan o
achican todo el texto, Ctrl y 0 vuelve a las fuentes habituales (Command
en macOS), y el diálogo "Fuente…" ("Font…") elige las fuentes y sus
tamaños.  La elección se guarda en la sección [fonts] del archivo de
configuración (text_family, text_size, ui_family, ui_size), y vale
para todas las ventanas.

Hay tres clases de texto: los resultados (y la salida de "Probar" del
editor), en `text`, de ancho fijo porque las formas van en columnas; el
resto de las ventanas, en la fuente de la aplicación; y el cuadro donde
se escriben las palabras, en `entry`, un poco más grande.  Un cambio
emite la señal `changed`, para lo que usa `text` o `entry`.
"""

from __future__ import annotations

from PySide6.QtCore import QObject, Qt, Signal
from PySide6.QtGui import QAction, QFont, QFontDatabase, QKeySequence
from PySide6.QtWidgets import (QApplication, QDialog, QFontComboBox,
                               QGridLayout, QHBoxLayout, QLabel,
                               QPlainTextEdit, QPushButton, QSpinBox)

import config
from interface import tr

#  La fuente de ancho fijo habitual: la primera de estas que esté
#  instalada
MONOSPACE = ('DejaVu Sans Mono', 'Liberation Mono', 'Noto Sans Mono',
             'Menlo', 'Consolas', 'Courier New', 'Courier')
TEXT_SIZE = 11
ENTRY_EXTRA = 2         # el cuadro de escritura, tantos puntos más grande
MIN_SIZE, MAX_SIZE = 6, 40
KEYS = ('text_family', 'text_size', 'ui_family', 'ui_size')


def _clamp(size: int) -> int:
    return max(MIN_SIZE, min(MAX_SIZE, size))


class Fonts(QObject):
    """The fonts of the application.  Use `Fonts.of()`, which makes them
    once."""

    changed = Signal()

    _fonts: 'Fonts | None' = None

    @classmethod
    def of(cls) -> 'Fonts':
        if cls._fonts is None:
            cls._fonts = cls()
        return cls._fonts

    def __init__(self):
        super().__init__()
        app = QApplication.instance()
        installed = set(QFontDatabase.families())
        fixed = QFontDatabase.systemFont(QFontDatabase.FixedFont).family()
        ui = app.font()
        self.defaults = {
            'text_family': next((f for f in MONOSPACE if f in installed),
                                fixed),
            'text_size': TEXT_SIZE,
            'ui_family': ui.family(),
            'ui_size': ui.pointSize() if ui.pointSize() > 0 else 10}
        self.values = dict(self.defaults)
        self.values.update(self.load())
        self.text = QFont()
        self.entry = QFont()
        self.bold = QFont()
        self.apply()

    # Los ajustes ----------------------------------------------------------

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

    # Los cambios ----------------------------------------------------------

    def apply(self):
        v = self.values
        self.text = QFont(v['text_family'], v['text_size'])
        self.text.setStyleHint(QFont.TypeWriter)
        self.text.setFixedPitch(True)
        self.entry = QFont(v['ui_family'], _clamp(v['ui_size'] +
                                                  ENTRY_EXTRA))
        self.bold = QFont(v['ui_family'], _clamp(v['ui_size'] + 1))
        self.bold.setBold(True)
        #  (la fuente de la aplicación llega a todos los widgets que no
        #  tienen una propia)
        QApplication.instance().setFont(QFont(v['ui_family'], v['ui_size']))
        self.changed.emit()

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

    def actions(self, window) -> list[QAction]:
        """The actions Larger text, Smaller text and Usual size, with
        their keys, for the menu of WINDOW (whose keys work in all of it)."""
        out = []
        for name, step, keys in (
                (tr('Larger text'), 1, (QKeySequence.ZoomIn, 'Ctrl+=')),
                (tr('Smaller text'), -1, (QKeySequence.ZoomOut,)),
                (tr('Usual size'), 0, ('Ctrl+0',))):
            action = QAction(name, window)
            action.setShortcuts([QKeySequence(k) for k in keys])
            action.setShortcutContext(Qt.WindowShortcut)
            action.triggered.connect(lambda _=False, s=step: self.key(s))
            window.addAction(action)    # (también sin el menú)
            out.append(action)
        return out

    # El diálogo -----------------------------------------------------------

    def dialog(self, parent) -> QDialog:
        """A window to choose the fonts; the changes show at once."""
        win = QDialog(parent)
        win.setWindowTitle(tr('Fonts'))
        grid = QGridLayout(win)
        grid.setContentsMargins(16, 16, 16, 16)
        grid.setHorizontalSpacing(10)
        boxes = {}
        rows = ((tr('Results (fixed-width)'), 'text_family', 'text_size',
                 QFontComboBox.MonospacedFonts),
                (tr('Window'), 'ui_family', 'ui_size',
                 QFontComboBox.AllFonts))
        for row, (label, family_key, size_key, kinds) in enumerate(rows):
            grid.addWidget(QLabel(label), row, 0)
            family = QFontComboBox()
            family.setFontFilters(kinds)
            family.setMinimumWidth(260)
            family.setCurrentFont(QFont(self.values[family_key]))
            grid.addWidget(family, row, 1)
            size = QSpinBox()
            size.setRange(MIN_SIZE, MAX_SIZE)
            size.setValue(self.values[size_key])
            grid.addWidget(size, row, 2)
            boxes[family_key], boxes[size_key] = family, size

        sample = QPlainTextEdit()
        sample.setReadOnly(True)
        sample.setFixedHeight(70)
        sample.setPlainText('amicus, amici  ' + tr('noun, 2nd declension')
                            + '\n  amic-orum      ' + tr('genitive plural'))
        grid.addWidget(sample, 2, 0, 1, 3)
        key = 'Command' if QApplication.instance().platformName() == \
            'cocoa' else 'Ctrl'
        note = QLabel(tr('{key} and + or − change all the sizes; {key} and 0 '
                         'brings back the usual fonts.', key=key))
        note.setObjectName('muted')
        grid.addWidget(note, 3, 0, 1, 3)

        updating = []

        def changed(*_):
            if updating:
                return
            self.set(text_family=boxes['text_family'].currentFont().family(),
                     ui_family=boxes['ui_family'].currentFont().family(),
                     text_size=boxes['text_size'].value(),
                     ui_size=boxes['ui_size'].value())

        def refresh():
            """Shows the current values (after a reset or a zoom)."""
            updating.append(1)
            for k, box in boxes.items():
                if k.endswith('size'):
                    box.setValue(self.values[k])
                else:
                    box.setCurrentFont(QFont(self.values[k]))
            sample.setFont(self.text)
            updating.clear()

        for k, box in boxes.items():
            if k.endswith('size'):
                box.valueChanged.connect(changed)
            else:
                box.currentFontChanged.connect(changed)
        self.changed.connect(refresh)
        win.finished.connect(lambda _: self.changed.disconnect(refresh))
        sample.setFont(self.text)

        buttons = QHBoxLayout()
        buttons.addStretch()
        usual = QPushButton(tr('Usual fonts'))
        usual.clicked.connect(self.reset)
        close = QPushButton(tr('Close'))
        close.clicked.connect(win.accept)
        close.setDefault(True)
        buttons.addWidget(usual)
        buttons.addWidget(close)
        grid.addLayout(buttons, 4, 0, 1, 3)
        win.boxes, win.refresh = boxes, refresh     # (para las pruebas)
        win.show()
        return win
