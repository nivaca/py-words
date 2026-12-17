"""Lo importa primero cada módulo de pruebas: las pruebas (y los
programas que corren) usan una caché, una carpeta de ajustes y un
historial de búsquedas propios, vacíos al principio, para que ni la caché
del usuario ni su config.toml cambien los resultados, y para que las
pruebas no cambien ninguno de los dos.  Con la caché, el diccionario se
lee de su XML una vez (cerca de un segundo) y de la caché de ahí en
adelante (un cuarto de segundo); tools/test.py, que corre a la vez los
archivos de pruebas, les da a todos la misma ($PY_WORDS_TEST_CACHE).

Las ventanas de Qt se abren, como las de tools/screenshots.py, fuera de
la vista (la plataforma "offscreen" de Qt); sin PySide6 sus pruebas se
omiten (display()).  Para los programas que corren las pruebas y abren
algo en X, se arranca aquí un Xvfb propio si lo hay, una vez para toda la
corrida, y se detiene al final.  $PY_WORDS_TEST_DISPLAY=screen deja la
pantalla actual, para ver las ventanas.
"""

import atexit
import os
import shutil
import subprocess
import sys
import tempfile

CACHE = os.environ.get('PY_WORDS_TEST_CACHE')
if not CACHE:
    CACHE = tempfile.mkdtemp(prefix='py-words-cache-')
    atexit.register(shutil.rmtree, CACHE, ignore_errors=True)
os.environ['PY_WORDS_CACHE'] = CACHE
CONFIG = tempfile.mkdtemp(prefix='py-words-config-')
os.environ['PY_WORDS_CONFIG'] = CONFIG
atexit.register(shutil.rmtree, CONFIG, ignore_errors=True)
#  (y el historial de búsquedas también es el de las pruebas)
os.environ['PY_WORDS_HISTORY'] = os.path.join(CONFIG, 'history')
#  The socket of the program in the background (gui_tray.py): the tests'
#  own, never that of a py-words that runs on this computer
os.environ['PY_WORDS_SOCKET'] = os.path.join(CONFIG, 'py-words.socket')

#  La pantalla del Xvfb: cabe la ventana más grande de las pruebas
SCREEN = '1600x1200x24'


def _xvfb():
    """Starts an Xvfb and makes it the display of the tests (and of the
    programs they start), if there is one, on systems with X."""
    if sys.platform in ('win32', 'darwin') or \
            os.environ.get('PY_WORDS_TEST_DISPLAY') == 'screen' or \
            not shutil.which('Xvfb'):
        return
    read, write = os.pipe()
    try:
        server = subprocess.Popen(
            ['Xvfb', '-displayfd', str(write), '-screen', '0', SCREEN,
             '-nolisten', 'tcp'], pass_fds=(write,),
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except OSError:
        os.close(read)
        os.close(write)
        return
    os.close(write)
    with os.fdopen(read) as f:
        number = f.readline().strip()
    if not number:                      # (no arrancó: como si no lo hubiera)
        server.kill()
        server.wait()
        return

    def stop():
        #  Desde Python 3.15.3, Tk cierra su conexión con X al final de
        #  todo, después de atexit: detenido aquí, el Xvfb se iba antes y
        #  Tk moría con "XIO: fatal IO error" (y la prueba fallaba).  Lo
        #  detiene un vigilante aparte, cuando este proceso ya terminó.
        try:
            subprocess.Popen(
                ['sh', '-c', f'while kill -0 {os.getpid()} 2>/dev/null; '
                 f'do sleep 0.1; done; kill {server.pid}'],
                start_new_session=True, stdin=subprocess.DEVNULL,
                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            server.returncode = 0       # (que Popen no se queje al final)
            return
        except OSError:
            pass
        server.terminate()
        try:
            server.wait(5)
        except subprocess.TimeoutExpired:
            server.kill()
    atexit.register(stop)
    os.environ['DISPLAY'] = f':{number}'
    #  (X only: GTK programs and the browser would go to Wayland)
    os.environ.pop('WAYLAND_DISPLAY', None)


_xvfb()
_has_display = None
#  Un PySide6 de pip en ~/.local que hace abortar a Python (mezclado con
#  el del sistema): las pruebas usan entonces el del sistema, sin los
#  paquetes del usuario, como hacen las ventanas (version.check_pyside)
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(
    __file__))))
import version  # noqa: E402
if version._user_pyside() and not version._imports_pyside(sys.executable) \
        and version._imports_pyside(sys.executable, '-s'):
    import site  # noqa: E402
    _user = site.getusersitepackages()
    sys.path[:] = [p for p in sys.path if p != _user]
    os.environ['PYTHONNOUSERSITE'] = '1'    # (y los programas que corren)

#  Las ventanas de Qt, fuera de la vista: sin pantalla, y con el mismo
#  tamaño y las mismas fuentes en todos los computadores
if os.environ.get('PY_WORDS_TEST_DISPLAY') != 'screen':
    os.environ['QT_QPA_PLATFORM'] = 'offscreen'


def display() -> bool:
    """Whether the windows can be opened (PySide6 is there and loads), for
    unittest.skipUnless.  Qt draws them off screen ("offscreen"), unless
    $PY_WORDS_TEST_DISPLAY=screen."""
    global _has_display
    if _has_display is None:
        _has_display = False
        try:
            import PySide6.QtWidgets  # noqa: F401
            _has_display = True
        except ImportError:
            pass
    return _has_display


_has_tk = None


def tk_display() -> bool:
    """Whether the windows of Tk (the reserve ones, without PySide6) can
    be opened: a Tk made and destroyed, for unittest.skipUnless."""
    global _has_tk
    if _has_tk is None:
        _has_tk = False
        if os.environ.get('DISPLAY') or os.environ.get('WAYLAND_DISPLAY') \
                or sys.platform in ('win32', 'darwin'):
            try:
                import tkinter
                tkinter.Tk().destroy()
                _has_tk = True
            except Exception:
                pass
    return _has_tk
