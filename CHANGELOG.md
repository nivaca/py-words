# Changelog

All notable changes to py-words. The releases, with the zip, the AppImage,
the installers (from 3.29), the signed .deb and the signed RPM, are on
[GitHub](https://github.com/nivaca/py-words/releases); the RPM for Fedora is
also on Copr, in `nivaca/py-words`. The repository starts at 2.13
(2026-10-22); the versions before it are summed up at the end, without
dates, from the list "Version" of the README.

## Unreleased

## 3.52 — 2027-01-01

- Three Spanish meanings (*ordinatrum*, *ordinatralis*, *ordinatraliter*) say
  “computador” in place of “ordenador”, like the rest of the program.

## 3.51 — 2027-01-01

- The documentation and the help were revised, in English and in Spanish:
  plainer sentences, one spelling (British, with *-ise*), no contractions,
  and in Spanish curly quotes (“ ”) everywhere, *la AppImage*, and *versión
  publicada*, *etiqueta* and *flujo de trabajo* instead of the English
  words. Some Spanish messages that said "tú" now say "usted".
- Facts that were out of date, corrected in the three READMEs and the
  three manuals: the F-Droid repository is at
  `https://nicolasvaughan.org/fdroid/repo`; the installer for Linux needs
  glibc 2.28 (not 2.17); the manuals give the APT repository and the option
  `--meanings-from`; `docs/DESCRIPTION.md` names Wiktionary among the
  sources.

## 3.50 — 2026-12-31

- **No Flatpak in the releases** any more (3.49 has the last one):
  `tools/release.py` makes it only with `--flatpak` (in place of
  `--no-flatpak`). Whoever wants it makes it from the source with
  `tools/bundle-flatpak.py`, as the READMEs and the manuals say.

## 3.49 — 2026-12-28

- **The entries of one dictionary:** the results can show only the entries
  of one of the dictionaries that py-words was made from, each offered in
  its own language (with English meanings WORDS, Latham, Lewis and Short and
  Wiktionary; with Spanish De Miguel, Echave-Sustaeta and Wiktionary): its
  own words and those with a meaning taken from it, with that meaning and
  its name after it (with Lewis and Short, `quia` loses its medieval entry);
  a word it lacks altogether shows its usual entries, and the irregular
  forms stay. Chosen in the list beside "Search in" (which with Local shows
  these dictionaries, and with Logeion Logeion's), under the languages of F5
  in `words_tui.py`, with the new `~M` in interactive mode and
  `--meanings-from` on the command line; kept for the next start
  (`meanings_from` in `[search]`, or in a visitor's cookies). New module
  `dictionaries.py`, `tests/test_dictionaries.py`.
- `tools/release.py --no-zenodo` passes `--no-zenodo` on to the script of
  py-words for Android, which in 3.48 still tried to upload the app's
  deposit to Zenodo, and stopped there before the F-Droid repository.

## 3.48 — 2026-12-28
- **1,503 words from the English Wiktionary**, rare, medieval and modern
  (New Latin) words that the dictionary did not have: 1,046 adjectives, 407
  nouns, 43 verbs and 7 adverbs, with the new source code `w`. Their grammar
  comes from the inflection tables of Wiktionary, as extracted by
  wiktextract (kaikki.org); each was kept only if the analyser reads at
  least nine in ten of the forms of its table with the right case and
  number, and not if one of its forms is also a form of a frequent word (so
  *umbra* is not read as *umber*, "Umbrian"). Their meanings are
  Wiktionary's; when one is longer than 80 letters, `dictionary.xml` has its
  first senses and `data/languages/en.xml` the whole of it, marked
  "(Wiktionary)". Their Spanish meanings were translated from the English.
  The dictionary now has 94,876 entries.
- **Spanish meanings from the Spanish Wiktionary** for 265 entries whose
  Spanish was only a translation from the English (*citra*, *octies*,
  *contagium*), and for two of the new words; the results say
  "(Wiktionary)" after them (`source="w"` in `data/languages/es.xml`).
- The credits (About, Help > Sources and licence), the READMEs, the
  manuals and the list of licences name Wiktionary, under CC BY-SA 4.0.
- New `tests/test_wiktionary.py`.
- The Zenodo deposit holds the source of the tag as a `.zip`
  (`py-words-VERSION-source.zip`, made by `git archive`, manuals included),
  with its signature, a signed `SHA256SUMS` and the public key; before, it
  was a `.tar.gz`. `dist/` no longer keeps a copy of it: the ZIP of the
  release, kept there, has the same files. `tools/zenodo.py` still takes a
  deposit with a `.tar.gz`, as older drafts have.

## 3.47 — 2026-12-17
- Installer for Linux (.run): the window opens on systems without the X11
  libraries that Qt needs, as the AppImage does since 3.46 (on a new Ubuntu
  22.04 py-words ended with "no Qt platform plugin could be initialized"):
  tools/bundle-installer.py puts the same Debian 10 libraries in x11-libs/
  and the same hook in the sitecustomize.py of its Python, and bin/py-words
  points to them (Linux x86_64 only).

## 3.46 — 2026-12-17
- AppImage: the window opens on systems without the X11 libraries that Qt
  6.5 and later needs (a new Ubuntu 22.04 has no libxcb-cursor, libxcb-
  icccm, libxkbcommon-x11 and five others; the AppImage ended with "no Qt
  platform plugin could be initialized"): it carries them, from Debian 10
  (glibc 2.28), and loads each one only when the system lacks it
  (packaging/appimage/x11_libs.py, at the end of its Python's
  sitecustomize.py), with their copyright notices; docs/LICENCES.md lists
  them.

## 3.45 — 2026-12-15
- The window (Qt and Tk) has Help > What's new…: the notes of each version,
  the newest first, in the language of the interface (news.py, from
  data/news/, which tools/news.py copies from the READMEs).

## 3.44 — 2026-12-15

- **The `~` commands work everywhere they are typed.**  A file of words
  (`-f`, `@FILE`, or words piped in) now does `~V TEXT` (the vocabulary of
  the text), `~H` and `~A`, which were taken for a direction; the
  full-screen terminal (`words_tui.py`) does `~E`, `~L`, `~G`, `~D` and
  `~H` as its keys do, instead of looking them up as Latin, and `~V` there
  is the vocabulary also with Logeion chosen.  One reader for all of them
  (new `commands.py`).
- **Where to search, Logeion's dictionary and the direction** are kept in
  one place (new `choices.py`), with the same rules in the window, the
  windows of Tk, the terminal, the command line and the web page:
  Logeion searches from Latin only, and choosing it keeps that direction
  too.
- The dictionary editor (both windows) no longer closes when the save asked
  for on closing fails: it stays open, with the changes.
- The window (Qt and Tk) no longer closes when loading the dictionary again
  (after the editor saves, or a change of settings) fails: it keeps the
  dictionary it had, and says so.
- The full-screen terminal programs (words_tui.py and the editor
  words_edit.py) no longer crash when a box (help, lists, questions) opens
  in a very small terminal, and their boxes follow the terminal when it is
  resized.
- Background mode on a desktop with no system tray no longer leaves an
  invisible program behind: it waits 30 seconds for a tray (at login it may
  come later), and meanwhile closing the window ends py-words; a start with
  --background and no tray at all ends. The tray's menu changes with the
  language of the interface.
- words.py -f FILE (also with --vocabulary) with a file that cannot be read
  says so in one line, before loading the dictionary, and ends with status
  1, instead of a Python traceback.
- Web page: on a narrow screen (a phone, the Android app) a long line of py-
  words' results wraps two spaces further in than the line, as Logeion's
  entries do, instead of going back to the left edge.
- Web page: a change made while the vocabulary is shown (the language, fuzzy
  search, the source, the settings...) comes back to the vocabulary, not to
  the plain results, and one made in the settings comes back to them, not to
  the top of the page.
- Every program starts faster: the dictionary is read from its cache in
  about 0.28 s instead of 0.41 s, with Python's garbage collector paused
  while it loads.
- The window (Qt) opens at the size it had when it was last closed,
  maximized if it was (width, height and maximized in [window] of
  config.toml).
- Logeion: its pages are asked for four at a time, so a line of several
  words comes much sooner; the window counts them in its status line
  ("Asking Logeion… 2 of 5") and its Look up button becomes Stop, and in
  words_tui.py Esc stops the search; the results shown before stay.
- The window (Qt and Tk) has View > Back and Forward (Alt+Left, Alt+Right,
  and in Qt the mouse's side buttons): the last 50 results shown, again,
  without searching.
- The window (Qt and Tk) has the keys of words_tui.py where they do not
  clash: F2 the other direction, F3 the settings, F4 the dictionary editor,
  F6 the language of the interface, F7 copies all the results, F8 this
  dictionary or Logeion, F9 clears the history (new items in the Dictionary
  and Edit menus). F5 stays the vocabulary there.
- Web page on phones: one tap on a form (arm-a) looks it up, a double tap on
  a word of the meanings looks it up instead of zooming, and the buttons,
  lists and boxes are larger to tap. With the keyboard, Tab reaches the
  codes and the analyses and shows what they mean.
- Keyboard: the menus of the window (Qt and Tk) open with Alt and a letter,
  underlined, chosen in each language so that none repeats; the dictionary
  editor's windows have the keys of the terminal editor (F2 save, F3 apply,
  F4 new, F5 new like this, F6 try) and Ctrl+S, Ctrl+N and Ctrl+F, shown on
  the buttons' tooltips in Qt.
- Options: words_tui.py takes, like words.py, words to look up at once, -e
  (English to Latin) and --logeion or --local, all for that run only; the
  windows answer --help with their usage and refuse an unknown --option
  instead of looking it up (a search that starts with a hyphen, as -que, is
  still a search).
- Web page: each page is made about ten times faster (0.9 ms instead of 9):
  git is asked for the commit once, not on every page, and the names of the
  interface languages are read again only when their files change. A form
  sent from a page left open too long (after a restart of the server) goes
  back to its search with a message, instead of a bare "403 Forbidden".
- Logeion: a dictionary that on a lemma's page only refers to other pages
  shows their entries instead. The DMLBS files its verbs under the
  infinitive, so indicare showed only "See: indicare, See: indicere"; it now
  shows both entries.
- Logeion: the DMLBS's headwords no longer break in odd places ("affaitare,
  ~iare" with "[OF afaitier…]" and a lone comma on lines of their own,
  "[CL]" under "indicare"): the line breaks of its XML are spaces, as in a
  browser, and its senses and quotations are still set apart.

## 3.43 — 2026-12-10

- **In the background, in the system tray** (the window made with Qt).
  Three new settings in "Settings…": "Keep running in the background"
  leaves py-words running when the window is closed, with its icon in the
  system tray, and the window opens again at once, also when
  `words_gui.py` is started again (the new start hands its words to the
  program that runs); "Dictionary > Quit also ends the program in the
  background (and its tray icon)"; and "Start at login, in the system
  tray".  The first two are kept in `[window]` of `config.toml`.  New
  options `--background` (in the tray, without a window) and `--no-tray`.
  The Flatpak may now show the icon (`org.kde.StatusNotifierWatcher`) and
  write in `~/.config/autostart`.  New `gui_tray.py` and
  `gui_autostart.py`, and tests.
- **Logeion on PythonAnywhere.**  The free accounts there may reach only
  some sites, and Logeion is not one of them: its proxy refuses it
  ("Tunnel connection failed: 403 Forbidden").  The web page now says so
  and links to the same search at <https://py-words.uniandes.edu.co/>,
  the copy of the Universidad de los Andes, which reaches Logeion.

## 3.42 — 2026-12-10

- **Logeion's entries are easier to read.** The line breaks of an entry
  that keeps them (`xml:space="preserve"`, as the DMLBS does) are kept.
  In the DMLBS each sense stands apart, its definitions in bold, with
  its quotations below it, indented and in italics, one group (a, b,
  c ...) to a line. Each article of Du Cange is a paragraph of its own.
  So in the window, the terminal, the command line and the web page, and
  in py-words for Android, which shows the web page.
- The release script (`tools/release.py`) makes the tag with the main
  address of the signing key as the tagger's, so that GitHub shows the
  tag as verified; the commits keep their own address. The published
  key (`packaging/RPM-GPG-KEY-py-words`) has that address first and
  nicolasvaughan@proton.me second, so that the older tags still verify.

## 3.41 — 2026-12-04

- **The Flatpak's ID is now `io.github.nivaca.py-words`** (it was
  `io.github.nivaca.PyWords` in 3.40), as Flathub asks: the last part of
  an ID of `io.github` is the name of the repository, as it is. It is
  run with `flatpak run io.github.nivaca.py-words`. The Flatpak of 3.40
  is another application for flatpak; it goes with
  `flatpak uninstall --user io.github.nivaca.PyWords` (its settings, in
  `~/.var/app/io.github.nivaca.PyWords/`, can be copied to the new
  folder first).

## 3.40 — 2026-12-03

- **A Flatpak again.** Each release has `py-words-v.VERSION.flatpak`,
  installed with `flatpak install --user` and run as
  `flatpak run io.github.nivaca.PyWords` (with `cli`, `tui`, `web` ... as
  in the AppImage). The Flatpak of 3.15–3.16 built Tcl/Tk for the old
  windows; this one rests on Qt's base for PySide6
  (`io.qt.PySide.BaseApp` 6.11) and the KDE runtime of the same Qt, with
  its Python 3.13. `tools/bundle-flatpak.py` makes it in `build/release/`
  from `packaging/flatpak/`, and `tools/release.py` builds, signs and
  publishes it with the rest (`--no-flatpak` leaves it out). It is not on
  Flathub.

## 3.39 — 2026-12-03

- **The cookie banner of the public page appears again.** The script of
  Usercentrics, which the university asked for, loads its parts with
  `new Function`, and the Content-Security-Policy of the page refused it,
  so the banner never showed. The public page now allows `'unsafe-eval'`
  in `script-src` (only there: the local page has no banner).

## 3.38 — 2026-12-02

- **The windows of Tk as a reserve.** When PySide6 is not installed, the
  window and the editor open in their older form, made with Tk
  (`words_gui_tk.py`, `words_edit_gui_tk.py`, and the modules `tk_*.py`,
  as they were in 3.36), and say so on the terminal. Only if Tk is
  missing too do they stop, saying what to install. Their tests came back
  with them.
- **No crash with a PySide6 of pip.** A PySide6 installed with pip in the
  user's own folder (`~/.local`) was loaded together with the system's,
  and Python aborted while starting the windows, with no message. The
  RPM and the .deb now start Python without the user's packages
  (`python3 -s`); run from the folder, the windows try PySide6 first in a
  process of their own, and start again without those packages when only
  that works.
- **A project of uv.** The folder has a `pyproject.toml` and a
  `uv.lock`: `uv run words.py amicus`, `uv run words_gui.py` or `uv run
  python tools/test.py` make an environment in `.venv`, with Python 3.13,
  PySide6 and certifi (and windows-curses on Windows), and run the
  program in it. Nothing is built or installed: the scripts are run from
  the folder, as before.
- **Qt or Tk, as one likes.** Settings… in the window has a new choice,
  "Windows made with": Qt (PySide6) or Tk. It serves the window and the
  editor, is kept in `[appearance]` of `config.toml` (`windows = "qt"` or
  `"tk"`), and applies from the next start; the dialogue offers to start
  again at once. Without the chosen one, the other is used. The moon and
  the web page, which also write `[appearance]`, now keep this key.

## 3.37 — 2026-12-02

- **The windows are Qt.** The dictionary window and the editor window
  are now made with Qt, through PySide6, instead of Tk. They keep their
  parts, menus, keys and settings (shared with the other programs as
  before), with a neater look: rounded fields, the main button in the
  accent colour of the web page, check boxes and radio buttons drawn in
  the same colours, and a dark mode that changes every open window at
  once. On Windows and macOS the light mode keeps the system's own
  style. The results keep their styles, links, explanations on hover,
  double click and find bar.
- PySide6 is needed only by the windows: the command line, the terminal
  in full screen and the web page still use the standard library alone.
  Without it, the windows say what to install and stop. The RPM
  requires `python3-pyside6`, the .deb `python3-pyside6.qtwidgets`; the
  AppImage and the installers bring PySide6 6.9 (its wheels run with
  glibc 2.28 and macOS 12, older systems than the newest need), without
  Qt's development tools.
- The tests of the windows run on Qt's "offscreen" platform, so they need
  no display; `tools/screenshots.py` takes the window in the same way,
  without ImageMagick's `import`.

## 3.36 — 2026-12-01

- The installers for Windows and macOS are no longer published with the
  releases. Whoever needs one makes it on that system from the source,
  with `tools/bundle-installer.py` (Python 3.13; Inno Setup on Windows,
  pkgbuild on macOS; unsigned); it now writes them in `build/installers/`,
  not in `dist/`. The workflow `installers.yml` runs only by hand, to
  check that they are still made well. The installer for Linux (`.run`)
  still comes with every release, signed.
- The releases are on GitHub only; they are no longer published on
  Codeberg. `tools/release.py` sends the RPM to Copr first and waits for
  the build, and only then makes the tag, pushes it and makes the release
  on GitHub, so that nothing is published if the build fails. The
  Zenodo deposit links only to the tag on GitHub.
- The tests give a program that fills the terminal up to 60 seconds to
  quit after its last key (20 before): with every test at once, the
  editor fell behind the keys typed ahead.

## 3.35 — 2026-11-28

- **Reading in context.** In a line of several words, the reading of each
  word that fits its sentence comes first, as the tagger of Collatinus
  chooses it: *cum* is the preposition in *Cum exercitu venit* and the
  conjunction in *Cum venisset, dixit*; *in* takes the case of the word
  after it. The new module `tagger.py` uses the sequences of three tags
  counted by the LASLA (now also in `data/frequencies.xml`) in an ordinary
  hidden Markov model; the new parameter `read_in_context` turns it off.
  The qu- pronouns (*qui*, *quis*, *quidam* ...) now have their counts too,
  and entries that are equally usual are ordered by their frequency code.
- **The vocabulary of a text**, as Collatinus gives it: its lemmas, the
  most frequent first, with their meanings and the forms in which they
  appear, the doubtful words counted and the unknown ones at the end. In
  the window, "Vocabulary of the words" (F5) and "Vocabulary of a file…"
  in the Dictionary menu; on the web page (and in the app for Android),
  the button "Vocabulary"; on the command line, `-V` (`--vocabulary`); in
  any box of the search, a line that starts with `~V`. New module
  `vocabulary.py`.
- **The stress**: with the new parameter `show_stress` (off by default), the
  forms show their stressed vowel with an acute accent (*dómin-us*,
  *am-ā́bat*), by the rule of the penult, as in Collatinus, where the length
  of the penult is known; otherwise nothing is marked. New module
  `stress.py`.

## 3.34 — 2026-11-28

- The dative and ablative plural in -iis written with one i, as poets and
  inscriptions often do (*gaudis*, *conubis*, *auspicis* for *gaudiis*,
  *conubiis*, *auspiciis*), is read also when the word is found as it is
  (*gaudis* is also Gaudos, *conubis* co- + nubis), for the nouns of the
  2nd declension and the adjectives of the 1st/2nd. Only frequent entries
  are kept, as frequent as the best reading of the word as it is (so
  *urbis* is not Urbius). The idea comes from Collatinus.
- *est* written *-st* after an enclitic is understood: *modoquest* is
  *modo* + *-que* + *est*, as in Collatinus.
- Three frequent words that the dictionary lacked, found by comparing it
  with the lemmas of Collatinus that occur most in the texts of the
  LASLA: *Aeneas* (until now read only as *aeneus*), *Caelius* and the
  archaic *sanguen* (blood), with their meanings from Lewis and Short and
  De Miguel: 93,373 entries.
- **The most usual readings first.** The entries of a word are listed by
  how often they occur in the classical Latin texts lemmatised by the
  LASLA (Université de Liège), as Philippe Verkerk counted them for
  Collatinus: *suis* shows *suus* before *sus*, *amor* the noun before
  the verb, *rosarum* rosa before rodo. The counts of 22,829 entries and
  of 88 kinds of forms are in the new file `data/frequencies.xml`; the new
  module `usage.py` weighs them as Collatinus does. The irregular forms
  still come first, and the qu- pronouns keep their order by kind.
  `words_check.py` and `words.xsd` know the new file.
- The credits (About, the help, the README, `docs/LICENCES.md`) say what
  came from Collatinus and from the LASLA.

## 3.33 — 2026-11-27

- The public web page (`--public`, `public_app`) shows the cookie consent
  of the Universidad de los Andes (Usercentrics, with the university's
  settings id), as the university asked. Its script carries the page's
  nonce, and the Content-Security-Policy lets the page reach
  `https://*.usercentrics.eu`. The local page has no cookies and needs no
  internet, so it stays without it.
- `tools/release.py` makes and signs the release files in `build/release/`
  (and the Zenodo deposit in `build/zenodo/`), publishes them from there
  and deletes both folders at the end; `dist/` keeps only the newest RPM,
  zip and source.

## 3.32 — 2026-11-26

- Logeion could not be reached from the installer for Windows ("certificate
  verify failed: self-signed certificate in certificate chain"). Logeion's
  server sends the root of its chain, SSL.com TLS RSA Root CA 2022, which
  Windows does not bring installed: it fetches it only when its own
  verifier needs it, and Python's does not. The connections to Logeion now
  trust the certificates of certifi as well as the system's. The check of
  each installer on GitHub (`packaging/installer/check.py`) now also looks
  for certifi and makes a search in Logeion with the program's own code.

- The installer for Windows can be signed with Authenticode by SignPath
  (free code signing for open-source projects, with SignPath Foundation's
  certificate), from `.github/workflows/installers.yml` at each tag, once
  the project is accepted there; `CODE_SIGNING_POLICY.md` is its policy,
  and the installer now says its product name and version.
- `tools/zenodo.py`: the description of the deposit is now the whole README
  of the tag, in HTML. The draft also gets the contributor (the project
  leader), the languages, the copyright, the repository on GitHub, the
  programming language and the development status, these last through
  Zenodo's records API (its deposit API does not take them). The token can
  be kept in the desktop keyring
  (`secret-tool store --label="Zenodo token" service
  zenodo`) instead of `$ZENODO_TOKEN`; `tools/zenodo.py
  check-token` says whether there is one.

- `tools/zenodo.py` prepares the deposit of a release for Zenodo. `collect`
  puts in `dist/zenodo/` the tree of the tag as
  `py-words-VERSION-source.tar.gz`, with its signature, a signed
  `SHA256SUMS` of the deposit and the public key, and checks every signature
  with only that key (`--packages` adds the files of the release). `upload`
  sends it to Zenodo as a draft, a new version of the deposit if there is
  one already, and never publishes it. `tools/release.py` now collects the
  deposit after the tag and uploads it as a draft, unless `--no-zenodo`. The
  metadata are in `.zenodo.json`.
- `tools/zenodo.py`: the description of the deposit leaves out the line
  that points to the README in other languages and the Screenshots section,
  whose images Zenodo does not show.
- `tools/release.py` now publishes each release on Zenodo
  (`tools/zenodo.py upload --publish`), instead of leaving a draft;
  `--zenodo-draft` still leaves one. `tools/zenodo.py publish` publishes a
  draft already there (by default the one waiting with the project's title).

## 3.31 — 2026-11-24

- The README says how to get py-words on Android ("On Android"): from the
  releases of the app, with Obtainium, or from its F-Droid repository
  (`https://nivaca.codeberg.page/fdroid/repo`).
- tools/release.py also finds py-words for Android in
  `../../Android/py-words-android`, the folder's name on some machines;
  there, the app was not updated with each release.
- The workflows that add the AppImage and the installers to a release
  wait for the release that tools/release.py publishes, and no longer make
  it themselves: in 3.30 both made it at once, and the first upload
  failed.

## 3.30 — 2026-11-22

- **Every release signed**: besides the RPM and the .deb, each file
  published (the zip, the AppImage, the installers) comes with its
  OpenPGP signature (`.asc`), with `SHA256SUMS` and its signature, and
  with the public key; the tag of the version is signed too.
  `tools/release.py` always makes the signed RPM now (`--no-rpm` leaves it
  out) and checks each signature with the published key before anything
  is published (`tools/sign_release.py`); `--installers` signs those of
  Windows and macOS. The workflows on GitHub no longer replace the signed
  AppImage and installer for Linux. The README says how to check a
  download.

## 3.29 — 2026-11-22

- **Installers for Windows, macOS and Linux**, each with its own Python
  3.13 (from python-build-standalone, of a fixed version, checked by its
  SHA-256), so that nothing else is needed (`tools/bundle-installer.py`,
  `packaging/installer/`):
  - Windows (`py-words-v.3.29-windows-x64-setup.exe`, Inno Setup): for
    the user without administrator rights, or for everyone; English or
    Spanish; the four programs in the Start menu, a desktop shortcut and
    the `py-words` command in the PATH if wanted; an uninstaller that
    asks whether to remove the settings too.
  - macOS (`-macos-arm64.pkg`, `-macos-x86_64.pkg`): `py-words.app`, the
    three Terminal programs and the command in `/usr/local/bin`, the last
    two optional; `sudo py-words uninstall [--purge]` removes it.
  - Linux (`-linux-x86_64.run`): a shell script with the program inside,
    for the user (`~/.local`) or, with `sudo`, for everyone (`/opt`,
    `/usr/local`); the four menu entries, the icons, the command and an
    uninstaller; it checks itself before installing.
  - All of them give the `py-words` command of the AppImage and the
    packages, plus `py-words uninstall`, and keep the dictionary
    read-only, so that an update cannot overwrite edits.
- `.github/workflows/installers.yml` makes the installers on GitHub,
  each on its own system, installs each one, tries it (Tk, curses, HTTPS,
  a search) and removes it, and adds them to the release of each tag.
- `tools/release.py` makes the installer for Linux (`--no-installer`
  does not), and `--installers` copies those for Windows and macOS from
  the release on GitHub to that on Codeberg.
- Tests of the installers (`tests/test_installer.py`); the manuals, the
  READMEs and the lists of licences describe them.

## 3.28 — 2026-11-21

- **The language of the interface in the main window** of each program,
  as on the author's web page: its code (EN, ES or LA), which opens the
  list of the languages (each in itself, the current one marked).  In the
  window it is at the bottom right, beside the moon, with its name in the
  status line under the mouse; on the web page it is a round button just
  before the moon, that works without JavaScript and goes back to the
  search, not to the settings.  `words_tui.py` shows the code at the right
  of its top line; F6 changes it, as before.
- Tests for the button of the window and for that of the web page.

## 3.27 — 2026-11-21

- **A .deb package for Debian, Ubuntu and their derivatives**
  (`packaging/build-deb.py`), attached to the releases with a detached
  OpenPGP signature (`.deb.asc`) made with the RPM's key.  It installs
  the same as the RPM (the program in `/usr/share/py-words`, the
  `py-words` command, the four menu entries, the icons and the
  documentation) and depends on `python3 (>= 3.13)` and `python3-tk`.
  It is assembled with Python's standard library alone (an ar archive
  with two tar.xz), so it is built on Fedora, without dpkg; like the RPM,
  the newest one is also copied into `dist/`.
- `tools/release.py` makes, signs and attaches the .deb (`--no-deb`
  leaves it out).
- `tests/test_build_deb.py` builds the package in a temporary folder,
  checks its format and contents, and runs the program it installs.

## 3.26 — 2026-11-21

- A user manual in PDF, in English, Spanish and Medieval Latin
  (`docs/MANUAL_en.pdf`, `docs/MANUAL_es.pdf`, `docs/MANUAL_la.pdf`, with
  their LaTeX sources, built with `latexmk`): installing, the four
  programs, reading the results, Logeion, the settings, the editors and
  the keys, with tables of the codes, the abbreviations, the options and
  the keys, and an index.  The RPM installs them.
- The interface can also be in Medieval Latin (`data/interface/la.xml`;
  "Latina" in "Language of the interface", `--interface la`): the menus,
  buttons, messages and help.  The meanings stay in English or Spanish.
- `README_la.md`: the README in Medieval Latin, with Latin screenshots
  (`tools/screenshots.py` now takes them too).

## 3.25 — 2026-11-21

- `docs/LICENCES.md` and `docs/LICENCIAS_es.md` list the open-source
  software py-words uses, with the licence of each one: what it runs on
  (Python, Tcl/Tk, ncurses), the code and data it took in (WORDS,
  Collatinus, py-logeion), what the AppImage and the RPM carry or need,
  and the tools used to make, test and publish it.  The READMEs and the
  descriptions point to them, and the RPM installs them.
- `docs/DESCRIPCIÓN_es.md` no longer says that the program never needs
  the internet: Logeion does.

## 3.24 — 2026-11-20

- On a high-resolution display scaled to 200%, the text of the windows
  follows the scaling even when fontconfig fixes a DPI. A rule of 96 in the
  user's own fontconfig settings left the text at half its size with the Tk
  9 of the RPM; the windows now start fontconfig with the usual
  configuration plus one rule that sets the DPI of the desktop.
- `packaging/build-rpm.sh` copies the newest RPM into `dist/` too, in
  place of the older ones there.
- `docs/DESCRIPCIÓN_es.md` keeps to six sections (Análisis, Diseño,
  Implementación, Validación, Plataforma and Ambiente), each of at most
  4000 characters, in the third person.

## 3.23 — 2026-11-18

- When Logeion is the source, its dictionary is the DMLBS (the
  Dictionary of Medieval Latin from British Sources) until another one is
  chosen, in all the programs; before, it was all of them. A dictionary
  already chosen is kept, and "All dictionaries" is still in the list.
- On the web page, "Search in" offers py-words or Logeion.

## 3.22 — 2026-11-18

- **The web page can also show the entries of Logeion**, as the window,
  the terminal and the command line already could. "Search in" (Local or
  Logeion) and a list of Logeion's dictionaries are beside "Meanings
  in". Each word is analysed here first, and its analysis comes before
  Logeion's entries for its lemmas; the links to other words of Logeion
  look them up on the page.
- Meanwhile the other direction, the language of the meanings and the
  fuzzy search are greyed out, since Logeion searches in Latin only.
- On a public server the choice is each visitor's, kept in their
  cookies, and Logeion is asked only for the first twelve words of a
  search.
- The contact email is now nicolasvaughan@proton.me.

## 3.21 — 2026-11-17

- The documentation no longer describes the version that ran in the
  browser (Pyodide), which is gone: the README's "Online" and the
  descriptions in `docs/` speak only of the server,
  <https://nivaca.pythonanywhere.com/>. The program does not change.

## 3.20 — 2026-11-14

- Python 3.13 or later is needed (it was 3.11): the check in
  `version.py`, the RPM, the tests on GitHub and the documents. The
  AppImage carries its own Python 3.13, and every supported Fedora has a
  newer one.

## 3.19 — 2026-11-14

- The documentation and the comments of the code are written more
  plainly, in English and in Spanish; no code changed. Facts that were
  out of date are corrected: there is no site any more, the version in
  the browser is described in the past, and the 366 tests run with
  `tools/test.py`.

## 3.18 — 2026-11-13

- With Logeion, each word shows first its analysis, as py-words gives it
  but without its meanings (*dixi*: *dico, dicere, dixi, dictus*;
  *dix-ī 1SG.PRF.ACT.IND*), and then Logeion's entries. Entries that are
  alike come once, with all their forms, and a form's own page is shown
  only if Lewis and Short has it (*arma*, not *dixi*).
- The source, Logeion's dictionary and the direction last chosen are
  kept for the next start of every program (`[logeion]` and `[search]`
  in the configuration file); `--local`, `--logeion`, `--dictionary`
  and `-e` change them for one run.
- In interactive mode, `~G` changes between Local and Logeion and `~D`
  chooses Logeion's dictionary; they work in files too.
- In a terminal, results longer than the screen open in the pager
  (`less`, or `$PAGER`), and the results of the command line and of
  `words_tui.py` are in colour (`colours.py`; `NO_COLOR` turns it off).
- The site at `nicolasvaughan.org/py-words/` is gone, with its code
  (`pages/`); the dictionary online is at nivaca.pythonanywhere.com. The
  workflow on GitHub only runs the tests.
- `tools/test.py` runs each class of tests in a process of its own, in
  about a minute and a half instead of nine. The terminal tests wait for
  the answers of the programs instead of fixed times.

## 3.17 — 2026-11-13

- **Logeion as a second source.** The window ("Search in": Local or
  Logeion), `words_tui.py` (F8) and the command line (`--logeion`) can
  show, instead of this dictionary's entries, those of Logeion
  (logeion.uchicago.edu) for the lemmas of the words. py-words analyses
  the words first, since Logeion does not analyse inflected forms. A
  list beside "Search in" (F5 in the terminal, `--dictionary` on the
  command line) shows only one of its dictionaries (Lewis & Short,
  Gaffiot, Georges, Du Cange ...) or all of them. It needs the internet.
- Meanwhile the other direction, the language of the meanings, the fuzzy
  search and the dictionary editor are greyed out.
- The Flatpak is no longer made, and the version that ran in the browser
  is gone with its code (`pages/index.html`, `pages/app.js`,
  `pages/build.py --browser`).
- The tests of the windows run on a virtual display of their own (Xvfb),
  without `xvfb-run`.
- The lists of `words_tui.py` (F5, F6) show their whole title.

## 3.16 — 2026-11-13

- Selected text in the results of the window is readable. It was drawn
  in the colours of the results (a headword, in light mode, in the very
  colour of the selection), and white on light grey where the results
  were not focused. Now it is white on the colour of the selection, in
  both modes.

## 3.15 — 2026-11-13

- The window has an Edit menu, with Cut, Copy and Paste (Ctrl and X, C,
  V), for the search box and the box of "Find in results", or for
  copying text selected in the results.
- In the terminal, F7 copies all the results as they are (not cut at the
  width of the screen), through the system's clipboard program
  (wl-copy, xclip, xsel, pbcopy, clip) or else the terminal itself (OSC
  52). When the keys do not fit in the last line, as in 80 columns,
  those between F5 and F10 are left out, so that F1 and F10 are always
  seen.
- The program is also a Flatpak (`tools/bundle-flatpak.py`,
  `release.py --flatpak`), attached to the releases of 3.15 and 3.16
  only. In the Flatpak the dictionary cannot be edited, and the program
  says so.
- The version that ran in the browser (Pyodide) is no longer published:
  its address sends to the server too.

## 3.14 — 2026-11-13

- **The terminal interface starts in the AppImage.** The Python in the
  AppImage could not read how most terminals describe themselves (those
  with 256 colours, as in Fedora and Debian 12 and later), and the `tui`
  stopped at once with "setupterm: could not find terminal". The
  AppImage now carries those descriptions in a form its ncurses can
  read.

## 3.13 — 2026-11-13

- An entry is shown once for each word, with all its forms under it. A
  verb's own forms and its participles came under two copies of the
  entry (*concito*: *concio* and *concieo* twice each), and so did
  entries of WORDS that show the same: *qui* has one for each gender and
  number (*quae* showed each pronoun up to three times), and an
  irregular form one for each case (*eadem*).

## 3.12 — 2026-11-13

- Entries of the same word that have the same forms, as a word of WORDS
  and its medieval sense from Latham (*subsisto*, *cura*), show those
  forms once, after the last of them, as WORDS did.
- 114 entries showed in English the same definition of Lewis and Short
  as another entry of the same word (*subsisto*, *agmen*), because 3.3
  had missed copies that differed only in capitals. Now only the entry
  it belongs to has it, and the others have their own meanings again.
- The RPM signing key is pinned in `packaging/build-rpm.sh`, which signs
  only with it and says how to import it when it is missing;
  `release.py --rpm` checks for it first. The next day it was replaced
  by a new key, `8187 0643 CA22 1AF9 0C30 554E BE68 32CD 3599 4948`
  (ed25519, valid until 2029), whose public key is in
  `packaging/RPM-GPG-KEY-py-words`.

## 3.11 — 2026-11-11

- On a high-resolution display with the desktop scaled (at 200% in Plasma,
  for example), the windows of the AppImage came out very small: its Tk 8.6
  ignored the scaling that the desktop gives to X11 programs (`Xft.dpi`).
  Now the windows read it, and their text and size grow with it. The RPM,
  with the system's Tk 9, was already right.
- `tools/release.py --rpm` also sends the signed source RPM to Copr
  (`--no-copr` does not), and the RPMs are always signed. The READMEs
  give the installation from Copr first.

## 3.10 — 2026-11-11

- **An RPM package for Fedora** (`packaging/`), signed and attached to
  the releases with its public key. It installs the program in
  `/usr/share/py-words`, the `py-words` command (with the commands of
  the AppImage), the four menu entries and the icon. `build-rpm.sh
  --sign` signs it and refuses to pack a private key, and
  `tools/release.py --rpm` builds it and attaches it.
- The web page ends with the logo of the Universidad de los Andes
  (School of Arts and Humanities) and its legal notice, as the
  university asked.
- The former address of the site, <https://nicolasvaughan.org/py-words/>,
  sends to <https://nivaca.pythonanywhere.com/> with the search; the
  version that runs in the browser is now at `browser/`.

## 3.9 — 2026-11-09

- `words_web.py` can serve everyone: `public_app()` (the WSGI
  application for a web server, such as PythonAnywhere) and `--public`
  keep each visitor's settings, languages, dark mode and earlier
  searches in the cookies of their browser, and save nothing on the
  server. With no cookies, the page follows the language of the browser.

## 3.8 — 2026-11-06

- In the window, changing the language of the interface no longer
  leaves the parts of the window built before tied to the changes of the
  look and of the fonts, which gave errors after each change.
- If the file of a language of the interface is wrong, the window stays
  in the language it was in and says why in the status bar. Before, it
  went on in English without a word.

## 3.7 — 2026-11-06

- `words_install.py --uninstall` removes on Linux only the `.desktop`
  entries and the icons (`py-words.png` and `.svg`, in every size that
  is installed, even one the program no longer has), and nothing else.
  `icons/linux/uninstall.sh` removes the same, by their exact names.
- The titles, the web page and the menu entries say "A Latin Dictionary"
  ("Un diccionario de latín" in Spanish).

## 3.6 — 2026-11-05

- `words_install.py --only-gui` adds only the window's menu entry, and
  removes the other three if they were there.
- The scripts that make the zip and the AppImage are now in `tools/`:
  `tools/bundle-zip.py` and `tools/bundle-appimage.py`.
- `tools/icons.py` makes all the icons in `icons/` from
  `icons/py-words.svg`, with Inkscape and Pillow.

## 3.5 — 2026-11-03

- **An AppImage for Linux**: one file, with a Python of its own (with
  Tk), that runs without installing anything. It starts the window, and
  a first argument chooses another program (`cli`, `tui`, `web`, `edit`
  ...). `bundle-appimage.py` makes it, and a workflow on GitHub adds it
  to the release of each pushed tag.
- `bundle-zip.py` writes the zip in `dist/`, and the AppImage goes there
  too.
- The dictionary cannot be edited where its data folder cannot be
  written to, as in the AppImage: "Edit dictionary…" is greyed out, and
  the editors say why instead of failing when they save.
- The version is shown in the title of the window and of the editors,
  and at the start of the interactive mode.
- `tools/release.py` makes a release on GitHub and Codeberg.

## 3.4 — 2026-10-31

- With the medieval spellings, the e of a word that is found may also be
  ae or oe: *queruntur* gives *queror*, and also *quaeruntur*, of
  *quaero*. Only frequent entries are added, and not for a final e, so
  *esse*, *bene* or *ille* give nothing more.
- The windows look better. On Linux, light mode has the colours of the
  web page instead of Tk's plain grey theme; in both modes "Look up" is
  in the colour of the accent, the check boxes have a tick, and the
  results have more room.
- The window looks up the words given on its command line
  (`python3 words_gui.py perspicio`; with `-e`, to Latin).
- Some words showed the same meaning twice (*diligo*, *abnego*, *os*): a
  definition of De Miguel or of Lewis and Short had been given to every
  entry with the same stems. Now only the entry it belongs to has it,
  and 1,935 Spanish and 1,040 English meanings are again those of their
  own entries. The README lists this fix under 3.3, as it was made
  before the version number changed.
- In the search to Latin, the meanings no longer show the bars (|) with
  which WORDS marks the further senses of a word.
- In the web page too, the commit in "About" is a link. The README
  presents krunner-py-words, which puts the dictionary in KRunner.

## 3.3 — 2026-10-26

- "About" (in the window, the terminal, the web page, `~A` and
  `--version`) gives the commit the program comes from, as the address
  of that commit on GitHub; in the window it is a link with the short
  hash. The zip and the web site carry it in a file `COMMIT`.
- The Help menu of the window has "Web page", which opens the project
  page on GitHub.
- The documents, "About", the help and `--help` say that WORDS was the
  starting point, that its code and data were redesigned, and that
  py-words now includes a new English dictionary (Lewis and Short) and
  two new Spanish ones (Echave-Sustaeta and De Miguel).

## 3.2 — 2026-10-25

This tag also carries 3.1, which had no tag of its own.

### Added

- **The dictionary has 93,370 entries.** Lewis and Short gave 6,653 rare
  words and 1,783 names, R. de Miguel's *Nuevo diccionario latino-español
  etimológico* (1867) 25,149 words and names, and Latham 16,995 more
  medieval words.
- The Spanish meanings come from De Miguel (50,678, his whole
  definitions, in his spelling) and from Echave-Sustaeta (168) where
  they have the word; the other 42,515 are translations. The results
  name the source after the meaning: "(De Miguel)".
- The English meanings come from Lewis and Short (31,755) where they have
  the word and the sense; the others are those of WORDS. The results say
  "(Lewis and Short)" after them.
- In 3.1, the online version starts with a loading bar, and its zip is
  smaller (3.2 MB instead of 4.4): the meanings in French, German,
  Catalan and Galician were downloaded only when their language was
  chosen.

### Changed

- Only English and Spanish remain as languages of the meanings; those
  in French, German, Catalan and Galician, from Collatinus, are taken
  out.
- There are 18 settings instead of 33, in three groups: some became one,
  some are now always on, others got clearer names. `show_examples`,
  `unknowns_only` and `word_list_check` are gone. Configuration files
  with the old names are still read.
- The environment variables are now `$PY_WORDS_DATADIR`,
  `$PY_WORDS_CONFIG`, `$PY_WORDS_HISTORY` and `$PY_WORDS_CACHE`; the old
  `$WHITAKERS_WORDS_...` still work.
- New icons. The tests of the windows run under Xvfb.

## 3.0 — 2026-10-23

This tag also carries 2.16, which had no tag of its own; the new first
number marks the changes of 2.16.

### Added

- **The long vowels.** The forms show them in the stem and in the
  ending (*amīc-ōrum*, *am-ābat*, *ros-ā*), from the lemmas and the
  models of Collatinus, by Yves Ouvrard and Philippe Verkerk. The new
  file `data/quantities.xml` has the stems, and the endings have an
  attribute `long` in `data/inflections.xml`; the parameter
  `show_long_vowels` hides them.
- The meanings can also be in French, German, Catalan and Galician,
  taken from the lemmas of Collatinus.
- Medieval spellings are recognised in a more general way (*michi*,
  *ecclesie*, *hystorie*), the prodelision of est is understood (*amatust*,
  *bonumst*), and two words declined together (*rempublicam*) give only the
  forms that agree. Six abbreviations (*Agr.*, *Kalen.* ...) and the form
  *quaesumus* were added: 44,386 entries.
- The program says where its dictionary comes from (WORDS, Latham,
  Echave-Sustaeta and Collatinus) and under which licence, in "About", in
  a new last section of the help, "Sources and licence", in the README
  and in `docs/`. The dictionaries and people that Collatinus thanks are
  thanked here too.

### Changed

- **The licence is now the GNU General Public License, version 3 or
  later** (until 2.15, the MIT License), so that py-words can take code
  and data from Collatinus.
- The settings that wrote the files WORD.OUT, WORD.UNK and WORD.STA are
  taken out, with the files. `-o FILE` keeps the results in a file; a
  configuration file that still has these settings is read without
  complaint.
- Dark mode is chosen with a moon (☾), which becomes a sun (☀) while the
  window or the page is dark, instead of the box "Dark mode".
- The button "Usual settings" is now "Default settings".

## 2.15 — 2026-10-22

This tag also carries 2.14.

- The dictionary was compared with the medieval word-list of R. E.
  Latham, and it now has 44,380 entries (39,846 before), all with their
  Spanish meanings: 2,444 medieval senses of words it had, 21 corrected
  meanings, 1,140 new words and parts of speech, and 1,204 spelling
  variants, with the source code M.
- In 2.14, the dictionary was compared with the Latin-Spanish basic
  vocabulary of J. Echave-Sustaeta: 321 entries were corrected and 254
  added, in English and in Spanish, with the new source code A.
- An entry can have several sources (`source="O M"`), and the codes show
  them with "+" (`[XXXCO+M]`); the dictionary editors have a field
  "other sources", and `words_check.py` checks each one.
- The menus of the window follow the dark mode too.
- `tools/screenshots.py` makes the pictures of the README.

## 2.13 — 2026-10-22

- First version in this repository: py-words, a Latin-English-Latin and
  Latin-Spanish-Latin dictionary, made from WORDS, the program of William
  Whitaker, with its code and data redesigned in Python. It analyses
  Latin words and finds the Latin for English or Spanish words, in a
  window (`words_gui.py`), on the command line (`words.py`), full-screen
  in the terminal (`words_tui.py`) and in a web browser
  (`words_web.py`), with two dictionary editors.
- The Spanish texts of the programs and of the README address the user
  with "usted" and not with "tú".

## 1.0 to 2.12 — before 2026-10-22

These versions came before the repository and have no dates.

- 2.12: the window is easier to read: the word looked up is bigger, the
  dictionary form is in bold, and the codes, forms and notes have other
  colours. A click on the first word of an entry, or a double click on
  any word, looks it up; the codes and the analyses explain themselves
  under the mouse. Three menus instead of four buttons, a right-click
  menu and Ctrl and F in the results. The web page has the same, from
  `layout.py`.
- 2.11: words written with long marks, breves, diaereses or the
  ligatures æ and œ are read correctly (*amīcus* was looked up as "am"
  and "cus").
- 2.10: "Fuzzy search" is a box on the main screen of the window and of
  the web page.
- 2.9: the online version starts more quickly, with the cache of the
  dictionary kept in the browser (IndexedDB).
- 2.8: a help guide in each program (`guide.py`): "Help", F1, `~H` and
  `--guide`.
- 2.7: **a fuzzy search**: when a word of three letters or more finds
  nothing, the results of three near spellings at most come after it
  ("amicuss" finds *amicus*); `--no-fuzzy` turns it off.
- 2.6: the online version picks up a new version on the next visit.
- 2.5: the dictionary is online, at <https://nicolasvaughan.org/py-words/>,
  published on GitHub Pages at each push.
- 2.4: a first version that works in the browser, without a server
  (Pyodide).
- 2.3: the screenshots of the Spanish README show the programs in
  Spanish.
- 2.2: dark mode for the windows and the web page.
- 2.1: **the complete dictionary in Spanish**, translated from the
  English, and the interface in Spanish (`data/interface/es.xml`). The
  editors edit the meanings in another language too. `README_es.md`.
- 2.0: the meanings can be in languages other than English, one file for
  each language in `data/languages/`; each entry, irregular form and
  affix has a stable `id`.
- 1.8: `words_web.py`, the dictionary in a web browser from a small
  local server; the analysis written in plain Python, without the
  structures kept from the Ada program.
- 1.7: `words_tui.py`, the dictionary full-screen in the terminal.
- 1.6: the searches are remembered between sessions and shared by the
  command line and the window.
- 1.5: a "Settings…" dialogue in the window; the parameter `use_glosses`.
- 1.4: the analyses are written with the abbreviations of the Leipzig
  Glossing Rules (`GEN.PL`, `2SG.PRF.ACT.IND`), kept in `data/gloss.xml`.
- 1.3: corrected dictionary forms of numerals with one stem and English
  examples of the subjunctive; more regression tests.
- 1.2: the two dictionary editors share one implementation (`editor.py`),
  and three of their bugs are corrected.
- 1.1: the dictionary editors no longer lose changes; the names of the
  sources are kept in `data/sources.xml`.
- 1.0: first public version: WORDS, the Latin dictionary of William
  Whitaker, in Python, from its Ada version, with its data in XML.
