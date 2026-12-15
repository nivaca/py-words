#!/usr/bin/env python3
"""Una ventana para editar el diccionario: python3 words_edit_gui.py

Está hecha con PySide6 (Qt), como la del diccionario.  Se busca una
entrada (por una forma latina como "amicorum", una raíz o una palabra de
su significado), se corrige, se añade una nueva (desde cero o como copia
de la mostrada) o se borra.  La vista previa muestra cómo mostrará WORDS
la entrada y los problemas que tenga; "Probar" ("Try") muestra qué hace
WORDS con una palabra usando el diccionario tal como se editó.  Un cambio
cuenta una vez aplicado ("Aplicar cambios"); "Guardar" ("Save") aplica la
entrada mostrada y escribe el archivo, y al dejar una entrada con cambios
sin aplicar se pregunta qué hacer con ellos.  Nada se escribe hasta
"Guardar"; el primer guardado conserva el archivo original como
dictionary.xml.bak (y el de cada idioma de los significados).

"Significados en" ("Meanings in") elige un idioma de los significados
además del inglés: el formulario tiene entonces también el significado en
ese idioma, que "Guardar" escribe en su archivo de languages/.
"""

from version import check_pyside, check_python
check_python()          # (antes de los módulos que lo necesitan)
#  Started as a program, without PySide6: the windows of Tk, if there are
#  any.  (Imported, as by the tests, it needs PySide6.)
if __name__ == '__main__' and not check_pyside():
    import sys
    import words_edit_gui_tk
    sys.exit(words_edit_gui_tk.main())

import os
import sys

from PySide6.QtCore import Qt
from PySide6.QtGui import QAction, QKeySequence
from PySide6.QtWidgets import (QComboBox, QFormLayout, QHBoxLayout, QLabel,
                               QLineEdit, QListWidget, QMainWindow,
                               QPlainTextEdit, QPushButton, QSplitter,
                               QVBoxLayout, QWidget)

import interface
from editor import Editor, Editing, Fields, FIELD_LABELS, POS_CHOICES
from editor import read_only, read_only_message
from interface import tr
from lexicon import DICTIONARY, default_datadir
from gui_fonts import Fonts
from gui_theme import Theme, application, ask, error
from settings import Settings, ensure_config
from version import NAME, VERSION
from xmldata import DataError

SEP = ' — '            # between a code and its description


def _show(value, description):
    return value + SEP + description if description else value


def _value(shown):
    return shown.split(SEP)[0].strip()


class Field:
    """One box of the form: a line, or a list to choose from (which may
    also be typed in)."""

    def __init__(self, widget):
        self.widget = widget

    def get(self) -> str:
        w = self.widget
        return w.currentText() if isinstance(w, QComboBox) else w.text()

    def set(self, value: str):
        w = self.widget
        if isinstance(w, QComboBox):
            i = w.findText(value)
            if i >= 0:
                w.setCurrentIndex(i)
            elif w.isEditable():
                w.setEditText(value)
            else:
                #  (un valor que la lista no tiene: lo de antes de que el
                #  menú lo ofreciera)
                w.addItem(value)
                w.setCurrentIndex(w.count() - 1)
        else:
            w.setText(value)


class EditorWindow(QMainWindow):
    def __init__(self, datadir, on_save=None, language='en'):
        """LANGUAGE: the language of the meanings edited besides
        English."""
        super().__init__()
        self.editor = Editor(datadir, language)
        self.editing = Editing(self.editor)
        self.on_save = on_save
        self.fields = Fields()
        self.vars: dict[str, Field] = {}
        self.fonts = Fonts.of()
        Theme.of()                      # (claro u oscuro, como se guardó)
        self.setWindowTitle(tr('{name} {version}: dictionary editor',
                               name=NAME, version=VERSION))
        self.resize(1120, 740)
        central = QWidget()
        layout = QVBoxLayout(central)
        layout.setContentsMargins(14, 12, 14, 10)
        layout.setSpacing(10)

        #  arriba, la búsqueda y el idioma de los significados
        top = QHBoxLayout()
        top.addWidget(QLabel(tr('Find:')))
        self.query = QLineEdit()
        self.query.setFont(self.fonts.entry)
        self.query.setPlaceholderText(tr('a Latin form, a stem or a word of '
                                         'the meanings'))
        self.query.setClearButtonEnabled(True)
        self.query.returnPressed.connect(self.find)
        top.addWidget(self.query, 1)
        find = QPushButton(tr('Find'))
        find.setObjectName('accent')
        find.clicked.connect(self.find)
        top.addWidget(find)
        top.addSpacing(16)
        top.addWidget(QLabel(tr('Meanings in:')))
        self.language_codes = {tr(name): code for code, name in
                               self.editor.language_names.items()}
        self.language_box = QComboBox()
        self.language_box.addItems(list(self.language_codes))
        self.language_box.setCurrentText(tr(self.editor.language_name))
        self.language_box.textActivated.connect(
            lambda _: self.choose_language())
        top.addWidget(self.language_box)
        layout.addLayout(top)

        panes = QSplitter(Qt.Horizontal)
        panes.setChildrenCollapsible(False)
        left = QWidget()
        column = QVBoxLayout(left)
        column.setContentsMargins(0, 0, 0, 0)
        self.listbox = QListWidget()
        self.listbox.currentRowChanged.connect(lambda _: self.select())
        column.addWidget(self.listbox, 1)
        buttons = QHBoxLayout()
        made = {}
        for text, action in ((tr('New'), self.new),
                             (tr('New like this'), self.copy),
                             (tr('Delete'), self.delete)):
            button = made[action] = QPushButton(text)
            button.clicked.connect(lambda _=False, a=action: a())
            buttons.addWidget(button)
        buttons.addStretch()
        column.addLayout(buttons)
        panes.addWidget(left)

        right = QWidget()
        side = QVBoxLayout(right)
        side.setContentsMargins(12, 0, 0, 0)
        self.form_box = QWidget()
        self.form = QFormLayout(self.form_box)
        self.form.setContentsMargins(0, 0, 0, 0)
        self.form.setLabelAlignment(Qt.AlignRight | Qt.AlignVCenter)
        #  (las listas, todas del ancho del formulario)
        self.form.setFieldGrowthPolicy(QFormLayout.AllNonFixedFieldsGrow)
        side.addWidget(self.form_box)
        self.preview = QLabel()
        self.preview.setFont(self.fonts.bold)
        self.preview.setWordWrap(True)
        self.preview.setTextInteractionFlags(Qt.TextSelectableByMouse)
        side.addSpacing(6)
        side.addWidget(self.preview)
        self.problems = QLabel()
        self.problems.setObjectName('error')
        self.problems.setWordWrap(True)
        side.addWidget(self.problems)
        actions = QHBoxLayout()
        self.apply_button = QPushButton(tr('Apply changes'))
        self.apply_button.setObjectName('accent')
        self.apply_button.clicked.connect(self.apply)
        revert = QPushButton(tr('Revert'))
        revert.clicked.connect(self.revert)
        actions.addWidget(self.apply_button)
        actions.addWidget(revert)
        actions.addStretch()
        side.addLayout(actions)

        trybox = QHBoxLayout()
        trybox.addWidget(QLabel(tr('Try a word:')))
        self.word = QLineEdit()
        self.word.returnPressed.connect(self.try_word)
        trybox.addWidget(self.word, 1)
        tried = QPushButton(tr('Try'))
        tried.clicked.connect(self.try_word)
        trybox.addWidget(tried)
        side.addSpacing(6)
        side.addLayout(trybox)
        self.output = QPlainTextEdit()
        self.output.setReadOnly(True)
        self.output.setFont(self.fonts.text)
        side.addWidget(self.output, 1)
        panes.addWidget(right)
        panes.setStretchFactor(0, 1)
        panes.setStretchFactor(1, 2)
        panes.setSizes([380, 740])
        layout.addWidget(panes, 1)

        bottom = QHBoxLayout()
        self.status = QLabel()
        bottom.addWidget(self.status, 1)
        fonts = QPushButton(tr('Font…'))
        fonts.clicked.connect(lambda: self.fonts.dialog(self))
        save = QPushButton(tr('Save'))
        save.clicked.connect(self.save)
        close = QPushButton(tr('Close'))
        close.clicked.connect(self.close)
        for button in (fonts, save, close):
            bottom.addWidget(button)
        layout.addLayout(bottom)
        self.setCentralWidget(central)
        for action in self.fonts.actions(self):
            self.addAction(action)
        #  las teclas de words_edit.py (F2 a F6), y las de siempre; cada una
        #  pulsa su botón (uno en gris no hace nada), que la dice al pasar
        #  el ratón
        for keys, button in ((('F2', 'Ctrl+S'), save),
                             (('F3',), self.apply_button),
                             (('F4', 'Ctrl+N'), made[self.new]),
                             (('F5',), made[self.copy]),
                             (('F6',), tried),
                             (('Ctrl+F',), find)):
            action = QAction(self)
            action.setShortcuts([QKeySequence(k) for k in keys])
            #  (Ctrl+F lleva al cuadro de búsqueda, sin buscar aún)
            action.triggered.connect(self.to_query if button is find
                                     else button.click)
            self.addAction(action)
            button.setToolTip('  '.join(keys))
        self.fonts.changed.connect(self.refont)
        Theme.of().changed.connect(self.refont)

        self.new()
        self.update_status()
        self.query.setFocus()

    def refont(self):
        self.query.setFont(self.fonts.entry)
        self.preview.setFont(self.fonts.bold)
        self.output.setFont(self.fonts.text)

    # El formulario ---------------------------------------------------------

    def build_form(self):
        """(Re)builds the fields for the current part of speech."""
        while self.form.rowCount():
            self.form.removeRow(0)
        self.vars = {}
        f = self.fields
        pos = QComboBox()
        pos.addItems([_show(v, tr(d)) for v, d in POS_CHOICES])
        pos.setCurrentText(_show(f.pos, tr(dict(POS_CHOICES)[f.pos])))
        pos.textActivated.connect(lambda text: self.change_pos(_value(text)))
        self.form.addRow(tr('part of speech'), pos)
        for i, text in enumerate(f.stem_labels()):
            self.add(f'stem{i}', tr(text), self.line(f.stems[i], 16))
        for name in f.names():
            options = self.editor.options(name, f.pos)
            current = f.attrs.get(name, 'X' if name in (
                'age', 'area', 'geo', 'freq', 'source') else '')
            if options:
                shown = dict(options)
                box = QComboBox()
                box.addItems([_show(v, d) for v, d in options])
                #  (la declinación y la conjugación también se escriben)
                box.setEditable(name in ('decl', 'conj'))
                field = Field(box)
                field.set(_show(current, shown.get(current, '')))
                box.currentTextChanged.connect(lambda _: self.changed())
                self.vars[name] = field
                self.form.addRow(tr(FIELD_LABELS.get(name, name)), box)
            else:
                self.add(name, tr(FIELD_LABELS.get(name, name)),
                         self.line(current, 10))
        meanings = [('meaning', tr('meaning'), f.meaning)]
        if f.translation is not None:       # (y en el idioma elegido)
            meanings = [('meaning', tr('meaning in English'), f.meaning),
                        ('translation',
                         tr('meaning in {language}',
                            language=tr(self.editor.language_name)),
                         f.translation)]
        for key, text, value in meanings:
            self.add(key, text, self.line(value))
        self.changed()

    def line(self, value: str, width: int = 0) -> QLineEdit:
        """A box of the form with VALUE (WIDTH characters wide, or as wide
        as the form)."""
        box = QLineEdit(value)
        if width:
            box.setFixedWidth(self.fontMetrics().horizontalAdvance('m') *
                              width + 20)
        box.textChanged.connect(lambda _: self.changed())
        return box

    def add(self, key: str, label: str, box: QLineEdit):
        self.vars[key] = Field(box)
        self.form.addRow(label, box)

    def read_form(self):
        f = self.fields
        for i in range(len(f.stem_labels())):
            f.stems[i] = self.vars[f'stem{i}'].get().strip()
        for name in f.names():
            f.attrs[name] = _value(self.vars[name].get())
        f.meaning = self.vars['meaning'].get()
        if 'translation' in self.vars:
            f.translation = self.vars['translation'].get()

    def change_pos(self, pos):
        self.read_form()
        self.fields.set_pos(pos)
        self.build_form()

    def changed(self):
        """Updates the preview and the problems."""
        if 'meaning' not in self.vars:
            return
        self.apply_button.setText(tr('Add to the dictionary')
                                  if self.current is None
                                  else tr('Apply changes'))
        self.read_form()
        try:
            entry = self.fields.entry()
        except DataError as e:
            self.preview.setText('')
            self.problems.setText('✖ ' + e.message)
            self.apply_button.setEnabled(False)
            return
        self.preview.setText(self.editor.describe(entry))
        warnings = self.editor.warnings(entry, self.fields.translation)
        self.problems.setText('\n'.join('⚠ ' + w for w in warnings))
        self.apply_button.setEnabled(True)

    # Las acciones ----------------------------------------------------------

    @property
    def current(self):
        """The entry shown, or None for a new one."""
        return self.editing.current

    @property
    def results(self):
        return self.editing.results

    def values(self) -> Fields:
        """The values in the form."""
        self.read_form()
        return self.fields

    def find(self):
        self.editing.find(self.query.text())
        self.listbox.blockSignals(True)
        self.listbox.clear()
        for e in self.results:
            self.listbox.addItem(self.editor.summary(e, 80))
        self.listbox.blockSignals(False)
        self.status.setText(tr('{n} found', n=len(self.results))
                            if self.results else tr('Nothing found'))
        if self.results:
            self.listbox.setCurrentRow(0)
            self.select()

    def select(self):
        row = self.listbox.currentRow()
        if row < 0 or row >= len(self.results) or \
                self.results[row] is self.current:
            return
        entry = self.results[row]
        if not self.leave():                # se queda en la entrada mostrada
            self.refresh_list()
            return
        self.show_entry(entry)
        self.refresh_list()             # (marcada en la lista)

    def show_entry(self, entry):
        self.fields = self.editor.fields(entry)
        self.build_form()
        self.showing(entry)

    def showing(self, entry):
        """The form now shows ENTRY (None: a new one)."""
        self.editing.start(entry, self.values())
        self.changed()                  # (the button says Add or Apply)

    def new(self, ask_first=True):
        """An empty form, for a new entry (ASK_FIRST: what to do with
        changes not applied)."""
        if ask_first and not self.leave():
            return
        self.fields = Fields('N', {'decl': '', 'gender': '', 'kind': 'X'},
                             translation=self.editor.translation(None))
        self.unselect()
        self.build_form()
        self.showing(None)

    def copy(self):
        """A new entry with the values of the one shown."""
        self.read_form()
        self.unselect()
        self.build_form()
        self.showing(None)

    def unselect(self):
        self.listbox.blockSignals(True)
        self.listbox.setCurrentRow(-1)
        self.listbox.clearSelection()
        self.listbox.blockSignals(False)

    def choose_language(self):
        """Edits the meanings in the language chosen (after asking about
        the changes not applied)."""
        code = self.language_codes.get(self.language_box.currentText())
        if code is None or code == self.editor.language:
            return
        if not self.leave():
            self.language_box.setCurrentText(tr(self.editor.language_name))
            return
        try:
            self.editor.set_language(code)
        except (LookupError, DataError) as e:
            error(self, NAME, str(e))
            self.language_box.setCurrentText(tr(self.editor.language_name))
            return
        if self.current is not None:
            self.show_entry(self.current)
        else:
            self.new(ask_first=False)
        self.refresh_list()

    def revert(self):
        if self.current is not None:
            self.show_entry(self.current)
        else:
            self.new(ask_first=False)

    def pending(self) -> bool:
        """Whether the form has changes that were not applied."""
        return 'meaning' in self.vars and self.editing.pending(self.values())

    def leave(self) -> bool:
        """Before the form shows something else: asks what to do with
        changes not applied.  False: stay."""
        if 'meaning' not in self.vars:
            return True

        def question(what):
            return ask(self, NAME, tr('Apply the changes to {what} first?',
                                      what=what) + '\n\n' +
                       tr('No leaves them out; Cancel stays on the entry.'),
                       cancel=True)
        try:
            return self.editing.leave(self.values(), question)
        except DataError as e:
            error(self, NAME, e.message)
            return False
        finally:
            self.refresh_list()

    def apply(self) -> bool:
        """Puts the form into the dictionary; False if it has an error."""
        try:
            entry, done = self.editing.apply(self.values())
        except DataError as e:
            error(self, NAME, e.message)
            return False
        self.applied(entry, done)
        return True

    def applied(self, entry, done):
        self.refresh_list()
        self.update_status(f'{tr(done)}: {self.editor.summary(entry, 60)}')
        self.changed()

    def delete(self):
        if self.current is None:
            return
        if not ask(self, NAME, tr('Delete this entry?') + '\n\n' +
                   self.editor.summary(self.current, 90)):
            return
        self.editing.delete()
        self.refresh_list()
        self.new(ask_first=False)
        self.update_status(tr('Deleted'))

    def refresh_list(self):
        self.listbox.blockSignals(True)
        self.listbox.clear()
        for e in self.results:
            self.listbox.addItem(self.editor.summary(e, 80))
        if self.current is not None:
            for i, e in enumerate(self.results):
                if e is self.current:
                    self.listbox.setCurrentRow(i)
        self.listbox.blockSignals(False)

    def try_word(self):
        word = self.word.text().strip()
        if not word:
            return
        text = self.editor.try_word(word)
        self.output.setPlainText(text.strip() or tr('(nothing)'))

    def save(self) -> bool:
        """Applies the entry shown, if it has changes, and saves.  Whether
        it was saved."""
        try:
            applied = self.editing.save(self.values())
        except DataError as e:
            error(self, NAME, e.message)
            self.update_status(tr('Not saved: the entry shown has an '
                                  'error'))
            return False
        except OSError as e:
            error(self, NAME, tr('Cannot save: {error}', error=e))
            return False
        if applied:
            self.applied(*applied)
        self.update_status(
            tr('Saved {path} and the meanings in {language}',
               path=self.editor.path,
               language=tr(self.editor.language_name))
            if self.editor.translating else
            tr('Saved {path}', path=self.editor.path))
        if self.on_save:
            self.on_save()
        return True

    def update_status(self, message=''):
        unsaved = '  ' + tr('(unsaved changes)') if self.editor.dirty \
            else ''
        self.status.setText(message + unsaved)

    def to_query(self):
        self.query.setFocus()
        self.query.selectAll()

    def closeEvent(self, event):
        """Closing asks about the changes not applied, and those not
        saved."""
        if not self.leave():
            event.ignore()
            return
        if self.editor.dirty:
            answer = ask(self, NAME, tr('Save the changes to the '
                                        'dictionary?'), cancel=True)
            if answer is None:
                event.ignore()
                return
            if answer and not self.save():
                #  (no se guardó: la ventana sigue abierta, con los cambios)
                event.ignore()
                return
        event.accept()


def main():
    ensure_config()                 # (made at the first start)
    interface.use_configured()
    datadir = default_datadir()
    if not os.path.isfile(os.path.join(datadir, DICTIONARY)):
        raise SystemExit(tr('There is no {file} in {folder}',
                            file=DICTIONARY, folder=datadir))
    if read_only(datadir):
        raise SystemExit(read_only_message(datadir))
    settings = Settings()
    settings.load(datadir)
    app = application()
    from words_gui import translate_qt
    translate_qt(interface.code())
    window = EditorWindow(datadir, language=settings.language)
    window.show()
    sys.exit(app.exec())


if __name__ == '__main__':
    main()
