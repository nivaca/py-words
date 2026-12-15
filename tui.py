"""Lo que comparten los programas de pantalla completa en la terminal
(words_tui.py, words_edit.py): teclas, una línea de texto para editar y
una pantalla con cuadros y preguntas.  Está construido sobre curses (en
Windows necesita el paquete windows-curses)."""

import curses

from interface import tr, yes

SEP = ' — '                     # entre un valor y su descripción


def ctrl(c):
    return ord(c) & 0x1f


ENTER = (10, 13, curses.KEY_ENTER)
BACKSPACE = (curses.KEY_BACKSPACE, 127, 8)


class Field:
    """A line of the form: a text field, or one with choices."""

    def __init__(self, key, label, value, options=None):
        self.key = key              # 'pos', 'stem0', 'decl', 'meaning' ...
        self.label = label
        self.value = value
        self.options = options or []    # [(valor, descripción)]
        self.cursor = len(value)

    @property
    def choice(self):
        return bool(self.options) and self.key not in ('decl', 'conj')

    def shown(self):
        for v, d in self.options:
            if v == self.value and d:
                return self.value + SEP + d
        return self.value

    def cycle(self, step):
        values = [v for v, _ in self.options]
        i = values.index(self.value) if self.value in values else -1
        self.value = values[(i + step) % len(values)]
        self.cursor = len(self.value)

    def key_press(self, ch):
        """Edits the text; returns whether the key was used."""
        code = ord(ch) if isinstance(ch, str) and len(ch) == 1 else ch
        v, c = self.value, self.cursor
        if code in BACKSPACE:
            if c > 0:
                self.value, self.cursor = v[:c - 1] + v[c:], c - 1
        elif code == curses.KEY_DC:
            self.value = v[:c] + v[c + 1:]
        elif code == curses.KEY_LEFT:
            self.cursor = max(0, c - 1)
        elif code == curses.KEY_RIGHT:
            self.cursor = min(len(v), c + 1)
        elif code == curses.KEY_HOME:
            self.cursor = 0
        elif code == curses.KEY_END:
            self.cursor = len(v)
        elif isinstance(ch, str) and ch.isprintable():
            self.value, self.cursor = v[:c] + ch + v[c:], c + len(ch)
        else:
            return False
        return True


class Screen:
    """A full-screen program on the curses window SCR: writing, boxes and
    prompts."""

    def __init__(self, screen):
        self.scr = screen

    def put(self, y, x, text, attr=0):
        h, w = self.scr.getmaxyx()
        if 0 <= y < h and x < w:
            try:
                self.scr.addnstr(y, x, text, w - x - (1 if y == h - 1
                                                      else 0), attr)
            except curses.error:
                pass

    @staticmethod
    def scrolled(field, width):
        """Where a text field's visible part starts, so that its cursor is
        on the screen."""
        if width <= 1 or field.cursor < width:
            return 0
        return field.cursor - width + 1

    # Small windows ---------------------------------------------------------

    #  El recuadro más pequeño que se dibuja: el borde y una línea
    MIN_BOX = (3, 6)

    def box_size(self, title, lines):
        """The height and width of the box for LINES (and where it goes),
        on the screen as it is now; None if the screen is too small."""
        h, w = self.scr.getmaxyx()
        if h < self.MIN_BOX[0] or w < self.MIN_BOX[1]:
            return None
        want_w = max([len(title) + 6] + [len(s) + 4 for s in lines])
        #  (un margen de dos alrededor, si cabe)
        bw = max(min(w, self.MIN_BOX[1]), min(w - 4, want_w))
        bh = max(min(h, self.MIN_BOX[0]), min(h - 4, len(lines) + 2))
        return bh, bw, (h - bh) // 2, (w - bw) // 2

    def redraw(self):
        """Draws the screen behind a box again (after a resize)."""
        draw = getattr(self, 'draw', None)
        if draw is not None:
            draw()

    def popup(self, title, lines, choose=False, start=0):
        """Shows LINES in a box; with CHOOSE, returns the index chosen
        (None if cancelled).  Up/Down/PgUp/PgDn scroll, Esc closes.  The
        box follows the size of the terminal; one too small to hold it
        closes it (as if cancelled)."""
        pos, top = start, 0
        size = win = None
        while True:
            now = self.box_size(title, lines)
            if now is None:
                curses.beep()
                return None
            if now != size:
                #  (otro tamaño: la ventana de curses se hace de nuevo)
                size = now
                bh, bw, y, x = size
                win = curses.newwin(bh, bw, y, x)
                win.keypad(True)
            rows = bh - 2
            if pos < top:
                top = pos
            elif pos >= top + rows:
                top = pos - rows + 1
            win.erase()
            win.box()
            try:
                win.addnstr(0, 2, f' {title} ', max(0, bw - 4))
            except curses.error:
                pass
            for i, line in enumerate(lines[top:top + rows]):
                attr = curses.A_REVERSE if choose and top + i == pos else 0
                try:
                    win.addnstr(1 + i, 2, line, max(0, bw - 4), attr)
                except curses.error:
                    pass
            win.refresh()
            ch = win.get_wch()
            if ch == curses.KEY_RESIZE:
                #  lo de atrás, de nuevo, y el recuadro a la medida nueva
                self.redraw()
                continue
            if ch in ('\x1b', 27):
                return None
            if ch in ('\n', '\r') or ch in ENTER:
                return pos if choose else None
            if ch == curses.KEY_UP:
                pos = max(0, pos - 1) if choose else max(0, top - 1)
                if not choose:
                    top = pos
            elif ch == curses.KEY_DOWN:
                if choose:
                    pos = min(len(lines) - 1, pos + 1)
                else:
                    top = pos = min(max(0, len(lines) - rows), top + 1)
            elif ch == curses.KEY_PPAGE:
                pos = max(0, pos - rows)
                if not choose:
                    top = pos
            elif ch == curses.KEY_NPAGE:
                pos = min(len(lines) - 1, pos + rows)
                if not choose:
                    top = pos = min(max(0, len(lines) - rows), pos)
            elif not choose:
                return None

    def ask(self, prompt):
        """A line of text from the user (None if cancelled)."""
        field = Field('ask', prompt, '')
        while True:
            #  (the size is read each time: the terminal may change)
            h, w = self.scr.getmaxyx()
            y = max(0, h - 2)
            self.put(y, 0, (prompt + ' ' + field.value).ljust(max(0, w - 1)),
                     curses.A_BOLD)
            try:
                self.scr.move(y, max(0, min(len(prompt) + 1 + field.cursor,
                                            w - 1)))
                curses.curs_set(1)
            except curses.error:
                pass
            ch = self.scr.get_wch()
            if ch == curses.KEY_RESIZE:
                self.redraw()
                continue
            if ch in ('\x1b', 27):
                return None
            if ch in ('\n', '\r') or ch in ENTER:
                return field.value
            field.key_press(ch)

    def confirm(self, question):
        return yes(self.ask(question + ' ' + tr('(y/n)')))
