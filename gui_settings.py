"""El diálogo de Ajustes de la ventana: cada parámetro (el diálogo # de
la línea de comandos) y cada modo de desarrollador (!), con lo que hace.

Los cambios se aplican enseguida y se
guardan en el archivo de configuración.  Un ajuste que solo tiene sentido
con otro aparece en gris mientras ese otro está desactivado.  La pausa y
los caracteres de las órdenes solo importan en la línea de comandos
interactiva, y van bajo su propio título.  Arriba están el idioma de la
interfaz y las fuentes; abajo, la explicación entera del ajuste que está
bajo el ratón.
"""

from __future__ import annotations

from PySide6.QtCore import QEvent, QObject, Qt
from PySide6.QtGui import QFont
from PySide6.QtWidgets import (QCheckBox, QComboBox, QDialog, QFrame,
                               QGridLayout, QHBoxLayout, QLabel, QLineEdit,
                               QPushButton, QScrollArea, QTabWidget,
                               QVBoxLayout, QWidget)

import config
import interface
import version
from helptext import HELP
from interface import tr
from gui_theme import ask, error
from settings import (CHARACTERS, COMMAND_LINE, DEPENDS, DEV_MODES, GROUPS,
                      MODES, ON_SCREEN, Settings, first_sentence,
                      is_command_character, label)


class Hover(QObject):
    """Shows a text in the help line while the mouse is over a widget."""

    def __init__(self, show, text: str, parent):
        super().__init__(parent)
        self.show, self.text = show, text

    def eventFilter(self, watched, event):
        if event.type() == QEvent.Enter:
            self.show(self.text)
        return False


class SettingsDialog(QDialog):
    """GET(name) gives a setting's value and CHANGE(name, value) changes
    it (the window applies and saves it)."""

    def __init__(self, parent, get, change, name='py-words',
                 clear_history=None, fonts=None):
        """CLEAR_HISTORY, if given, forgets the earlier searches; FONTS,
        if given, opens the fonts dialogue (FONTS(parent))."""
        super().__init__(parent)
        self.get, self.change, self.name = get, change, name
        self.boxes: dict[str, QCheckBox] = {}
        self.entries: dict[str, QLineEdit] = {}
        self.setWindowTitle(tr('{name}: settings', name=name))
        self.resize(760, 640)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(14, 12, 14, 12)
        #  la explicación entera del ajuste señalado
        self.help = QLabel(tr('Point at a setting to read more about it.  '
                              'Changes apply at once and are kept for next '
                              'time.'))
        self.help.setWordWrap(True)
        self.help.setMinimumHeight(self.fontMetrics().lineSpacing() * 4)
        self.help.setAlignment(Qt.AlignTop | Qt.AlignLeft)
        self.help.setContentsMargins(4, 8, 4, 4)

        layout.addLayout(self.interface_row(fonts))
        layout.addLayout(self.windows_row())
        tabs = QTabWidget()
        layout.addWidget(tabs, 1)
        notes = (tr('Parameters (# in the command line).'),
                 tr('Parameters (# in the command line).'),
                 tr('The developer modes (! in the command line), for '
                    'special purposes.'))
        for (title, names), note in zip(GROUPS, notes):
            page, column = self.scrolled()
            tabs.addTab(page, tr(title))
            muted = QLabel(note)
            muted.setObjectName('muted')
            column.addWidget(muted)
            for name in names:
                if name not in COMMAND_LINE + ON_SCREEN:
                    self.row(column, name)
            if names is DEV_MODES:
                self.command_line(column)
            column.addStretch()

        layout.addWidget(self.help)

        buttons = QHBoxLayout()
        if clear_history:
            forget = QPushButton(tr('Clear history'))

            def clear():
                if ask(self, self.name, tr('Forget the earlier searches (in '
                                           'the window and the command '
                                           'line)?')):
                    clear_history()
            forget.clicked.connect(clear)
            buttons.addWidget(forget)
        buttons.addStretch()
        usual = QPushButton(tr('Default settings'))
        usual.clicked.connect(self.usual)
        close = QPushButton(tr('Close'))
        close.clicked.connect(self.close)
        close.setDefault(True)
        buttons.addWidget(usual)
        buttons.addWidget(close)
        layout.addLayout(buttons)
        self.refresh()

    # La construcción ------------------------------------------------------

    def explain(self, widget, text: str):
        """TEXT in the help line while the mouse is over WIDGET."""
        widget.installEventFilter(Hover(self.help.setText, text, widget))

    def interface_row(self, fonts=None) -> QHBoxLayout:
        """The language of the interface (the window is built again in
        it), and the button of the fonts dialogue."""
        names = interface.names()
        codes = {name: code for code, name in names.items()}
        row = QHBoxLayout()
        row.addWidget(QLabel(tr('Language of the interface:')))
        box = QComboBox()
        box.addItems(list(codes))
        box.setCurrentText(names.get(self.get('interface'), names['en']))

        def chosen(text):
            code = codes.get(text)
            if code and code != self.get('interface'):
                self.change('interface', code)
        box.textActivated.connect(chosen)
        row.addWidget(box)
        row.addStretch()
        if fonts is not None:
            button = QPushButton(tr('Font…'))
            button.clicked.connect(lambda: fonts(self))
            row.addWidget(button)
        self.explain(box, tr(HELP['interface']))
        self.interface_box = box
        return row

    def windows_row(self) -> QHBoxLayout:
        """What the windows are made with, Qt or Tk (for the next start;
        the program can start again at once)."""
        row = QHBoxLayout()
        row.addWidget(QLabel(tr('Windows made with:')))
        box = QComboBox()
        box.addItems([version.WINDOWS_NAMES[w] for w in version.WINDOWS])
        #  (estas ventanas son de Qt, aunque el archivo diga otra cosa)
        box.setCurrentIndex(version.WINDOWS.index('qt'))
        box.textActivated.connect(lambda text: self.choose_windows(box))
        row.addWidget(box)
        row.addStretch()
        self.explain(box, tr(HELP['windows']))
        self.windows_box = box
        return row

    def choose_windows(self, box):
        value = version.WINDOWS[box.currentIndex()]
        if value == version.chosen_windows() and value == 'qt':
            return
        #  Tk tiene que estar, o no hay nada que elegir
        if not version.windows_available(value):
            error(self, self.name,
                  tr('The windows of {windows} cannot be opened here: it '
                     'is not installed.',
                     windows=version.WINDOWS_NAMES[value]))
            box.setCurrentIndex(version.WINDOWS.index('qt'))
            return
        try:
            version.choose_windows(value)
        except (OSError, config.ConfigError) as e:
            error(self, self.name,
                  tr('The settings were not saved: {error}', error=e))
            return
        if value != 'qt' and ask(
                self, self.name,
                tr('The windows will be made with {windows} from the next '
                   'start.  Start again now?',
                   windows=version.WINDOWS_NAMES[value])):
            version.restart()

    @staticmethod
    def scrolled() -> tuple[QScrollArea, QVBoxLayout]:
        """A scrolling page (for the long lists), and its column."""
        area = QScrollArea()
        area.setWidgetResizable(True)
        area.setFrameShape(QFrame.NoFrame)
        inner = QWidget()
        column = QVBoxLayout(inner)
        column.setContentsMargins(14, 12, 14, 12)
        column.setSpacing(2)
        area.setWidget(inner)
        return area, column

    def row(self, column: QVBoxLayout, name: str):
        """A check box for setting NAME, with what it does under it."""
        box = QCheckBox(label(name))
        box.toggled.connect(lambda _, n=name: self.toggled(n))
        column.addWidget(box)
        text = QLabel(first_sentence(tr(HELP.get(name, ''))))
        text.setObjectName('muted')
        text.setWordWrap(True)
        text.setContentsMargins(26, 0, 0, 8)
        column.addWidget(text)
        for widget in (box, text):
            self.explain(widget, tr(HELP.get(name, '')))
        self.boxes[name] = box

    def command_line(self, column: QVBoxLayout):
        """The settings that only the interactive command line uses."""
        line = QFrame()
        line.setFrameShape(QFrame.HLine)
        line.setFrameShadow(QFrame.Plain)
        column.addSpacing(8)
        column.addWidget(line)
        heading = QLabel(tr('Only in the interactive command line'))
        bold = QFont(heading.font())
        bold.setBold(True)
        heading.setFont(bold)
        heading.setContentsMargins(0, 6, 0, 6)
        column.addWidget(heading)
        for name in COMMAND_LINE:
            self.row(column, name)
        grid = QGridLayout()
        for i, (_, name) in enumerate(CHARACTERS):
            grid.addWidget(QLabel(label(name)), i, 0)
            entry = QLineEdit()
            entry.setMaxLength(1)
            entry.setFixedWidth(self.fontMetrics().horizontalAdvance('MM')
                                + 24)
            entry.editingFinished.connect(lambda n=name: self.character(n))
            grid.addWidget(entry, i, 1)
            self.explain(entry, tr(HELP['characters']))
            self.entries[name] = entry
        grid.setColumnStretch(2, 1)
        column.addLayout(grid)
        note = QLabel(first_sentence(tr(HELP['characters'])))
        note.setObjectName('muted')
        note.setWordWrap(True)
        column.addWidget(note)

    # Los cambios ----------------------------------------------------------

    def toggled(self, name: str):
        value = self.boxes[name].isChecked()
        if value == self.get(name):
            return
        self.change(name, value)
        for child, parent in DEPENDS.items():
            if parent == name and not value and self.get(child):
                self.change(child, False)
        self.refresh()

    def character(self, name: str):
        value = self.entries[name].text().strip()
        if value == self.get(name):
            return
        others = {self.get(n) for _, n in CHARACTERS if n != name} | {'~'}
        if len(value) == 1 and is_command_character(value) and \
                value not in others:
            self.change(name, value)
        else:
            error(self, self.name, tr(
                '“{value}” cannot be {setting}: it must be one punctuation '
                'character, different from the others and from ~.',
                value=value, setting=label(name).lower()))
        self.refresh()

    def usual(self):
        if not ask(self, self.name, tr('Go back to the default value of '
                                       'every setting?')):
            return
        usual = Settings()
        for name in MODES + DEV_MODES + tuple(n for _, n in CHARACTERS):
            if self.get(name) != getattr(usual, name):
                self.change(name, getattr(usual, name))
        self.refresh()

    def refresh(self):
        """Shows the values (after a change here or in the window)."""
        for name, box in self.boxes.items():
            if box.isChecked() != bool(self.get(name)):
                box.blockSignals(True)
                box.setChecked(bool(self.get(name)))
                box.blockSignals(False)
        for name, entry in self.entries.items():
            if not entry.hasFocus():
                entry.setText(self.get(name))
        names = interface.names()
        self.interface_box.blockSignals(True)
        self.interface_box.setCurrentText(
            names.get(self.get('interface'), names['en']))
        self.interface_box.blockSignals(False)
        for child, parent in DEPENDS.items():
            if child in self.boxes:
                self.boxes[child].setEnabled(bool(self.get(parent)))
