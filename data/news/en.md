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
