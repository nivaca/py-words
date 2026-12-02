"""Los resultados en la ventana: el mismo texto que imprime words.py,
dispuesto para la vista y con cosas en las que hacer clic.

* cada línea lleva el estilo de lo que es (véase layout.py): la palabra
  buscada (en negrita, más grande), la línea de una entrada (su forma de
  diccionario en negrita y en color, sus códigos entre corchetes en
  gris), el significado, las formas (el análisis en otro color) y las
  notas (en gris, en cursiva).  Con los códigos de Pearse el texto se
  muestra tal cual;
* la forma de diccionario de una entrada es un enlace a su búsqueda, y un
  doble clic en una palabra la busca (hacia el latín, si es una palabra de
  los significados);
* al señalar los códigos o un análisis, un globo dice qué significan;
* un clic derecho ofrece Copiar, Buscar la palabra, Seleccionar todo y
  Buscar en los resultados; Ctrl-F abre la barra de búsqueda;
* las entradas de Logeion se ajustan al ancho de los resultados, y de
  nuevo cuando este cambia.

El texto se escribe con un QTextCursor, no como HTML, para que los
espacios de las columnas queden como vienen.  Los colores siguen el
aspecto claro u oscuro, y las fuentes las elegidas: cuando cambian, lo
mostrado se dibuja otra vez.
"""

from __future__ import annotations

import webbrowser

from PySide6.QtCore import QTimer, Qt, Signal
from PySide6.QtGui import (QColor, QFont, QFontInfo, QKeySequence,
                           QTextBlockFormat, QTextCharFormat, QTextCursor,
                           QTextDocument)
from PySide6.QtWidgets import (QHBoxLayout, QLabel, QLineEdit, QMenu,
                               QPushButton, QTextBrowser, QTextEdit,
                               QVBoxLayout, QWidget)

import logeion
from interface import tr
from layout import FORM_LINE, CODES, HEADWORD, WORD, analysis_of, kind_of
from logeion_api import entry_target
from logeion_render import Style
from logeion_text import styled_segments

#  Los colores de lo que lleva estilo, en el aspecto claro y en el oscuro
COLOURS = {
    False: {'headword': '#8a2c1f', 'form': '#55534d', 'analysis': '#245a8a',
            'muted': '#77756e', 'found': '#ffe58a', 'found_now': '#ffb84d'},
    True: {'headword': '#e8957f', 'form': '#b8b4aa', 'analysis': '#8fb8e0',
           'muted': '#9a9890', 'found': '#5c4d16', 'found_now': '#8a5f10'},
}
#  Cuánto más alta que el texto es cada línea (en por ciento)
LINE_HEIGHT = 125


class View(QTextBrowser):
    """The text of the results, with the double click and the menu of a
    right click."""

    double_clicked = Signal(int)        # (la posición en el texto)

    def __init__(self, owner: 'Results'):
        super().__init__()
        self.owner = owner
        self.setObjectName('results')
        self.setOpenLinks(False)
        self.setOpenExternalLinks(False)
        self.setTextInteractionFlags(Qt.TextBrowserInteraction)
        self.document().setDocumentMargin(14)

    def mouseDoubleClickEvent(self, event):
        position = self.cursorForPosition(event.position().toPoint())
        if not self.owner.double_click(position.position()):
            super().mouseDoubleClickEvent(event)

    def contextMenuEvent(self, event):
        position = self.cursorForPosition(event.pos()).position()
        self.owner.menu(position).exec(event.globalPos())

    def resizeEvent(self, event):
        super().resizeEvent(event)
        self.owner.rewrap_later()


class Results(QWidget):
    """The results, with the find bar.  ON_LOOKUP(query, to_latin) looks a
    word up; EXPLAIN_CODES and EXPLAIN_ANALYSIS give the text of the
    tooltips ('' for none)."""

    def __init__(self, fonts, theme, on_lookup,
                 explain_codes=lambda codes: '',
                 explain_analysis=lambda analysis: ''):
        super().__init__()
        self.fonts, self.theme = fonts, theme
        self.on_lookup = on_lookup
        self.explain_codes = explain_codes
        self.explain_analysis = explain_analysis
        self.links: list[tuple[str, bool]] = []
        self.urls: list[str] = []
        self.logeion_words = None       # (los resultados de Logeion mostrados)
        self.logeion_width = 0
        self.logeion_dictionary = logeion.ALL
        self.to_latin_words = False     # (lo buscado no es latín)
        self.shown = None               # (cómo dibujar otra vez lo mostrado)
        self.matches: list[QTextCursor] = []
        self.match = -1

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(6)
        self.text = View(self)
        self.text.anchorClicked.connect(self._follow)
        layout.addWidget(self.text)
        self.find_bar = self._find_bar()
        layout.addWidget(self.find_bar)
        self.find_bar.hide()

        self.rewrap_timer = QTimer(self)
        self.rewrap_timer.setSingleShot(True)
        self.rewrap_timer.setInterval(150)
        self.rewrap_timer.timeout.connect(self._rewrap)
        theme.changed.connect(self.redraw)
        fonts.changed.connect(self.redraw)
        self._formats()

    # Los estilos ----------------------------------------------------------

    def _formats(self):
        """The formats of the styled parts, in the fonts and colours now
        chosen."""
        c = COLOURS[self.theme.dark]
        base = QFont(self.fonts.text)
        self.text.setFont(base)

        def fmt(colour=None, bold=False, italic=False, larger=0):
            f = QTextCharFormat()
            font = QFont(base)
            font.setBold(bold)
            font.setItalic(italic)
            if larger:
                font.setPointSize(base.pointSize() + larger)
            f.setFont(font)
            if colour:
                f.setForeground(QColor(colour))
            return f
        link = self.theme.palette['link']
        self.f = {
            'plain': fmt(), 'word': fmt(bold=True, larger=2),
            'entry': fmt(bold=True), 'headword': fmt(c['headword'], True),
            'codes': fmt(c['muted']), 'note': fmt(c['muted'], italic=True),
            'detail': fmt(c['muted']), 'form': fmt(c['form']),
            'analysis': fmt(c['analysis']), 'meaning': fmt(),
            'lg_title': fmt(bold=True, larger=2),
            'lg_section': fmt(c['headword'], True),
            'lg_bold': fmt(bold=True), 'lg_italic': fmt(italic=True),
            'lg_bold_italic': fmt(bold=True, italic=True),
            'lg_dim': fmt(c['muted']), 'lg_example': fmt(c['analysis']),
            'lg_link': fmt(link)}
        self.colours = c

    def redraw(self):
        """Draws again what is shown (after a change of the look or of the
        fonts)."""
        self._formats()
        if self.shown is not None:
            top = self.text.verticalScrollBar().value()
            function, args = self.shown
            function(*args)
            self.text.verticalScrollBar().setValue(top)

    # La presentación ------------------------------------------------------

    def _start(self) -> QTextCursor:
        self.links, self.urls = [], []
        self.logeion_words = None
        self.matches, self.match = [], -1
        document = QTextDocument(self.text)
        document.setDocumentMargin(14)
        document.setDefaultFont(self.fonts.text)
        self.text.setDocument(document)
        self.text.setExtraSelections([])
        return QTextCursor(document)

    def _end(self):
        self.text.verticalScrollBar().setValue(0)
        if self.find_bar.isVisible() and self.find_entry.text():
            self._search()

    @staticmethod
    def _block(kind: str = '') -> QTextBlockFormat:
        b = QTextBlockFormat()
        b.setLineHeight(LINE_HEIGHT, 1)     # (ProportionalHeight)
        if kind in ('word', 'lg_head'):
            b.setTopMargin(10)
            b.setBottomMargin(3)
        return b

    def _new_line(self, cursor: QTextCursor, kind: str = ''):
        """A new block for a line of KIND (the first one is there
        already)."""
        if cursor.position() == 0 and cursor.block().length() == 1 and \
                not cursor.block().previous().isValid():
            cursor.setBlockFormat(self._block(kind))
        else:
            cursor.insertBlock(self._block(kind))

    def show_plain(self, text: str):
        """TEXT as it is (a message, or results in another layout)."""
        self.shown = (self.show_plain, (text,))
        cursor = self._start()
        for line in text.split('\n'):
            self._new_line(cursor)
            cursor.insertText(line, self.f['plain'])
        self._end()

    def show_text(self, text: str, to_latin: bool = False,
                  styled: bool = True):
        """The results TEXT; TO_LATIN: they are of a search to Latin (the
        words looked up are not Latin)."""
        if not styled:
            self.show_plain(text)
            return
        self.shown = (self.show_text, (text, to_latin, styled))
        self.to_latin_words = to_latin
        cursor = self._start()
        for line in text.split('\n'):
            self._line(cursor, line)
        self._end()

    def _line(self, cursor: QTextCursor, line: str):
        """One line of the results, in its style."""
        kind = kind_of(line)
        self._new_line(cursor, kind)
        base = self.f.get(kind, self.f['plain'])
        #  los trozos con su propio estilo: (inicio, fin, formato)
        pieces = []
        if kind == 'entry':
            m = HEADWORD.match(line)
            if m:
                pieces.append((m.start(1), m.end(1),
                               self._link_format(self.f['headword'],
                                                 m.group(1), False)))
            for m in CODES.finditer(line):
                f = QTextCharFormat(self.f['codes'])
                f.setToolTip(self.explain_codes(m.group(0).strip('[]')))
                pieces.append((m.start(), m.end(), f))
        elif kind == 'form':
            m = FORM_LINE.fullmatch(line)
            analysis = analysis_of(m.group(4))
            if analysis:
                f = QTextCharFormat(self.f['analysis'])
                f.setToolTip(self.explain_analysis(analysis))
                pieces.append((m.start(4), m.start(4) + len(analysis), f))
        at = 0
        for begin, end, f in sorted(pieces, key=lambda p: p[0]):
            if begin > at:
                cursor.insertText(line[at:begin], base)
            cursor.insertText(line[begin:end], f)
            at = end
        if at < len(line):
            cursor.insertText(line[at:], base)

    def _link_format(self, f: QTextCharFormat, query: str,
                     to_latin: bool) -> QTextCharFormat:
        """F, as a link that looks QUERY up."""
        out = QTextCharFormat(f)
        out.setAnchor(True)
        out.setAnchorHref(f'look:{len(self.links)}')
        self.links.append((query, to_latin))
        return out

    def show_welcome(self, text: str, examples: list[tuple[str, str, bool]]):
        """The text shown before the first search, with EXAMPLES to click:
        (label, query, to Latin)."""
        self.shown = (self.show_welcome, (text, examples))
        cursor = self._start()
        #  (un texto, no columnas: en la fuente de la ventana)
        #  (la familia que de verdad se usa: un alias como "Sans Serif"
        #  tomaría el tipo de ancho fijo del documento)
        ui = QFont(QFontInfo(self.font()).family(), self.font().pointSize())
        ui.setStyleHint(QFont.SansSerif)
        normal = QTextCharFormat()
        normal.setFont(ui)
        example = QTextCharFormat(normal)
        example.setFontWeight(QFont.Bold)
        example.setForeground(QColor(self.colours['headword']))
        for line in text.split('\n'):
            self._new_line(cursor)
            cursor.insertText(line, normal)
        self._new_line(cursor)
        self._new_line(cursor)
        cursor.insertText(tr('Try, for example:') + '  ', normal)
        for i, (label, query, to_latin) in enumerate(examples):
            if i:
                cursor.insertText('  ·  ', normal)
            cursor.insertText(label, self._link_format(example, query,
                                                       to_latin))
        self._end()

    def show_logeion(self, words: list, dictionary: str = logeion.ALL):
        """The entries of Logeion for WORDS (logeion.Word), wrapped to the
        width of the results: those of all its dictionaries, or of the one
        whose code is DICTIONARY."""
        self.logeion_dictionary = dictionary
        self._show_logeion(words, self._width())
        self.text.verticalScrollBar().setValue(0)

    def _width(self) -> int:
        """How many characters of the text font fit in a line."""
        margin = 2 * self.text.document().documentMargin()
        pixels = self.text.viewport().width() - margin
        if pixels < 50:                 # (aún no dibujado)
            pixels = 600
        advance = self.text.fontMetrics().horizontalAdvance('0') or 8
        return max(30, int(pixels // advance) - 1)

    def _show_logeion(self, words: list, width: int):
        self.shown = (self._show_logeion_again, (words,))
        cursor = self._start()
        self.logeion_words, self.logeion_width = words, width
        lines = logeion.render(words, Style(True), width,
                               self.logeion_dictionary, wrap_analysis=False)
        for kind, line in lines:
            if kind == logeion.ANALYSIS:
                self._line(cursor, line)    # (como los de este programa)
                continue
            self._new_line(cursor, 'lg_head' if kind == logeion.HEAD
                           else '')
            for piece, codes, url in styled_segments(line):
                f = self._format(codes)
                if kind == logeion.HEAD:
                    f = QTextCharFormat(self.f['lg_title'])
                if url:
                    f = self._url_format(f, url)
                cursor.insertText(piece, f)
        self._end()

    def _show_logeion_again(self, words):
        self._show_logeion(words, self._width())

    def _format(self, codes: tuple) -> QTextCharFormat:
        """The format of a piece of an entry of Logeion with the ANSI CODES
        (those of logeion_render.Style)."""
        if 4 in codes:
            return self.f['lg_title']
        if 36 in codes:
            return self.f['lg_section']
        if 1 in codes and 3 in codes:
            f = QTextCharFormat(self.f['lg_bold_italic'])
        elif 1 in codes:
            f = QTextCharFormat(self.f['lg_bold'])
        elif 3 in codes:
            f = QTextCharFormat(self.f['lg_italic'])
        else:
            f = QTextCharFormat(self.f['plain'])
        if 2 in codes:
            f.setForeground(QColor(self.colours['muted']))
        if 32 in codes:
            f.setForeground(QColor(self.colours['analysis']))
        return f

    def _url_format(self, f: QTextCharFormat, url: str) -> QTextCharFormat:
        """A link of an entry of Logeion: to a word of Logeion, looked up;
        else, to open in the browser."""
        out = QTextCharFormat(f)
        out.setForeground(QColor(self.theme.palette['link']))
        out.setAnchor(True)
        target = entry_target(url)
        if target is not None:
            out.setAnchorHref(f'look:{len(self.links)}')
            self.links.append((target[0], False))
        else:
            out.setAnchorHref(f'url:{len(self.urls)}')
            self.urls.append(url)
        return out

    def rewrap_later(self):
        """Wraps the entries of Logeion again, a moment after the width
        changes (as the window is being resized)."""
        if self.logeion_words is not None:
            self.rewrap_timer.start()

    def _rewrap(self):
        if self.logeion_words is not None and \
                self._width() != self.logeion_width:
            top = self.text.verticalScrollBar().value()
            self._show_logeion(self.logeion_words, self._width())
            self.text.verticalScrollBar().setValue(top)

    # Los clics ------------------------------------------------------------

    def _follow(self, url):
        kind, _, n = url.toString().partition(':')
        if self.text.textCursor().hasSelection():   # (una selección)
            return
        if kind == 'look':
            self.on_lookup(*self.links[int(n)])
        elif kind == 'url':
            webbrowser.open(self.urls[int(n)])

    def word_at(self, position: int) -> tuple[str, bool] | None:
        """(the word at POSITION, whether to look it up to Latin), or
        None."""
        block = self.text.document().findBlock(position)
        line = block.text()
        column = position - block.position()
        if self.logeion_words is None:
            kind = kind_of(line)
            if kind == 'form':
                #  (la forma entera, no un trozo de raíz-desinencia: arm-a
                #  es arma)
                m = FORM_LINE.fullmatch(line)
                if m.start(2) <= column < m.end(2):
                    return m.group(2).replace('-', ''), False
        else:
            kind = 'logeion'                # (Latin, as it is)
        word = next((m.group(0) for m in WORD.finditer(line)
                     if m.start() <= column <= m.end()), '')
        if len(word) < 2:
            return None
        to_latin = kind == 'meaning' or (kind == 'word' and
                                         self.to_latin_words)
        return word, to_latin

    def double_click(self, position: int) -> bool:
        found = self.word_at(position)
        if found:
            self.on_lookup(*found)
            return True
        return False

    def menu(self, position: int) -> QMenu:
        """The menu of a right click at POSITION."""
        t = self.text
        menu = QMenu(t)
        copy = menu.addAction(tr('Copy'), t.copy)
        copy.setEnabled(t.textCursor().hasSelection())
        copy.setShortcut(QKeySequence.Copy)
        found = self.word_at(position)
        if found:
            word, to_latin = found
            label = tr('Find “{word}” in Latin', word=word) if to_latin \
                else tr('Look up “{word}”', word=word)
            menu.addAction(label, lambda: self.on_lookup(word, to_latin))
        menu.addAction(tr('Select all'), t.selectAll)
        menu.addSeparator()
        find = menu.addAction(tr('Find in results…'), self.show_find)
        find.setShortcut(QKeySequence.Find)
        return menu

    # La búsqueda ----------------------------------------------------------

    def _find_bar(self) -> QWidget:
        bar = QWidget()
        row = QHBoxLayout(bar)
        row.setContentsMargins(0, 0, 0, 0)
        row.addWidget(QLabel(tr('Find:')))
        self.find_entry = FindEntry(self)
        self.find_entry.setMaximumWidth(260)
        self.find_entry.textEdited.connect(lambda _: self._search())
        row.addWidget(self.find_entry)
        previous = QPushButton(tr('Previous'))
        previous.clicked.connect(lambda: self.step(-1))
        following = QPushButton(tr('Next'))
        following.clicked.connect(lambda: self.step(1))
        row.addWidget(previous)
        row.addWidget(following)
        self.find_count = QLabel()
        self.find_count.setObjectName('muted')
        row.addWidget(self.find_count)
        row.addStretch()
        close = QPushButton(tr('Close'))
        close.clicked.connect(self.hide_find)
        row.addWidget(close)
        return bar

    def show_find(self):
        self.find_bar.show()
        self.find_entry.setFocus()
        self.find_entry.selectAll()

    def hide_find(self):
        self.find_bar.hide()
        self.matches, self.match = [], -1
        self.text.setExtraSelections([])
        self.find_count.setText('')
        self.text.setFocus()

    def _search(self):
        """Marks every place where the text of the find bar is."""
        self.matches, self.match = [], -1
        wanted = self.find_entry.text()
        if not wanted:
            self.find_count.setText('')
            self.text.setExtraSelections([])
            return
        document = self.text.document()
        cursor = QTextCursor(document)
        while True:
            cursor = document.find(wanted, cursor)
            if cursor.isNull():
                break
            self.matches.append(QTextCursor(cursor))
        if self.matches:
            self.find_count.setText(tr('{count} found',
                                       count=len(self.matches)))
            self.step(1)
        else:
            self.find_count.setText(tr('Not found'))
            self.text.setExtraSelections([])

    def step(self, step: int):
        """The next (or previous) place found, marked and shown."""
        if not self.matches:
            return
        self.match = (self.match + step) % len(self.matches)
        marks = []
        for i, cursor in enumerate(self.matches):
            mark = QTextEdit.ExtraSelection()
            mark.cursor = cursor
            mark.format.setBackground(QColor(self.colours[
                'found_now' if i == self.match else 'found']))
            marks.append(mark)
        self.text.setExtraSelections(marks)
        now = QTextCursor(self.matches[self.match])
        now.clearSelection()
        self.text.setTextCursor(now)
        self.text.ensureCursorVisible()

    def plain_text(self) -> str:
        return self.text.toPlainText()

    def anchors(self) -> list[tuple[str, str]]:
        """(text, href) of every link shown (for the tests)."""
        out = []
        block = self.text.document().begin()
        while block.isValid():
            it = block.begin()
            while not it.atEnd():
                frag = it.fragment()
                f = frag.charFormat()
                if f.isAnchor():
                    out.append((frag.text(), f.anchorHref()))
                it += 1
            block = block.next()
        return out

    def tooltip_at(self, text: str) -> str:
        """The tooltip of the first piece TEXT shown (for the tests)."""
        found = self.text.document().find(text)
        if found.isNull():
            return ''
        c = QTextCursor(found)
        c.setPosition(found.selectionStart() + 1)
        return c.charFormat().toolTip()


class FindEntry(QLineEdit):
    """The box of the find bar: Enter goes to the next place, Shift-Enter
    to the previous one, Escape closes the bar."""

    def __init__(self, owner: Results):
        super().__init__()
        self.owner = owner

    def keyPressEvent(self, event):
        key = event.key()
        if key in (Qt.Key_Return, Qt.Key_Enter):
            self.owner.step(-1 if event.modifiers() & Qt.ShiftModifier
                            else 1)
        elif key == Qt.Key_Escape:
            self.owner.hide_find()
        else:
            super().keyPressEvent(event)
