#!/usr/bin/env python3
"""Una ventana para py-words: python3 words_gui.py [-e] [WORD ...]
[--background | --no-tray]

Está hecha con PySide6 (Qt).  Se escriben palabras latinas (o, en la otra
dirección, una palabra en el idioma de los significados) y se pulsa
Enter; los resultados son los que muestra la línea de comandos, con
estilos y enlaces (véase gui_results.py).  Las palabras WORD dadas se
buscan enseguida (con -e, hacia el latín).

Si los ajustes lo piden, el programa sigue corriendo en segundo plano al
cerrar la ventana, con un icono en la bandeja del sistema, y otro
arranque le pasa su búsqueda (véase gui_tray.py).  --background arranca
así, sin ventana (como al empezar la sesión); --no-tray, esta vez sin
segundo plano.

"Buscar en" ("Search in") elige dónde: Local (el diccionario de este
programa) o Logeion (sus entradas para los lemas de las palabras, véase
logeion.py), que necesita internet; la lista de al lado elige entonces su
diccionario (o todos).
"""

from version import check_pyside, check_python
check_python()          # (antes de los módulos que lo necesitan)
#  Started as a program, without PySide6: the windows of Tk, if there are
#  any.  (Imported, as by the tests, it needs PySide6.)
if __name__ == '__main__' and not check_pyside():
    import sys
    import words_gui_tk
    sys.exit(words_gui_tk.main())

import html
import os
import sys
import threading
import webbrowser

from PySide6.QtCore import QEvent, QLibraryInfo, Qt, QTranslator
from PySide6.QtGui import QActionGroup, QFont, QKeySequence
from PySide6.QtWidgets import (QApplication, QButtonGroup, QCheckBox,
                               QComboBox, QDialog, QFileDialog, QHBoxLayout,
                               QLabel, QMainWindow, QMenu, QPushButton,
                               QRadioButton, QStatusBar, QTextBrowser,
                               QToolButton, QVBoxLayout, QWidget)

import arguments
import config
import guide
import gui_tray
import dictionaries
import interface
import logeion
import news
from config import ConfigError
from editor import read_only
from history import History
from interface import N_, tr
from lexicon import DICTIONARY, Lexicon, default_datadir
from gui_fonts import Fonts
from gui_results import Results
from gui_settings import SettingsDialog
from gui_theme import Bridge, Theme, application, error
from choices import Choices
from session import Session
from settings import COMMAND_LINE, Settings, section_of
from version import NAME, URL, VERSION, about

#  El botón del modo oscuro: lo que hace un clic (sin imágenes, solo
#  letras que tienen las fuentes habituales)
MOON = '☾'                 # ☾  (make it dark)
SUN = '☀'                  # ☀  (make it light)

#  Lo que muestra la ventana hasta la primera búsqueda
WELCOME = N_('Type a Latin word or line, and press Enter.  "Help" explains '
             'the results, and "About" shows the credits.')

#  La traducción de los textos propios de Qt (los menús de un cuadro de
#  texto, los diálogos de archivos), si Qt la tiene
_translator: QTranslator | None = None


def translate_qt(code: str):
    """Qt's own texts in the language CODE, if Qt has them."""
    global _translator
    app = QApplication.instance()
    if _translator is not None:
        app.removeTranslator(_translator)
        _translator = None
    translator = QTranslator(app)
    if translator.load(f'qtbase_{code}', QLibraryInfo.path(
            QLibraryInfo.LibraryPath.TranslationsPath)):
        app.installTranslator(translator)
        _translator = translator


class App(QMainWindow):
    def __init__(self, datadir, query: str = '', to_latin=False):
        super().__init__()
        self.datadir = datadir
        self.query = (query, to_latin)  # (se busca cuando esté lista)
        self.session = None
        self.saved = None               # (véase ready)
        self.settings_window = None
        self.help_window = None
        self.news_window = None
        self.editor_window = None
        self.busy = False
        self.lock = threading.Lock()
        #  (set while Logeion is asked: the button stops it)
        self.stopping: threading.Event | None = None
        #  Back and Forward: the results shown (search, results, Logeion's
        #  words), and which of them is shown now
        self.visited: list[tuple] = []
        self.place = -1
        self.bridge = Bridge()
        self.fonts = Fonts.of()
        self.theme = Theme.of()
        #  las búsquedas (de esta sesión y de las anteriores, y de la línea
        #  de comandos), en la lista del cuadro donde se escriben
        self.history = History()
        self.languages: dict[str, str] = {}         # name -> code
        self.fuzzy = Settings().fuzzy_search
        #  dónde se busca, el diccionario de Logeion y la dirección: los
        #  últimos elegidos (la dirección, la de las palabras dadas, si las
        #  hay); se guardan cuando se eligen con sus botones
        self.choices = Choices.saved(to_latin if query.strip() else None)
        self.logeion = logeion.Logeion()    # (sus páginas, guardadas)
        self.shown_words = None         # (the results of Logeion shown)
        self.shown = None               # (los resultados, y su dirección)
        self.gloss_table: dict[str, str] = {}
        self.welcome = True             # (until the first search)
        self.restore_size()
        self.build()
        self.show_welcome()
        self.status.setText(tr('Loading the dictionary…'))
        self.fonts.changed.connect(self.refont)
        self.theme.changed.connect(self.show_dark)
        #  (una hoja de estilo nueva devuelve las fuentes a las de la
        #  aplicación)
        self.theme.changed.connect(self.refont)
        self.set_busy(True)
        self.bridge.run(self.load)

    # La construcción ------------------------------------------------------

    def build(self):
        """The widgets of the window, in the language of the interface."""
        self.setWindowTitle(tr('{name} {version}: A Latin Dictionary',
                               name=NAME, version=VERSION))
        central = QWidget()
        layout = QVBoxLayout(central)
        layout.setContentsMargins(16, 14, 16, 8)
        layout.setSpacing(10)

        #  el cuadro de búsqueda (con las búsquedas anteriores) y su botón
        top = QHBoxLayout()
        top.setSpacing(8)
        self.entry = QComboBox()
        self.entry.setEditable(True)
        self.entry.setInsertPolicy(QComboBox.NoInsert)
        self.entry.setMaxVisibleItems(20)
        self.entry.lineEdit().setPlaceholderText(tr('Search…'))
        self.entry.lineEdit().setClearButtonEnabled(True)
        self.entry.addItems(self.history.recent())
        self.entry.setCurrentIndex(-1)
        self.entry.lineEdit().returnPressed.connect(self.lookup)
        self.entry.textActivated.connect(lambda _: self.lookup())
        top.addWidget(self.entry, 1)
        self.button = QPushButton(tr('Look up'))
        self.button.setObjectName('accent')
        self.button.clicked.connect(self.look_up_or_stop)
        top.addWidget(self.button)
        layout.addLayout(top)

        #  las opciones, en dos filas: dónde buscar, y en qué dirección y
        #  con qué significados
        sources = QHBoxLayout()
        sources.setSpacing(14)
        sources.addWidget(QLabel(tr('Search in')))
        self.source_group = QButtonGroup(self)
        self.source_buttons = {}
        for source in logeion.SOURCES:
            button = QRadioButton(tr(logeion.NAMES[source]))
            button.setChecked(source == self.choices.source)
            self.source_group.addButton(button)
            self.source_buttons[source] = button
            button.toggled.connect(lambda on, s=source:
                                   on and self.choose_source(s))
            sources.addWidget(button)
        #  los diccionarios de la fuente elegida: los de Logeion, o los de
        #  py-words cuyas entradas se muestran (show_source la llena)
        self.dictionaries = QComboBox()
        self.dictionaries_of = None
        self.dictionaries.activated.connect(lambda _: self.choose_dictionary())
        sources.addWidget(self.dictionaries)
        sources.addStretch()
        layout.addLayout(sources)

        options = QHBoxLayout()
        options.setSpacing(14)
        english = tr('English')
        self.to_language = QRadioButton(tr('Latin → {language}',
                                           language=english))
        self.to_latin = QRadioButton(tr('{language} → Latin',
                                        language=english))
        self.direction = QButtonGroup(self)
        for button, value in ((self.to_language, False),
                              (self.to_latin, True)):
            self.direction.addButton(button)
            button.setChecked(self.choices.to_latin == value)
            button.toggled.connect(lambda on, v=value:
                                   on and self.choose_direction(v))
            options.addWidget(button)
        options.addStretch()
        options.addWidget(QLabel(tr('Meanings in')))
        #  (los idiomas se conocen una vez cargado el diccionario)
        self.language = QComboBox()
        self.language.setEnabled(False)
        self.language.setMinimumContentsLength(9)
        self.language.textActivated.connect(lambda _: self.choose_language())
        options.addWidget(self.language)
        self.fuzzy_box = QCheckBox(tr('Fuzzy search'))
        self.fuzzy_box.setChecked(self.fuzzy)
        self.fuzzy_box.toggled.connect(self.choose_fuzzy)
        options.addWidget(self.fuzzy_box)
        layout.addLayout(options)

        self.results = Results(self.fonts, self.theme, self.look_up,
                               self.explain_codes, self.explain_analysis)
        self.results.text.viewport().installEventFilter(self)
        layout.addWidget(self.results, 1)
        self.text = self.results.text
        self.setCentralWidget(central)

        self.menus()
        self.status_line()
        self.refont()
        self.show_source()

    def status_line(self):
        """The status line, and at its right the language of the interface
        and the dark mode."""
        bar = QStatusBar()
        bar.setSizeGripEnabled(False)
        bar.setContentsMargins(12, 0, 6, 2)
        self.status = QLabel()
        bar.addWidget(self.status, 1)
        #  el idioma de la interfaz: su código (EN, ES, LA), que abre la
        #  lista de los idiomas, como en la página web
        self.interface_button = QToolButton()
        self.interface_button.setObjectName('flat')
        self.interface_button.setText(interface.code().upper())
        self.interface_button.setToolTip(tr('Language of the interface'))
        self.interface_button.setPopupMode(QToolButton.InstantPopup)
        self.interface_button.setMenu(self.interface_menu())
        bar.addPermanentWidget(self.interface_button)
        #  el modo oscuro: una luna para oscurecer la ventana, un sol para
        #  aclararla de nuevo
        self.dark_button = QToolButton()
        self.dark_button.setObjectName('flat')
        self.dark_button.setToolTip(tr('Dark mode'))
        self.dark_button.clicked.connect(
            lambda: self.choose_dark(not self.theme.dark))
        bar.addPermanentWidget(self.dark_button)
        self.setStatusBar(bar)
        self.show_dark()

    def menus(self):
        """The menu bar: Dictionary, Edit, View and Help."""
        bar = self.menuBar()
        bar.clear()
        dictionary = bar.addMenu(tr('Dictionary'))
        #  (en gris donde los datos no se pueden escribir, y mientras está
        #  elegido Logeion: véase show_source)
        self.edit_action = dictionary.addAction(tr('Edit dictionary…'),
                                                self.edit_dictionary)
        #  las teclas, las de words_tui.py donde no chocan (F5 es aquí el
        #  vocabulario)
        self.edit_action.setShortcut(QKeySequence('F4'))
        settings = dictionary.addAction(tr('Settings…'),
                                        self.settings_dialog)
        settings.setShortcut(QKeySequence('F3'))
        dictionary.addSeparator()
        other = dictionary.addAction(tr('Other direction'),
                                     self.other_direction)
        other.setShortcut(QKeySequence('F2'))
        source = dictionary.addAction(
            tr('Search in this dictionary or in Logeion'), self.other_source)
        source.setShortcut(QKeySequence('F8'))
        languages = dictionary.addAction(tr('Language of the interface'),
                                         lambda: self.interface_button.showMenu())
        languages.setShortcut(QKeySequence('F6'))
        forget = dictionary.addAction(tr('Clear history'),
                                      self.forget_history)
        forget.setShortcut(QKeySequence('F9'))
        dictionary.addSeparator()
        #  (el vocabulario de lo que hay en el cuadro de búsqueda, o de un
        #  archivo; véase vocabulary.py)
        words = dictionary.addAction(tr('Vocabulary of the words'),
                                     lambda: self.vocabulary())
        words.setShortcut(QKeySequence('F5'))
        dictionary.addAction(tr('Vocabulary of a file…'),
                             self.vocabulary_file)
        dictionary.addSeparator()
        leave = dictionary.addAction(tr('Quit'), self.quit_program)
        leave.setShortcut(QKeySequence.Quit if sys.platform == 'darwin'
                          else QKeySequence('Ctrl+Q'))

        edit = bar.addMenu(tr('Edit'))
        self.edit_actions = {}
        for name, key, what in ((N_('Cut'), QKeySequence.Cut, 'cut'),
                                (N_('Copy'), QKeySequence.Copy, 'copy'),
                                (N_('Paste'), QKeySequence.Paste, 'paste')):
            action = edit.addAction(tr(name),
                                    lambda w=what: self.edit_event(w))
            #  (las teclas son las de cada cuadro; aquí solo se muestran)
            action.setShortcut(QKeySequence(key))
            action.setShortcutContext(Qt.WidgetShortcut)
            self.edit_actions[what] = action
        edit.addSeparator()
        copy_all = edit.addAction(tr('Copy all the results'),
                                  self.copy_results)
        copy_all.setShortcut(QKeySequence('F7'))
        edit.aboutToShow.connect(self.edit_states)

        view = bar.addMenu(tr('View'))
        #  (Alt+Left and Alt+Right, and the mouse's side buttons)
        self.back_action = view.addAction(tr('Back'), lambda: self.go(-1))
        self.back_action.setShortcut(QKeySequence.Back)
        self.forward_action = view.addAction(tr('Forward'),
                                             lambda: self.go(1))
        self.forward_action.setShortcut(QKeySequence.Forward)
        self.go_states()
        view.addSeparator()
        find = view.addAction(tr('Find in results…'), self.find)
        find.setShortcut(QKeySequence.Find)
        view.addSeparator()
        for action in self.fonts.actions(self):
            view.addAction(action)
        view.addAction(tr('Font…'), lambda: self.fonts.dialog(self))
        view.addSeparator()
        self.dark_action = view.addAction(tr('Dark mode'))
        self.dark_action.setCheckable(True)
        self.dark_action.setChecked(self.theme.dark)
        self.dark_action.toggled.connect(self.choose_dark)

        helping = bar.addMenu(tr('Help'))
        guide_action = helping.addAction(tr('Help'), self.help)
        guide_action.setShortcut(QKeySequence('F1'))
        helping.addAction(tr('What\'s new…'), self.whats_new)
        helping.addAction(tr('Web page'), lambda: webbrowser.open(URL))
        helping.addAction(tr('About'), self.about)
        #  Alt y una letra abren cada menú (subrayada), en cualquier idioma
        titles = bar.actions()
        for action, place in zip(titles, interface.mnemonics(
                [a.text() for a in titles])):
            text = action.text().replace('&', '&&')
            if place >= 0:
                text = text[:place] + '&' + text[place:]
            action.setText(text)

    def interface_menu(self) -> QMenu:
        """The languages of the interface, each in itself; choosing
        another changes the interface (and the window is built again)."""
        menu = QMenu(self)
        group = QActionGroup(menu)
        for code, name in interface.names().items():
            action = menu.addAction(name)
            action.setCheckable(True)
            action.setChecked(code == interface.code())
            group.addAction(action)
            action.triggered.connect(
                lambda _=False, c=code: self.choose_interface(c))
        return menu

    def refont(self):
        """The fonts of the search box and of the status buttons (after a
        change of the fonts)."""
        self.entry.setFont(self.fonts.entry)
        size = self.font().pointSize()
        bigger = QFont(self.font())
        bigger.setPointSize(round(size * 1.4))
        if hasattr(self, 'dark_button'):
            self.dark_button.setFont(bigger)
            bold = QFont(self.font())
            bold.setBold(True)
            self.interface_button.setFont(bold)

    # El menú Edición actúa sobre el cuadro que tiene el foco del teclado
    # o, para copiar, sobre los resultados, donde se selecciona pero no se
    # escribe.

    def edit_widget(self, what: str):
        """The widget that WHAT (cut, copy or paste) would act on, or
        None if it cannot now."""
        focus = QApplication.focusWidget()
        line = getattr(focus, 'lineEdit', lambda: None)() or focus
        selected = getattr(line, 'hasSelectedText', None)
        if what == 'copy':
            if selected and selected():
                return line
            if self.text.textCursor().hasSelection():
                return self.text
            return None
        if not hasattr(line, 'isReadOnly') or line.isReadOnly() or \
                not hasattr(line, 'paste'):
            return None
        if what == 'cut':
            return line if selected and selected() else None
        return line if QApplication.clipboard().text() else None

    def edit_states(self):
        """Greys out what the Edit menu cannot do now."""
        for what, action in self.edit_actions.items():
            action.setEnabled(self.edit_widget(what) is not None)

    def edit_event(self, what: str):
        widget = self.edit_widget(what)
        if widget is not None:
            getattr(widget, what)()

    def choose_dark(self, dark: bool):
        if dark != self.theme.dark:
            self.theme.set(dark)

    def show_dark(self):
        """The moon or the sun, and the check of the menu."""
        self.dark_button.setText(SUN if self.theme.dark else MOON)
        self.dark_action.blockSignals(True)
        self.dark_action.setChecked(self.theme.dark)
        self.dark_action.blockSignals(False)

    def choose_interface(self, code: str):
        if self.session is None:            # (still loading)
            self.interface_button.setMenu(self.interface_menu())
            return
        if code != interface.code():
            self.change_setting('interface', code)

    def find(self):
        self.results.show_find()

    def rebuild(self):
        """Builds the window again in the language of the interface (now
        another), keeping what it shows."""
        query = self.entry.currentText()
        busy = self.busy
        translate_qt(interface.code())
        self.build()
        if _INSTANCE is not None:
            _INSTANCE.retranslate()     # (el menú de la bandeja también)
        self.entry.setEditText(query)
        if self.welcome or (self.shown is None and self.shown_words is None):
            self.show_welcome()
        elif self.shown_words is not None:
            self.results.show_logeion(self.shown_words,
                                      self.choices.dictionary)
        else:
            self.show_results(*self.shown)
        self.status.setText(tr('Loading the dictionary…') if busy
                            else tr('Ready.'))
        self.button.setEnabled(not busy)
        if self.session is not None:
            self.fill_languages()

    # El diccionario se carga, y las palabras se buscan, en un hilo de
    # trabajo, que pasa los resultados a la ventana (véase gui_theme.Bridge).

    def load(self):
        saved = None
        try:
            settings = Settings()
            settings.load(self.datadir)
            saved = settings.copy()
            settings.pause_in_screen_output = False     # (aquí no se pagina)
            session = Session(Lexicon.load(self.datadir), settings)
            failure = None
        except Exception as e:              # keep the window alive
            session, failure = None, e
        self.bridge.later(self.ready, session, failure, saved)

    def ready(self, session, failure, saved=None):
        if failure is not None:
            error(self, NAME, tr('Could not load the dictionary:') +
                  f'\n{failure}')
            if self.session is not None:
                #  al cargarlo de nuevo: se sigue con el que había
                self.status.setText(tr('The dictionary was not loaded '
                                       'again; the one before is kept.'))
                self.set_busy(False)
                return
            self.close()
            #  (también en segundo plano: sin diccionario no hay nada que
            #  esperar)
            if background_active():
                end()
            return
        self.session = session
        # el diccionario de los significados, también para el vocabulario
        session.meanings_from = self.choices.meanings_from
        #  los ajustes tal como se guardaron, que la ventana conserva para
        #  la línea de comandos (session.settings difiere en lo que la
        #  ventana no puede usar)
        self.saved = saved or session.settings.copy()
        self.fill_languages()
        self.fuzzy_box.blockSignals(True)
        self.fuzzy_box.setChecked(self.saved.fuzzy_search)
        self.fuzzy_box.blockSignals(False)
        self.gloss_table = guide.gloss_table(session)
        if self.welcome:
            self.show_welcome()         # (sus ejemplos, en el idioma)
        self.status.setText(session.notice or tr('Ready.'))
        self.set_busy(False)
        self.entry.setFocus()
        query, self.query = self.query, ('', False)
        if query[0].strip():
            self.look_up(*query)

    def fill_languages(self):
        """The languages of the meanings, in their list."""
        self.languages = {tr(name): code for code, name in
                          self.session.lexicon.language_names().items()}
        self.language.blockSignals(True)
        self.language.clear()
        self.language.addItems(list(self.languages))
        self.language.blockSignals(False)
        self.show_language()
        self.show_source()

    def setting(self, name):
        return getattr(self.saved, name)

    def choose_fuzzy(self, on: bool):
        """The "Fuzzy search" box (the setting fuzzy_search)."""
        if self.session is None:            # (aún cargando: como estaba)
            self.fuzzy_box.blockSignals(True)
            self.fuzzy_box.setChecked(not on)
            self.fuzzy_box.blockSignals(False)
            return
        self.change_setting('fuzzy_search', on)

    def change_setting(self, name, value):
        """Changes a setting (a parameter, developer mode, command
        character or language), applies it, and keeps it in the
        configuration file.  The meanings follow the language of the
        interface, if the dictionary has it."""
        if name == 'interface' and not interface.use(value):
            #  (su archivo está mal: como estaba, y diciendo por qué)
            problem = interface.error() or value
            interface.use(self.saved.interface)
            self.status.setText(tr(
                'The language of the interface could not be changed: '
                '{error}', error=problem))
            if self.settings_window is not None:
                self.settings_window.refresh()
            return
        if name == 'interface' and value != self.session.language.code and \
                value in self.session.lexicon.language_names():
            self.change_setting('language', value)
        setattr(self.saved, name, value)
        if name == 'interface':
            interface.use(value)
            self.gloss_table = guide.gloss_table(self.session)
        section = section_of(name)
        with self.lock:
            if name not in COMMAND_LINE:
                setattr(self.session.settings, name, value)
            self.session.settings_changed()     # (language, cache)
            try:
                self.saved.save(section, only=[name])
            except (OSError, ConfigError) as e:
                self.status.setText(tr('The settings were not saved: '
                                       '{error}', error=e))
        if name == 'interface':
            self.rebuild()
            if self.settings_window is not None:
                self.settings_window.close()
                self.settings_window = None
                self.settings_dialog()
            return
        self.fuzzy_box.blockSignals(True)
        self.fuzzy_box.setChecked(self.saved.fuzzy_search)
        self.fuzzy_box.blockSignals(False)
        # (otro idioma, otros diccionarios en la lista)
        self.fill_dictionaries()
        if self.settings_window is not None:
            self.settings_window.refresh()
        if self.entry.currentText().strip():
            self.lookup()

    def choose_direction(self, to_latin: bool):
        """Keeps the direction chosen with its buttons for the next
        start."""
        problem = self.choices.set_to_latin(to_latin)
        if problem:
            self.status.setText(problem)

    def set_direction(self, to_latin: bool):
        """The direction shown and used, but not kept (words given)."""
        self.choices.to_latin = to_latin
        button = self.to_latin if to_latin else self.to_language
        button.blockSignals(True)
        button.setChecked(True)
        button.blockSignals(False)

    def choose_source(self, source: str):
        """The choice of "Search in": kept, and the words looked up again
        there."""
        problem = self.choices.set_source(source)
        self.show_source()
        if problem:
            self.status.setText(problem)
        if self.entry.currentText().strip():
            self.lookup()

    def set_source(self, source: str):
        """SOURCE chosen and kept, and its button checked."""
        problem = self.choices.set_source(source)
        if problem:
            self.status.setText(problem)
        button = self.source_buttons[source]
        button.blockSignals(True)
        button.setChecked(True)
        button.blockSignals(False)

    def show_source(self):
        """What Logeion cannot do (search to Latin, the meanings in a
        language, the fuzzy search), and the dictionary editor, greyed
        out while it is chosen."""
        on = self.choices.logeion
        if on:
            self.set_direction(False)
        #  (el editor edita este diccionario, no el de Logeion)
        self.edit_action.setEnabled(not on and not read_only(self.datadir))
        self.fill_dictionaries()
        self.to_latin.setEnabled(not on)
        self.fuzzy_box.setEnabled(not on)
        self.language.setEnabled(self.session is not None and not on)

    def fill_dictionaries(self):
        """The list beside "Search in": Logeion's dictionaries, or py-words'
        own in the language of the meanings, with the one chosen."""
        on = self.choices.logeion
        language = self.session.language.code if self.session else 'en'
        if self.dictionaries_of == (on, language):
            return
        self.dictionaries_of = (on, language)
        self.dictionaries.blockSignals(True)
        self.dictionaries.clear()
        if on:
            for code in logeion.DICTIONARIES:
                self.dictionaries.addItem(logeion.dictionary_name(code), code)
            current = self.choices.dictionary
        else:
            for code in dictionaries.available(language):
                self.dictionaries.addItem(dictionaries.name(code), code)
            # (uno de otro idioma: todos, mientras tanto)
            current = dictionaries.effective(self.choices.meanings_from,
                                             language)
        self.dictionaries.setCurrentIndex(
            max(0, self.dictionaries.findData(current)))
        self.dictionaries.setToolTip(
            tr("Logeion's dictionary") if on else
            tr('Only the entries of this dictionary'))
        self.dictionaries.blockSignals(False)

    def choose_dictionary(self):
        """A dictionary chosen in the list: of Logeion (kept, and the
        results shown again with it; Logeion is not asked again), or of
        py-words (kept, and the words looked up again)."""
        if not self.choices.logeion:
            code = self.dictionaries.currentData() or dictionaries.ALL
            if code == dictionaries.effective(
                    self.choices.meanings_from,
                    self.session.language.code if self.session else 'en'):
                return
            problem = self.choices.set_meanings_from(code)
            if self.session is not None:
                self.session.meanings_from = code
            if problem:
                self.status.setText(problem)
            if self.shown is not None and self.entry.currentText().strip():
                self.lookup()
            return
        code = self.dictionaries.currentData() or logeion.ALL
        if code == self.choices.dictionary:
            return
        problem = self.choices.set_dictionary(code)
        if problem:
            self.status.setText(problem)
        if self.shown_words is not None:
            self.results.show_logeion(self.shown_words, code)

    def show_language(self):
        """The language of the meanings, in its list and on the direction
        buttons."""
        name = tr(self.session.language.name)
        self.language.blockSignals(True)
        self.language.setCurrentText(name)
        self.language.blockSignals(False)
        self.to_language.setText(tr('Latin → {language}', language=name))
        self.to_latin.setText(tr('{language} → Latin', language=name))

    def choose_language(self):
        code = self.languages.get(self.language.currentText())
        if code is None or self.session is None or \
                code == self.session.language.code:
            return
        self.change_setting('language', code)
        self.show_language()
        if self.session.notice:
            self.status.setText(self.session.notice)

    def settings_dialog(self):
        """Opens the dialogue with every setting (or brings it forward)."""
        if self.session is None:
            return
        if self.settings_window is not None and \
                self.settings_window.isVisible():
            self.settings_window.raise_()
            self.settings_window.activateWindow()
            return
        self.settings_window = SettingsDialog(
            self, self.setting, self.change_setting, NAME,
            clear_history=self.clear_history, fonts=self.fonts.dialog,
            background=lambda on: background(self, on))
        self.settings_window.show()

    # El tamaño de la ventana ------------------------------------------------

    #  The size at the first start, and the smallest one taken from
    #  config.toml (logical pixels: Qt scales them on a HiDPI screen)
    SIZE = (1040, 680)
    MIN_SIZE = (320, 240)

    def restore_size(self):
        """The size the window had when it was last closed ([window] in
        config.toml), or SIZE."""
        kept = config.section(gui_tray.SECTION)
        size = []
        for key, usual, least in zip(('width', 'height'), self.SIZE,
                                     self.MIN_SIZE):
            value = kept.get(key)
            #  (un valor raro, escrito a mano: el de siempre)
            ok = isinstance(value, int) and not isinstance(value, bool) \
                and least <= value <= 20000
            size.append(value if ok else usual)
        self.resize(*size)
        if kept.get('maximized') is True:
            self.setWindowState(self.windowState() |
                                Qt.WindowState.WindowMaximized)

    def keep_size(self):
        """Keeps the size of the window for the next start (silently: if
        config.toml cannot be written, it is not worth a message)."""
        maximized = self.isMaximized()
        #  (maximizada, se guarda el tamaño que tendrá al dejar de serlo)
        size = self.normalGeometry().size() if maximized else self.size()
        values = {'width': size.width(), 'height': size.height(),
                  'maximized': maximized}
        kept = config.section(gui_tray.SECTION)
        if all(kept.get(k) == v for k, v in values.items()):
            return
        try:
            config.update(gui_tray.SECTION, {**kept, **values})
        except (OSError, ConfigError):
            pass

    def closeEvent(self, event):
        self.keep_size()
        super().closeEvent(event)

    # En segundo plano -----------------------------------------------------

    def show_window(self, query: str = '', to_latin: bool | None = None):
        """The window shown again (from the tray, or for another start of
        the program), with QUERY looked up in it if given; TO_LATIN is its
        direction (None: the one shown)."""
        if self.isMinimized():
            self.showNormal()
        self.show()
        self.raise_()
        self.activateWindow()
        if not query.strip():
            return
        direction = self.choices.to_latin if to_latin is None \
            else to_latin
        if self.session is None:
            self.query = (query, direction)     # (when it is ready)
        else:
            self.look_up(query, direction)

    def quit_program(self):
        """Dictionary > Quit: the window closed; the program in the
        background goes on, in the tray, unless the settings say that Quit
        ends it too (the tray's own Quit always ends it)."""
        if background_active() and not gui_tray.quit_ends_all():
            self.close()
        else:
            end()

    def other_direction(self):
        """F2: the other direction (not with Logeion: Latin only)."""
        if self.choices.logeion:
            self.status.setText(tr('Logeion is searched in Latin only.'))
            return
        (self.to_language if self.choices.to_latin else self.to_latin).click()

    def other_source(self):
        """F8: this dictionary or Logeion, the one not chosen."""
        other = logeion.LOCAL if self.choices.logeion else logeion.LOGEION
        self.source_buttons[other].click()

    def copy_results(self):
        """F7: all the results, as text, in the clipboard."""
        QApplication.clipboard().setText(self.results.plain_text())
        self.status.setText(tr('The results were copied.'))

    def forget_history(self):
        """F9: the history of the searches cleared, as in Settings."""
        self.clear_history()
        self.status.setText(tr('The history of the searches is cleared.'))

    def clear_history(self):
        self.history.clear()
        text = self.entry.currentText()
        self.entry.clear()
        self.entry.setEditText(text)

    # Las búsquedas --------------------------------------------------------

    def look_up(self, query: str, to_latin: bool = False):
        """Looks QUERY up (a word clicked in the results), in the
        direction given."""
        if self.session is None or self.busy:
            return
        if to_latin and self.choices.logeion:
            #  (un ejemplo hacia el latín, que solo hace este diccionario)
            self.set_source(logeion.LOCAL)
            self.show_source()
        self.set_direction(to_latin)
        self.entry.setEditText(query)
        self.lookup()

    def explain_codes(self, codes: str) -> str:
        return guide.explain_codes(codes, self.datadir)

    def explain_analysis(self, analysis: str) -> str:
        return guide.explain_analysis(analysis, self.gloss_table)

    def remember(self, line: str):
        """LINE in the history, and the list of the search box again."""
        self.history.add(line)
        self.entry.blockSignals(True)
        self.entry.clear()
        self.entry.addItems(self.history.recent())
        self.entry.setCurrentIndex(-1)
        self.entry.setEditText(line)
        self.entry.blockSignals(False)

    def lookup(self):
        line = self.entry.currentText().strip()
        if not line or self.session is None or self.busy:
            return
        self.remember(line)
        self.set_busy(True)
        if self.choices.logeion:
            self.lookup_logeion(line)
            return
        self.status.setText(tr('Looking up…'))
        reverse = self.choices.to_latin
        meanings_from = self.choices.meanings_from

        def work():
            with self.lock:
                self.session.reverse = reverse
                self.session.meanings_from = meanings_from
                try:
                    result = self.session.lookup(line)
                except Exception as e:      # show it, keep going
                    result = tr('(error: {error})', error=e)
            self.bridge.later(self.show_found, result, reverse)
        self.bridge.run(work)

    def look_up_or_stop(self):
        """The button: Look up, or, while Logeion is asked, Stop."""
        if self.stopping is not None:
            self.stopping.set()
            self.button.setEnabled(False)   # (hasta que pare)
            self.status.setText(tr('Stopping…'))
        else:
            self.lookup()

    def lookup_logeion(self, line: str):
        """Looks the words of LINE up in Logeion: their lemmas (from the
        analysis here), and then the pages of these (from the internet),
        counted in the status line; the button stops it."""
        self.status.setText(tr('Asking Logeion…'))
        stopping = self.stopping = threading.Event()
        self.button.setText(tr('Stop'))
        self.button.setEnabled(True)

        def progress(done, total):
            self.bridge.later(self.logeion_progress, done, total)

        def work():
            try:
                with self.lock:
                    words = logeion.queries(self.session, line)
                self.logeion.fetch(words, progress, stopping.is_set)
            except logeion.Cancelled:
                self.bridge.later(self.stopped)
                return
            except Exception as e:          # show it, keep going
                self.bridge.later(self.show_found,
                                  tr('(error: {error})', error=e))
                return
            self.bridge.later(self.show_logeion, words)
        self.bridge.run(work)

    def logeion_progress(self, done: int, total: int):
        if self.stopping is not None and not self.stopping.is_set():
            self.status.setText(tr('Asking Logeion… {done} of {total}',
                                   done=done, total=total))

    def stopped(self):
        """Logeion stopped: the results shown before stay."""
        self.done()
        self.status.setText(tr('Stopped.'))

    def show_logeion(self, words):
        self.welcome = False
        self.shown, self.shown_words = None, words
        self.results.show_logeion(words, self.choices.dictionary)
        self.visit()
        self.done()

    def show_welcome(self):
        """The welcome text, with examples to click."""
        code = self.session.language.code if self.session else 'en'
        self.results.show_welcome(tr(WELCOME), guide.examples(code))

    def show_results(self, text: str, to_latin: bool):
        self.shown, self.shown_words = (text, to_latin), None
        plain = self.session is None or \
            self.session.settings.pearse_codes   # (otra disposición)
        self.results.show_text(text, to_latin, styled=not plain)

    def show_found(self, result, to_latin=False):
        self.welcome = False
        self.show_results(result.strip('\n') or tr('(no results)'),
                          to_latin)
        self.visit()
        self.done()

    # Atrás y Adelante ------------------------------------------------------

    #  How many results Back can go to
    VISITED = 50

    def visit(self):
        """Remembers the results just shown, for Back (what was ahead of
        the place shown, for Forward, is forgotten)."""
        here = (self.entry.currentText(), self.shown, self.shown_words)
        del self.visited[self.place + 1:]
        self.visited.append(here)
        del self.visited[:-self.VISITED]
        self.place = len(self.visited) - 1
        self.go_states()

    def go(self, step: int):
        """Back (-1) or Forward (1): the results shown before, again,
        without searching."""
        place = self.place + step
        if self.busy or not 0 <= place < len(self.visited):
            return
        self.place = place
        query, shown, words = self.visited[place]
        self.welcome = False
        self.entry.setEditText(query)
        if words is not None:
            self.shown, self.shown_words = None, words
            self.results.show_logeion(words, self.choices.dictionary)
        else:
            self.show_results(*shown)
        self.go_states()

    def go_states(self):
        """Back and Forward, in grey where there is nothing."""
        if hasattr(self, 'back_action'):
            self.back_action.setEnabled(self.place > 0)
            self.forward_action.setEnabled(
                self.place < len(self.visited) - 1)

    def eventFilter(self, watched, event):
        #  los botones laterales del ratón, sobre los resultados
        if event.type() == QEvent.Type.MouseButtonPress:
            if event.button() == Qt.MouseButton.BackButton:
                self.go(-1)
                return True
            if event.button() == Qt.MouseButton.ForwardButton:
                self.go(1)
                return True
        return super().eventFilter(watched, event)

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.BackButton:
            self.go(-1)
        elif event.button() == Qt.MouseButton.ForwardButton:
            self.go(1)
        else:
            super().mousePressEvent(event)

    def done(self):
        """After a search: ready for the next one, its text selected."""
        if self.stopping is not None:
            #  (el botón vuelve a buscar)
            self.stopping = None
            self.button.setText(tr('Look up'))
        self.status.setText(tr('Ready.'))
        self.set_busy(False)
        self.entry.lineEdit().selectAll()
        self.entry.setFocus()

    def vocabulary(self, text: str | None = None):
        """Shows the vocabulary of TEXT (by default, what is in the search
        box): its lemmas, the most frequent first."""
        if text is None:
            text = self.entry.currentText().strip()
        if not text.strip() or self.session is None or self.busy:
            return
        self.set_busy(True)
        self.status.setText(tr('Making the vocabulary…'))

        def work():
            with self.lock:
                try:
                    result = self.session.vocabulary(text)
                except Exception as e:      # show it, keep going
                    result = tr('(error: {error})', error=e)
            self.bridge.later(self.show_found, result, False)
        self.bridge.run(work)

    def vocabulary_file(self):
        """Asks for a file of Latin text and shows its vocabulary."""
        name, _ = QFileDialog.getOpenFileName(
            self, tr('Vocabulary of a file…'), '',
            f'{tr("Text files")} (*.txt);;{tr("All files")} (*)')
        if not name:
            return
        try:
            with open(name, encoding='utf-8', errors='replace') as f:
                text = f.read()
        except OSError as e:
            error(self, NAME, str(e))
            return
        self.vocabulary(text)

    # Las otras ventanas ---------------------------------------------------

    def edit_dictionary(self):
        """Opens the dictionary editor; after a save, the dictionary is
        loaded again.  (Not while Logeion is chosen: its menu item is
        greyed out then.)"""
        if self.choices.logeion or self.session is None:
            return
        if self.editor_window is not None and self.editor_window.isVisible():
            self.editor_window.raise_()
            self.editor_window.activateWindow()
            return
        from words_edit_gui import EditorWindow
        try:
            self.editor_window = EditorWindow(
                self.datadir, on_save=self.reload,
                language=self.session.language.code)
        except Exception as e:              # (a bad data file, say)
            error(self, NAME, tr('Cannot open the editor:') + f'\n{e}')
            return
        self.editor_window.show()

    def reload(self):
        self.set_busy(True)
        self.status.setText(tr('Loading the dictionary again…'))
        self.bridge.run(self.load)

    def help(self):
        """A window with the help (see guide.py): how to search, and how
        to read the results."""
        if self.session is None:
            return                      # (el diccionario se está cargando)
        if self.help_window is not None:
            self.help_window.close()    # (se hace de nuevo: los idiomas
                                        # pueden haber cambiado)
        win = self.help_window = QDialog(self)
        win.setWindowTitle(tr('{name}: help', name=NAME))
        win.resize(820, 660)
        layout = QVBoxLayout(win)
        text = QTextBrowser()
        text.setOpenExternalLinks(True)
        with self.lock:
            blocks = guide.blocks(self.session, guide.paragraphs(
                guide.WINDOW) + [guide.configuration()])
        mono = html.escape(self.fonts.text.family())
        text.document().setDefaultStyleSheet(
            'h3 { margin-top: 14px; margin-bottom: 4px; }'
            'p, li { margin-bottom: 6px; }'
            f'pre {{ font-family: "{mono}"; margin-left: 16px; }}')
        text.document().setDocumentMargin(14)
        text.setHtml(guide.html(blocks))
        layout.addWidget(text)
        buttons = QHBoxLayout()
        buttons.addStretch()
        close = QPushButton(tr('Close'))
        close.clicked.connect(win.close)
        buttons.addWidget(close)
        layout.addLayout(buttons)
        win.show()
        text.setFocus()

    def whats_new(self):
        """A window with what each version brought (see news.py), in the
        language of the interface, the newest first."""
        if self.news_window is not None:
            self.news_window.close()    # (otra vez: el idioma pudo cambiar)
        win = self.news_window = QDialog(self)
        win.setWindowTitle(tr('{name}: what\'s new', name=NAME))
        win.resize(760, 620)           # (Qt lo escala)
        layout = QVBoxLayout(win)
        text = QTextBrowser()
        text.setOpenExternalLinks(True)
        mono = html.escape(self.fonts.text.family())
        text.document().setDefaultStyleSheet(
            'h3 { margin-top: 14px; margin-bottom: 4px; }'
            'li { margin-bottom: 6px; }'
            f'code {{ font-family: "{mono}"; }}')
        text.document().setDocumentMargin(14)
        notes = news.read()
        text.setHtml(news.as_html(notes) if notes else html.escape(
            tr('The notes of the versions could not be read.')))
        layout.addWidget(text)
        buttons = QHBoxLayout()
        buttons.addStretch()
        close = QPushButton(tr('Close'))
        close.setDefault(True)
        close.clicked.connect(win.close)
        buttons.addWidget(close)
        layout.addLayout(buttons)
        win.show()
        text.setFocus()

    def about(self):
        """A small window with the credits."""
        win = QDialog(self)
        win.setWindowTitle(tr('About {name}', name=NAME))
        layout = QVBoxLayout(win)
        layout.setContentsMargins(20, 18, 20, 14)
        heading = QLabel(f'{NAME} {VERSION}')
        big = QFont(heading.font())
        big.setPointSize(big.pointSize() + 6)
        big.setBold(True)
        heading.setFont(big)
        layout.addWidget(heading)
        credits = QLabel(credits_html(about()))
        credits.setTextFormat(Qt.RichText)
        credits.setOpenExternalLinks(True)
        credits.setTextInteractionFlags(Qt.TextBrowserInteraction)
        layout.addWidget(credits)
        buttons = QHBoxLayout()
        buttons.addStretch()
        page = QPushButton(tr('Open the {name} project page', name=NAME))
        page.clicked.connect(lambda: webbrowser.open(URL))
        close = QPushButton(tr('Close'))
        close.setDefault(True)
        close.clicked.connect(win.accept)
        buttons.addWidget(page)
        buttons.addWidget(close)
        layout.addSpacing(8)
        layout.addLayout(buttons)
        win.setModal(True)
        win.show()
        self.about_window = win         # (para las pruebas)

    def set_busy(self, busy: bool):
        if busy != self.busy:
            if busy:
                QApplication.setOverrideCursor(Qt.WaitCursor)
            else:
                QApplication.restoreOverrideCursor()
        self.busy = busy
        self.button.setEnabled(not busy)


def credits_html(text: str) -> str:
    """The credits TEXT as rich text, with the commit (a line 'Commit:
    URL') as a link that shows its short hash."""
    out = []
    for line in text.split('\n'):
        if line.startswith('Commit: '):
            label, url = line.split(' ', 1)
            out.append(f'{html.escape(label)} <a href="{html.escape(url)}">'
                       f'{html.escape(url.rsplit("/", 1)[1][:7])}</a>')
        else:
            out.append(html.escape(line))
    return '<br>'.join(out)


#  El programa en segundo plano, si lo está (véase gui_tray.py)
_INSTANCE: gui_tray.Instance | None = None


def background(window: App, on: bool) -> bool:
    """Keeps running in the background (ON), with WINDOW shown again from
    the tray or for another start, or not, from now on.  Whether it
    could."""
    global _INSTANCE
    if on:
        if _INSTANCE is None:
            _INSTANCE = gui_tray.Instance(window.show_window, end)
        return _INSTANCE.start()
    if _INSTANCE is not None:
        _INSTANCE.stop()
    return True


def background_active() -> bool:
    """Whether the program runs in the background now."""
    return _INSTANCE is not None and _INSTANCE.active


def end():
    """Ends the program, also if it runs in the background."""
    if _INSTANCE is not None:
        _INSTANCE.stop()
    QApplication.instance().quit()


def main(argv: list[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    #  --background: en la bandeja, sin ventana (al empezar la sesión);
    #  --no-tray: esta vez sin segundo plano, y sin pasarle la búsqueda a
    #  uno que ya corre (para probar una versión sin cerrar la otra)
    interface.use_configured()      # (la ayuda, en su idioma)
    query, to_latin, given = arguments.window(argv, 'words_gui.py', {
        '--background': tr('start in the system tray, without a window'),
        '--no-tray': tr('this time, a window of its own, not in the '
                        'background')})
    hidden = '--background' in given
    no_tray = '--no-tray' in given
    if hidden and no_tray:
        print('words_gui.py: --background and --no-tray cannot go '
              'together', file=sys.stderr)
        return 2
    #  Si el programa ya corre en segundo plano, él muestra su ventana (y
    #  busca), y este arranque termina aquí, antes de hacer nada más (un
    #  socket local no necesita la aplicación de Qt)
    if hidden and gui_tray.running():
        return 0
    if not hidden and not no_tray and gui_tray.enabled() and \
            gui_tray.send(query, to_latin):
        return 0
    interface.use_configured()
    app = application()
    translate_qt(interface.code())
    Theme.of()
    Fonts.of()
    datadir = default_datadir()
    if not os.path.isfile(os.path.join(datadir, DICTIONARY)):
        datadir = QFileDialog.getExistingDirectory(
            None, tr('Choose the folder containing {file}',
                     file=DICTIONARY))
        if not datadir:
            return 1
    window = App(datadir, query, to_latin)
    if hidden:
        #  solo el icono de la bandeja; la ventana, oculta, carga el
        #  diccionario mientras tanto
        if not background(window, True):
            print('words_gui.py: it could not start in the background',
                  file=sys.stderr)
            return 1
    else:
        window.show()
        if gui_tray.enabled() and not no_tray:
            background(window, True)
    app.exec()
    return 0


if __name__ == '__main__':
    sys.exit(main())
