# py-words, a Latin dictionary and parser.
# Copyright (C) 2026 Nicolas Vaughan <nicolasvaughan@proton.me>
#
# This program is free software: you can redistribute it and/or modify it
# under the terms of the GNU General Public License as published by the
# Free Software Foundation, either version 3 of the License, or (at your
# option) any later version. This program is distributed WITHOUT ANY
# WARRANTY; see the LICENCE.txt file, or <https://www.gnu.org/licenses/>.
"""Comprueba, con el Python de una instalación de py-words hecha por uno
de sus instaladores, lo que el programa necesita de ese Python:

    CARPETA/python/bin/python3 check.py CARPETA [--no-network]

(en Windows, CARPETA\\python\\python.exe).  Prepara el entorno como
launcher.py y prueba Qt (sin pantalla: no abre ninguna ventana), curses,
certifi y, salvo con --no-network, una conexión HTTPS y una búsqueda en
Logeion, con el código del programa.  Lo usa
.github/workflows/installers.yml tras instalar cada uno.
"""

import os
import sys


def main(argv: list[str]) -> int:
    if not argv:
        print('Usage: python check.py FOLDER [--no-network]',
              file=sys.stderr)
        return 2
    root = os.path.abspath(argv[0])
    sys.path.insert(0, root)
    import launcher
    env = dict(os.environ)
    launcher.certificates(env)
    os.environ.update(env)
    failed = 0

    def check(what, test):
        nonlocal failed
        try:
            result = test()
        except Exception as e:      # (cualquier fallo cuenta)
            failed += 1
            print(f'FAILED  {what}: {type(e).__name__}: {e}')
        else:
            print(f'ok      {what}: {result}')

    check('Python', lambda: f'{sys.version.split()[0]} in {sys.base_prefix}')
    def qt():
        #  (una aplicación de Qt sin pantalla: carga sus bibliotecas y la
        #  plataforma, y dibuja un widget fuera de la vista)
        os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
        from PySide6 import __version__
        from PySide6.QtWidgets import QApplication, QLabel
        app = QApplication.instance() or QApplication([])
        label = QLabel('amicus')
        label.grab()
        return f'PySide6 {__version__} ({app.platformName()})'
    check('Qt', qt)
    check('curses', lambda: __import__('curses').__name__)
    check('certifi', lambda: __import__('certifi').where())
    def program():
        path = os.path.join(root, 'program', 'words.py')
        if not os.path.isfile(path):
            raise FileNotFoundError(path)
        return path
    check('the program', program)
    if '--no-network' not in argv:
        def https():
            import urllib.request
            with urllib.request.urlopen('https://github.com',
                                        timeout=30) as r:
                return f'HTTP {r.status}'
        check('HTTPS', https)

        #  Logeion con el contexto del programa (los certificados del
        #  sistema y los de certifi): en Windows faltaba la raíz que manda
        #  su servidor, y fallaba aunque la conexión con GitHub funcionara
        def logeion():
            sys.path.insert(0, os.path.join(root, 'program'))
            import logeion_api
            words = logeion_api._get('search', {'q': 'amic'}).get('words')
            return f'{len(words or [])} words for amic-'
        check('Logeion', logeion)
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
