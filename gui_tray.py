"""El programa en segundo plano, con su icono en la bandeja del sistema
(el ajuste background de [window] en config.toml), como en py-pdftools.

Al cerrar la ventana, el programa sigue corriendo, con el diccionario ya
cargado y un icono en la bandeja (donde el escritorio la tiene), que
vuelve a abrir la ventana o termina el programa.  words_gui.py, arrancado
otra vez, le pasa a ese programa lo que se le pidió buscar (por un socket
local), y el programa muestra su ventana al instante, en lugar de
arrancar otro y cargar el diccionario de nuevo.

Salir, en la bandeja, termina el programa siempre; Diccionario > Salir
solo cierra la ventana, salvo que los ajustes digan que también lo
termina (quit_ends_all).  Empezar con la sesión (gui_autostart.py) es
empezar así, sin ventana: words_gui.py --background.
"""

from __future__ import annotations

import getpass
import json
import os

from PySide6.QtCore import QObject
from PySide6.QtNetwork import QLocalServer, QLocalSocket

import config
from interface import tr

#  La sección de config.toml, y sus claves
SECTION = 'window'
BACKGROUND, QUIT_ENDS_ALL = 'background', 'quit_ends_all'
#  To reach the program running: if it does not answer by then, another
#  one is started
TIMEOUT_MS = 1500
#  (la ruta de un socket de Unix no puede pasar de unos 108 bytes)
MAX_PATH = 100
SOCKET = 'py-words.socket'
#  Al empezar la sesión, la bandeja puede llegar tarde: se la espera este
#  tiempo (en segundos), mirando cada TRAY_CHECK_MS
TRAY_WAIT = 30
TRAY_CHECK_MS = 1000


def flatpak() -> str:
    """The ID of the Flatpak this program runs in ('' outside one)."""
    if os.path.isfile('/.flatpak-info'):
        return os.environ.get('FLATPAK_ID', '')
    return ''


def server_name() -> str:
    """The local socket of the program running: $PY_WORDS_SOCKET if set
    (the tests'), in the user's runtime folder where there is one (only
    the user can reach it), or else a name of the user's."""
    if os.environ.get('PY_WORDS_SOCKET'):
        return os.environ['PY_WORDS_SOCKET']
    runtime = os.environ.get('XDG_RUNTIME_DIR')
    #  (en un Flatpak cada arranque tiene su carpeta: solo app/ID es de
    #  todos)
    if runtime and flatpak():
        runtime = os.path.join(runtime, 'app', flatpak())
    if runtime and os.path.isdir(runtime) and \
            len(os.path.join(runtime, SOCKET)) <= MAX_PATH:
        return os.path.join(runtime, SOCKET)
    try:
        user = getpass.getuser()
    except (OSError, KeyError):
        user = 'user'
    return f'py-words-{user}'


def _setting(key: str) -> bool:
    return bool(config.section(SECTION).get(key, False))


def enabled() -> bool:
    """Whether the settings say to keep running in the background."""
    return _setting(BACKGROUND)


def quit_ends_all() -> bool:
    """Whether Dictionary > Quit also ends the program in the background."""
    return _setting(QUIT_ENDS_ALL)


def save(key: str, value: bool) -> None:
    """Keeps KEY (BACKGROUND or QUIT_ENDS_ALL) in config.toml, with the
    other keys of its section.  OSError or ConfigError if it cannot."""
    config.update(SECTION, {**config.section(SECTION), key: value})


def _ask(message: dict) -> bool:
    """Sends MESSAGE to the program running; whether it answered "ok"."""
    socket = QLocalSocket()
    socket.connectToServer(server_name())
    if not socket.waitForConnected(TIMEOUT_MS):
        return False
    socket.write(json.dumps(message).encode() + b'\n')
    #  (la respuesta dice que se leyó: si no, un programa que termina
    #  podría perderla)
    ok = socket.waitForBytesWritten(TIMEOUT_MS) and \
        socket.waitForReadyRead(TIMEOUT_MS) and \
        socket.readAll().data().strip() == b'ok'
    socket.disconnectFromServer()
    return ok


def running() -> bool:
    """Whether the program runs in the background already (it answers,
    and shows nothing)."""
    return _ask({'ping': True})


def send(query: str = '', to_latin: bool = False) -> bool:
    """Gives QUERY (none: only the window) to the program running in the
    background, if there is one.  Whether it took it."""
    return _ask({'show': True, 'query': query, 'to_latin': to_latin})


class Instance(QObject):
    """The program running in the background: its server (see send) and
    its tray icon.  SHOW(query, to_latin) shows the window (and looks
    QUERY up); QUIT() ends the program."""

    def __init__(self, show, quit_, parent=None):
        super().__init__(parent)
        self.show, self.quit = show, quit_
        self.server: QLocalServer | None = None
        self.tray = None
        self._menu = None
        self._waiting = None        # (the timer that waits for a tray)
        self._deadline = 0.0

    def start(self) -> bool:
        """Listens for the searches of other starts, and shows the tray
        icon.  Whether the server could start."""
        from PySide6.QtWidgets import QApplication
        if self.server is None:
            #  un socket que dejó un programa que se detuvo se quita antes;
            #  uno que corre contesta a send, y entonces este no arranca
            QLocalServer.removeServer(server_name())
            self.server = QLocalServer(self)
            self.server.setSocketOptions(
                QLocalServer.SocketOption.UserAccessOption)
            self.server.newConnection.connect(self._connection)
            if not self.server.listen(server_name()):
                self.server = None
                return False
        if not self._show_tray():
            #  sin bandeja, nada que vuelva a abrir la ventana: cerrarla
            #  termina el programa, mientras se espera una
            QApplication.instance().setQuitOnLastWindowClosed(True)
            self._wait_for_tray()
        return True

    def _wait_for_tray(self):
        """Looks for a tray every TRAY_CHECK_MS, for TRAY_WAIT seconds;
        if none comes, a program with no window shown ends."""
        import time
        from PySide6.QtCore import QTimer
        if self._waiting is None:
            self._deadline = time.monotonic() + TRAY_WAIT
            self._waiting = QTimer(self)
            self._waiting.setInterval(TRAY_CHECK_MS)
            self._waiting.timeout.connect(self._check_tray)
            self._waiting.start()

    def _check_tray(self):
        import time
        from PySide6.QtWidgets import QApplication
        if self._show_tray():
            self._stop_waiting()
        elif time.monotonic() >= self._deadline:
            self._stop_waiting()
            #  (en segundo plano de verdad, sin ventana: nadie lo vería)
            if not any(w.isVisible()
                       for w in QApplication.instance().topLevelWidgets()):
                self.quit()

    def _stop_waiting(self):
        if self._waiting is not None:
            self._waiting.stop()
            self._waiting = None

    def stop(self):
        """Back to a program that ends with its window."""
        from PySide6.QtWidgets import QApplication
        self._stop_waiting()
        if self.server is not None:
            self.server.close()
            self.server = None
        if self.tray is not None:
            self.tray.hide()
            self.tray = None
        QApplication.instance().setQuitOnLastWindowClosed(True)

    @property
    def active(self) -> bool:
        return self.server is not None

    def _connection(self):
        while self.server is not None and \
                self.server.hasPendingConnections():
            socket = self.server.nextPendingConnection()
            #  The other start writes its line as soon as it is connected:
            #  it is waited for here (TIMEOUT_MS at most)
            while not socket.canReadLine() and \
                    socket.waitForReadyRead(TIMEOUT_MS):
                pass
            self._read(socket)

    def _read(self, socket: QLocalSocket):
        if not socket.canReadLine():
            return
        try:
            message = json.loads(socket.readLine().data().decode())
        except (ValueError, UnicodeDecodeError):
            message = {}
        if not isinstance(message, dict):
            message = {}
        socket.write(b'ok\n')
        #  (escrita antes de colgar: si no, la respuesta puede perderse, y
        #  el otro arranque abre otra ventana)
        socket.waitForBytesWritten(TIMEOUT_MS)
        socket.disconnectFromServer()
        if message.get('show'):
            query = message.get('query')
            self.show(query if isinstance(query, str) else '',
                      bool(message.get('to_latin')))

    def _show_tray(self) -> bool:
        """Shows the tray icon, if the desktop has a tray (and then the
        program goes on without its window).  Whether it is shown."""
        from PySide6.QtWidgets import QApplication, QSystemTrayIcon
        from gui_theme import icon      # (el del programa)
        if self.tray is not None:
            return True
        if not QSystemTrayIcon.isSystemTrayAvailable():
            return False
        self.tray = QSystemTrayIcon(icon(), self)
        self.retranslate()
        #  un clic en el icono abre la ventana
        self.tray.activated.connect(
            lambda reason: self.show('', None)
            if reason == QSystemTrayIcon.ActivationReason.Trigger else None)
        self.tray.show()
        QApplication.instance().setQuitOnLastWindowClosed(False)
        return True

    def retranslate(self):
        """The tooltip and the menu of the icon, in the language of the
        interface (again, when it changes)."""
        from PySide6.QtWidgets import QMenu
        if self.tray is None:
            return
        self.tray.setToolTip(tr('py-words (in the background)'))
        menu = QMenu()
        menu.addAction(tr('Open the window'), lambda: self.show('', None))
        menu.addSeparator()
        menu.addAction(tr('Quit py-words'), self.quit)
        self.tray.setContextMenu(menu)
        self._menu = menu           # (kept: the tray does not own it)
