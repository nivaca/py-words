Software libre que usa py-words
===============================

py-words está bajo la Licencia Pública General de GNU, versión 3 o posterior
(GPL-3.0-or-later; véase [LICENCE.txt](../LICENCE.txt)).  Esta lista da el
resto del software libre y de código abierto que usa, con la licencia de
cada uno, con su identificador SPDX cuando lo tiene.  Los libros y datos de
los que viene el diccionario (Lewis y Short, De Miguel, Wiktionary,
Echave-Sustaeta, Latham...) no son software; el README los enumera, con sus
licencias, en “Fuentes”.

Las licencias se tomaron del archivo de licencia o de los metadatos de
paquete de cada proyecto, en noviembre de 2026.  Si alguno cambia de
licencia, lo que vale es lo que digan sus propios archivos.


1.  Lo que el programa necesita para funcionar
---------------------------------------------

Sin esto py-words no funciona, se use el zip, el RPM, el .deb o una copia
del repositorio. py-words no lo incluye: viene con Python o con el sistema.
(La AppImage, el Flatpak y los instaladores sí lo incluyen; véanse las
secciones 3 a 5.)

| Software | Para qué lo usa py-words | Licencia |
|---|---|---|
| [Python](https://www.python.org) 3.13 o posterior, con su biblioteca estándar | todo: py-words solo usa la biblioteca estándar, sin otros paquetes de Python que PySide6 para las ventanas | Licencia de la Python Software Foundation, versión 2 (`Python-2.0.1`); algunos módulos de la biblioteca estándar tienen sus propias licencias permisivas (MIT, BSD, Apache-2.0...) |
| [Qt](https://www.qt.io) 6, mediante [PySide6](https://wiki.qt.io/Qt_for_Python) (Qt para Python) y su shiboken6 | la ventana (`words_gui.py`) y el editor del diccionario en una ventana (`words_edit_gui.py`), desde la versión 3.37 (antes, Tcl/Tk mediante `tkinter`) | GNU LGPL, versión 3 (`LGPL-3.0-only`; los dos se ofrecen también bajo la GPL, versión 2 o 3); py-words solo los usa como bibliotecas, sin cambios y cargadas al ejecutarse, y no copia nada de su código |
| [Tcl/Tk](https://www.tcl-lang.org), mediante `tkinter` (opcional) | las ventanas antiguas (`words_gui_tk.py`, `words_edit_gui_tk.py`), que se usan cuando PySide6 no está instalado | licencia de Tcl/Tk (`TCL`), de tipo BSD |
| [ncurses](https://invisible-island.net/ncurses/), mediante `curses` (Linux y macOS) | la pantalla completa de la terminal (`words_tui.py`) y el editor de terminal (`words_edit.py`) | de tipo MIT (`MIT-open-group`) |
| [windows-curses](https://github.com/zephyrproject-rtos/windows-curses) (solo en Windows; se instala aparte) | `curses` en Windows, para esos mismos dos programas | Licencia de la Python Software Foundation; está hecho sobre PDCurses, que es de dominio público |


2.  Código y datos incorporados a py-words
-----------------------------------------

Partes de estos están dentro de py-words, en su código o en `data/`.

| Software | Qué tomó py-words de él | Licencia |
|---|---|---|
| [WORDS](https://github.com/mk270/whitakers-words), de William Whitaker (1936-2010), en la versión en Ada que mantiene mk270 | el punto de partida: los análisis, las flexiones, las formas irregulares y las entradas originales del diccionario | el permiso de Whitaker “for any and all use of program and data” (citado entero en LICENCE.txt) |
| [Collatinus](https://github.com/biblissima/collatinus) 11, de Yves Ouvrard y Philippe Verkerk | las vocales largas de los temas y de las desinencias (de sus modelos de flexión), seis abreviaturas y la forma quaesumus; los recuentos de los textos del LASLA (`lemmes.la`, `tags.la`), ahora en `data/frequencies.xml`; la idea de algunos trucos (la prodelisión de est, también tras un enclítico; -iis escrito -is; dos palabras declinadas juntas), su manera de ordenar las lecturas con esos recuentos, su etiquetador (`tagger.py`, que usa un modelo oculto de Márkov corriente donde Collatinus pondera las etiquetas de cada palabra entre sí), su lista de los lemas de un texto (`vocabulary.py`) y su acento por la regla de la penúltima (`stress.py`). Su código (C++) solo se leyó: lo que py-words hace con estas ideas es código nuevo en Python | GNU GPL: sus archivos fuente dicen versión 2 o posterior, y el proyecto lo distribuye ahora bajo la versión 3 |
| El [LASLA](http://web.philo.ulg.ac.be/lasla/) (Laboratoire d'Analyse Statistique des Langues Anciennes, Université de Liège), por medio de Collatinus | las ocurrencias de los lemas, de las clases de formas y de las sucesiones de tres de ellas en sus textos latinos lematizados, contadas por Philippe Verkerk para Collatinus (`data/frequencies.xml`) | distribuidas con Collatinus bajo la GPL de GNU; el LASLA confió sus textos a los autores de Collatinus para esto |
| [py-logeion](https://github.com/nivaca/py-logeion) 0.2.1, de Nicolas Vaughan | el código que consulta Logeion y muestra sus entradas (`logeion_api.py`, `logeion_entry.py`, `logeion_render.py`, `logeion_dom.py`, `logeion_text.py`) | GNU GPL, versión 3 o posterior (`GPL-3.0-or-later`) |


3.  Dentro de la AppImage
------------------------

La AppImage lleva su propio Python, así que contiene copias de lo
siguiente.

| Software | Qué es en la AppImage | Licencia |
|---|---|---|
| Python, compilado por [python-appimage](https://github.com/niess/python-appimage) | el Python 3.13 de la AppImage, con ncurses (sin los archivos de Tcl/Tk) | Python, bajo la licencia de la Python Software Foundation; la herramienta python-appimage, bajo la GNU GPL, versión 3 (`GPL-3.0`), y su `AppRun` y otros archivos, bajo la licencia MIT |
| ncurses, dentro de ese Python | como en la sección 1 | `MIT-open-group` |
| PySide6 6.9 (PySide6-Essentials) y shiboken6, con las bibliotecas de Qt 6.9 que traen sus ruedas de [PyPI](https://pypi.org/project/PySide6-Essentials/) | las ventanas, como en la sección 1 (sin Designer ni las demás herramientas de Qt) | `LGPL-3.0-only`; las pocas bibliotecas que Qt lleva en las ruedas (ICU y otras), bajo sus propias licencias permisivas, que Qt enumera. Las bibliotecas siguen siendo archivos aparte, que pueden cambiarse por otros; su código fuente está en [qt.io](https://download.qt.io/official_releases/) y en PyPI |
| las descripciones de terminales (terminfo) de ncurses | se copian del sistema al hacer la AppImage, para que su ncurses, más antiguo, pueda leerlas | `MIT-open-group` |
| las bibliotecas de X11 que Qt 6.5 y posteriores necesitan y que muchos sistemas no traen: libxcb-cursor, libxcb-icccm, libxcb-image, libxcb-keysyms, libxcb-render-util y libxcb-util ([xcb-util](https://gitlab.freedesktop.org/xorg/lib), de la X.Org Foundation y otros), libxcb-xkb ([libxcb](https://gitlab.freedesktop.org/xorg/lib/libxcb)) y libxkbcommon con libxkbcommon-x11 ([libxkbcommon](https://xkbcommon.org/), de Daniel Stone, Ran Benita y otros) | las bibliotecas compiladas de [Debian 10](https://archive.debian.org/debian/) (para glibc 2.28, como el resto de la AppImage; libxcb-util.so.1, de Debian 11), copiadas sin cambios en `opt/x11-libs/` con el aviso de copyright de cada paquete; la AppImage solo las carga si el sistema no las tiene (`packaging/appimage/x11_libs.py`) | licencia MIT (`MIT`) y licencia X11 (`X11`); los archivos de empaquetado de Debian, bajo la GPL de GNU, versión 2 o posterior |
| [appimagetool](https://github.com/AppImage/appimagetool) y el [runtime de AppImage](https://github.com/AppImage/type2-runtime) | la herramienta que hace la AppImage, y el pequeño programa del comienzo que la monta y la ejecuta | licencia MIT (`MIT`) |


4.  Dentro del Flatpak
----------------------

El Flatpak (`tools/bundle-flatpak.py`) lleva py-words y lo que trae su
base; el runtime se descarga aparte, de Flathub, con `flatpak`.

| Software | Qué es en el Flatpak | Licencia |
|---|---|---|
| [io.qt.PySide.BaseApp](https://github.com/flathub/io.qt.PySide.BaseApp) 6.11, la base de Qt para aplicaciones de PySide6 en Flathub | sus archivos se copian en el Flatpak: PySide6 y shiboken6 6.11 (las ventanas, como en la sección 1) y algunos paquetes de Python que py-words no usa (numpy, PyOpenGL, distro); QtWebEngine se quita | PySide6 y shiboken6: `LGPL-3.0-only`; numpy: `BSD-3-Clause`; PyOpenGL: de tipo BSD; distro: `Apache-2.0`; el manifiesto de la base: licencia MIT |
| [org.kde.Platform](https://develop.kde.org/docs/getting-started/building/flatpak/) 6.11, el runtime de KDE (no va en el archivo: lo descarga `flatpak`) | Qt 6.11 mismo, Python 3.13 y las bibliotecas del sistema bajo el Flatpak | cada una la suya: Qt `LGPL-3.0-only`; Python `Python-2.0.1`; lo demás del SDK de freedesktop bajo licencias libres |


5.  Dentro de los instaladores
------------------------------

Los instaladores para Windows, macOS y Linux (`tools/bundle-installer.py`)
también llevan su propio Python, así que contienen copias de lo
siguiente.

| Software | Qué es en los instaladores | Licencia |
|---|---|---|
| Python, compilado por [python-build-standalone](https://github.com/astral-sh/python-build-standalone) | el Python 3.13 de los instaladores, con Tcl/Tk (y ncurses, salvo en Windows) | Python, bajo la licencia de la Python Software Foundation (`Python-2.0.1`); los scripts de compilación de python-build-standalone, bajo la Mozilla Public License 2.0 (`MPL-2.0`) |
| las bibliotecas dentro de ese Python: Tcl/Tk, ncurses y sus descripciones de terminales, OpenSSL, SQLite, zlib, libffi, expat, bzip2, xz, mpdecimal... | lo que necesita la biblioteca estándar de Python | cada una la suya: `TCL`; `MIT-open-group`; OpenSSL, bajo la licencia Apache 2.0 (`Apache-2.0`); SQLite, en el dominio público; las demás, bajo licencias permisivas (`Zlib`, `MIT`, `bzip2-1.0.6`, `0BSD`, `BSD-2-Clause`...) |
| [certifi](https://github.com/certifi/python-certifi) | los certificados raíz para las conexiones con Logeion, cuando no se encuentran los del sistema | Mozilla Public License 2.0 (`MPL-2.0`) |
| PySide6 6.9 y shiboken6, con las bibliotecas de Qt 6.9 | las ventanas, como en la sección 3 | como en la sección 3 |
| [windows-curses](https://github.com/zephyrproject-rtos/windows-curses) (solo Windows) | `curses` en Windows, como en la sección 1 | como en la sección 1 |
| las bibliotecas de X11 de la sección 3 (libxcb-cursor y las demás, libxkbcommon con libxkbcommon-x11), de Debian 10 (solo Linux x86_64) | en `x11-libs/` de la instalación, con el aviso de copyright de cada paquete; se cargan solo si el sistema no las tiene, como en la AppImage | licencia MIT (`MIT`) y licencia X11 (`X11`); los archivos de empaquetado de Debian, bajo la GPL de GNU, versión 2 o posterior |
| [Inno Setup](https://jrsoftware.org/isinfo.php) (solo Windows) | la herramienta que hace el instalador para Windows, y los programas de instalación y desinstalación que pone en él | Inno Setup License, una licencia permisiva propia (cualquier uso, conservando sus avisos de copyright) |

`pkgbuild` y `productbuild`, que hacen el `.pkg` para macOS, son parte de
las herramientas de línea de comandos de Xcode, de Apple, y no van en el
paquete; el instalador para Linux es un script de shell y un tar.gz,
hechos con la biblioteca estándar de Python.


6.  El RPM y el .deb
-------------------

El RPM y el .deb instalan solo py-words; lo que necesitan lo ponen Fedora,
Debian o Ubuntu.  El .deb se arma solo con la biblioteca estándar de
Python, así que no necesita herramientas de Debian.

| Software | Para qué | Licencia |
|---|---|---|
| python3 y python3-pyside6 (Fedora) | los necesita el RPM, como en la sección 1 | `Python-2.0.1`; PySide6 y Qt: `LGPL-3.0-only` |
| [hicolor-icon-theme](https://gitlab.freedesktop.org/xdg/default-icon-theme) | lo necesita el RPM: las carpetas de los iconos | GNU GPL, versión 2 o posterior (`GPL-2.0-or-later`) |
| [rpm-build](https://rpm.org) y rpm-sign | hacer el RPM y firmarlo | `GPL-2.0-or-later` |
| [desktop-file-utils](https://www.freedesktop.org/wiki/Software/desktop-file-utils/) | instalar y comprobar las entradas del menú al hacer el RPM | `GPL-2.0-or-later` |
| [GnuPG](https://gnupg.org) | la clave que firma el RPM | GNU GPL, versión 3 o posterior (`GPL-3.0-or-later`), con partes bajo la LGPL y otras licencias libres |
| [copr-cli](https://github.com/fedora-copr/copr) | enviar el RPM a compilar en Copr, de Fedora | `GPL-2.0-or-later` |
| python3 y python3-pyside6.qtwidgets (Debian, Ubuntu) | los necesita el .deb, como en la sección 1 | `Python-2.0.1`; PySide6 y Qt: `LGPL-3.0-only` |
| hicolor-icon-theme (Debian, Ubuntu) | lo recomienda el .deb: las carpetas de los iconos | `GPL-2.0-or-later` |
| GnuPG | la firma aparte del .deb, con la misma clave | `GPL-3.0-or-later` |


7.  Herramientas con las que se hace py-words
--------------------------------------------

Se usan solo para desarrollar, probar y publicar py-words; ninguna va en
lo que se distribuye.

| Software | Para qué | Licencia |
|---|---|---|
| [uv](https://github.com/astral-sh/uv) (Astral) | el entorno del proyecto (`pyproject.toml`, `uv.lock`): `uv run` con Python 3.13 y PySide6 | licencia MIT o licencia Apache 2.0 (`MIT OR Apache-2.0`) |
| [Flatpak](https://flatpak.org) y [flatpak-builder](https://github.com/flatpak/flatpak-builder) | construir el Flatpak y su paquete de un solo archivo | GNU LGPL, versión 2.1 o posterior (`LGPL-2.1-or-later`) |
| [Xvfb](https://www.x.org) (X.Org) | una pantalla virtual para las pruebas de las ventanas y para las capturas | licencia MIT y GNU GPL, versión 2 (`MIT AND GPL-2.0-only`) |
| [tmux](https://github.com/tmux/tmux) | ejecutar los programas de terminal fuera de la vista para las capturas | licencia ISC (`ISC`) |
| [ImageMagick](https://imagemagick.org) | tomar, unir y recortar las capturas | licencia de ImageMagick (`ImageMagick`), basada en la Apache License 2.0 |
| [Inkscape](https://inkscape.org) | dibujar los iconos en todos los tamaños a partir de `icons/py-words.svg` | GNU GPL, versión 3 o posterior, para el programa entero (la mayor parte de su código está bajo la versión 2 o posterior) |
| [Pillow](https://python-pillow.org) | armar el icono de Windows (`.ico`) | licencia MIT-CMU (`MIT-CMU`) |
| [Git](https://git-scm.com) | la historia del código | GNU GPL, versión 2 (`GPL-2.0-only`) |
| [GitHub CLI](https://github.com/cli/cli) (`gh`) | publicar las versiones en GitHub | licencia MIT (`MIT`) |
| [actions/checkout](https://github.com/actions/checkout) y [actions/setup-python](https://github.com/actions/setup-python) | las pruebas en GitHub con cada envío | licencia MIT (`MIT`) |
| [fuentes DejaVu](https://dejavu-fonts.github.io) | las fuentes de las pruebas de las ventanas en GitHub | licencia de Bitstream Vera, y dominio público para los cambios de DejaVu |

`tools/screenshots.py` usa además un navegador Chrome para la captura de
la página web.  Google Chrome no es software libre; Chromium, bajo la
licencia BSD-3-Clause y otras, funciona igual, y el script lo usa cuando
no está Chrome.


Logeion
-------

Las entradas de [Logeion](https://logeion.uchicago.edu) que muestra
py-words se le piden a ese servicio, de la Universidad de Chicago, por
internet.  Con py-words no se distribuye ningún software ni dato de
Logeion; sus diccionarios (Lewis y Short, Gaffiot, el DMLBS...) están
bajo las condiciones de sus propios editores.
