# py-words, a Latin dictionary and parser.
# Copyright (C) 2026 Nicolas Vaughan <nicolasvaughan@proton.me>
#
# This program is free software: you can redistribute it and/or modify it
# under the terms of the GNU General Public License as published by the
# Free Software Foundation, either version 3 of the License, or (at your
# option) any later version. This program is distributed WITHOUT ANY
# WARRANTY; see the LICENCE.txt file, or <https://www.gnu.org/licenses/>.
#
# Build with packaging/build-rpm.sh, which makes the source tarball.

Name:           py-words
Version:        3.52
Release:        1%{?dist}
Summary:        Latin dictionary and parser (Latin-English and Latin-Spanish)

# The code is GPL-3.0-or-later. In data/: the Lewis and Short meanings are
# CC BY-SA 4.0 (the Perseus text); William Whitaker's WORDS data are free
# for any use. See LICENCE.txt and the README.
License:        GPL-3.0-or-later AND CC-BY-SA-4.0
URL:            https://github.com/nivaca/py-words
Source0:        %{name}-%{version}.tar.gz

BuildArch:      noarch

BuildRequires:  python3-devel
BuildRequires:  desktop-file-utils

Requires:       python3 >= 3.13
# The window (words_gui.py) and the dictionary editor's window are Qt.
Requires:       python3-pyside6
Requires:       hicolor-icon-theme

%description
py-words is a Latin dictionary that parses inflected Latin words: it gives
each form's analysis (case, number, tense ...) and the dictionary entry
with its meanings, in English or Spanish, and looks up words the other
way round. It started from WORDS by William Whitaker, with a redesigned
program and data, a new English dictionary (Lewis and Short) and two new
Spanish ones (Echave-Sustaeta and De Miguel).

It comes as a window, a command line, a full-screen terminal program and
a web page served on this computer, all started by the py-words command.

%prep
%autosetup -n %{name}-%{version}

%build
# Nothing to build: the program is Python.

%install
# The program: the top-level modules and what they read (data/ and the
# icons), not the tests, tools, docs or the site. words_install.py adds
# menu entries for a checkout; the package has its own.
install -d %{buildroot}%{_datadir}/%{name}
for f in *.py; do
    [ "$f" = words_install.py ] && continue
    install -pm 0644 "$f" %{buildroot}%{_datadir}/%{name}/
done
[ -f COMMIT ] && install -pm 0644 COMMIT %{buildroot}%{_datadir}/%{name}/
cp -pr data %{buildroot}%{_datadir}/%{name}/
install -d %{buildroot}%{_datadir}/%{name}/icons/linux/icons
install -pm 0644 icons/py-words.svg icons/uniandes.svg \
    %{buildroot}%{_datadir}/%{name}/icons/
cp -pr icons/linux/icons/hicolor \
    %{buildroot}%{_datadir}/%{name}/icons/linux/icons/
# Compiled now: users cannot write next to the modules, so Python would
# otherwise compile every module on every start.
%py_byte_compile %{python3} %{buildroot}%{_datadir}/%{name}

install -d %{buildroot}%{_bindir}
sed -e 's|@DATADIR@|%{_datadir}/%{name}|' -e 's|@PYTHON@|%{python3}|' \
    packaging/py-words-launcher.in > %{buildroot}%{_bindir}/py-words
chmod 0755 %{buildroot}%{_bindir}/py-words

for f in packaging/*.desktop; do
    desktop-file-install --dir=%{buildroot}%{_datadir}/applications "$f"
done
install -d %{buildroot}%{_datadir}/icons
cp -pr icons/linux/icons/hicolor %{buildroot}%{_datadir}/icons/

%check
for f in %{buildroot}%{_datadir}/applications/*.desktop; do
    desktop-file-validate "$f"
done
! grep -l '@[A-Z]*@' %{buildroot}%{_bindir}/py-words
# The installed command line finds its data and parses a word, with no
# settings or cache of the builder's.
export HOME="$PWD/check-home" PY_WORDS_CACHE= PY_WORDS_CONFIG="$PWD/check-home/config"
sed -e 's|@DATADIR@|%{buildroot}%{_datadir}/%{name}|' -e 's|@PYTHON@|%{python3}|' \
    packaging/py-words-launcher.in > check-py-words
out="$(bash check-py-words cli --interface en amo)"
echo "$out" | grep -q 'love'
bash check-py-words cli --version | grep -q '%{version}'

%files
%license LICENCE.txt
%doc README.md README_es.md README_la.md docs/DESCRIPTION.md docs/DESCRIPCIÓN_es.md
%doc docs/LICENCES.md docs/LICENCIAS_es.md
%doc docs/MANUAL_en.pdf docs/MANUAL_es.pdf docs/MANUAL_la.pdf
%{_bindir}/py-words
%{_datadir}/%{name}/
%{_datadir}/applications/py-words.desktop
%{_datadir}/applications/py-words.cli.desktop
%{_datadir}/applications/py-words.tui.desktop
%{_datadir}/applications/py-words.web.desktop
%{_datadir}/icons/hicolor/*/apps/py-words.*

%changelog
* Fri Jan 01 2027 Nicolas Vaughan <nicolasvaughan@proton.me> - 3.52-1
- Three Spanish meanings say computador in place of ordenador

* Fri Jan 01 2027 Nicolas Vaughan <nicolasvaughan@proton.me> - 3.51-1
- Documentation and help revised in English and Spanish; facts out of date
  corrected (F-Droid address, glibc 2.28, APT repository)

* Thu Dec 31 2026 Nicolas Vaughan <nicolasvaughan@proton.me> - 3.50-1
- No Flatpak in the releases any more: tools/release.py makes it only with
  --flatpak

* Mon Dec 28 2026 Nicolas Vaughan <nicolasvaughan@proton.me> - 3.49-1
- Version 3.49: the results can show only the entries of one of the dictionaries
  that py-words was made from, each in its own language.

* Mon Dec 28 2026 Nicolas Vaughan <nicolasvaughan@proton.me> - 3.48-1
- Version 3.48: 1,503 rare, medieval and modern words from the English
  Wiktionary, and Spanish meanings from the Spanish Wiktionary for 265 entries.

* Thu Dec 17 2026 Nicolas Vaughan <nicolasvaughan@proton.me> - 3.47-1
- Version 3.47: the installer for Linux carries the X11 libraries that Qt
  needs, and says why it stops when the answer is not a yes.

* Thu Dec 17 2026 Nicolas Vaughan <nicolasvaughan@proton.me> - 3.46-1
- Version 3.46: the AppImage carries the X11 libraries that Qt needs and
  many systems lack.

* Tue Dec 15 2026 Nicolas Vaughan <nicolasvaughan@proton.me> - 3.45-1
- Version 3.45: Help > What's new in the window, with the notes of each
  version in the language of the interface.

* Tue Dec 15 2026 Nicolas Vaughan <nicolasvaughan@proton.me> - 3.44-1
- Version 3.44: Logeion asked in parallel, with Stop, and the DMLBS's
  verbs in full; Back and Forward, more keys and menu letters in the
  window; the web page easier on phones; failures no longer lose work.

* Thu Dec 10 2026 Nicolas Vaughan <nicolasvaughan@proton.me> - 3.43-1
- Version 3.43: the window can keep running in the background, with an icon
  in the system tray; the web page on PythonAnywhere says where Logeion is.

* Thu Dec 10 2026 Nicolas Vaughan <nicolasvaughan@proton.me> - 3.42-1
- Version 3.42: the entries of Logeion are easier to read (the line breaks of
  the DMLBS, its senses and quotations; the articles of Du Cange).

* Fri Dec 04 2026 Nicolas Vaughan <nicolasvaughan@proton.me> - 3.41-1
- Version 3.41: the Flatpak's ID is io.github.nivaca.py-words, as Flathub asks
  (no change to the RPM).

* Thu Dec 03 2026 Nicolas Vaughan <nicolasvaughan@proton.me> - 3.40-1
- Version 3.40: a Flatpak again, on Qt's base for PySide6 (no change to the RPM
  itself)

* Thu Dec 03 2026 Nicolas Vaughan <nicolasvaughan@proton.me> - 3.39-1
- Version 3.39: the cookie banner of the public web page appears again
  ('unsafe-eval' in its Content-Security-Policy)

* Wed Dec 02 2026 Nicolas Vaughan <nicolasvaughan@proton.me> - 3.38-1
- Version 3.38: the windows of Tk as a reserve without PySide6; the launcher
  runs python3 -s, so that a PySide6 of pip in ~/.local cannot make the windows
  abort

* Wed Dec 02 2026 Nicolas Vaughan <nicolasvaughan@proton.me> - 3.37-1
- Version 3.37: the windows are made with Qt (PySide6) instead of Tk; requires
  python3-pyside6

* Wed Dec 02 2026 Nicolas Vaughan <nicolasvaughan@proton.me> - 3.36-1
- Version 3.36: the releases on GitHub only, the RPM on Copr first; the
  installers for Windows and macOS no longer published

* Sat Nov 28 2026 Nicolas Vaughan <nicolasvaughan@proton.me> - 3.35-1
- Version 3.35: reading in context (a tagger over the LASLA tag counts, from
  Collatinus); the vocabulary of a text; the stress (show_stress)

* Sat Nov 28 2026 Nicolas Vaughan <nicolasvaughan@proton.me> - 3.34-1
- Version 3.34: the most usual readings first (counts of the LASLA texts, from
  Collatinus); -iis written -is; modoquest; Aeneas, Caelius and sanguen

* Fri Nov 27 2026 Nicolas Vaughan <nicolasvaughan@proton.me> - 3.33-1
- The public web page shows the university's cookie consent (Usercentrics);
  the release files are made in build/release/

* Thu Nov 26 2026 Nicolas Vaughan <nicolasvaughan@proton.me> - 3.32-1
- Logeion from the installer for Windows: the connections trust certifi's
  certificates as well as the system's; each release published on Zenodo

* Tue Nov 24 2026 Nicolas Vaughan <nicolasvaughan@proton.me> - 3.31-1
- The README says how to get py-words on Android; tools/release.py finds
  py-words for Android under Android/ as well

* Sun Nov 22 2026 Nicolas Vaughan <nicolasvaughan@proton.me> - 3.30-1
- Every release signed: each file with its signature (.asc), SHA256SUMS and
  its signature, the public key, and the tag

* Sun Nov 22 2026 Nicolas Vaughan <nicolasvaughan@proton.me> - 3.29-1
- Installers for Windows, macOS and Linux, each with a Python of its own

* Sat Nov 21 2026 Nicolas Vaughan <nicolasvaughan@proton.me> - 3.28-1
- The code of the language of the interface (EN, ES, LA) in the main window, the
  web page and the terminal, which opens the list of the languages

* Sat Nov 21 2026 Nicolas Vaughan <nicolasvaughan@proton.me> - 3.27-1
- A .deb package for Debian and Ubuntu, signed, attached to the releases

* Sat Nov 21 2026 Nicolas Vaughan <nicolasvaughan@proton.me> - 3.26-1
- User manuals in English, Spanish and Medieval Latin (docs/MANUAL_*.pdf)
- The interface in Medieval Latin, and the README in Latin

* Sat Nov 21 2026 Nicolas Vaughan <nicolasvaughan@proton.me> - 3.25-1
- The open-source software used, with its licences, in docs/LICENCES.md

* Fri Nov 20 2026 Nicolas Vaughan <nicolasvaughan@proton.me> - 3.24-1
- The windows' text follows the scaling of a hi-res display even when fontconfig
  fixes a DPI

* Wed Nov 18 2026 Nicolas Vaughan <nicolasvaughan@proton.me> - 3.23-1
- Logeion's dictionary is the DMLBS until another one is chosen

* Wed Nov 18 2026 Nicolas Vaughan <nicolasvaughan@proton.me> - 3.22-1
- The web page can also search in Logeion

* Tue Nov 17 2026 Nicolas Vaughan <nicolasvaughan@proton.me> - 3.21-1
- The documentation no longer describes the former in-browser version

* Sat Nov 14 2026 Nicolas Vaughan <nicolasvaughan@proton.me> - 3.20-1
- Python 3.13 or later is needed

* Sat Nov 14 2026 Nicolas Vaughan <nicolasvaughan@proton.me> - 3.19-1
- Plainer, more idiomatic documentation and comments; stale facts corrected

* Sat Nov 14 2026 Nicolas Vaughan <nicolasvaughan@proton.me> - 3.18-1
- With Logeion, the analysis of each word comes first, without duplicates
- The source, dictionary and direction last chosen are kept for the next
  start; ~G and ~D in interactive mode
- Long results in the pager, and colours, in the terminal

* Fri Nov 13 2026 Nicolas Vaughan <nicolasvaughan@proton.me> - 3.17-1
- Logeion as a second source: its entries for the lemmas of the words, of
  all its dictionaries or of one
- No Flatpak, and no version in the browser, any more

* Fri Nov 13 2026 Nicolas Vaughan <nicolasvaughan@proton.me> - 3.16-1
- Selected text in the results of the window is readable

* Fri Nov 13 2026 Nicolas Vaughan <nicolasvaughan@proton.me> - 3.15-1
- An Edit menu in the window (cut, copy, paste); F7 in the terminal copies
  all the results
- A Flatpak of the program

* Fri Nov 13 2026 Nicolas Vaughan <nicolasvaughan@proton.me> - 3.14-1
- The AppImage carries terminal descriptions in the old format, so words_tui.py
  starts in it

* Fri Nov 13 2026 Nicolas Vaughan <nicolasvaughan@proton.me> - 3.13-1
- An entry is shown once per word, with all its forms: a verb's forms and
  its participles together, and entries that show the same only once

* Fri Nov 13 2026 Nicolas Vaughan <nicolasvaughan@proton.me> - 3.12-1
- Entries of the same word with the same forms show them once; 114 English
  meanings that repeated another entry's are their own again

* Wed Nov 11 2026 Nicolas Vaughan <nicolasvaughan@proton.me> - 3.11-1
- The windows follow the desktop's scaling (Xft.dpi) on hi-res displays

* Wed Nov 11 2026 Nicolas Vaughan <nicolasvaughan@proton.me> - 3.10-1
- First package: runs on the system's Python and Tk; the py-words
  command starts the window, the command line, the terminal program,
  the web page or the editor, as the AppImage does
- The web page ends with the logo and legal notice of the Universidad de
  los Andes
