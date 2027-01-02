py-words
========

*(Español: [README_es.md](README_es.md); Latine: [README_la.md](README_la.md))*

py-words is a Latin-English-Latin and Latin-Spanish-Latin dictionary with
inflectional morphology.  William Whitaker's WORDS was its starting point,
but both the code and the data have been redesigned, and it now includes a
new English dictionary (Lewis and Short's *A Latin Dictionary*) and two new
Spanish ones (J. Echave-Sustaeta's *Lengua latina. Vocabulario básico* and
R. de Miguel's *Nuevo diccionario latino-español etimológico*).  It analyses
inflected Latin words (and also complete lines of Latin) into their forms
and dictionary entries, with the meanings in English or in Spanish, and it
finds the Latin for English or Spanish words.  The Spanish meanings come
from De Miguel's and Echave-Sustaeta's Latin-Spanish dictionaries wherever
they have the word, and some from the Spanish Wiktionary; the others, and
the rest of the results in Spanish, were translated from the English (see
"The Spanish meanings").  It is possible to add other languages.  Besides
the entries of WORDS and those of these three dictionaries (the rare words
and English definitions of Lewis and Short, the rare words and proper names
of De Miguel), the dictionary has R. E. Latham's medieval word-list and some
1,500 rare, medieval and modern words of Wiktionary, and the long vowels
come from Collatinus, Lewis and Short and De Miguel (see "Sources").  It is
free software, under the GNU General Public License (see "Licensing").

I am Nicolas Vaughan (<nicolasvaughan@proton.me>), and I wrote it in 2026.
First it was a faithful translation of the Ada version maintained at
[mk270/whitakers-words](https://github.com/mk270/whitakers-words); then I
redesigned it as idiomatic Python, with the same analyses, easier-to-read
output and a modern command line, and moved its data from the fixed-column
text files of the original to XML.  The only thing you need is Python 3.13
or later.  You can also use it online: <https://nivaca.pythonanywhere.com/>
(see "Online").

[Nicolas
Vaughan](https://artehum.uniandes.edu.co/profesores/nicolas-vaughan/) is
Associate Professor of Literature at the School of Arts and Humanities of
the Universidad de los Andes, Bogotá, Colombia.

Screenshots
-----------

The same word, *perspicio*, in the window (`words_gui.py`, in dark mode):

![The window](docs/img/gui_en.png)

on the command line (`words.py`, interactive):

![The command line](docs/img/cli_en.png)

in the terminal, in full screen (`words_tui.py`):

![The terminal, full screen](docs/img/tui_en.png)

and in a web browser (`words_web.py`):

![The web page](docs/img/web_en.png)

These twelve pictures (four programs, three languages: the Latin ones
are in [README_la.md](README_la.md)) are made by `python3
tools/screenshots.py`, which runs each program out of sight and writes
them to `docs/img/`.  It needs Linux with PySide6, ImageMagick, tmux and
Chrome; `--help` lists the options.

Installation
------------

### What is needed

The installers (see "Installers" below), the AppImage and the packages need
nothing else: the first two bring their own Python and Qt, and the packages
install what they need.  To run the program from its folder, you need Python
3.13 or later: the command line, the full-screen terminal version and the
web page use only the standard library of Python.  The windows (the
dictionary and the editor) also need PySide6, that is, Qt for Python:

    $ sudo dnf install python3-pyside6               # Fedora
    $ sudo apt install python3-pyside6.qtwidgets     # Debian, Ubuntu
    $ python3 -m pip install PySide6-Essentials      # elsewhere (Windows, macOS)

Without it, the windows open in their older form, made with Tk, if
Python has it (`python3-tkinter` on Fedora, `python3-tk` on Debian and
Ubuntu); without either, they say what to install.  The other programs
need neither.

To see which Python you have, run `python3 --version`.  The Python that
comes with macOS can be too old; in that case, install a more recent one
from python.org or with Homebrew.  If the Python is too old, the program
tells you so and stops.

The commands below use `python3`; on Windows, write `python` instead.

### Getting the program

Clone the repository:

    $ git clone https://github.com/nivaca/py-words.git

or download it as a zip (on GitHub: "Code", and then "Download ZIP") and
unpack it anywhere.  The folder is the complete program: there is nothing
to build or to install, and you can run it from where it is:

    $ cd py-words                              # (or the unpacked folder)
    $ python3 words.py amicus                  # a first test
    $ python3 words_gui.py                     # the window

The folder is also a project of [uv](https://docs.astral.sh/uv/)
(`pyproject.toml`, `uv.lock`).  With uv, nothing else needs to be
installed by hand: the first `uv run` makes an environment in `.venv`,
with a Python 3.13 and PySide6, and runs the program in it:

    $ uv run words.py amicus                   # the command line
    $ uv run words_gui.py                      # the window
    $ uv run python tools/test.py              # the tests

### Installers (Windows, macOS, Linux)

The simplest way to install the program is with the installer for your
system.  It brings its own Python 3.13 and Qt (PySide6), so nothing
else is needed.

| System                                | File                                       |
|---------------------------------------|--------------------------------------------|
| Windows 10 or later (64-bit)          | `py-words-v.VERSION-windows-x64-setup.exe` |
| macOS 11 or later, Apple silicon      | `py-words-v.VERSION-macos-arm64.pkg`       |
| macOS 11 or later, Intel              | `py-words-v.VERSION-macos-x86_64.pkg`      |
| Linux on x86-64 (glibc 2.28 or later) | `py-words-v.VERSION-linux-x86_64.run`      |

The installer for Linux comes with every release, on
[GitHub](https://github.com/nivaca/py-words/releases).  Those for
Windows and macOS are not published: you make the one you need yourself,
on that system, from the source (a clone of the repository, or the
`.tar.gz` of a release; not the ZIP, which leaves out `tools/` and
`packaging/`).  In its folder, run

    > python tools\bundle-installer.py          (Windows)
    $ python3 tools/bundle-installer.py         (macOS)

It needs Python 3.13 or later, and the internet the first time, to download
the Python that goes into the installer.  On Windows it also needs [Inno
Setup](https://jrsoftware.org/isinfo.php); on macOS, `pkgbuild` and
`productbuild`, which come with the system.  It makes the installer for this
computer's architecture and writes it in `build/installers/`; the end of
"What is where" gives the other options.  An installer made in this way is
not signed by anybody.  If you prefer not to make one, run the program from
its folder with Python, as described above.

Each one installs the program, the menu entries and the `py-words`
command, which has the same commands as the AppImage (`py-words` opens
the window, `py-words cli amicus` looks up a word, `py-words help` lists
the other programs), and a way to remove all of it.  A newer version
replaces the older one.  The settings, the history and the cache are in
your own folders, so they are kept.  As in the packages, the dictionary
of an installed program cannot be edited, because an update would replace
it; to edit it, copy the `data` folder and give the copy as the data
folder.  If you used `words_install.py` before, remove its entries with
`python3 words_install.py --uninstall`, or they appear beside the
installer's.

**Windows.**  Run the `.exe`.  It installs for you alone, without
administrator rights (in `%LOCALAPPDATA%\Programs\py-words`), unless you
choose on its first page to install for all users (in `C:\Program
Files\py-words`).  It speaks English or Spanish.  It adds the window to the
Start menu and, if you want, the command line, the full-screen terminal
version and the web page, a shortcut on the desktop, and the `py-words`
command to the PATH.  To remove it, use "Installed apps" in the Settings
(or "Programs and Features"); it asks then whether to remove your settings
too.  The installer is not signed, so SmartScreen may warn about it:
choose "More info" and then "Run anyway".  It can also be run without
questions:

    > py-words-v.3.52-windows-x64-setup.exe /VERYSILENT /CURRENTUSER /TASKS="terminal,path"

**macOS.**  Open the `.pkg`.  It puts `py-words.app` (the window) in
Applications and, unless you leave them out under "Customize",
`py-words (CLI)`, `py-words (TUI)` and `py-words (Web)`, which open in
Terminal, and the `py-words` command in `/usr/local/bin`.  The package is
not signed by Apple, so macOS refuses it the first time: in System
Settings, "Privacy & Security", choose "Open Anyway" (on older versions,
Control-click the package in Finder and choose "Open").  To remove it:

    $ sudo py-words uninstall [--purge]

(or `sudo /Applications/py-words.app/Contents/Resources/uninstall.sh`;
`--purge` removes your settings, history and cache as well).

**Linux.**  The `.run` file is a shell script with the program inside:

    $ sh py-words-v.3.52-linux-x86_64.run

Run as a normal user, it installs for you alone, in
`~/.local/share/py-words`, with the command in `~/.local/bin`; run with
`sudo`, it installs for everyone, in `/opt/py-words`, with the command in
`/usr/local/bin`.  It adds the four menu entries and the icons.  It says
first what it will do and asks; `--yes` asks nothing, `--prefix` and
`--bindir` choose other folders, `--only-gui` adds only the entry of the
window, and `--help` lists the other options.  It checks itself before
installing (`--check` only does that).  `py-words uninstall` removes it
(with `sudo` if it was installed for everyone), and asks whether to
remove your settings too.  It needs only `sh`, `tar` and `gzip`, which
every Linux system has.  The installer speaks English or Spanish, after
the language of the environment.

### An AppImage (Linux)

On Linux there is also an AppImage, a single file that brings its own
Python and Qt (PySide6), so that nothing else is needed; it runs on
systems with glibc 2.28 or later (from 2018 on).  Download
`py-words-v.VERSION-x86_64.AppImage` from the
[Releases](https://github.com/nivaca/py-words/releases) on GitHub, make it
executable and run it:

    $ chmod +x py-words-v.3.52-x86_64.AppImage
    $ ./py-words-v.3.52-x86_64.AppImage                # the window
    $ ./py-words-v.3.52-x86_64.AppImage cli amicus     # the command line
    $ ./py-words-v.3.52-x86_64.AppImage help           # the other programs

The first argument chooses the program: `gui` (the default), `cli`, `tui`,
`web`, `edit`, `edit-gui`, `check` or `convert`; the arguments after it go
to the program.  A link to the AppImage named after one of the programs
(`words`, `words_tui` ...) runs that one.  The AppImage cannot be written
to, so editing the dictionary is off: "Edit dictionary…" is greyed out in
the window, F4 in the terminal version says why, and `edit` and `edit-gui`
stop with a message.  To edit it, copy the `data` folder somewhere and
give the copy as the data folder (in the settings, with `--datadir` or
with `$PY_WORDS_DATADIR`).  `words_install.py` is not in it; tools such as
AppImageLauncher or Gear Lever add it to the menu.

### A Flatpak (Linux)

There is also a Flatpak, a single file `py-words-v.VERSION.flatpak`. The
[Releases](https://github.com/nivaca/py-words/releases) have it up to
3.49; after that you make it from the source with `python3
tools/bundle-flatpak.py` (see "What is where").  It runs on the Qt
(PySide6) of Flathub's KDE runtime, which `flatpak` downloads the first
time; it is not on Flathub itself.  Install it for your user and run it:

    $ flatpak install --user build/release/py-words-v.3.52.flatpak
    $ flatpak run io.github.nivaca.py-words                # the window
    $ flatpak run io.github.nivaca.py-words cli amicus     # the command line
    $ flatpak run io.github.nivaca.py-words help           # the other programs

The first argument chooses the program, as in the AppImage; the four menu
entries are installed with it.  As in the AppImage, the dictionary cannot be
edited there, and it has no Tk, so the windows are always of Qt.  Its
settings are in `~/.var/app/io.github.nivaca.py-words/config/py-words`,
apart from those of the other forms of the program.  A newer file is made
and installed over the older one in the same way;
`flatpak uninstall io.github.nivaca.py-words` removes it.

### An RPM package (Fedora)

On Fedora (and other systems with RPM packages) the program can be
installed as a package, which uses the system's Python and PySide6 and adds the
four menu entries and the icon.  The simplest way is from
[Copr](https://copr.fedorainfracloud.org/coprs/nivaca/py-words/), so that
`dnf upgrade` brings each new version:

    $ sudo dnf copr enable nivaca/py-words
    $ sudo dnf install py-words

Or download `py-words-VERSION-1.fc45.noarch.rpm` and
`RPM-GPG-KEY-py-words` from the
[Releases](https://github.com/nivaca/py-words/releases) on GitHub (the
package is signed; import its key once) and install it:

    $ sudo rpm --import RPM-GPG-KEY-py-words
    $ sudo dnf install ./py-words-3.52-1.fc45.noarch.rpm

It runs on any Fedora with Python 3.13 or later, whatever the `fc`
number in its name.  Or build it from the program's folder (a git
clone):

    $ sudo dnf install rpm-build python3-devel desktop-file-utils
    $ packaging/build-rpm.sh
    $ sudo dnf install build/rpm/RPMS/noarch/py-words-*.rpm

Then `py-words` starts it, with the same commands as the AppImage:

    $ py-words                    # the window
    $ py-words cli amicus         # the command line
    $ py-words help               # the other programs

The program is installed in `/usr/share/py-words`, which cannot be written
to, so editing the dictionary is off as in the AppImage (copy the `data`
folder and give the copy as the data folder to edit it).  The settings,
the history and the cache are in the user's folders, as always.  If you
ran `words_install.py` before, run `python3 words_install.py --uninstall`,
or its entries are shown instead of the package's.

The package is built from the files in the folder as they are, committed or
not.  Packages you build are not signed, so `dnf` warns that it skipped the
OpenPGP check; `packaging/build-rpm.sh --sign` signs them with the project's
key (`SIGNING_KEY` in the script; `--sign=KEY` for another one), which needs
`rpm-sign`, and exports the public key as `build/rpm/RPM-GPG-KEY-py-words`,
which others import once before installing:
`sudo rpm --import RPM-GPG-KEY-py-words`.  The releases are signed with the
author's key, fingerprint
`8187 0643 CA22 1AF9 0C30 554E BE68 32CD 3599 4948` (from 3.11 on; earlier
ones with `1C16 55FF C029 6282 8A87 315E E750 A4F9 6998 9DA6`); a copy is in
`packaging/RPM-GPG-KEY-py-words`.  `packaging/COPR.org` tells how to publish
it on Fedora's Copr.

### A .deb package (Debian, Ubuntu)

On Debian, Ubuntu and the systems derived from them there is also a
package, which, like the RPM, uses the system's Python and PySide6 and adds the
four menu entries and the icon.  Download `py-words_VERSION-1_all.deb`
from the [Releases](https://github.com/nivaca/py-words/releases) on
GitHub and install it:

    $ sudo apt install ./py-words_3.52-1_all.deb

It needs Python 3.13 or later (Debian 13, Ubuntu 25.04 or later); `apt`
installs `python3-pyside6.qtwidgets` with it.  The signature is apart:
`py-words_VERSION-1_all.deb.asc` is an OpenPGP signature made with the
same key as the RPM, which is checked like this:

    $ gpg --import RPM-GPG-KEY-py-words
    $ gpg --verify py-words_3.52-1_all.deb.asc py-words_3.52-1_all.deb

Or add, once, the APT repository of my programs
([github.com/nivaca/apt](https://github.com/nivaca/apt)), signed with the
same key; then `apt upgrade` brings each new version:

    $ sudo curl -fsSLo /usr/share/keyrings/nivaca-archive-keyring.gpg \
        https://github.com/nivaca/apt/releases/download/stable/nivaca-archive-keyring.gpg
    $ echo "deb [signed-by=/usr/share/keyrings/nivaca-archive-keyring.gpg] https://github.com/nivaca/apt/releases/download/stable ./" \
        | sudo tee /etc/apt/sources.list.d/nivaca.list
    $ sudo apt update && sudo apt install py-words

Then `py-words` starts it, as with the RPM, and `sudo apt remove
py-words` removes it.  To build it from the program's folder (a git
clone), on any system and with nothing but Python:

    $ python3 packaging/build-deb.py [--sign[=KEY]]

This writes `build/deb/py-words_VERSION-1_all.deb` and copies it to
`build/release/`.

### On Android

[py-words for Android](https://github.com/nivaca/py-words-android) carries
the program and its data, with a Python of its own, and works on the phone
without the internet; in its settings it can show the web page instead.  It
needs Android 10 or newer, on a 64-bit ARM device.  Each release of py-words
brings a version of the app with it.  The app can be installed in three
ways, all with the same signed APK, so that any of them updates the others:

- from the releases of the app, on
  [GitHub](https://github.com/nivaca/py-words-android/releases):
  download `py-words-android-VERSION.apk` and open it on the phone;
- with [Obtainium](https://github.com/ImranR98/Obtainium), adding the app
  with the address `https://github.com/nivaca/py-words-android`;
- with F-Droid (or Droid-ify, Neo Store), adding the repository
  `https://nicolasvaughan.org/fdroid/repo`, whose key has the fingerprint
  `E930B855E234BD2DE4F083D454DA0195549005D91A89309F9A3E5510D71E2E46`.  The
  page <https://nicolasvaughan.org/fdroid/>, opened on the phone, adds it in
  one touch.

### Checking a download

From the release after 3.29 on, every file of a release is signed with the
author's key, the same that signs the RPM: each comes with its detached
OpenPGP signature, `FILE.asc`, and the release has also `SHA256SUMS`, with
the SHA-256 sum of each file, and its signature, `SHA256SUMS.asc`.  The tag
of the version is signed with the same key.  To check a download, import the
key once, and then check the signature of the file, or its sum:

    $ gpg --import RPM-GPG-KEY-py-words
    $ gpg --verify py-words-v.3.52.zip.asc py-words-v.3.52.zip
    $ gpg --verify SHA256SUMS.asc SHA256SUMS && sha256sum -c --ignore-missing SHA256SUMS

The RPM carries its signature inside as well: after `sudo rpm --import
RPM-GPG-KEY-py-words`, `rpm -K` checks it.  In a clone, `git tag -v
vVERSION` checks the tag.  These are OpenPGP signatures, not the ones
that Windows and macOS look for, so the warnings described under
"Installers" still appear.

### A menu entry

If you want to start the program from the applications menu, run once

    $ python3 words_install.py

This adds four entries, with the program's icon: the window, the command
line, the full-screen terminal version (these two open in a terminal), and
the web version (its server runs in a terminal, and the browser opens).
Where they go depends on the system:

* Linux (and other systems with freedesktop menus): in the applications
  menu, as `.desktop` files and icons in `~/.local/share`;
* Windows: in the Start menu, as shortcuts;
* macOS: in `~/Applications`, as four small applications.

To add only the window's entry, give `--only-gui` (the other three are
removed, if they were already there):

    $ python3 words_install.py --only-gui

It does not need administrator rights.  The entries start the program in
its folder, so if you move the folder you must run the script again.

### Updating

With git, do `git pull` in the folder; if not, download the program again
and replace the folder.  If you edited the dictionary, first keep a copy
of `data/dictionary.xml` (with git, make a commit).  The menu entries keep
working as long as the folder stays in the same place.

### Uninstalling

    $ python3 words_install.py --uninstall     # remove the menu entries

and after that delete the folder.  The program also keeps a cache, which
you can delete too: `~/.cache/py-words` on Linux,
`~/Library/Caches/py-words` on macOS, `%LOCALAPPDATA%\py-words` on
Windows; the configuration file, if it was created (see "Settings and
files"); and the search history (see "Usage").

What is where
-------------

    words.py            the dictionary (command line and interactive)
    meanings.py         the same, showing only dictionary forms and meanings
    words_gui.py        the dictionary in a window
    words_tui.py        the dictionary in the terminal, full screen
    words_web.py        the dictionary in a web browser
    words_edit.py       edit the dictionary in the terminal
    words_edit_gui.py   edit the dictionary in a window
    words_check.py      check the data files after editing them by hand
    words_convert.py    convert data in the original text format to XML
    words_install.py    add the program to the applications menu
    *.py                the rest of the program, used by the above
    data/               the dictionary and the other data files
    icons/              the program's icons
    packaging/          the RPM and .deb packages: the spec, build-rpm.sh,
                        build-deb.py, the menu entries and the py-words
                        command; installer/, the parts of the installers
                        (not in the zip)
    tests/              the tests (not needed to use the program)
    tools/              scripts to make the zip, the AppImage, the
                        installers, the icons, the screenshots and the
                        releases (not in the zip)

To use it elsewhere, copy the folder, or make a zip of the program to
distribute it:

    $ python3 tools/bundle-zip.py [-o FOLDER] [--tests]

This writes `build/release/py-words-v.3.52.zip` (with the version of the
program; `-o` gives another folder), with the program inside a folder of the
same name.  It contains the programs, the data, the icons and the documents,
and a file `COMMIT` with the commit it was made from, which "About" shows.
It does not contain hidden files (`.git` ...), nor the things that are made
when the program runs or is edited (`__pycache__`, `.bak` files, WORD.OUT
...), nor the things that are in its folder but are not part of it (`dist/`,
`local-only/`, `tools/`, `packaging/`, `build/`, the `TAGS` of an editor),
nor the tests, unless you give `--tests`.

On Linux, the AppImage (see "An AppImage") is made with

    $ python3 tools/bundle-appimage.py [-o FOLDER] [--python APPIMAGE]
          [--python-version VERSION] [--appimagetool APPIMAGE]

It writes `build/release/py-words-v.3.52-x86_64.AppImage` (`-o` gives
another folder), with the same files as the zip (but not
`words_install.py`), a Python of its own with PySide6, and the menu entry
and icons.  The Python (Python 3.13, from
[python-appimage](https://github.com/niess/python-appimage)), the wheels of
PySide6 (the same as in the installers) and
[appimagetool](https://github.com/AppImage/appimagetool) are downloaded the
first time and kept in `~/.cache/py-words-build`; `--python` and
`--appimagetool` give others instead.  The workflow
`.github/workflows/appimage.yml` makes it on GitHub, and adds it to the
release of each pushed tag.

The Flatpak (see "A Flatpak"), which the releases no longer have, is
made with

    $ python3 tools/bundle-flatpak.py [-o FOLDER] [--install]

It writes `build/release/py-words-v.3.52.flatpak` from the manifest
`packaging/flatpak/io.github.nivaca.py-words.yml`, with the files of the
zip, on Qt's base for PySide6 (`io.qt.PySide.BaseApp`) and the KDE
runtime of the same Qt.  It needs `flatpak-builder` and, once,
`flatpak install --user flathub org.kde.Sdk//6.11
io.qt.PySide.BaseApp//6.11`; it works in `build/flatpak/`.

The installers (see "Installers") are made with

    $ python3 tools/bundle-installer.py [--system linux|windows|macos]
          [--arch ARCH] [-o FOLDER] [--python TARBALL] [--no-extras]
          [--stage-only]

It writes, for this system unless `--system` and `--arch` say otherwise,
`build/installers/py-words-v.3.52-linux-x86_64.run` or its Windows or macOS
counterpart (`-o` gives another folder; in `build/installers/`, the
installers of older versions for the same system are removed).  Each one has
the files of the zip (but not `words_install.py`), a Python of its own and
`packaging/installer/launcher.py`, which is the `py-words` command.  The
Python is Python 3.13, from
[python-build-standalone](https://github.com/astral-sh/python-build-standalone),
of a fixed version whose checksums are in the script; tests, IDLE, pip and
the files for building extensions are left out.  It also gets
[certifi](https://pypi.org/project/certifi/) (the certificates for Logeion,
beside the system's: these may be missing where that Python looks for them,
and Windows lacks some roots until it fetches them), PySide6 for the windows
(version 6.9, whose wheels run on more systems than the newest: glibc 2.28
on Linux, macOS 12; without Designer and the other tools of Qt) and, for
Windows, [windows-curses](https://pypi.org/project/windows-curses/).  All of
them are downloaded the first time, checked, and kept in
`~/.cache/py-words-build`; `--python` gives another Python, and
`--no-extras` leaves out the others.

The installer for Linux (`packaging/installer/install.sh` followed by a
tar.gz) can be made on any system.  The one for Windows needs
[Inno Setup](https://jrsoftware.org/isinfo.php)
(`packaging/installer/py-words.iss`), and the one for macOS needs
`pkgbuild` and `productbuild` (`packaging/installer/macos/`), so they are
made on those systems; `--stage-only` only lays out the folder of an
installer, to look at it.  The workflow `.github/workflows/installers.yml`
makes the four on GitHub, each on its own system, installs each one,
tries it and removes it.  It is run only by hand, on a branch, to check
that they are still made well, and keeps them only as artifacts of the
run: none of those for Windows and macOS is published.

The icons in `icons/` are all made from `icons/py-words.svg` with

    $ python3 tools/icons.py [--svg FILE] [-o FOLDER] [--dry-run]

which draws each size with Inkscape (the Flatpak, if there is one) and
puts together the `.ico` with Pillow and the `.icns` as
`words_install.py` does.

A release on GitHub, with its files, is made with

    $ python3 tools/release.py [--redo] [--notes TEXT | --notes-file FILE]
          [--no-build] [--no-appimage] [--flatpak] [--no-installer] [--no-deb]
          [--no-rpm | --no-copr] [--no-android] [--dry-run] [--yes]

It needs `gh` (GitHub) and a clean `main`.  It makes the zip, the AppImage,
the installer for Linux (`--no-installer` leaves it out), the Flatpak only
with `--flatpak`, the signed .deb (with `packaging/build-deb.py --sign`;
`--no-deb` leaves it out) and the signed RPM (with
`packaging/build-rpm.sh --sign`; `--no-rpm` leaves it out).  Then it signs
every file, writes `SHA256SUMS` and signs it, and checks each signature with
only the public key that is published, `packaging/RPM-GPG-KEY-py-words`
(`tools/sign_release.py`; see "Checking a download"); if one does not
verify, it stops before publishing anything.  It tags the commit `vVERSION`
with a tag signed by the same key, and checks it, pushes `main` and the tag,
and makes the release on GitHub (or keeps the existing one), attaching the
files, their signatures and the public key, and replacing those of the same
name.  It shows the commands and asks before running them; `--dry-run` only
shows them.  If the tag is on another commit it stops, unless `--redo` moves
it, which remakes a release.  Before the tag, it sends the RPM to Copr and
waits for the build (`copr-cli build py-words`; `--no-copr` skips this): if
the build fails, nothing is published.  `--rpm`, which used to add the
RPM, is still accepted and changes nothing.  The installers for Windows and
macOS are not part of a release: whoever needs one makes it on that system
(see "Installers").  Everything but the RPM is made in `build/release/` (and
the deposit for Zenodo in `build/zenodo/`), and both are deleted once all is
published: only the RPM (also in `build/rpm/`) and the zip are kept here, in
`dist/`, the newest of each.  At the end, if there is a clone of py-words
for Android in `../../Android/py-words-android` or
`../../android/py-words-android` (or where `PY_WORDS_ANDROID` says), it runs
that project's `tools/update-py-words.py --tag vVERSION`, which puts this
version in the app and releases the app; it asks on its own before doing
anything.  `--no-android` skips this.

Usage
-----

    $ python3 words.py rem acu tetigisti
    $ python3 words.py                         # interactive
    $ python3 words_gui.py                     # a window
    $ python3 words_gui.py perspicio           # a window, looking it up
    $ python3 words_gui.py -e look             # a window, to Latin
    $ python3 words_tui.py                     # full screen, in a terminal
    $ python3 words_web.py                     # in a web browser
    $ python3 words.py --logeion arma          # the entries of Logeion
    $ python3 words.py --dictionary ls arma    # those of Lewis and Short

`words_tui.py` is like the window, but in the terminal: there is a line for
searching (Up and Down bring back the earlier searches), the results below
(PgUp and PgDn scroll them), and the keys are shown in the last line.  F2
switches between Latin to English and English to Latin, F3 lists the
settings (Space changes one), F4 opens the dictionary editor, F5 chooses the
language of the meanings (with Logeion, its dictionary), F6 that of the
interface (its code, EN, ES or LA, is at the right of the top line), F7
copies all the results, F8 searches in this dictionary or in Logeion (see
"Logeion"), F9 clears the history, F1 shows the help, and F10 quits.  The
`~` commands of interactive mode work in its search line too (`~E`, `~L`,
`~G`, `~D`, `~V TEXT`, `~H`).  Like `words.py`, it takes words to look up at
once, `-e` for English to Latin, and `--logeion` or `--local`, all for that
run only (`words_tui.py --help`).  It shares the settings and the history
with `words.py` and with the window.  (On Windows it needs the package
windows-curses.)

`words_web.py` starts a small web server and opens the browser at
`http://127.0.0.1:8000/` (or on another port, if this one is busy).  The
page has a search box with Latin to English or English to Latin, the
language of the meanings, the results as in the window (the first word of
each entry is a link to its own search), the earlier searches, and all the
settings.  Each search has its own address, for example
`http://127.0.0.1:8000/?q=amicus+est` (`&lang=en` for English to Latin),
so you can bookmark it.  It shares the settings and the history with the
other programs, and it reads the dictionary again when an editor changes
it.  Only this computer can access it, unless you say otherwise with
`--host` (`--host 0.0.0.0` lets you use it from a phone on the same
network); there are no passwords, so do this only on a network you trust.
Its moon (☾), next to "Meanings in", makes the page dark, and then the sun
(☀) light again (until you first use it, the page follows the system); it
is the same setting as the window's.  Just before the moon, a round button
with the code of the language of the interface (EN, ES or LA) opens the
list of the languages.  The dictionary cannot be edited from
the browser.  `--port` chooses the port and `--no-browser` does not open
the browser; Ctrl-C stops the server.

The results on the page are shown as in the window: the dictionary form in
bold and as a link, the codes and the notes in grey, the analyses in blue.
If you hover the mouse over the codes in brackets or over an analysis
(GEN.PL), or tap them on a phone, a small box explains what they mean.  A
double click on any word looks it up (a word of the meanings is looked up in
Latin), and before the first search there are some examples to click.  On a
phone one tap on a form (arm-a) looks it up, and a double tap on a word of
the meanings does not zoom; with the keyboard, Tab reaches the codes and the
analyses and shows their box.  All this also works in the online version.

The credits (the authors, the sources and the Spanish translation) are
shown only when you ask for them: "About" in the window and at the foot
of the web page, F1 in `words_tui.py`, `~A` in the interactive command
line, and `--version`.

### In the background, in the system tray

The window can stay ready, so that it opens at once, without loading the
dictionary again.  In "Settings…", "Keep running in the background"
leaves py-words running when the window is closed, with its icon in the
system tray (where the desktop has one).  Where it has none
(or not yet, 30 seconds after the start), closing the window ends
py-words, as before.  A click on the icon shows the
window again, and so does starting `words_gui.py` again: the new start
hands its words (`words_gui.py amicus`) to the program that runs and ends
at once.  The icon's menu has "Open the window" and "Quit py-words".
"Dictionary > Quit also ends the program in the background" makes Ctrl+Q
end it too; otherwise Ctrl+Q only closes the window.  "Start at login, in
the system tray" starts py-words without a window when you log in (a
file in `~/.config/autostart` on Linux, the key Run of the registry on
Windows, a launch agent on macOS), so that the first search is quick
too; it turns the first setting on, and turning that one off turns it off.
The first two are kept in `[window]` of `config.toml` (`background` and
`quit_ends_all`).  `words_gui.py --background` starts in the tray, without
a window, and `--no-tray` starts a window of its own this time, apart from
the program in the background.  Only the window made with Qt has this.
The same section keeps the size of the window when it was last closed
(`width`, `height`, `maximized`), for the next start.

### The vocabulary of a text

Instead of the analysis of each word, py-words can list the vocabulary of
a text, as Collatinus does: its lemmas, from the most frequent in it to
the least, each with its meaning (cut after about ninety characters) and
the forms in which it appears.  Each word counts for its first reading,
the most usual in its sentence (see "Reading in context"); a word that
could also be another entry is counted as doubtful as well, and the
unknown words are listed at the end.

    $ python3 words.py --language en -V Gallia est omnis divisa in partes tres
    Vocabulary: 7 words, 7 lemmas
      divido, dividere, divisi, divisus  verb, 3rd conjugation  ×1
        to force asunder, separate, divide; to divide into two parts; …
          divisa
      ...

In the window it is "Vocabulary of the words" in the Dictionary menu (F5),
for what is in the box of the search, where a whole paragraph can be
pasted, and "Vocabulary of a file…"; on the web page and in the app for
Android, the button "Vocabulary"; on the command line, `-V` (or
`--vocabulary`) with words or with a file (`-f`); and, in any box of the
search, a line that starts with `~V`.

### Help

Each program has a help guide that explains how to search and how to read
the results: what each line means, the codes in brackets after an entry
([XXXBO]; see "The codes in brackets") and the abbreviations of the
analyses, with a real example taken from the dictionary.  In the window it
is "Help" (or F1); on the web page, "Help" at the foot; in `words_tui.py`,
F1; in the interactive command line, `~H`; and `python3 words.py --guide`
prints it.  It comes in the language of the interface.

There is also a user manual, in PDF, with all of this and more: how to
install the program, the window and the other three programs, how to read
the results (with tables of the codes and the abbreviations), Logeion, the
settings and the dictionary editors, the keys, and where everything is
kept.  It is [docs/MANUAL_en.pdf](docs/MANUAL_en.pdf) (in Spanish,
[docs/MANUAL_es.pdf](docs/MANUAL_es.pdf); in Medieval Latin,
[docs/MANUAL_la.pdf](docs/MANUAL_la.pdf)).  Its source is
`docs/MANUAL_en.tex`, which `latexmk` builds with LuaLaTeX in `docs/`;
its pictures are those of `docs/img/` (see "Screenshots").

### The entries of one dictionary

The dictionary of py-words was made from several: WORDS, Latham's
medieval word-list, Lewis and Short, De Miguel, Echave-Sustaeta and
Wiktionary (see "Sources").  Usually the results show the entries of all
of them.  They can show the entries of only one: its own words, and those
whose meaning was taken from it, each with that meaning and the
dictionary's name after it.  A word it does not have at all shows its
usual entries, since Wiktionary gave only 1,503 words and Echave-Sustaeta
168 meanings, and a text would be left almost empty.  The irregular
forms and the numerals, which are no dictionary's, stay.

Each dictionary is offered in the language it wrote in: with the meanings
in English, WORDS, Latham, Lewis and Short and Wiktionary; in Spanish, De
Miguel, Echave-Sustaeta and Wiktionary.  With WORDS, *amicus* shows
Whitaker's short "friend, ally, disciple; …" instead of the definition of
Lewis and Short; with Lewis and Short, *quia* loses its medieval entry.
The dictionary's entries are those it gave (in `dictionary.xml`) and those
with a meaning taken from it in `data/languages/` (the `source` of a
`<meaning>`); for WORDS, the 39,338 entries that came from it.  When the
language of the meanings changes to one the dictionary chosen did not
write in, the results show all the entries again, and the choice comes
back with its language.

To choose: in the window and on the web page, the list beside "Search
in", which, with Local (py-words) chosen, gives these dictionaries, or
"All dictionaries", the usual; in `words_tui.py`, under the languages of
F5; in the interactive command line, `~M` with a code or a name (`~M ls`,
`~M "De Miguel"`), or `~M` alone for a numbered list.  The codes are
`all`, `words`, `latham`, `ls`, `miguel`, `echave` and `wiktionary`.  The
choice is kept for the next start of any of the programs (`meanings_from`
in the section `[search]` of the configuration file; on a public server,
in each visitor's cookies), and `--meanings-from` changes it for one run:

    $ python3 words.py --meanings-from ls -m quia
    quia
      quia  conjunction  [XXXAX]
        because; that; (Lewis and Short)

(With all of them, a second *quia* follows: "that (in indirect
statement) (bibl.)", medieval.)

The search from English or Spanish to Latin shows only that dictionary's
entries too.

### Logeion

The window, `words_tui.py`, the command line and the web page
(`words_web.py`) can also show, instead of the entries of this dictionary,
those of [Logeion](https://logeion.uchicago.edu), the Latin and Greek
dictionaries of the University of Chicago: Lewis and Short, Lewis's
Elementary, Georges, Gaffiot, the DMLBS, Du Cange and others, with the short
definition, the frequency and examples from its corpus.  In the window it is
"Search in" (Local or Logeion), above the direction; on the web page,
"Search in" (py-words or Logeion), beside "Meanings in"; in `words_tui.py`,
F8; in the interactive command line, `~G`.  The last choice made in any of
them is kept the next time any of them starts (`source` in the section
`[logeion]` of the configuration file), and so are Logeion's dictionary (see
below) and the direction, Latin to English or back (`to_latin` in
`[search]`): the programs start as they were left.  On the command line,
`--logeion`, `--local` and `--dictionary` change them for one run, without
keeping them.  It needs an internet connection.  Its pages are asked for
four at a time; while they come, the window counts them in its status line
and its "Look up" button becomes "Stop", and in `words_tui.py` Esc stops the
search.  A dictionary that on a lemma's page only refers to other pages (the
DMLBS files verbs under the infinitive: *indico* says only "See: indicare,
See: indicere") shows the entries of those pages instead.

Logeion does not analyse inflected forms, so the words are analysed here
first, and Logeion is asked for their lemmas: the first of the principal
parts of each entry found (*dixit*: *dico*; *est*: *edo* and *sum*;
*mihi*: *ego*).  The form as written is asked for too, but shown only when
it is a headword of its own in Lewis and Short (*arma*, whose lemma here
is *armum*; not *dixi*, which other dictionaries have only as a
cross-reference to *dico*).  Each word shows first its analysis, as this
program gives it but without its meanings (the entries and the forms, with
their explanations in the window; each entry only as its dictionary form
and part of speech, without the codes, flags and numbers that go with this
program's meanings, and entries that are alike only once, with all their
forms: the four of *dico*, the eight of *quae*), and then Logeion's pages
of its lemmas:

    $ python3 words.py --logeion arma
    arma  →  armum, armo
      armum, armi  noun, 2nd declension, neuter
        arm-a          NOM.PL
        arm-a          VOC.PL
        arm-a          ACC.PL
      armo, armare, armavi, armatus  verb, 1st conjugation, transitive
        arm-ā          2SG.PRS.ACT.IMP

    arma

    Short definition
      • arma, weapons; implements, outfit, instruments, tools

    Lewis & Short
      arma, ōrum, n. ...

Logeion searches in Latin only: while it is chosen, the other direction,
the language of the meanings, the fuzzy search and "Edit dictionary…"
(the editor edits this dictionary, not Logeion) are greyed out in the
window and on the web page, and F4 in `words_tui.py` says so.

On the web page, the list beside "Search in" chooses Logeion's
dictionary.  The server asks Logeion for the first twelve words of a
search only; the others are analysed, but not looked up there.  The
entries are wrapped by the browser, and their links to other words look
those words up on the page; the other links open in a new tab.  On a
public server (`public_app()`), the source and the dictionary are each
visitor's, kept in the cookies of their browser like the other settings,
and the configuration file of the server is left alone.

In the interactive command line, `~G` switches between Logeion and this
dictionary, and `~D` chooses Logeion's dictionary: `~D gaffiot`, or `~D`
alone for a numbered list (it turns Logeion on, as `--dictionary` does).
Both are kept for the next start, as `~E` and `~L` keep the direction; the
start of the session says which source is in use.  The lines `~E`, `~L`,
`~G` and `~D DICT` of a file (`-f`, `@`) change them only while it is
read.

The entries can be those of all the dictionaries of Logeion, or of only
one; until another is chosen, it is the DMLBS (the Dictionary of Medieval
Latin from British Sources).  To choose: in the window, the list beside
"Search in" (available when Logeion is chosen); in `words_tui.py`, F5
(which, with Logeion, chooses the dictionary instead of the language of
the meanings); on the command line, `--dictionary` with its code or name
(`--dictionary ls`, `--dictionary "Du Cange"`; it needs no `--logeion`,
and `--dictionaries` lists them).  The choices are Lewis & Short (`ls`),
Lewis's Elementary (`lewis`), Georges, Gaffiot 2016 (`gaffiot`), the DMLBS
(`dmlbs`), LaNe, Du Cange (`ducange`), Lana-Michelone (`lana`),
Frieze-Dennison for Vergil (`frieze`) and the Latino-Sinicum (`sinicum`).
The short definition, the frequency and the examples from the corpus are
shown with any of them; a lemma that the dictionary does not have says
which ones have it.  Changing the dictionary shows the results again at
once, without asking Logeion, and it is kept for next time (`dictionary`
in `[logeion]`).  Its entries are wrapped to the width of the window or
the terminal; in the window, their links to other words look those words
up, and the other links open in the browser.  The pages are kept while the
program runs, so a word asked for again is shown at once.  The part of the
program that asks Logeion and shows its entries (`logeion_*.py`) comes
from my program [py-logeion](https://github.com/nivaca/py-logeion).

### Online

The dictionary is also online, with nothing to install, at
<https://nivaca.pythonanywhere.com/>: the page of `words_web.py`, on a
public server (see below), where each visitor has their own settings and
earlier searches.  There, Logeion cannot be reached (the free accounts of
PythonAnywhere reach only some sites); the page says so, with a link to the
same search at <https://py-words.uniandes.edu.co/>, the copy of the
Universidad de los Andes, where Logeion is reached.

The whole program can also run on a public web server (the searches are
made by the server, and there is nothing to download).  Its WSGI
application is then `public_app()`, and each visitor has their own
settings, languages of the meanings and of the interface, dark mode and
earlier searches, kept in the cookies of their browser; none of this is
saved on the server.  With no cookies, the page is in the language of the
browser, if there is one for it.  On PythonAnywhere, for example (a web
app with "Manual configuration"), its WSGI file is:

    import sys
    sys.path.insert(0, '/home/USER/py-words')
    from words_web import public_app
    application = public_app(hosts={'USER.pythonanywhere.com'})

(`hosts`: the names of the site; without it, any.)  `python3 words_web.py
--public` tries this mode on your computer.  The searches are part of the
address of the page, so the server can keep them in its logs.

### In KRunner (KDE Plasma)

In KDE Plasma 6, a separate helper,
[krunner-py-words](https://github.com/nivaca/krunner-py-words), puts the
dictionary in KRunner (Alt+Space): type `la amicorum`, or `la ~e friend`
for the Latin of a word, and the entries appear as you type, each one with
its meaning and its forms.  Enter copies the results, and an action opens
the search online.  It uses this program (by default in the folder
`py-words` next to its own) and its settings, and has a small settings
window of its own (`la ?`): the prefix `la`, the languages of the meanings
and of the interface, and how many results to show.  It needs the D-Bus
bindings of Python (python3-dbus and python3-gobject); see its README for
how to install it.

### The language of the interface

The programs can talk in English, in Spanish or in Medieval Latin: their
menus, buttons, labels, messages, help, the settings and what they mean, the
dictionary editors, the checker and the comments of the configuration file.
You choose the language with the button with its code (EN, ES or LA) at the
bottom right of the window and at the top of the web page, with "Language of
the interface" in the Settings of the window and of the web page, with F6 in
`words_tui.py`, or at the end of the `#` dialogue of `words.py`
(`--interface es` or `--interface la` uses another one for one run only).
The choice is kept in the configuration file (the setting `interface`, `en`
unless it says otherwise), so all the programs start with it, including the
next time; if a program saves another setting, it does not touch this one.
The window and the web page change immediately.  There are no Latin
meanings, so with the Latin interface the meanings stay in English or
Spanish, as they were, and so do the notes of the results, such as
"(unknown)".

When you change the language of the interface, that of the meanings
changes too, if the dictionary has it (Spanish: the Spanish meanings;
English: the English ones).  After that you can still choose the meanings
separately (see "The languages of the meanings"): the interface can be in
Spanish and the meanings in English, or the opposite.  The translations
are in `data/interface/es.xml`, one `<text>` for each text of the
programs, with the English (`<en>`) and its translation (`<tr>`); to add
another language, make a file for it (`fr.xml` ...), and what it does not
translate is shown in English.

On Windows, write `python` instead of `python3`; `pythonw words_gui.py`
opens the window without a console.

In the windows, Ctrl and + or − make the text bigger or smaller, and Ctrl
and 0 restores the normal size (on macOS, Command instead of Ctrl).
"Font…", in the View menu and in the Settings of the window (and in the
editor's window), chooses the fonts: a fixed-width one for the results,
because their columns must be aligned, and another for the rest of the
window.  The moon (☾) at the bottom right of the window makes the windows
dark at once (the dictionary, its dialogues and the editor), and then the
sun (☀) makes them light again.  Beside it, the code of the language of the
interface (EN, ES or LA) opens the list of the languages.  Both choices are
remembered in the configuration file (see "Settings and files").  To start
the program from the applications menu, see "Installation" above.

The window has four menus: Dictionary (the dictionary editor, the Settings,
and Quit), Edit (cut, copy and paste), View (find in the results, the size
of the text, the fonts and the dark mode) and Help (the help and the
credits).  The results are the same text as on the command line, but laid
out more clearly: the word looked up is bigger, the dictionary form is in
bold, and the codes, the forms and the notes have other colours.  You can
click the first word of an entry to look it up, or double-click any word (a
word of the meanings is looked up in Latin).  If you hover the mouse over
the codes in brackets or over an analysis (GEN.PL), a small box explains
what they mean.  With a right click you can copy or look up a word, and Ctrl
and F finds a text in the results.  When the developer mode pearse_codes is
on, the results are shown as they are, without colours, because their layout
is different.

    words.py                          interactive
    words.py amicus est               look up words (a line of Latin)
    words.py -f in.txt [-o out.txt]   each line of a file ('-': standard input)
    words.py -e friend [--pos N]      English to Latin
    words.py -V ... | -V -f in.txt    the vocabulary of the words, or of a file
    words.py -m ...                   dictionary forms and meanings only
                                      (the same as `meanings.py ...`)
    words.py --no-glosses ...         analyses in words, not abbreviations
    words.py --no-fuzzy ...           no near spellings when nothing is found
    words.py --language es ...        the meanings in another language
    words.py --languages              list the languages of the meanings
    words.py --meanings-from ls ...   only the entries of one dictionary
    words.py --interface es ...       the interface in another language
    words.py --datadir DIR ...        the data files in DIR
    words.py --guide                  the help: how to read the results
    words.py --config                 create/show the configuration file
    words.py --clear-history          forget the earlier searches
    words.py --help

The program looks for the data files first with `--datadir`, then in
`$PY_WORDS_DATADIR`, then in the folder of the configuration file, and
finally in the folder `data` next to the program.

In interactive mode, each line is looked up, unless it starts with one of
these:

    ~E / ~L    English to Latin / Latin to English
    ~G         Logeion or this dictionary (see "Logeion")
    ~D [DICT]  Logeion's dictionary (alone: a list to choose from)
    ~M [DICT]  only the entries of one dictionary (see "The entries of one
               dictionary"; alone: a list to choose from)
    ~V TEXT    the vocabulary of TEXT: its lemmas, the most frequent first
    @FILE      look up each line of FILE
    #          change the parameters
    !          change the developer modes
    ~A         about: the version and the credits
    ?          help

Two empty lines, or Ctrl-D, quit.  Ctrl-C does not quit: it stops what the
program is doing (a long list of results, a file, a dialogue, which in
this case saves nothing), and the program waits for the next line; outside
the interactive mode, Ctrl-C ends the program.  A file given with `-f` or
`@` can also change the direction with lines `~E` and `~L`, and the source
with `~G` and `~D DICT`.

In a terminal, results longer than the screen (a long line of Latin, the
entries of Logeion, a file) open in the system's pager, as `git` and `man`
do: `less`, or the one `$PAGER` names.  PgUp and PgDn (or Space and `b`)
and the arrows scroll them, `/` finds a text, `g` and `G` go to the start
and the end, and `q` goes back (in interactive mode, to the `=>` prompt,
with what was shown left on the screen).  `less` gets the options `FRX`
unless `$LESS` gives others.  Shorter results, and those written to a file
or a pipe, are printed as always.  The developer mode
`pause_in_screen_output` turns this off; where there is no pager (as
usually on Windows), interactive mode pauses instead after each screenful
("-- more (Enter) --").

In a terminal the results are also in colour, as in the window: the word
looked up in bold, the entries in bold with their headword in red and
their codes dimmed, the analyses of the forms in blue, and the notes
dimmed; Logeion's entries have their own (headings in cyan, examples in
green).  These are the terminal's own colours, so they follow its light
or dark theme.  `words_tui.py` shows the same colours.  Results written
to a file or a pipe are plain, and `NO_COLOR=1` (see <https://no-color.org>)
turns the colours off.

The program remembers the searches, even from one session to the next: in
interactive mode, Up and Down bring them back, and in the window the box
where you type the words lists them (Down opens the list, the most recent
first).  The command line and the window share them.  The last 1,000 are
kept in `$XDG_STATE_HOME/py-words/history` on Linux (normally
`~/.local/state/py-words`), in `~/Library/Application Support/py-words` on
macOS and in `%LOCALAPPDATA%\py-words` on Windows (`$PY_WORDS_HISTORY`
gives another file; if it is empty, nothing is kept).  `words.py
--clear-history`, or "Clear history" in the Settings of the window,
forgets them.

The output
----------

After each word, the program shows what it can be:

    laudatus
      laudo, laudare, laudavi, laudatus  verb, 1st conjugation  [XXXAX]
        recommend; praise, approve, extol; call upon, name; deliver eulogy on;
        laudat-us      PRF.PASS.PTCP.NOM.SG.M
        participle + est  3SG.PRF.PASS.IND
          PERF PASSIVE PPL + verb TO_BE => PASSIVE perfect system

For a dictionary entry it shows the principal parts and the grammar, the
codes in brackets (see below; the parameter show_codes hides them), the
meaning, and the forms that the word can be, written as stem-ending.  If
the word has a prefix, a suffix or an enclitic, or if a trick was needed
to find it (a change of spelling, a syncopated perfect, two words written
as one ...), this has its own line, followed by what was found with it.  A
word not found is marked "(unknown)", and "(less likely forms are not
shown)" means that trim_output left out some results.  When the meanings
are in another language, the rest is also in that language, as far as its
file translates it (`sustantivo, 2.ª declinación, masculino`; see "The
languages of the meanings").

A form shows its long vowels, in the stem and in the ending, when they are
known: amīc-ōrum, rēg-is, am-ābat, ros-ā (the parameter show_long_vowels
hides them).  The stems come from `data/quantities.xml` and the endings
from `data/inflections.xml`, both made from Collatinus (see "The long
vowels" below).  Marks typed in a word are still removed before the
analysis, so rosā shows all the readings of rosa.

The entries of a word come from the most usual to the least, by how often
they occur in the classical texts lemmatised by the LASLA of Liège, as
Collatinus counted them: suis shows suus before sus, amor the noun before
the verb, Aeneas the hero before aeneus (see "The most usual readings
first" below).

### The codes in brackets

The five letters in brackets after an entry, for example the `[XXXBO]` of
*amicus, amici*, tell when, where, how often and with which authority the
word is used.  The order is: age, area (the subject of the word), region,
frequency and source.  An X means only that there is nothing special to
say.  So `[XXXBO]` is read: any age, any subject, everywhere, frequent,
and taken from the Oxford Latin Dictionary.  The letters are:

* Age: X in use throughout; A archaic; B early (before the classical
  period); C classical; D late (after 200); E later (after 600); F medieval
  (after 1000); G scholarly (Renaissance and after); H modern.
* Area: X general; A agriculture, plants, animals, the land; B biology,
  medicine, the body; D drama, music, the arts; E the Church, the Bible; G
  grammar, rhetoric, logic, literature, school; L law, government, money,
  titles; P poetry; S science, philosophy, mathematics, measures; T
  technical, architecture, surveying; W war, the army, the navy; Y
  mythology.
* Region: X everywhere; A Africa; B Britain; C China; D Scandinavia; E
  Egypt; F France, Gaul; G Germany; H Greece; I Italy, Rome; J India; K the
  Balkans; N the Netherlands; P Persia; Q the Near East; R Russia; S Spain;
  U Eastern Europe.
* Frequency: X unknown; A very frequent; B frequent; C common; D lesser; E
  uncommon; F very rare; I only in inscriptions; M only in graffiti; N only
  in Pliny.
* Source: X general or unknown; A Echave-Sustaeta, Lengua latina,
  vocabulario básico; B Beeson, Medieval Latin; C Cassell's Latin
  Dictionary; D Adams, Latin Sexual Vocabulary; E Stelten, Ecclesiastical
  Latin; F Deferrari, St. Thomas Aquinas; G Gildersleeve and Lodge, Latin
  Grammar; H Collatinus (Ouvrard); I Leverett, Lexicon; J Bracton, De
  Legibus; K Calepinus Novus (Licoppe); L Lewis, Elementary Latin
  Dictionary; M Latham, Medieval Word List; N Nelson, word list; O Oxford
  Latin Dictionary; P Souter, Later Latin; Q other dictionaries; R Plater
  and White, Vulgate grammar; S Lewis and Short; T found in a translation; U
  Du Cange; V Blatt, Saxo; W Whitaker's guess; Y temporary; Z sent by a
  user; and, in lower case, m De Miguel, Nuevo diccionario latino-español.

When the age is known, it is also written in words after the codes, and so
is the frequency when it is lesser or rarer (`archaic`, `lesser` ...).
The names of the sources come from `data/sources.xml`.

An entry can have more than one source: then the others follow the five
letters, each after a `+`.  For example `[XXXBO+A]`, of *tectum*, is read
as before, and the meaning also comes from Echave-Sustaeta (A).

### The abbreviations of the analyses

The analyses of the forms are written with glossing abbreviations, as in
the [Leipzig Glossing
Rules](https://www.eva.mpg.de/lingua/resources/glossing-rules.php): the
categories are separated by dots, and the person and the number go
together (`2SG.PRF.ACT.IND` is 2nd person singular perfect active
indicative).  The abbreviations are those of the [list of glossing
abbreviations](https://en.wikipedia.org/wiki/List_of_glossing_abbreviations);
the ones marked with * are not part of the standard Leipzig ones:

* Case: NOM nominative, GEN genitive, DAT dative, ACC accusative, ABL
  ablative, VOC vocative, LOC locative
* Number: SG singular, PL plural
* Gender: M masculine, F feminine, N neuter, C* common (masculine or
  feminine)
* Person: 1 first person, 2 second person, 3 third person
* Tense: PRS present, IMPF* imperfect, FUT future, PRF perfect, PLUP*
  pluperfect, FUT.PRF* future perfect
* Voice: ACT* active, PASS passive
* Mood: IND indicative, SBJV subjunctive, IMP imperative, INF infinitive,
  PTCP participle
* Other verb forms: SUP* supine
* Degree: POS* positive, CMPR* comparative, SPRL* superlative
* Numerals: CARD* cardinal numeral, ORD* ordinal numeral, DISTR distributive
  numeral, MULT* multiplicative numeral (numeral adverb)

They are kept in `data/gloss.xml`, and you can change them there.  With
the parameter `use_glosses` off ("Use glosses" in the Settings of the
window; `--no-glosses` on the command line, for one run), or if that file
is missing, the analyses are written in words ("genitive plural", "2nd
person singular perfect active indicative").

### Fuzzy search

Normally the program looks up a word exactly as it was written (with u/v and
i/j as the same letter, and with the spelling tricks of WORDS), so with a
typo it finds nothing.  That is what the fuzzy search is for.  When a word
of three letters or more still finds nothing, it tries the words one change
away (one letter less, one more, one different, or two adjacent letters
swapped) and shows the results of three of them at most, first those of the
most frequent entries and of the most probable typos:

    amcius
      (unknown)
      (near spellings: amicus, aecius, amicius)

    amicus
      amicus, amici  noun, 2nd declension, masculine  [XXXBO]
      ...

The search to Latin does the same with the words of the meanings, so it
also finds other forms of a word: "freind" finds "friend", "wolfs" finds
"wolf", and in Spanish "corazn" finds "corazón" (`(near words: ...)`).
The words that find something are shown as always.  So are capitalised
words when unknown names are ignored, and with the words that the search
to Latin never looks for ("the", "a" ...).

It is the parameter `fuzzy_search`, and it is on unless you untick it: the
box "Fuzzy search" next to "Meanings in", in the window and on the web
page; F3 in `words_tui.py`; the `#` dialogue; or `--no-fuzzy` on the
command line, for one run.

Settings and files
------------------

The parameters (`#`) and the developer modes (`!`) come from the original
program; in their dialogues, `?` explains each one.  In the window,
"Settings…" shows all of them, with what each one does; a change there is
applied immediately.  The parameters are of two kinds.  What the results
show: show_dictionary_forms, show_only_meanings, use_glosses,
show_long_vowels, show_stress, show_codes, explain_codes (the age and
frequency in words), trim_output and trim_medieval.  How words are looked
up: fuzzy_search, use_affixes, use_tricks, medieval_spellings,
read_compounds, read_in_context, ignore_unknown_names and near_entries.  The
developer modes are show_entry_source, pearse_codes and
pause_in_screen_output.  In 3.2 three more were removed: show_examples (the
English example glosses), unknowns_only and word_list_check.

Until 3.1 there were 33 of them, many only for testing WORDS itself.  Now
some have been merged (show_age and show_frequency are explain_codes;
show_dictionary and show_dictionary_line, show_entry_source), others were
removed, because they are now always on, as they usually were (the
prefixes, suffixes and enclitics, syncope, the two words written as one,
and leaving out archaic and uncommon forms with trim_output), and the rest
got clearer names (do_fixes is use_affixes, do_tricks use_tricks, and so
on).  A configuration file with the old names is read as before, and
written back with the new ones; the old WORD.MOD and WORD.MDV files can
keep their names.  They are kept, together with the fonts of the windows
and (if you want) the data folder, in one configuration file,
`config.toml`:

| System  | Configuration file                                         |
|---------|------------------------------------------------------------|
| Linux   | `$XDG_CONFIG_HOME/py-words/config.toml` (usually `~/.config/py-words`) |
| macOS   | `~/Library/Application Support/py-words/config.toml`       |
| Windows | `%APPDATA%\py-words\config.toml`                           |

(`$PY_WORDS_CONFIG` gives another folder.)  The program writes it
when you save the settings in the `#` or `!` dialogue, or when the fonts
change;

    $ python3 words.py --config

creates it with the current settings and shows where it is.  It is plain
text, with a comment for each setting, and you can edit it by hand:

    [data]
    folder = ""              # empty: the data folder next to the program

    [parameters]
    trim_output = true
    show_codes = true
    language = "en"          # the language of the meanings
    interface = "en"         # the language of the interface
    ...

    [developer]
    pearse_codes = false
    start_file_character = "@"
    ...

    [fonts]
    text_size = 13

    [appearance]
    dark_mode = true         # dark windows and web page (false: light)

You can leave out any setting, and then it has its default value.  When
the program writes the file again it keeps the values, but not your own
comments.

The settings files of the original program, WORD.MOD (the parameters) and
WORD.MDV (the developer modes), are still read if they exist, in the
current folder or in the program's folder, but the configuration file
takes priority.

The original program could also write the results, the unknown words and
some statistics to the files WORD.OUT, WORD.UNK and WORD.STA.  I removed
these settings: to keep the results in a file, use `-o FILE` or redirect
the output (`words.py -f text.txt > results.txt`).  A configuration file
that still has those settings is read without complaint, and they are
dropped from it when it is saved again.

The data files
--------------

| File (in `data/`) | Contents                                   |
|-------------------|--------------------------------------------|
| `dictionary.xml`  | the dictionary, one `<entry>` per word     |
| `inflections.xml` | the inflectional endings                   |
| `uniques.xml`     | irregular forms not built from a stem      |
| `addons.xml`      | prefixes, suffixes and enclitics (tackons) |
| `sources.xml`     | the names of the sources (dictionaries ...) |
| `gloss.xml`       | the glossing abbreviations of the analyses |
| `quantities.xml`  | the long vowels of the stems of the entries |
| `frequencies.xml` | how often the entries occur in the texts of the LASLA |
| `special.xml`     | (optional) a second, special dictionary    |
| `languages/`      | the languages of the meanings, one file each |
| `interface/`      | the languages of the interface, one file each (those next to the program are used) |
| `news/`           | the notes of "Version" of each README (Help > What's new…); `tools/news.py` copies them |

Each entry gives its source as a one-letter code (`source="O"`), or with
several codes separated by spaces, the main one first (`source="O M"`: the
Oxford Latin Dictionary, and also Latham); X, general or unknown, goes
alone.  The entries that cite Latham in their meaning, "(Latham)", have
his code M among their sources.  `sources.xml` says what each code means,
for example:

    <source code="O" name="Oxford Latin Dictionary"/>
    <source code="U" name="Du Cange"/>

The editors show these names when you choose the main source; the other
sources are typed as letters in the field "other sources" (`M A`).
`words_check.py` warns about entries with a code that is not in the list.
To add a source, give it an unused letter there.

`words.xsd` describes their format, so an XML editor can check them as you
write.  The grammatical codes are those of the original files; an entry of
`dictionary.xml` looks like this:

    <entry id="3014" pos="N" decl="2 1" gender="M" kind="P" age="X"
      area="X" geo="X" freq="B" source="O">
      <stem>amic</stem>
      <stem>amic</stem>
      <meaning>friend, ally, disciple; loved one; patron; counselor/courtier (to a prince);</meaning>
    </entry>

The order of the elements is important.  The editors and the converter
write the dictionary with this layout (each `<meaning>` must be on a
single line).

The `id` of an entry (and of an irregular form or an affix) is a number
that does not change when entries are added, moved or deleted: the
translations of the meanings use it.  In each file every id is used only
once (`words_check.py` reports an id used twice); the editors keep the id
of an entry that changes, and give a new entry the next free number.  If
the id is missing, it is the position in the file.

### The languages of the meanings

The meanings are in English, but other languages can be added, with one
file for each in `data/languages/`, named with the code of the language
(`es.xml`):

    <language code="es" name="Spanish" native="Español">
      <noise>el la los las un una</noise>
      <common pos="PREP">de a en con por para</common>
      <numeral sort="CARD">{n} (cardinal)</numeral>
      <meaning entry="3014">amigo, aliado, discípulo; ser querido; ...</meaning>
      <meaning unique="12">...</meaning>
      <meaning addon="315">-que = y (enclítico)</meaning>
      <meaning builtin="esse">ser; existir; ...</meaning>
      <text en="2nd declension">2.ª declinación</text>
      <text en="Word mod {1}/{2}">Modificador de palabra {1}/{2}</text>
    </language>

* `<meaning>`: the meaning of the entry of `dictionary.xml` (`entry`), of
  `special.xml` (`special`), of the irregular form (`unique`) or of the
  affix (`addon`) with that id, or of *esse*, which is built into the
  program.  A language does not need to translate everything: what it
  leaves out is shown in English, marked `[en]`.
* `<noise>` and `<common>`: for the search from the language to Latin
  (`~E`, `-e`), the words that are never looked for, and the ones that say
  little about an entry when they are part of a longer phrase (these are
  looked for only in the entries of the parts of speech in `pos`).  The
  words are compared without capitals and without accents: "corazon"
  finds "corazón".
* `<numeral>`: what a form of a numeral means, by its sort (`CARD`, `ORD`,
  `DIST`, `ADVERB`; `X` for a form that is not a numeral), with `{n}` for
  its value.
* `<text>`: the rest of the results in the language, by their English
  (`en`): the grammar in words (noun, 2nd declension, genitive plural),
  the labels (prefix, Roman numeral, spelling) and the notes about the
  tricks and the compound tenses.  The English can be a pattern, with
  `{1}`, `{2}` ... for its parts, which are also translated if they are
  texts themselves (`{1} {2} participle`: `participio {1} {2}`).  What is
  not translated is shown in English, unmarked.  The glossing
  abbreviations (`GEN.PL`) are the same in all the languages.

`en.xml` is the English, the language of the data files
(`reference="yes"`): it does not have `<meaning>`s, only the lists of
words and the numerals.

You choose the language with the list "Meanings in" in the window and on the
web page, or with F5 in `words_tui.py`; the choice is kept for the next time
(the setting `language` in the configuration file, `en` unless it says
otherwise).  `--language es` uses another one for one run of `words.py`, and
`--languages` lists the ones that exist.  The search to Latin (`~E`, the
second direction in the window, F2) goes from the language chosen.
`words_check.py` also checks the language files, and warns about meanings of
ids that do not exist.

### The long vowels

`data/quantities.xml` gives the stems of an entry with their long
vowels marked, or `-` where they are not known:

    <stems entry="3014">amīc amīc</stems>
    <stems entry="2870">am am amāv amāt</stems>

I made it from the lemmas and models of Collatinus (`lemmes.la`,
`lem_ext.la`, `modeles.la`): I matched each lemma of Collatinus to our
entries by its citation form, its part of speech and, for the nouns, its
genitive and gender (a proper name goes only with a proper name, and when
two lemmas claim the same entry neither is used), and the stems of the
entry were found among the stems that the model of the lemma builds.
About 30,000 entries were matched, and 20,297 of them have some long
vowel.  Collatinus marks the length of the syllables, for scanning verse,
so it also marks vowels that are long only by position (cōrd for cor,
cordis); the marks before two consonants (or x or z) were therefore left
out, and a vowel long there by nature (rēx, āctum) is not marked.  I kept
them only before ns and nf, because a vowel there is always long (amāns,
īnfāns).  The diphthongs (ae, au, oe) are not marked either.
`words_check.py` checks that each marked stem has the letters of the stem
of its entry; a stem changed later in the dictionary simply loses its
marks.

The endings are marked in `data/inflections.xml`, with the attribute
`long` (`ending="abat" long="ābat"`).  I built all the forms that the
models of Collatinus give for the matched lemmas, with their quantities,
and put each one beside the ending of py-words that makes the same form of
the same entry; an ending got the marks on which at least nine out of ten
of its forms agree.  731 endings were marked this way.  Some endings stay
unmarked because their length depends on the word: the ablative -e or -ī
of the adjectives of the 3rd declension, -imur in legimur and audīmur, -ei
in diēī and reī.

### The stress

With the parameter show_stress (off unless you tick it), the forms also
show their stressed vowel, with an acute accent: dómin-us, amī́c-us,
am-ā́bat, amīc-ṓrum.  `stress.py` applies the rule of the penult, as
Collatinus does: a word of two syllables is stressed on the first; a longer
one on the penult if it is heavy (a long vowel, a diphthong, or a vowel
before two consonants, but not before a stop followed by l or r: ténebrae)
and otherwise on the one before.  The length of the vowels comes from the
marks of `quantities.xml` and `inflections.xml`; the stems that have no
mark there count as short when their entry was matched with a lemma of
Collatinus (see "The most usual readings first"), since Collatinus knows
the length of every vowel.  Where the length of the penult is still not
known (an entry that was not matched, or one of the endings whose length
depends on the word, such as -imur and the -ei of diēī), nothing is
marked: the program does not guess.

### The most usual readings first

`data/frequencies.xml` says how often 22,785 entries occur in the Latin
texts lemmatised by the LASLA (Laboratoire d'Analyse Statistique des
Langues Anciennes, Université de Liège), which cover most of classical
Latin, and how often each kind of form occurs there: the 88 tags of
Collatinus, where n31 is the accusative singular of a noun and v21 a
present subjunctive.

    <tag name="n31" count="91444"/>
    <uses entry="3014" count="1371"/>

The counts were made for Collatinus by Philippe Verkerk (`lemmes.la`,
`tags.la`), from the texts that Dominique Longrée and the LASLA gave him.
I matched its lemmas with our entries as for the long vowels, by the
citation form and the part of speech, and by the genitive and the gender
(or the infinitive) where two entries share a citation form: dico,
dicere and dico, dicare; populus, the people, and populus, the poplar.
19,734 lemmas found their entries.  `usage.py` then orders the entries
of a word as Collatinus does.  An entry is worth its count times the
share that the tags of its forms have among those of its part of speech,
a third of it for adjectives, pronouns and participles (their tags have
no gender) and a half or a quarter for verbs (theirs have no person); an
entry that the LASLA does not count is worth the median of the counted
entries of its frequency code.  The irregular forms come first, as
before, and the qu- pronouns keep their order by kind.  These are counts
of classical texts: a medieval word is often missing from them, and then
only its frequency code speaks for it.

### Reading in context

A single word is ordered as above, out of context.  In a line of several
words, py-words also looks at the words around each one, as the tagger of
Collatinus does (the parameter read_in_context, on unless you untick it):
in *Cum exercitu venit* cum comes first as the preposition, in *Cum
venisset, dixit* as the conjunction; qui after Troiae is the relative
pronoun, not the adverb; and in comes first with the accusative in *in
partes tres*, with the ablative in *in urbe manet*.  `tagger.py` gives
each reading of each word its tag, and the sequences of three tags that
the LASLA counted (also in `data/frequencies.xml`, 111,399 of them) say
which tag follows best the two before it.  The sentence (up to a . ; : ?
or !) is read from the start to its end, and the most probable sequence of
tags wins (a Viterbi search, with the counts of three, two and one tag
mixed, so that a sequence never seen is still possible).  This differs
from Collatinus in one point: Collatinus weighs the tags of each word
only among themselves, so that a word with a single reading cannot speak
against the choice made for the word before it; here the probabilities
are those of an ordinary hidden Markov model, and the end of the sentence
counts too.  Nothing is hidden: the readings that fit the sentence only
come first, and a mark (an enclitic, a trick) stays before what it found.
It is a guess from statistics of classical texts, often right, sometimes
not.

### The Spanish meanings

The Spanish meanings (`data/languages/es.xml`) were translated from the
English of the dictionary with the help of Claude, the large language
model of Anthropic (the model Claude Opus 5.5, `claude-opus-5-5`), in
October 2026, at the request and under the direction of Nicolas Vaughan.
They cover the complete dictionary: the 39,592 entries, the 79 irregular
forms, the 343 prefixes, suffixes and enclitics, and the rest of the
results (the grammar in words, the labels and the notes about the
tricks).  A second revision of every translated entry corrected around
260 of them.

Also in October 2026 the dictionary was compared, entry by entry, with
the Latin-Spanish basic vocabulary of J. Echave-Sustaeta (*Lengua
latina. Vocabulario básico*): around 1,870 headwords, with the words
derived from them.  This was done with the help of Claude, the large
language model of Anthropic (the model Claude Opus 5.5,
`claude-opus-5-5`), at the request and under the direction of Nicolas
Vaughan.  When the vocabulary gives a sense that our entry did not have,
the sense was added in Spanish and also in English; if the English
meaning was already full (80 characters), the new senses go in a new
entry that continues it (its meaning begins with `|`).  Sometimes only
the Spanish was missing a sense that the English had, and then only the
Spanish changed; and a few wrong meanings were corrected (for example
*opus est*, "it is necessary").  So 321 entries were corrected and 254
were added: 249 continuations and 5 new words (*consularis*, the
ex-consul; *recitatio*; the noun *ornatus*; *timiditas*; *inrisus*).
All of them have the source code A, Echave-Sustaeta: after their own
source, when they had one other than X (`source="O A"`), or alone.

Later in October 2026 the dictionary was also compared with R. E. Latham's
*Revised Medieval Latin Word-List from British and Irish Sources*.  This
was done with the help of Claude, the large language model of Anthropic
(the model Claude Opus 5.5, `claude-opus-5-5`), at the request and under
the direction of Nicolas Vaughan, in two steps.  First, for the words that
the dictionary already had, the medieval senses of Latham that our entries
lacked were added, each one in a new entry after the old ones, as WORDS
does with medieval senses (2,444 entries).  61 more entries were added
where Latham uses a word as another part of speech (the noun *coronatus*,
a tonsured cleric), and 21 meanings were corrected (*humiditas* had the
meanings of *humilitas*).  Second, 1,079 words that the dictionary did not
have were added: the ones that Latham marks as frequent (\*), and also the
doubtful (†) and glossary-only (‡) ones with a clear meaning.  Their
grammar was inferred from their form.  Last, 1,204 spelling variants that
Latham gives for these words (and for words that the dictionary had) were
added, each with the meaning of its word; very short variants, which would
be confused with common Latin words, and lines that the scanned text of
the list left unreadable were left out.  All these entries have the source
code M, Latham, an age from the earliest date he gives, and a frequency
from his marks (C for the frequent words, F for the doubtful ones); their
Spanish meanings were translated in the same work.  With them the
dictionary has 44,380 entries.

Last, also in October 2026, I added the rare words of Lewis and Short's *A
Latin Dictionary* (Oxford, 1879) that WORDS did not have, from the digital
text of the Perseus Digital Library (CC BY-SA 4.0; see "Sources").  Of its
51,600 entries, about 21,000 ordinary words were not in our dictionary,
but the program already read almost 10,000 of them (participles,
compounds, other spellings) and almost 8,000 are only cross-references
(*v. ab*).  For the rest, the grammar was taken from what Lewis and Short
gives (the genitive or the principal parts, the gender, the conjugation),
and the meaning from the italic glosses of its first senses, in our short
style; then each new entry was tested, and it was kept only if the
analyzer reads its headword as its dictionary form.  The meanings were
revised one by one and translated into Spanish with the help of Claude
(the model Claude Opus 5.5, `claude-opus-5-5`), at the request and under
the direction of Nicolas Vaughan; about 460 words whose grammar or meaning
was not clear, and 26 names and titles, were left out, and also 31 that
only added a strange reading to a frequent word (*nome*, an ulcer, read
*nomen* as its accusative).  So 3,060 entries were added, with the source
code S (the code that WORDS already gave to Lewis and Short), an age from
Lewis and Short's notes (ante-class. B, post-class. D, late or
ecclesiastical E), an area from its subject notes, and the frequency E, or
F for words attested only once.  1,566 of them also have the long vowels
of the headword of Lewis and Short (`data/quantities.xml`).  With them the
dictionary has 47,446 entries.

Then, still in October 2026, I added the words and proper names of
Raimundo de Miguel and the Marqués de Morante's *Nuevo diccionario
latino-español etimológico* (Leipzig, 1867) that WORDS did not have, from
a digital text of the book.  Of its 60,000 headwords, 44,000 are ordinary
words, but only 2,800 of them were neither in our dictionary nor already
read by the program (participles, compounds, other spellings); of its
16,000 proper names, 14,600 were missing.  As with Lewis and Short, the
grammar was taken from what De Miguel gives (the genitive or the principal
parts, the gender), each new entry was kept only if the analyzer reads its
headword as its dictionary form, and about 520 were left out because they
only added a strange reading to a frequent word (the active forms of some
deponents, such as *loquo*, which De Miguel gives, were kept).  The
Spanish meanings were shortened from De Miguel's own, and the English ones
translated from them, with the help of Claude (the model Claude Opus 5.5,
`claude-opus-5-5`), at the request and under the direction of Nicolas
Vaughan; 69 more entries were left out then, and 228 names that were
really common words which the program already read.  So 12,918 entries
were added, 1,813 words and 11,105 names (the peoples, towns, rivers and
persons of the ancient world, and some later ones), with the source code m
(in lower case, because all the capitals were taken), the age F or H when
De Miguel marks a word as medieval or modern, and the frequency E.  5,966
of them also have the long vowels of the headword of De Miguel
(`data/quantities.xml`).  With them the dictionary has 60,364 entries.

Last, I wanted the Spanish meanings to come, as far as possible, from
the two Latin-Spanish dictionaries rather than from a translation.  For
every entry that De Miguel also has (some 27,000), his definition was
set beside our English, and the Spanish meaning was rewritten in his
own words, with modern spelling and only the senses that belong to that
entry; where De Miguel has another sense or another word of the same
spelling, the translation stayed.  The 575 entries of Echave-Sustaeta
that De Miguel does not cover got his gloss, in a few words.  Then I
went through what the three new sources still had and our dictionary
did not: 847 more words and names of De Miguel whose grammar the first
pass could not work out, 59 more rare words of Lewis and Short, and
8,897 medieval words of Latham (derivatives and spellings of the words
already taken, each with its own gloss, age and mark).  Each was kept
only if the analyzer reads it, and not if it added a reading to a
frequent word.  All this was done with the help of Claude (the model
Claude Opus 5.5, `claude-opus-5-5`), at the request and under the
direction of Nicolas Vaughan.  A second look showed that this was not
yet enough: the parser of De Miguel's lines had lost the definitions of
one word ("Ciudadano.", read as an author's abbreviation), and about
16,000 headwords had been left out because the program could already
read them, though only as a form of another word or with a suffix
(*portentosus* as *portentum* + -osus).  So every entry was compared
again with De Miguel's whole line, 11,384 of those headwords got entries
of their own, and 413 entries got De Miguel's sense when it was another
sense of the same word.  The same check showed the same gap in Lewis
and Short and in Latham, so 1,596 more words of Lewis and Short and
8,098 more medieval words of Latham got entries of their own.  Now the
dictionary has 91,245 entries; 50,678 Spanish meanings come from De
Miguel and 168 from Echave-Sustaeta, and the other 40,399 are still
translations (mostly medieval words and senses that De Miguel does not
have).

At first the meanings taken from De Miguel were shortened to our style, but
I preferred his whole definitions.  So now a Spanish meaning taken from De
Miguel is his definition as he wrote it, with his spelling of 1867 (*ú*,
*razon*): everything after the headword, the grammar and the etymology,
without the examples (after "—") and the names of the authors he cites; his
senses, which he ends with a period, are separated by ";" like ours.  And
the results say where a Spanish meaning comes from, after it: "(De Miguel)"
or "(Echave-Sustaeta)".  The search from Spanish ignores accents, so
*corazón* finds his *corazon*.  In `data/languages/es.xml` a meaning taken
from a dictionary carries its source code
(`<meaning entry="12" source="m">`); a meaning without it is a translation.
When you change a meaning in the editors, the code goes away, since the text
is no longer the dictionary's.

The same was done for English with Lewis and Short.  Every entry they have
(30,601 of them) shows their definition: the glosses in italics of its
senses, without the citations, the Latin examples and the notes on grammar,
after which the results say "(Lewis and Short)".  An entry takes their
definition only if it shares words with ours, so a medieval or another sense
keeps its own meaning.  These definitions are in `data/languages/en.xml`
(`source="S"`), and the meanings of WORDS stay in `data/dictionary.xml`: the
search from English looks in both.  Their proper names were added too, and
the words whose grammar differs from ours; in all, 8,436 entries come from
them (6,653 words and 1,783 names), and the dictionary has 93,373 entries.

In 3.3 a mistake of these two imports was corrected.  A definition of
De Miguel or of Lewis and Short had been given to every entry with the
same stems: so a medieval sense of Latham (*diligo* "desire"), the
further senses of a word in WORDS, and even another word spelled alike
(*os, ossis* "bone" showed the definition of *os, oris* "mouth") had
the same definition as the main entry, and the results showed it twice.
Now only the entry it belongs to keeps it (the one whose own meaning
shares most words with it, or else the main one), and the others have
their own meanings again: in Spanish the translation they had before
(1,935 entries), in English that of WORDS or of Latham (1,040).  Now
48,744 Spanish meanings come from De Miguel and 169 from
Echave-Sustaeta, and the other 44,872 are translations.  In 3.12 the
same was done for 114 English definitions that 3.3 had missed, because
the copies differed only in capitals (*subsisto*, *agmen*, *cura*).

In 3.48 came Wiktionary.  I compared the dictionary with the Latin
entries of the English Wiktionary (some 47,000 lemmas of one word, in the
data that wiktextract extracts for kaikki.org): py-words read about
43,000 of them, and some 3,800 not at all, half of them proper names.
Of the others, the words whose grammar the inflection tables of
Wiktionary make clear got entries of their own.  For each, the program
tried the declensions or conjugations that its endings allow, and kept
the one whose stems read at least nine in ten of the forms of the table
with the right case and number; a word was left out if one of its forms
is also a form of a frequent word (as *umber*, "Umbrian", whose *umbra*
would have been read beside the shadow).  So 1,503 entries were added
(1,046 adjectives, 407 nouns, 43 verbs and 7 adverbs; 586 of them New
Latin, many of them epithets of plants and animals, and 98 medieval),
with the source code w and the meanings of Wiktionary.  When a meaning
did not fit in the 80 letters of `dictionary.xml`, its first senses are
there and the whole meaning is in `data/languages/en.xml`, after which
the results say "(Wiktionary)".  Their Spanish meanings were translated
from the English.  The Spanish Wiktionary is much smaller (about 3,200
Latin lemmas of one word) and had hardly a word that py-words lacked, but
its Spanish was written by people: 265 entries whose Spanish was only a
translation, and two of the new words, took its meaning, and the results
say "(Wiktionary)" after it.  An entry took it only when the word is the
dictionary form of that entry and of no other of its part of speech.
Now the dictionary has 94,876 entries; 48,745 Spanish meanings come from
De Miguel, 168 from Echave-Sustaeta and 267 from Wiktionary, and the
other 45,687 are translations.

The translation follows the English closely: it keeps the senses and
their order (separated by `;`), the source codes and the abbreviations
(L+S, OLD, Ecc, PASS, GEN ...), and the Latin in brackets
(`[domi => en casa]`); "w/" is written "c/", and the measures are in the
metric system.  Where the English is wrong, normally the translation
follows it anyway.  A translation of this size surely has mistakes; you
can correct them with the dictionary editors (see "Editing the
dictionary"), or directly in the file.

Reading the files takes around half a second, so the program keeps what it
read in a cache (in `~/.cache/py-words` on Linux,
`~/Library/Caches/py-words` on macOS, `%LOCALAPPDATA%\py-words` on Windows)
and uses it as long as the files do not change; then the next start takes
around a quarter of a second.  The cache keeps four data folders at most.
`$PY_WORDS_CACHE` gives another folder for it; if it is empty, there is no
cache.  It is always safe to delete the cache.

Editing the dictionary
----------------------

There are two editors for adding, correcting and deleting entries of
`data/dictionary.xml`:

    $ python3 words_edit_gui.py      # a window
    $ python3 words_edit.py          # in the terminal

The window also opens with "Edit dictionary..." in the main window; the
terminal editor is a full-screen program (with F keys or Ctrl keys, shown
at the bottom; on Windows it needs the package windows-curses).  In both
of them:

* you find an entry by a Latin form ("amicorum"), a stem or a word of its
  meaning;
* you correct it, add a new one (from scratch, or "like this" one), or
  delete it.  The fields depend on the part of speech, and you choose the
  codes from lists that explain them;
* the preview shows the entry as WORDS will show it (amicus, amici  noun,
  2nd declension, masculine) and any problem; "try a word" shows what
  WORDS makes of a word with the dictionary as you edited it;
* you can edit the meanings in another language too: choose it with
  "Meanings in" in the window, F7 in the terminal (or `--language es`);
  at the start it is the language of the configuration file.  Then the
  form has the meaning in English and in that language; if one is empty,
  the entry stays without translation (and its English meaning is
  shown).  The list, the search, the preview and "try a word" use that
  language.

A change in an entry goes into the dictionary with "Apply changes" (F3 in
the terminal).  "Save" (F2) also applies the entry that is shown before
writing the file, and if you choose another entry, start a new one or
close the editor when the entry shown has changes not applied, the editor
asks if you want to apply them.  Nothing is written until you save.
Saving also writes the meanings changed in the chosen language to its file
(`languages/es.xml`), and deleting an entry removes its meanings from
every language file.  The first time you save in a session, the original
files are kept as `.bak` files.

You can also edit the files by hand: copy the entry of a similar word in
`data/dictionary.xml` and change it, and after that run

    $ python3 words_check.py

This reports, with the line numbers, what WORDS cannot read (malformed XML,
unknown codes, stems with characters that are not letters), and the entries
that probably do not do what you wanted (a declension without endings, a
missing stem, a meaning that is too long, a duplicate).  WORDS itself stops
at the file and line of the first error.

Data in the original text format (DICTLINE.GEN, INFLECTS.LAT, UNIQUES.LAT,
ADDONS.LAT) is converted with

    $ python3 words_convert.py SRC [DEST]

How it works
------------

| Module        | Role                                                          |
|---------------|---------------------------------------------------------------|
| `model.py`    | the grammatical codes and the records (Entry, Form, Inflection ...) |
| `xmldata.py`  | reading and writing the data files                            |
| `lexicon.py`  | the data, indexed: stems, endings, irregular forms, affixes   |
| `analyzer.py` | analysis of a word: stems + endings, qu- pronouns, affixes, enclitics, compound tenses |
| `tricks.py`   | other spellings, syncope, Roman numerals, two words as one    |
| `usage.py`    | the most usual readings first, from the counts of the LASLA   |
| `tagger.py`   | reading in context: the reading of each word that fits its sentence |
| `vocabulary.py` | the vocabulary of a text: its lemmas, the most frequent first |
| `stress.py`   | the stressed vowel of a form, by the rule of the penult       |
| `fuzzy.py`    | near spellings, for the fuzzy search                          |
| `results.py`  | the results: ordering, trimming and grouping                   |
| `languages.py`| the languages of the meanings: the meanings and texts of each |
| `reverse.py`  | the search from the language of the meanings to Latin        |
| `forms.py`    | principal parts, grammar in words, example glosses            |
| `render.py`   | the text of the results                                       |
| `layout.py`   | what each line of the results is (for the window and the page) |
| `settings.py` | the parameters and developer modes, and their files           |
| `session.py`  | a session: the settings, the language                         |
| `editor.py`   | editing the dictionary: what the two editors share            |
| `config.py`   | the configuration file, config.toml                           |
| `interface.py`| the language of the interface: tr() translates its texts      |
| `guide.py`    | the help ("Help"): how to search and read the results         |
| `helptext.py` | the help of the settings (`?` in the `#` and `!` dialogues)    |
| `version.py`  | the name, version and credits, and the Python needed          |
| `history.py`  | the history of the searches                                   |
| `choices.py`  | where to search, Logeion's dictionary and the direction       |
| `commands.py` | the `~` commands typed instead of words                       |
| `arguments.py` | what the windows are given when they start                  |
| `news.py`     | Help > What's new…: the notes of the versions, from `data/news/` |
| `gui_fonts.py`| the fonts of the windows (Qt): zoom, the "Font…" dialogue     |
| `gui_results.py` | the results in the window: styles, links, explanations, find |
| `gui_theme.py`| the light or dark look of the windows, the icon, the questions |
| `gui_settings.py` | the window's "Settings…" dialogue                         |
| `gui_tray.py` | the window in the background, with its icon in the tray     |
| `gui_autostart.py` | starting in the tray at login                          |
| `tk_*.py`, `words_*_tk.py` | the older windows, with Tk, used when PySide6 is missing |
| `words.py`    | the command line, interactive mode and setting dialogues      |
| `tui.py`      | what the two full-screen terminal programs share              |
| `words_*.py`, `meanings.py` | the other programs (see above)                  |

To analyse a word, the program splits it into all the possible stems and
endings, looks for the stems in the dictionary, and keeps the combinations
where the grammar agrees (the declension, the gender, the number of the
stem ...).  If this gives nothing, it tries prefixes and suffixes,
enclitics (-que, -ne ...) and, for the unknown words, the tricks.
Everything is looked up with u/v and i/j as the same letter.  Before that,
the line loses its long marks and other accents, and æ and œ are written
ae and oe (`plain_letters` in `analyzer.py`): so amīcus, ămīcŭs and AMĪCUS
are all amicus, and cælum is caelum.  The dictionary does not register the
length of the vowels, so the marks cannot help to choose between forms
(rosā shows all the readings of rosa).

The tricks of WORDS change one thing at a time, so a medieval word with
two changes, like hystorie for historiae, was not found.  With the
medieval tricks, `tricks._medieval_spellings` now compares the stems and
endings of the word with those of the dictionary under
`model.medieval_fold`, which writes e for ae and oe, i for y, f for ph, no
h, ci for ti before a vowel, mn for mpn and single consonants for doubled
ones (in the stems only).  So hystorie, phylosophia, dyabolus, ecclesie
and ympnus are found, and michi and nichil too (ch read as h).  It keeps
the respellings of the most frequent entries.  A word that is found as it
is may still be a medieval spelling with e for ae or oe: queruntur is a
form of queror, but it can also be quaeruntur, of quaero.  So
`tricks.diphthongs` reads each e of a word that is found (except a final
one) as ae or oe too, and adds what it finds; it keeps only frequent
entries, and no names, so that esse is not also essae, nor eum Aea.  A
final -st can also stand for est after a vowel, m or s (amatust, factumst,
bonast, opust: amatus est, factum est, bona est, opus est); this is
`Analyzer.prodelision`, and a participle found this way makes the compound
tense with that est.  I took the two ideas from Collatinus, but the code
is new.  Two words declined together, written as one (rempublicam,
reipublicae, rerumpublicarum, usumfructum), are now read with the forms of
both that agree in case, number and (unless both are nouns) gender,
instead of all the forms of each.  From the small lists of Collatinus also
came five abbreviations of praenomina that the dictionary did not have
(Agr., Opet., Sert., Vol., Vop.), Kalen. for the Kalends, and the
irregular quaesumus.

The fuzzy search runs the normal search with other spellings.  `fuzzy.edits`
makes all the spellings one change away from the word (around 350 for a word
of seven letters).  From Latin, `Analyzer.near_spellings` keeps the ones
that are words of the dictionary by themselves: stems and endings, irregular
forms, qu- pronouns and tackons, but not prefixes, suffixes or tricks,
because with them almost any string becomes something.  It orders them by
their most frequent entry, and then by how common the typo is (first swapped
letters, and the letters doubled or not doubled).  To Latin,
`ReverseIndex.near` keeps the words of the index that find entries of the
part of speech asked for, ordered by their best entry, and `reverse.spelled`
gives them back their accents ("corazon" is shown as "corazón").  None of
these searches go to the cache.  It takes around ten milliseconds for an
unknown Latin word, and less than one in the search to Latin.  `Session`
decides when to use it (the setting is on, nothing was found, the word has
at least three letters and it is not an ignored name or a word that the
search to Latin skips), and shows the results of the near spellings after
the note `(near spellings: ...)`, as if you had typed them, but without
counting them as words of the line.

Changes from the original program
---------------------------------

The analyses are those of the original program; with a corpus of 134,000
generated words, more than 99% give the same result.  The differences are
deliberate:

* the layout of the output and the command line are new;
* some bugs that only the Ada structure of the original explains are
  corrected: stems matched with other entries of the dictionary of the
  same length, results given to the wrong enclitic, duplicated results,
  an affix shown without the results it belonged to, malformed Roman
  numerals (CCD) read as numbers, a spelling rule (assimilated prefixes
  like ad- in appono) that could never apply, the voice of the active
  periphrastic, irregular forms without part of speech, and crashes with
  some lines;
* the enclitic -cumque with adjectives, which the original read wrong
  from ADDONS.LAT and so never used, is now used;
* there is no fixed limit for the number of results;
* the English index is built from the meanings with a simpler reading, but
  with the same ranking; most of the searches give the same results;
* the developer modes that did nothing are removed (NO_MEANINGS,
  DO_I_FOR_J, DO_U_FOR_V, NO_SCREEN_ACTIVITY, UPDATE_LOCAL_DICTIONARY,
  UPDATE_MEANINGS, MINIMIZE_OUTPUT, IGNORE_UNKNOWN_CAPS), and also the
  local dictionary DICT.LOC, which the original could never load.

Testing
-------

    $ python3 tools/test.py                    # all, at once (2–3 minutes)
    $ python3 tools/test.py test_cli test_editor.TranslationTests
    $ python3 -m unittest discover -s tests    # all, one after the other
    $ uv run python tools/test.py              # all, in the environment of uv

`tools/test.py` runs each class of tests in a process of its own, as many
at a time as the computer has processors (`-j` changes it), so the whole
suite takes about as long as its slowest class; `-v` shows each class as
it ends, and the output of the classes that fail comes at the end.  The
tests share a cache of the dictionary of their own (never the user's),
made once, and the tests of `words_tui.py` and of the terminal editor
wait for the program's answers rather than for fixed times.

The suite has the unit tests and the regression tests in `tests/regression`,
which compare the output for some inputs (among them, 735 lines of the
Aeneid) with the expected output.  Some regression tests activate options
with their own `config.toml`: the dictionary forms of every kind
(`50_forms`), the developer modes (`60_developer_modes`), and the results
without dictionary forms (`70_no_dictionary_forms`).  After a deliberate
change in the output, remake the expected files with `UPDATE_GOLDEN=1` and
review them with `git diff`.

The tests of the windows run out of sight, as `tools/screenshots.py`
does: Qt draws them on its "offscreen" platform, so nothing shows on the
screen, and the scaling and fonts of the desktop do not change the
results.  Without PySide6 they are skipped;
`PY_WORDS_TEST_DISPLAY=screen` uses the screen instead, to watch them.

Version
-------

- 3.52:
  - Three Spanish meanings (*ordinatrum*, *ordinatralis*,
    *ordinatraliter*) say “computador” in place of “ordenador”.
- 3.51:
  - The documentation and the help were revised, in English and in
    Spanish, and facts that were out of date corrected: the address of the
    F-Droid repository, the glibc that the installer for Linux needs
    (2.28), and, in the manuals, the APT repository and `--meanings-from`.
- 3.50:
  - No Flatpak in the releases any more (3.49 has the last one):
    whoever wants it makes it from the source with
    `tools/bundle-flatpak.py`, and `tools/release.py` makes it only with
    `--flatpak`.
- 3.49:
  - The results can show only the entries of one of the dictionaries
    that py-words was made from (WORDS, Latham, Lewis and Short and
    Wiktionary in English; De Miguel, Echave-Sustaeta and Wiktionary in
    Spanish): the list beside "Search in" with Local, F5 in the terminal,
    `~M` and `--meanings-from`.  A word it lacks shows its usual entries.
- 3.48:
  - 1,503 rare, medieval and modern words from the English Wiktionary,
    with their meanings (source code w): the dictionary has 94,876
    entries.
  - Spanish meanings from the Spanish Wiktionary for 265 entries whose
    Spanish was only a translation; the results say "(Wiktionary)".
- 3.47:
  - The installer for Linux (`.run`) opens the window on systems without
    the X11 libraries that Qt needs, as the AppImage does since 3.46.
  - Its build names each step, and the installer says why it stops when
    the answer to its question is not a yes.
- 3.46:
  - The AppImage opens on systems without the X11 libraries that Qt 6.5
    and later needs (a new Ubuntu 22.04 lacks `libxcb-cursor` and seven
    others): it carries them, and uses each one only when the system has
    none.
- 3.45:
  - The window (Qt and Tk) has Help > What's new…, with the notes of each
    version, the newest first, in the language of the interface.
- 3.44:
  - Logeion: four pages are asked at once, with a count in the window's
    status line, and a search can be stopped (Stop, or Esc in the
    terminal).  The DMLBS shows the entries of its verbs, which it files
    under the infinitive, instead of "See: indicare", and its headwords no
    longer break in odd places.
  - The window has View > Back and Forward, the keys of `words_tui.py`
    (F2 to F9), letters for its menus, and opens at its last size; the
    editor's windows have the keys of `words_edit.py`.
  - The `~` commands work in files of words and in `words_tui.py`, which
    also takes words to look up and `-e`, `--logeion` and `--local`.
  - The web page is easier to use on phones (one tap looks up a form) and
    is made ten times faster.
  - A failed save of the editor, or a failed reload of the dictionary, no
    longer loses work; small terminals and desktops without a tray no
    longer leave a program broken or hidden.
- 3.43:
  - The window can keep running in the background, with its icon in the
    system tray, and then opens at once, also when started again;
    Dictionary > Quit can close only the window, and py-words can start
    at login, in the tray (three new settings; `--background` and
    `--no-tray`).
  - On PythonAnywhere, where Logeion cannot be reached, the web page says
    so and links to the same search at py-words.uniandes.edu.co.
- 3.42:
  - Logeion's entries are easier to read: the DMLBS keeps its line
    breaks, each sense apart and its quotations below it, indented, one
    group (a, b, c ...) to a line; each article of Du Cange is a
    paragraph.
- 3.41:
  - The Flatpak's ID is `io.github.nivaca.py-words` (it was
    `io.github.nivaca.PyWords`), as Flathub asks; the Flatpak of 3.40 is
    removed with `flatpak uninstall --user io.github.nivaca.PyWords`.
- 3.40:
  - A Flatpak again (`py-words-v.3.40.flatpak` in the releases), now on
    Qt's base for PySide6 and the KDE runtime; `tools/bundle-flatpak.py`
    makes it, and `tools/release.py` signs and publishes it.
- 3.39:
  - The cookie banner of the public web page appears again: its script
    needs `'unsafe-eval'` in the page's Content-Security-Policy.
- 3.38:
  - Without PySide6, the windows open in their older form, with Tk
    (`words_gui_tk.py`, `words_edit_gui_tk.py`).
  - A PySide6 installed with pip in `~/.local` no longer makes the windows
    crash: the RPM and the .deb start Python without the user's packages,
    and from the folder the windows start again so when they must.
  - The folder is a project of uv (`pyproject.toml`, `uv.lock`):
    `uv run words_gui.py` makes its environment, with PySide6, and runs
    the window.
  - Settings… in the window: "Windows made with" Qt (PySide6) or Tk,
    for the window and the editor, from the next start
    (`windows` in `[appearance]` of `config.toml`).
- 3.37:
  - The windows (the dictionary and its editor) are made with Qt, through
    PySide6, instead of Tk: the same windows, settings and keys, with a
    neater look (rounded fields, the main button in the colour of the web
    page, a dark mode that changes every window at once). The RPM and the
    .deb require PySide6; the AppImage and the installers bring it.
- 3.36:
  - The installers for Windows and macOS are no longer published: they
    are made on that system from the source, with
    `tools/bundle-installer.py`, which writes them in `build/installers/`.
  - The releases are on GitHub only, no longer on Codeberg;
    `tools/release.py` sends the RPM to Copr first and publishes nothing
    if the build fails.
- 3.35:
  - Reading in context: in a line, the reading of each word that fits its
    sentence comes first (`tagger.py`, from the tag sequences of the
    LASLA counted for Collatinus; parameter read_in_context).
  - The vocabulary of a text: its lemmas, the most frequent first (`-V`,
    `~V`, "Vocabulary of the words" in the window, the button
    "Vocabulary" on the web page and in the app for Android).
  - The stress, marked on the forms with the parameter show_stress.
- 3.34:
  - The most usual readings first: the entries of a word are ordered by
    how often they occur in the Latin texts of the LASLA, as Collatinus
    counted them (`data/frequencies.xml`, `usage.py`; see "The most usual
    readings first").
  - -iis written -is (gaudis, conubis) is read also when the word is
    found otherwise; modoquest is modo + -que + est.
  - Aeneas, Caelius and sanguen were added to the dictionary.
- 3.33:
  - The public web page shows the cookie consent of the Universidad de
    los Andes (Usercentrics); the local page stays without it.
  - The release files are made in `build/release/`; `dist/` keeps only
    the newest RPM, zip and source.
- 3.32:
  - Logeion can be reached from the installer for Windows: the
    connections to it trust the certificates of certifi as well as the
    system's (Windows lacked the root that Logeion's server sends).
  - Each release is published on Zenodo (`tools/zenodo.py`), with the
    whole README as its description.
- 3.31:
  - "On Android", under "Installation": how to get py-words for Android
    (from its releases, with Obtainium, or from its F-Droid repository).
  - `tools/release.py` also finds py-words for Android in
    `../../Android/py-words-android`.
  - The workflows that add the AppImage and the installers to a release
    wait for the release that `tools/release.py` publishes.
- 3.30:
  - Every release signed: each file published (the zip, the AppImage,
    the installers, the .deb, the RPM) comes with its OpenPGP signature
    (`.asc`), with `SHA256SUMS` and its signature, and with the public
    key; the tag is signed too.  `tools/release.py` checks each signature
    with the published key before anything is published.  See "Checking
    a download".
- 3.29:
  - Installers for Windows, macOS and Linux, each with a Python of its
    own, so that nothing else is needed: a setup program for Windows
    (Inno Setup; for the user or for everyone, Start menu, PATH,
    uninstaller), a `.pkg` for macOS (Apple silicon and Intel; the
    window, the Terminal programs and the `py-words` command) and a `.run`
    for Linux (for the user or, with `sudo`, for everyone; menu entries,
    command, uninstaller).  See "Installers (Windows, macOS, Linux)".
  - `tools/bundle-installer.py` makes them; the workflow
    `.github/workflows/installers.yml` makes them on GitHub, installs and
    tries each one on its system, and adds them to the release.
    `tools/release.py` makes the one for Linux, and `--installers` copies
    the others to Codeberg.
- 3.28:
  - The code of the language of the interface (EN, ES or LA) is shown in
    the main window of each program, as on the author's web page: at the
    bottom right of the window, beside the moon, and on the web page as a
    round button before the moon; clicking it opens the list of the
    languages.  In `words_tui.py` the code is at the right of the top
    line, and F6 changes it.
- 3.27:
  - A .deb package for Debian, Ubuntu and their derivatives
    (`packaging/build-deb.py`), attached to the releases with its OpenPGP
    signature (`.deb.asc`, with the RPM's key).  It installs the same as
    the RPM, and it is made with Python's standard library alone, so it
    can be built on Fedora.  See "A .deb package (Debian, Ubuntu)".
  - `tools/release.py` makes it, signs it and attaches it (`--no-deb`
    does not).
- 3.26:
  - A user manual in PDF, in English, Spanish and Medieval Latin
    (`docs/MANUAL_en.pdf`, `MANUAL_es.pdf`, `MANUAL_la.pdf`, with their
    LaTeX sources): installing, the four programs, reading the results,
    Logeion, the settings, the editors and the keys, with tables of the
    codes, the abbreviations, the options and the keys.  The RPM installs
    them.
  - The interface can also be in Medieval Latin ("Latina" in "Language of
    the interface", `--interface la`): the menus, buttons, messages and
    help.  The meanings stay in English or Spanish.
  - The README in Medieval Latin, `README_la.md`, with Latin screenshots.
- 3.25:
  - `docs/LICENCES.md` (and `docs/LICENCIAS_es.md`, in Spanish) lists the
    open-source software py-words uses, with the licence of each one:
    what it runs on, the code it took in, what the AppImage and the RPM
    carry or need, and the tools used to make it.  The RPM installs both.
- 3.24:
  - On a high-resolution display scaled to 200%, the windows' text follows
    the scaling even when fontconfig fixes a DPI (a rule of 96 in the user's
    fontconfig settings left it at half its size with the Tk 9 of the RPM).
- 3.23:
  - Logeion's dictionary is the DMLBS until another one is chosen, in
    all the programs (it was all of them); a choice already made is
    kept.
  - On the web page, "Search in" offers py-words or Logeion.
- 3.22:
  - The web page can also show Logeion's entries: "Search in" (Local
    or Logeion) and, beside it, Logeion's dictionary, as in the window.
    On a public server they are each visitor's, in their cookies.  See
    "Logeion".
- 3.21:
  - The documentation no longer describes the version that ran in the
    browser (Pyodide), which is gone: the README's "Online" and the
    descriptions in docs/.  The program itself is unchanged.
- 3.20:
  - Python 3.13 or later is needed (it was 3.11), as in the other
    programs of the author.  The AppImage carries its own Python 3.13,
    and every supported Fedora has a newer one, so only those who run
    the zip with an older Python are affected.
- 3.19:
  - The documentation and the comments of the code read more plainly
    and idiomatically, in English and in Spanish; the program is the
    same.  Facts that were out of date are corrected: there is no site
    any more, the version in the browser is described in the past, and
    the tests (366) run with `tools/test.py`.
- 3.18:
  - With Logeion, each word shows first its analysis, as this program
    gives it but without its meanings (*dixi*: *dico, dicere, dixi,
    dictus*, *dix-ī 1SG.PRF.ACT.IND*), and then Logeion's entries.  Each
    entry shows only its dictionary form and part of speech, and entries
    that are alike come once with all their forms (the four of *dico*, the
    eight of *quae*).  A form's own page is shown only if Lewis and Short
    has it (*arma*, not *dixi*).
  - The source, Logeion's dictionary and the direction last chosen are
    kept the next time every program starts (`[logeion]` and `[search]` in
    the configuration file); `--local`, `--logeion`, `--dictionary` and
    `-e` change them for one run.
  - In interactive mode, `~G` switches between Local and Logeion ("~G:
    Local → Logeion") and `~D` chooses Logeion's dictionary; they work in
    files too.
  - In a terminal, results longer than the screen open in the pager
    (`less`, or `$PAGER`), and the results of the command line and of
    `words_tui.py` are in colour (`NO_COLOR` turns this off).
  - The site at `nicolasvaughan.org/py-words/` is gone with its code
    (`pages/`); the dictionary online is at nivaca.pythonanywhere.com.
  - The tests run at once with `tools/test.py` (about a minute and a
    half instead of nine).
- 3.17:
  - Logeion as a second source (see "Logeion"): the window ("Search in":
    Local or Logeion), `words_tui.py` (F8) and the command line
    (`--logeion`) can show, instead of this dictionary's entries, those
    of Logeion for the lemmas of the words, which are analysed here
    first (Logeion does not analyse inflected forms).  A list beside
    "Search in" (F5 in the terminal, `--dictionary` on the command line)
    shows only one of its dictionaries, or all.  Meanwhile the other
    direction, the language of the meanings, the fuzzy search and the
    dictionary editor are greyed out.
  - The Flatpak is no longer made, and the version that ran in the
    browser is gone, with its code (`pages/index.html`, `pages/app.js`,
    `pages/build.py --browser`).
  - The tests of the windows run on a virtual display of their own
    (Xvfb), without `xvfb-run` and out of sight.
  - The lists of `words_tui.py` (F5, F6) show their whole title.
- 3.16:
  - Selected text in the results of the window is readable: it was drawn
    in the colours of the results (a headword, in light mode, in the same
    colour as the selection), and where the results were not focused,
    white on light grey.  Now it is white on the colour of the selection,
    in both looks.
- 3.15:
  - The window has an Edit menu, with Cut, Copy and Paste (Ctrl and X,
    C, V), for the search box and the box of "Find in results", or for
    copying text selected in the results.
  - In the terminal, F7 copies all the results, as they are (not cut to
    the width of the screen), through the system's clipboard program
    (wl-copy, xclip, xsel, pbcopy, clip) or else the terminal itself.
    When the keys do not fit on the last line (as in 80 columns), those
    between F5 and F10 are left out, so that F1 (the help, which lists
    them all) and F10 (quit) are always seen.
  - The program is also a Flatpak, a single file attached to the
    releases of 3.15 and 3.16 (it is no longer made after them).
  - The version that ran in the browser (Pyodide) is no longer published:
    its address redirects to the server too, and `pages/build.py` builds
    it only with `--browser`.
- 3.14:
  - The terminal interface starts in the AppImage.  The Python in the
    AppImage could not read how most terminals describe themselves (those
    with 256 colours, as on Fedora and Debian 12 and later), and the `tui`
    stopped at once with "setupterm: could not find terminal".  The
    AppImage now carries those descriptions in a form it can read.
- 3.13:
  - An entry is shown once for each word, with all its forms under it.
    A verb's own forms and its participles came under two copies of
    the entry (*concito*: *concio* and *concieo* twice each), and so
    did entries of WORDS that show the same: *qui* has one for each
    gender and number (*quae* showed each pronoun up to three times),
    and an irregular form one for each case (*eadem*).
- 3.12:
  - Entries of the same word that have the same forms, as a word of
    WORDS and its medieval sense from Latham (*subsisto*, *cura*), show
    those forms once, after the last of them, as WORDS did, instead of
    after each one.
  - 114 entries showed in English the same Lewis and Short definition as
    another entry of the same word (*subsisto*, *agmen*): now only the
    entry it belongs to has it, and the others have their own meanings
    again (see "The Spanish meanings").
- 3.11:
  - On a high-resolution display with the desktop scaled (for example at
    200% in Plasma), the windows of the AppImage came out very small: its Tk
    (8.6) ignored the scaling that the desktop gives to X11 programs
    (`Xft.dpi`).  Now the windows read it, and their text and size grow with
    it.  (The RPM, with the system's Tk 9, was already right.)
  - `tools/release.py --rpm` also sends the signed RPM to Copr
    (`--no-copr` skips this).
- 3.10:
  - An RPM package for Fedora (`packaging/`), signed, attached to the
    releases with its public key: it installs the program in
    `/usr/share/py-words`, the `py-words` command (with the commands of
    the AppImage), the four menu entries and the icon.  See "An RPM
    package (Fedora)".
  - The web page ends with the logo of the Universidad de los Andes
    (School of Arts and Humanities) and its legal notice.
  - The former address of the site,
    <https://nicolasvaughan.org/py-words/>, redirects to
    <https://nivaca.pythonanywhere.com/> with the search; the version that
    runs in the browser is now at `browser/`.  See "Online".
- 3.9:
  - `words_web.py` can serve everyone: `public_app()` (the WSGI
    application for a web server, such as PythonAnywhere) and `--public`
    keep each visitor's settings, languages, dark mode and earlier
    searches in the cookies of their browser, and save nothing on the
    server.  With no cookies, the page follows the language of the
    browser.  See "Online".
- 3.8:
  - In the window, changing the language of the interface no longer leaves
    the parts of the window built earlier tied to the changes of the look
    and of the fonts, which gave errors after each change.
  - If the file of a language of the interface is wrong, the window
    stays in the language it was in and says why in the status bar
    (before, it went on in English without a word).
- 3.7:
  - `words_install.py --uninstall` removes on Linux only the `.desktop`
    entries and the icons (`py-words.png` and `.svg`, in every size that
    is installed, even one the program no longer has), and nothing else.
  - `icons/linux/uninstall.sh` removes the same: the four entries and the
    icons, by their exact names.
  - The titles, the web page and the menu entries say "A Latin
    Dictionary" (in Spanish, "Un diccionario de latín").
- 3.6:
  - `words_install.py --only-gui` adds only the window's entry (and
    removes the other three, if they were already there); `--uninstall`
    removes the entries, as before.
  - The scripts that make the zip and the AppImage are now in `tools/`:
    `tools/bundle-zip.py` and `tools/bundle-appimage.py`.
  - `tools/icons.py` makes all the icons in `icons/` from
    `icons/py-words.svg`, with Inkscape and Pillow.
- 3.5:
  - An AppImage for Linux: one file, with a Python of its own (with Tk),
    that runs without installing anything.  It starts the window, and a
    first argument chooses another program (`cli`, `tui`, `web`, `edit`
    ...).  See "An AppImage (Linux)".
  - `bundle-appimage.py` makes it, and a workflow
    (`.github/workflows/appimage.yml`) makes it on GitHub and adds it to
    the release of each pushed tag.
  - `bundle-zip.py` writes the zip in `dist/` (made if need be), unless
    `-o` gives another folder, and leaves `dist/` out of it;
    `bundle-appimage.py` writes the AppImage there too.
  - The dictionary cannot be edited where its data folder cannot be
    written to, as in the AppImage: "Edit dictionary…" is greyed out,
    and the editors say why instead of failing when they save.
  - The version of the program is shown in the title of the window and of
    the editors, and at the start of the interactive mode (the terminal
    version and the web page already showed it).
  - `tools/release.py` makes a release on GitHub and Codeberg.
- 3.4:
  - With the medieval spellings, the e of a word that is found may also
    be ae or oe: queruntur gives queror, and also quaeruntur, of quaero
    (and celum caelum and coelum).  Only frequent entries are added, and
    not for a final e, so esse, bene or ille give nothing more.
  - The windows look better: on Linux, light mode has the colours of
    the web page (it was Tk's plain grey theme; Windows and macOS keep
    their own), and in both modes "Look up" is in the colour of the
    accent, the check boxes have a tick, the dark mode button has no
    border, the results have more room and space between the lines, and
    the controls are spaced more evenly.
  - The window looks up the words given on its command line
    (`python3 words_gui.py perspicio`; with `-e`, to Latin).
- 3.3:
  - "About" (in the window, the terminal, the web page, `~A` and
    `--version`) gives the commit the program comes from, as the
    address of that commit on GitHub; in the window and the web page it
    is a link with the short hash.  The zip and the web site carry it in a file
    `COMMIT` (made by `bundle-zip.py` and `pages/build.py`); a clone of
    the repository asks git.
  - The Help menu of the window has "Web page", which opens the project
    page on GitHub.
  - The README presents krunner-py-words, a separate helper that puts
    the dictionary in KRunner (see "In KRunner").
  - Some words showed the same meaning twice (*diligo*, *abnego*,
    *os*): a definition of De Miguel or of Lewis and Short had been
    given to every entry with the same stems.  Now only the entry it
    belongs to has it, and 1,935 Spanish and 1,040 English meanings are
    again those of their own entries (see "The Spanish meanings").
  - In the search to Latin, the meanings no longer show the bars (|) with
    which WORDS marks the further senses of a word.
  - The documents, "About", the help and `--help` say that WORDS was
    the starting point, that its code and data were redesigned, and
    that py-words now includes a new English dictionary (Lewis and
    Short) and two new Spanish ones (Echave-Sustaeta and De Miguel).
- 3.2:
  - The dictionary now has 93,370 entries.  Lewis and Short gave 6,653
    rare words and 1,783 names, R. de Miguel's *Nuevo diccionario
    latino-español etimológico* (1867) 25,149 words and names, and Latham
    16,995 more medieval words (see "The Spanish meanings").
  - The Spanish meanings come from De Miguel (50,678, his whole
    definitions, in his spelling) and from Echave-Sustaeta (168) where
    they have the word; the other 42,515 are translations.  In
    `data/languages/es.xml` such a meaning carries its source
    (`source="m"`), and the results say it after the meaning: "(De
    Miguel)".
  - The English meanings come from Lewis and Short (31,755, their
    definitions made from their glosses) where they have the word and the
    sense; the others are those of WORDS.  They are in
    `data/languages/en.xml` (`source="S"`), and the results say "(Lewis and
    Short)" after them.
  - Only English and Spanish remain as languages of the meanings; the
    meanings in French, German, Catalan and Galician of Collatinus were
    taken out.
  - There are 18 settings instead of 33, in three groups (see "Settings
    and files"): some became one, some are now always on, others got
    clearer names.  The English example glosses (show_examples),
    unknowns_only and word_list_check are gone.  Configuration files with
    the old names are still read.
  - The environment variables are now `$PY_WORDS_DATADIR`,
    `$PY_WORDS_CONFIG`, `$PY_WORDS_HISTORY` and `$PY_WORDS_CACHE`; the
    old `$WHITAKERS_WORDS_...` still work.
  - On the web page, the link to nicolasvaughan.org is under the name of
    the program, on the left.
- 3.1:
  - The online version starts with a loading bar.  The download of
    `py-words.zip` moves it by its bytes, and the other stages (loading
    Python, unpacking, reading the dictionary) by how long they took on
    the last visit in that browser; while Python reads the dictionary the
    bar is moved by a CSS transition, which the browser animates even when
    the page is busy.  After a new version, when the cache is made again,
    it expects the longer time of that first reading.
  - The online zip is smaller (3.2 MB instead of 4.4): the meanings in
    French, German, Catalan and Galician are downloaded only the first
    time their language is chosen.  The zip keeps only the start of
    these files, with their names for the list "Meanings in"
    (`pages/build.py`; a new test checks what it writes).
- 3.0:
  - The new first number marks, with these changes, those of 2.16: the
    GNU General Public License and the data of Collatinus.
  - The program now says where its dictionary comes from: WORDS, by
    William Whitaker; R. E. Latham's *Revised Medieval Latin Word-List*;
    J. Echave-Sustaeta's *Lengua latina. Vocabulario básico*; and
    Collatinus, by Yves Ouvrard and Philippe Verkerk.  These sources, and
    the GNU General Public License (version 3 or later), are in "About"
    (in the window, the terminal, the web page, `~A` and `--version`), in
    a new last section of the help, "Sources and licence", in a new
    section "Sources" of this README, and at the beginning of the
    descriptions in `docs/`.
  - The dictionaries and people that Collatinus thanks for its lexicon and
    translations are thanked here too: the dictionaries of Gaffiot,
    Jeanneau, Du Cange and Lewis and Short, the lexicon extension of
    Philippe Verkerk, the LASLA of Liège, Pede Certo, Jean-Paul Woitrain,
    José Luis Redrejo and Philipp Roelli (see "Sources").  The files taken
    from Collatinus (`fr.xml`, `de.xml`, `ca.xml`, `gl.xml`,
    `quantities.xml`) name them in their first comment.
  - Dark mode is now chosen with a moon (☾), which becomes a sun (☀) while
    the window or the page is dark, instead of the box "Dark mode".  It
    needs no images: they are two letters that the usual fonts have.
  - The button "Usual settings" of the Settings is now "Default settings",
    and its question asks about the default values.
- 2.16:
  - py-words is now distributed under the GNU General Public License,
    version 3 or later (until 2.15, the MIT License), so that it can take
    code and data from Collatinus, by Yves Ouvrard and Philippe Verkerk
    (see "Licensing").
  - The meanings can also be in French, German, Catalan and Galician
    (`--language fr`, or the list "Meanings in"), taken from the lemmas of
    Collatinus: 23,044 entries in French, 6,301 in German, 7,624 in
    Catalan and 7,699 in Galician; the rest is shown in English (see "The
    meanings from Collatinus").
  - The forms show their long vowels, in the stem and in the ending
    (amīc-ōrum, am-ābat, ros-ā), from the lemmas and the models of
    Collatinus; the parameter show_long_vowels hides them (see "The long
    vowels").  The new file `data/quantities.xml` has the stems, and the
    endings have an attribute `long` in `data/inflections.xml`.
  - Medieval spellings are recognised in a more general way (michi,
    ecclesie, hystorie), the prodelision of est is understood (amatust,
    bonumst), and two words declined together (rempublicam) give only the
    forms that agree.  Six abbreviations (Agr., Kalen. ...) and the form
    quaesumus were added: the dictionary now has 44,386 entries.
  - The settings that wrote the files WORD.OUT, WORD.UNK and WORD.STA were
    taken out, with the files (have_output_file, write_output_to_file,
    write_unknowns_to_file, have_statistics_file, write_statistics_file
    and include_unknown_context).  To keep the results in a file there is
    `-o FILE`; a configuration file that still has these settings is read
    without complaint.
- 2.15:
  - The dictionary was compared with the medieval word-list of R. E.
    Latham, and it now has 44,380 entries (39,846 before), all with their
    Spanish meanings (see "The Spanish meanings").  It gave 2,444 medieval
    senses of words that the dictionary had, 21 corrected meanings, 1,140
    new words and parts of speech, and 1,204 spelling variants.  These
    entries have the source code M, Latham.
- 2.14:
  - The dictionary was compared with the Latin-Spanish basic vocabulary of
    J. Echave-Sustaeta: 321 entries were corrected and 254 added, in
    English and in Spanish (see "The Spanish meanings").
  - An entry can now have several sources (`source="O M"`), and the codes
    show them with "+" (`[XXXCO+M]`); the dictionary editors have a field
    "other sources" for them, and `words_check.py` checks each one.  The
    new source code A is Echave-Sustaeta.
  - The menus of the window (the menu bar, its menus and the right-click
    menu) now follow the dark mode too.
  - `tools/screenshots.py` makes the pictures of this README.
- 2.13:
  - The Spanish texts of the programs and of the README address the user
    with "usted" and not with "tú" (for example "Escriba una palabra… y
    pulse Intro", "Haga doble clic", "Pruebe, por ejemplo:").
- 2.12:
  - The window is easier to read and to use.  The results are the same text,
    but laid out more clearly: the word looked up is bigger, the dictionary
    form is in bold, and the codes, the forms and the notes have other
    colours, also in dark mode.  A click on the first word of an entry looks
    it up, and so does a double click on any word (a word of the meanings is
    looked up in Latin, and arm-a looks up arma).  If you hover the mouse
    over the codes in brackets or over an analysis (GEN.PL), a small box
    explains what they mean.  There is a right-click menu (Copy, Look up),
    and Ctrl and F finds a text in the results.
  - The window now has three menus, Dictionary, View and Help, instead of
    the four buttons it had, and before the first search it shows some
    examples to click.
  - The web page (also the online version) has the same: the colours, the
    explanations of the codes and analyses (also with a tap, on a phone),
    the double click and the examples.
  - The window and the page now take what each line of the results is from
    `layout.py`, which does not need Tk.
  - The web page has a small link to my page (nicolasvaughan.org) at the
    top right; it opens in a new tab, so the dictionary stays open.
  - In Spanish, the buttons for going back to the usual fonts and settings
    now say "Fuentes por defecto" and "Ajustes por defecto".
  - A Python warning when starting `words_web.py` (`"\p" is an invalid
    escape sequence`) is corrected.
- 2.11:
  - Words written with long marks are now read correctly.  Before, each
    marked letter split the word into pieces: amīcus was looked up as "am"
    and "cus", and the same happened with breves (ămīcŭs), diaereses
    (poëta) and the ligatures æ and œ (cælum).  Now the marks are taken
    out before the search, and æ and œ are written ae and oe, so amīcus is
    amicus and cælum is caelum, in all the programs.  The dictionary does
    not register the length of the vowels, so rosā shows all the readings
    of rosa, as before.  See "How it works".
  - The help no longer says to write the words without long marks.
- 2.10:
  - "Fuzzy search" is no longer in the Settings: now it is on the main
    screen of the window and of the web page, as a box next to "Meanings
    in".  When you tick or untick it, the search is run again.  In
    `words_tui.py` (F3) and in the interactive command line (`#`) it is
    still among the settings.
- 2.9:
  - The online version starts more quickly.  The program is now downloaded
    at the same time as Python, and the cache of the dictionary is kept in
    the browser (IndexedDB), so only the first visit, and the first after
    a new version, read the XML.  The next visits take around 1.4 seconds
    instead of 2.1, and the first one up to 2 seconds less.  See "Online"
    and "How it works".
- 2.8:
  - A help guide in each program ("Help" and F1 in the window, "Help" at
    the foot of the web page, F1 in `words_tui.py`, `~H` and `--guide` on
    the command line), about how to search and how to read the results,
    together with what the codes in brackets mean (`[XXXBO]`) and the
    abbreviations of the analyses.  See "Help" and "The codes in
    brackets".
  - The READMEs now explain the codes in brackets, and no longer say that
    the codes appear only with show_dictionary_codes (which is on anyway).
- 2.7:
  - A fuzzy search: when a word of three letters or more finds nothing,
    from Latin or to Latin, the results of three near spellings at most
    come after it ("amicuss" finds *amicus*, "freind" finds "friend").  It
    is the parameter `fuzzy_search`, on unless you untick it ("Fuzzy
    search" in the Settings, `--no-fuzzy` on the command line).  See
    "Fuzzy search", and "How it works" for the details.
  - `bundle-zip.py` also leaves out `local-only/` and the `TAGS` of an
    editor.
- 2.6:
  - The online version picks up a new version on the next visit: the
    browser now asks the server if its copy of the program is current, and
    no longer keeps it for up to 10 minutes.
- 2.5:
  - The dictionary is online, at <https://nicolasvaughan.org/py-words/>.
    A workflow (`.github/workflows/pages.yml`) runs the tests, builds the
    site and publishes it on GitHub Pages on each push to `main`.
  - The online version works from a folder on the server (as on GitHub
    Pages), and its address goes back to the start page together with the
    page.
  - `bundle-zip.py` leaves out the built site (`site/`).
  - The documents describe the online version ("Online", "How it
    works", and the descriptions in `docs/`).
- 2.4:
  - A first version that works in the browser, without a server (thanks to
    Pyodide): `python3 pages/build.py` writes a static site in `site/`,
    which any web server can host (GitHub Pages ...).
- 2.3:
  - The screenshots of the Spanish README show the programs in Spanish.
- 2.2:
  - Dark mode for the windows and for the web page: a box "Dark mode" in
    the window (at the bottom right) and in the page (next to "Meanings
    in"), with one setting kept in the configuration file.
  - When the language of the interface changes, that of the meanings
    changes too, if the dictionary has it; the message at the start
    changes with it.
  - `bundle-zip.py` makes the zip of the distribution,
    `py-words-v.VERSION.zip`.
  - The window is as wide as its buttons need, so none is cut with big
    fonts; "Meanings in" is below the direction (Latin → English ...).
  - Screenshots of the four programs in the READMEs.
- 2.1:
  - The complete dictionary in Spanish: the meanings of every entry,
    irregular form and affix, translated from the English with the help
    of Claude (Claude Opus 5.5, Anthropic; see "The Spanish meanings").
  - A language can also translate the rest of the results (the grammar in
    words, the labels, the notes about tricks and compound tenses), with
    `<text>`s; Spanish does it.
  - The interface can be in Spanish: the menus, buttons, messages and
    help of all the programs, the settings, the editors and the checker
    ("Language of the interface" in the Settings of the window and of the
    web page, F6 in `words_tui.py`, the `#` dialogue or `--interface` in
    `words.py`, or the setting `interface`, kept in the configuration
    file).  The translations are in `data/interface/es.xml`.
  - The dictionary editors also edit the meanings in a language other than
    English ("Meanings in" in the window, F7 or `--language` in the
    terminal), and save them to its file; deleting an entry removes its
    meanings from the language files.
  - The credits are no longer shown when the programs start, only when you
    ask for them ("About", F1 in `words_tui.py`, `~A`, `--version`).
  - `words.py`: `~A` in interactive mode shows the credits; Ctrl-C stops
    what the program is doing instead of ending it.
  - The button "Font…" of the window is in its Settings dialogue.
  - A program that saves a setting no longer puts the other ones back as
    they were when it started (maybe another program changed them).
  - The README in Spanish: `README_es.md`.
- 2.0:
  - The meanings can be in languages other than English: one file for each
    language in `data/languages/` (`es.xml` ...), with the meanings it
    translates; what it leaves out is shown in English, marked `[en]`.
    `en.xml` has the English word lists of the search to Latin and the
    meanings of the numerals, which before were in the program.
  - You choose the language with a list "Meanings in" in the window and on
    the web page, F5 in `words_tui.py`, or `--language` (and `--languages`
    lists them) in `words.py`; it is kept in the configuration file.  The
    search to Latin goes from the language chosen, and finds the words
    without their accents ("corazon": "corazón").
  - Each entry, irregular form and affix has an `id`, which does not
    change when others are added or moved; the translations use it.  The
    editors keep the ids, and `words_check.py` checks them and the
    language files.
  - `words_tui.py`: F1 again shows all the keys.
- 1.8:
  - `words_web.py`: the dictionary in a web browser, from a small web
    server on this computer (with only the standard library of Python): a
    search box with the search history, both languages, links from each
    entry to its own search, and all the settings.  `words_install.py`
    adds a menu entry for it.
  - The analysis is written in normal Python, without the structures it
    kept from the Ada program; the results are the same.
- 1.7:
  - `words_tui.py`: the dictionary in the terminal, full-screen, with a
    line for searching and its history, results that scroll, and keys for
    the language (F2), the settings (F3), the dictionary editor (F4) and
    for clearing the history (F9).  `words_install.py` adds a menu entry
    for it.
- 1.6:
  - The searches are remembered between sessions, and the command line
    (Up and Down in interactive mode) and the window (the list of the box
    where you write the words) share them.  `--clear-history`, or "Clear
    history" in the Settings of the window, forgets them.
  - The options of the window (Trim output, Examples ...) are only in the
    Settings dialogue, which has all of them.
- 1.5:
  - The window has a dialogue "Settings…" with all the parameters and
    developer modes of the command line, each one with what it does; the
    changes are applied immediately and kept in the configuration file.
  - The new parameter `use_glosses` (on by default) chooses between
    glossing abbreviations and words in the analyses: "Use glosses" in the
    Settings of the window, the `#` dialogue or `--glosses` /
    `--no-glosses` on the command line.
- 1.4:
  - The analyses of the forms are written with glossing abbreviations, as
    in the Leipzig Glossing Rules: `GEN.PL` (before, "genitive plural"),
    `2SG.PRF.ACT.IND` (before, "2nd person singular perfect active
    indicative").  The abbreviations are kept in `data/gloss.xml`, and
    `words_check.py` checks it; without that file the analyses are in
    words.
- 1.3:
  - Corrected the dictionary forms of numerals with only one stem:
    *centensimus, centensima, centensimum* (before, *centensim*), *biseni,
    bisenae, bisena*, *ambo, ambae, ambo*.
  - Corrected the English examples of the subjunctive: "let us ~" (before,
    "let us may/must/should ~"), and the passive "I may/must/should be
    ~ed" (before, "I may/must/should ~").
  - More regression tests: dictionary forms of every kind with the English
    examples, the developer modes, and the options that leave out
    dictionary forms or known words.  Each regression test can have its
    own options, in its own `config.toml`.
- 1.2:
  - The two dictionary editors share one implementation for editing an
    entry (applying the changes, asking before losing them, saving), in
    `editor.py`, so they work the same way.
  - Corrected: after "Apply changes", the editor in the window listed the
    entry twice (the old and the new); its button did not say "Add to the
    dictionary" with a new entry; and deleting from the list in the
    terminal editor did not ask about the unapplied changes to the entry
    being edited.
- 1.1:
  - The dictionary editors no longer lose changes: "Save" (F2) applies the
    entry being edited before writing the file, and if you choose another
    entry, start a new one or close the editor when the entry has
    unapplied changes, it asks if you want to apply them.
  - The names of the sources (Oxford Latin Dictionary, Du Cange ...) are
    kept in `data/sources.xml`, where you can change them or add new ones.
    `words_check.py` checks the file, and warns about entries with a
    source code that is not there.
- 1.0: first public version.

The Ada version
---------------

The Ada sources, their build files and the data in the original text
format are not in this repository; they are upstream, in
[mk270/whitakers-words](https://github.com/mk270/whitakers-words), and its
[website](http://mk270.github.io/whitakers-words/operational.html)
documents the original program.  `words_convert.py` converts data files
in the original format to XML.

Background
----------

WORDS was written by Colonel William Whitaker (USAF, Retired), who died in
2010.  The Ada version that py-words started from is a cleaned version of
       his program, maintained as an exercise of digital preservation.  Its
lexicon does not register the length of the vowels; py-words takes them from
Collatinus.

Sources
-------

The dictionary of py-words comes from these works:

- WORDS, by William Whitaker (1936-2010): the starting point of the program,
  its analyses, its inflections and irregular forms, and the original
  entries of the dictionary, in the Ada version maintained at
  [mk270/whitakers-words](https://github.com/mk270/whitakers-words).
  Whitaker made his dictionary from many others (the Oxford Latin
  Dictionary, Lewis and Short, Du Cange ...), which the source codes of the
  entries name (`data/sources.xml`).
- R. E. Latham, *Revised Medieval Latin Word-List from British and Irish
  Sources* (London: Oxford University Press for the British Academy,
  1965): 2,444 medieval senses of words that the dictionary had, 21
  corrected meanings, 1,140 new words and 1,204 spelling variants, and
  later 16,995 more medieval words, derivatives and spellings (source
  code M; see "The Spanish meanings").
- J. Echave-Sustaeta, *Lengua latina. Vocabulario básico*: 321 entries
  corrected and 254 added, in English and in Spanish, and the Spanish
  meanings of 168 entries that De Miguel does not cover (source code A;
  see "The Spanish meanings").
- C. T. Lewis and C. Short, *A Latin Dictionary* (Oxford: Clarendon Press,
  1879): 6,653 rare words and 1,783 names that WORDS did not have (source
  code S), with the long vowels of their headwords, and the English
  definitions of 30,601 entries (see "The Spanish meanings").  Text
  provided under a CC BY-SA license by Perseus Digital Library,
  <http://www.perseus.tufts.edu>, with funding from The National Endowment
  for the Humanities.  Data accessed from
  <https://github.com/PerseusDL/lexica/> on 23 October 2026.  The licence
  of this text, CC BY-SA 4.0, lets it be used in a program under the GPL
  version 3, as py-words is.
- R. de Miguel and the Marqués de Morante, *Nuevo diccionario
  latino-español etimológico* (Leipzig: F. A. Brockhaus, 1867): 25,149
  words and proper names that WORDS did not have, in Spanish and in
  English (source code m), with the long vowels of 12,756 of their
  headwords, and the Spanish meanings of 48,744 entries in all (see "The
  Spanish meanings").  The book is in the public domain.
- Wiktionary, the free dictionary (<https://en.wiktionary.org>,
  <https://es.wiktionary.org>), by its contributors, under the Creative
  Commons Attribution-ShareAlike licence (CC BY-SA 4.0): 1,503 rare,
  medieval and modern words of the English edition, with their grammar
  and their English meanings (source code w), and the Spanish meanings of
  267 entries from the Spanish edition (see "The Spanish meanings").  The
  data were taken from kaikki.org, where Tatu Ylönen's wiktextract
  (<https://github.com/tatuylonen/wiktextract>, MIT License) extracts
  them from the dumps of Wiktionary (English edition of 1 October 2026),
  on 28 December 2026: Tatu Ylonen, "Wiktextract: Wiktionary as
  Machine-Readable Structured Data", *Proceedings of the 13th Conference
  on Language Resources and Evaluation* (LREC 2022), pp. 1317-1325.  The
  code of wiktextract was not used, only its data.  As with Lewis and
  Short, CC BY-SA 4.0 lets these data be used in a program under the GPL
  version 3.
- Collatinus 11, by Yves Ouvrard and Philippe Verkerk
  (<https://outils.biblissima.fr/collatinus/>), under the GNU GPL: the
  long vowels of the stems and endings, six abbreviations and the form
  quaesumus (source code H), the ideas of some tricks (the prodelision
  of est, also after an enclitic as in modoquest; -iis written -is; two
  words declined together), the counts of the texts of the LASLA and the
  way of ordering the readings with them, the tagger that chooses them in
  context, the vocabulary of a text and the stress by the rule of the
  penult (see "The long vowels", "The stress", "The most usual readings
  first", "Reading in context" and "The vocabulary of a text"; the code
  of Collatinus was only read, and all this written again in Python), and
  the list of frequent lemmas with which Aeneas, Caelius and sanguen were
  found missing.  Until 3.1 py-words also had meanings in French, German,
  Catalan and Galician from Collatinus; I took them out afterwards, to
  keep only English and Spanish.

- The LASLA (Laboratoire d'Analyse Statistique des Langues Anciennes,
  Université de Liège, <http://web.philo.ulg.ac.be/lasla/>), whose
  lemmatised Latin texts, entrusted by Dominique Longrée and his team to
  the authors of Collatinus, gave the counts of `data/frequencies.xml`.

Collatinus, in its turn, thanks others for its lexicon (in
"Remerciements", the last page of its guide), and as these data are now
in py-words, I thank them too.  Its lexicon was made
with the help of the dictionaries of F. Gaffiot (the *Gaffiot 2016* of
Gérard Gréco), of Gérard Jeanneau, of Du Cange (by the École nationale
des chartes) and of Lewis and Short (the data of the Perseus Digital
Library), and of the lemmatiser of William Whitaker; its extension
(`lem_ext.la`, which py-words uses) was made by Philippe
Verkerk by collating digital dictionaries.  The frequencies of its
lemmas come from the lemmatised texts of the LASLA of the University of
Liège (Dominique Longrée and Gérald Purnelle).  Many mistakes were
corrected thanks to Pede Certo (Emanuela Colombi and Luigi Tessarolo)
and to Jean-Paul Woitrain.

The translated Spanish meanings, the comparisons with Latham and
Echave-Sustaeta, the Spanish meanings rewritten from De Miguel and
Echave-Sustaeta, and the English meanings of De Miguel were made with
the help of Claude, the large language model of Anthropic (see "The
Spanish meanings").

Code signing policy
-------------------

Until December 2026 the installer for Windows of some releases was signed
with Authenticode, when GitHub built it from this repository.  Since then
the releases have no installer for Windows, and one made by anybody from
the source is not signed; the files of a release have only the OpenPGP
signatures of "Checking a download".  What is signed, the
team roles and the privacy policy (the program goes to the internet only
when Logeion is chosen as the source of the entries) are in
[CODE_SIGNING_POLICY.md](CODE_SIGNING_POLICY.md).

Licensing
---------

py-words is distributed under the GNU General Public License, version 3 or
(at your option) any later version (see [LICENCE.txt](LICENCE.txt)): anybody
can use, copy, change and redistribute it, even commercially, but a changed
or bigger program that includes it must be distributed under the same
licence, with its source code.  The copyright notices recognise Nicolas
Vaughan (<nicolasvaughan@proton.me>, 2026) for the Python program and
William A. Whitaker (1936-2010) for WORDS and its dictionary data.  Until
version 2.15 py-words was distributed under the MIT License; I changed to
the GPL so that the program can include code from Collatinus, by Yves
Ouvrard and Philippe Verkerk, which is under the GPL too.  The original
permission of Whitaker, which allows any use of his program and data (so
also under the GPL), says:

WORDS, a Latin dictionary, by Colonel William Whitaker (USAF, Retired)

Copyright William A. Whitaker (1936-2010)

This is a free program, which means it is proper to copy it and pass
it on to your friends. Consider it a developmental item for which
there is no charge. However, just for form, it is Copyrighted
(c). Permission is hereby freely given for any and all use of program
and data. You can sell it as your own, but at least tell me.

This version is distributed without obligation, but the developer
would appreciate comments and suggestions.

All parts of the WORDS system, source code and data files, are made freely
available to anyone who wishes to use them, for whatever purpose.

The other free software that py-words uses, with the licence of each
one, is listed in [docs/LICENCES.md](docs/LICENCES.md): Python and its
standard library, Qt and PySide6, ncurses, what the AppImage and the RPM
carry or need, and the tools used to make, test and publish py-words.
