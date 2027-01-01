Open-source software used by py-words
=====================================

py-words itself is under the GNU General Public License, version 3 or
later (GPL-3.0-or-later; see [LICENCE.txt](../LICENCE.txt)).  This list
gives the other free and open-source software it uses, with the licence
of each one, as SPDX identifiers where there is one.  The books and data
that the dictionary comes from (Lewis and Short, De Miguel, Wiktionary,
Echave-Sustaeta, Latham ...) are not software; the README lists them, with
their licences, under "Sources".

The licences were taken from each project's own licence file or package
metadata, in November 2026.  If one of these projects changes its licence,
its own files say what holds.


1. What the program runs on
---------------------------

These are needed to run py-words, from the zip, the RPM, the .deb or a
clone. py-words does not include them: they come with Python or with the
system. (The AppImage, the Flatpak and the installers do include them; see
sections 3 to 5.)

| Software | What py-words uses it for | Licence |
|---|---|---|
| [Python](https://www.python.org) 3.13 or later, with its standard library | everything: py-words uses only the standard library, with no other Python packages but PySide6 for the windows | Python Software Foundation License, version 2 (`Python-2.0.1`); some modules of the standard library carry their own permissive licences (MIT, BSD, Apache-2.0 ...) |
| [Qt](https://www.qt.io) 6, through [PySide6](https://wiki.qt.io/Qt_for_Python) (Qt for Python) and its shiboken6 | the window (`words_gui.py`) and the dictionary editor in a window (`words_edit_gui.py`), since version 3.37 (before, Tcl/Tk through `tkinter`) | GNU LGPL, version 3 (`LGPL-3.0-only`; both are also offered under the GPL, version 2 or 3); py-words only uses them as libraries, unchanged and loaded at run time, and copies none of their code |
| [Tcl/Tk](https://www.tcl-lang.org), through `tkinter` (optional) | the older windows (`words_gui_tk.py`, `words_edit_gui_tk.py`), used when PySide6 is not installed | Tcl/Tk licence (`TCL`), a BSD-style licence |
| [ncurses](https://invisible-island.net/ncurses/), through `curses` (Linux and macOS) | the terminal in full screen (`words_tui.py`) and the editor in the terminal (`words_edit.py`) | MIT-style (`MIT-open-group`) |
| [windows-curses](https://github.com/zephyrproject-rtos/windows-curses) (Windows only; installed apart) | `curses` on Windows, for the same two programs | Python Software Foundation License; it is built on PDCurses, which is in the public domain |


2. Code and data taken into py-words
------------------------------------

Parts of these are inside py-words, in its code or in `data/`.

| Software | What py-words took from it | Licence |
|---|---|---|
| [WORDS](https://github.com/mk270/whitakers-words), by William Whitaker (1936-2010), in the Ada version maintained by mk270 | the starting point: the analyses, the inflections, the irregular forms and the original entries of the dictionary | Whitaker's permission "for any and all use of program and data" (quoted in full in LICENCE.txt) |
| [Collatinus](https://github.com/biblissima/collatinus) 11, by Yves Ouvrard and Philippe Verkerk | the long vowels of the stems and of the endings (from its inflection models), six abbreviations and the form quaesumus; the counts of the LASLA texts (`lemmes.la`, `tags.la`), now in `data/frequencies.xml`; the ideas of some tricks (the prodelision of est, also after an enclitic; -iis written -is; two words declined together), its way of ordering the readings by those counts, its tagger (`tagger.py`, which uses an ordinary hidden Markov model where Collatinus weighs each word's tags among themselves), its list of the lemmas of a text (`vocabulary.py`) and its stress by the rule of the penult (`stress.py`). Its code (C++) was only read: what py-words does with these ideas is new Python code | GNU GPL: its source files say version 2 or later, and the project now distributes it under version 3 |
| The [LASLA](http://web.philo.ulg.ac.be/lasla/) (Laboratoire d'Analyse Statistique des Langues Anciennes, Université de Liège), through Collatinus | the occurrences of the lemmas, of the kinds of forms and of the sequences of three of them in its lemmatised Latin texts, counted by Philippe Verkerk for Collatinus (`data/frequencies.xml`) | distributed with Collatinus under the GNU GPL; the LASLA entrusted its texts to the authors of Collatinus for this |
| [py-logeion](https://github.com/nivaca/py-logeion) 0.2.1, by Nicolas Vaughan | the code that asks Logeion and shows its entries (`logeion_api.py`, `logeion_entry.py`, `logeion_render.py`, `logeion_dom.py`, `logeion_text.py`) | GNU GPL, version 3 or later (`GPL-3.0-or-later`) |


3. Inside the AppImage
----------------------

The AppImage carries its own Python, so it holds copies of these.

| Software | What it is in the AppImage | Licence |
|---|---|---|
| Python, as built by [python-appimage](https://github.com/niess/python-appimage) | the Python 3.13 of the AppImage, with ncurses (its Tcl/Tk files are left out) | Python itself under the Python Software Foundation License; the python-appimage tool under the GNU GPL, version 3 (`GPL-3.0`), and its `AppRun` and other files under the MIT License |
| ncurses, inside that Python | as in section 1 | `MIT-open-group` |
| PySide6 6.9 (PySide6-Essentials) and shiboken6, with the Qt 6.9 libraries that their wheels on [PyPI](https://pypi.org/project/PySide6-Essentials/) bring | the windows, as in section 1 (without Designer and the other tools of Qt) | `LGPL-3.0-only`; the few libraries that Qt carries in the wheels (ICU and others) under their own permissive licences, listed with Qt. The libraries stay separate files, which can be replaced by others; their source is at [qt.io](https://download.qt.io/official_releases/) and on PyPI |
| the terminal descriptions (terminfo) of ncurses | copied from the system when the AppImage is made, so that its older ncurses can read them | `MIT-open-group` |
| the X11 libraries that Qt 6.5 and later needs and many systems lack: libxcb-cursor, libxcb-icccm, libxcb-image, libxcb-keysyms, libxcb-render-util and libxcb-util ([xcb-util](https://gitlab.freedesktop.org/xorg/lib), by the X.Org Foundation and others), libxcb-xkb ([libxcb](https://gitlab.freedesktop.org/xorg/lib/libxcb)) and libxkbcommon with libxkbcommon-x11 ([libxkbcommon](https://xkbcommon.org/), by Daniel Stone, Ran Benita and others) | the compiled libraries of [Debian 10](https://archive.debian.org/debian/) (built for glibc 2.28, like the rest of the AppImage; libxcb-util.so.1 from Debian 11), copied unchanged into `opt/x11-libs/` with the copyright notice of each package; the AppImage loads them only when the system lacks them (`packaging/appimage/x11_libs.py`) | MIT License (`MIT`) and the X11 licence (`X11`); Debian's own packaging files are under the GNU GPL, version 2 or later |
| [appimagetool](https://github.com/AppImage/appimagetool) and the [AppImage runtime](https://github.com/AppImage/type2-runtime) | the tool that makes the AppImage, and the small program at its start that mounts and runs it | MIT License (`MIT`) |


4. Inside the Flatpak
---------------------

The Flatpak (`tools/bundle-flatpak.py`) holds py-words and what its base
brings; the runtime is downloaded apart, from Flathub, by `flatpak`.

| Software | What it is in the Flatpak | Licence |
|---|---|---|
| [io.qt.PySide.BaseApp](https://github.com/flathub/io.qt.PySide.BaseApp) 6.11, the base of Qt for PySide6 apps on Flathub | its files are copied into the Flatpak: PySide6 and shiboken6 6.11 (the windows, as in section 1), and some Python packages py-words does not use (numpy, PyOpenGL, distro); QtWebEngine is removed | PySide6 and shiboken6: `LGPL-3.0-only`; numpy: `BSD-3-Clause`; PyOpenGL: BSD-style; distro: `Apache-2.0`; the manifest of the base: MIT License |
| [org.kde.Platform](https://develop.kde.org/docs/getting-started/building/flatpak/) 6.11, the KDE runtime (not in the file: `flatpak` downloads it) | Qt 6.11 itself, Python 3.13 and the libraries of the system under the Flatpak | each its own: Qt `LGPL-3.0-only`; Python `Python-2.0.1`; the rest of the freedesktop SDK under free licences |


5. Inside the installers
------------------------

The installers for Windows, macOS and Linux (`tools/bundle-installer.py`)
also carry their own Python, so they hold copies of these.

| Software | What it is in the installers | Licence |
|---|---|---|
| Python, as built by [python-build-standalone](https://github.com/astral-sh/python-build-standalone) | the Python 3.13 of the installers, with Tcl/Tk (and ncurses, except on Windows) | Python itself under the Python Software Foundation License (`Python-2.0.1`); the build scripts of python-build-standalone under the Mozilla Public License 2.0 (`MPL-2.0`) |
| the libraries inside that Python: Tcl/Tk, ncurses and its terminal descriptions, OpenSSL, SQLite, zlib, libffi, expat, bzip2, xz, mpdecimal ... | what the standard library of Python needs | each its own: `TCL`; `MIT-open-group`; OpenSSL under the Apache License 2.0 (`Apache-2.0`); SQLite in the public domain; the others under permissive licences (`Zlib`, `MIT`, `bzip2-1.0.6`, `0BSD`, `BSD-2-Clause` ...) |
| [certifi](https://github.com/certifi/python-certifi) | the root certificates for the connections to Logeion, when the system's are not found | Mozilla Public License 2.0 (`MPL-2.0`) |
| PySide6 6.9 and shiboken6, with the Qt 6.9 libraries | the windows, as in section 3 | as in section 3 |
| [windows-curses](https://github.com/zephyrproject-rtos/windows-curses) (Windows only) | `curses` on Windows, as in section 1 | as in section 1 |
| the X11 libraries of section 3 (libxcb-cursor and the rest, libxkbcommon with libxkbcommon-x11), from Debian 10 (Linux x86_64 only) | in `x11-libs/` of the installation, with the copyright notice of each package; loaded only when the system lacks them, as in the AppImage | MIT License (`MIT`) and the X11 licence (`X11`); Debian's own packaging files are under the GNU GPL, version 2 or later |
| [Inno Setup](https://jrsoftware.org/isinfo.php) (Windows only) | the tool that makes the installer for Windows, and the setup and uninstall programs it puts in it | Inno Setup License, a permissive licence of its own (any use, keeping its copyright notices) |

`pkgbuild` and `productbuild`, which make the `.pkg` for macOS, are part
of Apple's Xcode command line tools and are not in the package; the
installer for Linux is a shell script and a tar.gz, made with Python's
standard library.


6. The RPM and the .deb
-----------------------

The RPM and the .deb install only py-words; Fedora, Debian or Ubuntu
provide what they need.  The .deb is made with Python's standard library
alone, so it needs no Debian tool.

| Software | What for | Licence |
|---|---|---|
| python3 and python3-pyside6 (Fedora) | needed by the RPM, as in section 1 | `Python-2.0.1`; PySide6 and Qt: `LGPL-3.0-only` |
| [hicolor-icon-theme](https://gitlab.freedesktop.org/xdg/default-icon-theme) | needed by the RPM: the folders of the icons | GNU GPL, version 2 or later (`GPL-2.0-or-later`) |
| [rpm-build](https://rpm.org) and rpm-sign | making the RPM and signing it | `GPL-2.0-or-later` |
| [desktop-file-utils](https://www.freedesktop.org/wiki/Software/desktop-file-utils/) | installing and checking the menu entries while the RPM is made | `GPL-2.0-or-later` |
| [GnuPG](https://gnupg.org) | the key that signs the RPM | GNU GPL, version 3 or later (`GPL-3.0-or-later`), with parts under the LGPL and other free licences |
| [copr-cli](https://github.com/fedora-copr/copr) | sending the RPM to be built in Fedora's Copr | `GPL-2.0-or-later` |
| python3 and python3-pyside6.qtwidgets (Debian, Ubuntu) | needed by the .deb, as in section 1 | `Python-2.0.1`; PySide6 and Qt: `LGPL-3.0-only` |
| hicolor-icon-theme (Debian, Ubuntu) | recommended by the .deb: the folders of the icons | `GPL-2.0-or-later` |
| GnuPG | the detached signature of the .deb, with the same key | `GPL-3.0-or-later` |


7. Tools used to make py-words
------------------------------

These are used only to develop, test and publish py-words; none of them
is in what is distributed.

| Software | What for | Licence |
|---|---|---|
| [uv](https://github.com/astral-sh/uv) (Astral) | the project's environment (`pyproject.toml`, `uv.lock`): `uv run` with Python 3.13 and PySide6 | MIT License or Apache License 2.0 (`MIT OR Apache-2.0`) |
| [Flatpak](https://flatpak.org) and [flatpak-builder](https://github.com/flatpak/flatpak-builder) | building the Flatpak and its single-file bundle | GNU LGPL, version 2.1 or later (`LGPL-2.1-or-later`) |
| [Xvfb](https://www.x.org) (X.Org) | a virtual display for the tests of the windows and for the screenshots | MIT License and GNU GPL, version 2 (`MIT AND GPL-2.0-only`) |
| [tmux](https://github.com/tmux/tmux) | running the terminal programs out of sight for the screenshots | ISC License (`ISC`) |
| [ImageMagick](https://imagemagick.org) | taking, joining and trimming the screenshots | ImageMagick License (`ImageMagick`), based on the Apache License 2.0 |
| [Inkscape](https://inkscape.org) | drawing the icons in every size from `icons/py-words.svg` | GNU GPL, version 3 or later, for the program as a whole (most of its code is under version 2 or later) |
| [Pillow](https://python-pillow.org) | putting the Windows icon (`.ico`) together | MIT-CMU License (`MIT-CMU`) |
| [Git](https://git-scm.com) | the history of the code | GNU GPL, version 2 (`GPL-2.0-only`) |
| [GitHub CLI](https://github.com/cli/cli) (`gh`) | publishing the releases on GitHub | MIT License (`MIT`) |
| [actions/checkout](https://github.com/actions/checkout) and [actions/setup-python](https://github.com/actions/setup-python) | the tests on GitHub at each push | MIT License (`MIT`) |
| [DejaVu fonts](https://dejavu-fonts.github.io) | the fonts of the tests of the windows on GitHub | Bitstream Vera licence, and public domain for the DejaVu changes |

`tools/screenshots.py` also uses a Chrome browser for the picture of the
web page.  Google Chrome is not open-source software; Chromium, under the
BSD-3-Clause licence and others, works the same, and the script uses it
when Chrome is not there.


Logeion
-------

The entries that py-words shows from
[Logeion](https://logeion.uchicago.edu) are asked of that service, of the
University of Chicago, over the internet.  No software or data of Logeion
is distributed with py-words; its dictionaries (Lewis and Short, Gaffiot,
the DMLBS ...) are under the terms of their own publishers.
