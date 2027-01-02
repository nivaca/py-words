How py-words was made
=====================

py-words is a Latin-English-Latin and Latin-Spanish-Latin dictionary.
Nicolas Vaughan made it in 2026.  Its starting point was WORDS, the
Latin-English dictionary program that Colonel William Whitaker (1936-2010)
wrote, in the Ada version maintained at
[mk270/whitakers-words](https://github.com/mk270/whitakers-words); but
both the code and the data have been redesigned, and it now includes a new
English dictionary (Lewis and Short) and two new Spanish ones
(Echave-Sustaeta and De Miguel).  Here I explain how it was made, in
twenty-one stages.

The dictionary has seven sources: WORDS, by William Whitaker, the starting
point of the program and of the entries; R. E. Latham's *Revised Medieval
Latin Word-List from British and Irish Sources*, for medieval senses, words
and spellings; J. Echave-Sustaeta's *Lengua latina. Vocabulario básico*, for
senses and words in English and in Spanish; Lewis and Short's *A Latin
Dictionary*, in the text of the Perseus Digital Library (CC BY-SA 4.0), for
8,436 rare words and names and most of the English meanings; R. de Miguel
and the Marqués de Morante's *Nuevo diccionario latino-español etimológico*,
for 25,149 words and proper names and for most of the Spanish meanings; the
English and Spanish editions of Wiktionary (CC BY-SA 4.0), for 1,503 rare,
medieval and modern words and 267 Spanish meanings; and Collatinus, by Yves
Ouvrard and Philippe Verkerk, for the long vowels and for the counts of the
Latin texts of the LASLA (Université de Liège) that order the readings and
choose them in context (Collatinus, in its turn, built its lexicon from the
dictionaries of Gaffiot, Jeanneau, Du Cange and Lewis and Short, among
others, and the README names all the sources and people it thanks). py-words
is free software, under the GNU General Public License, version 3 or later;
the data of WORDS are free for any use, by permission of Whitaker.  Only the
windows use a library outside Python's standard library: Qt, through PySide6
(both under the GNU LGPL, version 3).  Python is under the Python Software
Foundation License, and the ncurses of the terminal under an MIT-style
licence.  [LICENCES.md](LICENCES.md) lists all the software it uses, with
its licences.

Nicolas Vaughan is Associate Professor of Literature at the School of Arts
and Humanities of the Universidad de los Andes, Bogotá, Colombia.

1. A faithful translation
-------------------------

The first version was a translation, line by line, of the Ada program.
Its modules followed the Ada packages closely, and it copied Ada's
behaviour exactly, with all its peculiarities: fixed-length strings padded
with blanks, arrays indexed from 1 (or from whatever bound the Ada code
declared), exceptions used for control flow, as Ada did with
`Constraint_Error` and `End_Error`, column-based output as with Ada's
`Text_IO`, and the dictionary kept in sorted files of stems, searched by
binary search through an index of their first two letters.

The goal was output identical, byte for byte, to that of the Ada program,
and the yardstick was the Ada version's own regression tests, whose inputs
include 735 lines of the *Aeneid*.  As a reference it was useful.  But
really it was Ada written in Python: around 10,300 lines in 26 modules,
hard to read and harder to change.

2. The data in XML
------------------

WORDS keeps its data in four text files with fixed columns: DICTLINE.GEN
(the dictionary), INFLECTS.LAT (the endings), UNIQUES.LAT (irregular
forms) and ADDONS.LAT (prefixes, suffixes and enclitics).  I converted
them to XML:

| Original      | Now               | Contents                          |
|---------------|-------------------|-----------------------------------|
| DICTLINE.GEN  | `dictionary.xml`  | 39,335 entries                    |
| INFLECTS.LAT  | `inflections.xml` | 1,797 inflectional endings        |
| UNIQUES.LAT   | `uniques.xml`     | 79 irregular forms                |
| ADDONS.LAT    | `addons.xml`      | prefixes, suffixes and enclitics  |
| (in the code) | `sources.xml`     | the 26 source codes and the dictionaries they stand for |
| (new)         | `gloss.xml`       | the glossing abbreviations of the analyses (Leipzig Glossing Rules) |

The grammatical codes are written as in the original files (`N`, `V`,
`NOM`, `PRES`, the declensions as "2 1" ...), so anyone who knows WORDS
can read an entry.  An XML Schema, `words.xsd`, describes the format, so
an XML editor can check the files as you write.  `words_convert.py`
converts files in the original format to XML, and `words_check.py` reports
mistakes in hand-edited files, with their line numbers.

3. A redesign in idiomatic Python
---------------------------------

With the translation as a reference, I rewrote the program in ordinary
Python.  What had to survive was what WORDS finds for a word; almost all
the rest could go.  The grammatical codes became enumerations, and the
entries, endings and forms became immutable records (dataclasses) that
mirror the XML.  Instead of the sorted files and the binary searches there
are now in-memory dictionaries, so the stems, endings and irregular forms
are looked up directly, with u/v and i/j as the same letter.  The analysis
now returns structured results, which are ordered and trimmed with an
ordinary sort, instead of filling shared arrays, and the settings are
passed explicitly instead of being changed for a moment as a way of
passing arguments.  There is no shared mutable state.

The output got a new, easier-to-read layout, and the command line a modern
one (`argparse`).  What users actually use was kept: the settings files
WORD.MOD and WORD.MDV, in their original format, with the `#` and `!`
dialogues, and the developer modes.  (The output files WORD.OUT, WORD.UNK
and WORD.STA were kept at first, and taken out later.)  The result has
around 6,700 lines, in modules organised by task (see "How it works" in
the README).

Checking the redesign ~~~~~~~~~~~~~~~~~~~~~

I compared the new analyser with the faithful translation on a corpus of
133,671 words: all the stems of the dictionary, forms generated from the
stems and the endings, and the inputs of the regression tests.  For each
word, the results of both versions were reduced to comparable records
(entry, stem, ending, grammatical form, and the affix or spelling trick
used, if any), and then compared.  99.2% of the words gave the same
results.  I reviewed every one of the other differences.  Each was a
deliberate change or a bug in the original that the redesign does not
repeat: stems matched with unrelated entries, results attributed to the
wrong enclitic, malformed Roman numerals accepted, a spelling rule that
could never apply.  They are listed in "Changes from the original program"
in the README.  The searches from English to Latin were checked in the
same way.

4. Tools and refinements
------------------------

On top of this base came the tools.  There is a window for the dictionary
(`words_gui.py`, with Tk, from the standard library), and two dictionary
editors, one in a window (`words_edit_gui.py`) and one in the terminal
(`words_edit.py`), for adding, correcting and deleting entries without
touching the XML.  They explain each code, show the entry as WORDS will
show it, and let you try a word with the edited dictionary before saving.
`dictionary.xml` got an easier layout to read, one element per line, which
the editors and the converter respect.

Startup got faster: the XML is read as a stream, and what is read goes to
a cache, so the program starts in around a quarter of a second.  The
organisation is simple (the programs in one folder, the data in `data/`),
and there is nothing to install apart from Python 3.13 or later.  The code
was updated to Python 3.11 (modern type annotations, f-strings, `match`,
dataclasses with slots), and each program says clearly when the Python
running it is too old.

The dictionary also works full-screen in the terminal (`words_tui.py`,
with `curses`) and in a web browser (`words_web.py`, a small
standard-library web server that, by default, only this computer can
access).  A configuration file, `config.toml`, keeps the settings, the
fonts and the data folder, and all the programs share the same history of
searches.  The analyses can use the abbreviations of the Leipzig Glossing
Rules (`GEN.PL`, `3SG.PRF.ACT.IND`), kept in `gloss.xml`, or be written
out in words.

Each program also has a help guide (`guide.py`): "Help" in the window and
on the web page, F1 in the terminal, `~H` or `--guide` on the command
line.  It explains how to search and how to read the results, including
the codes in brackets after an entry (`[XXXBO]`: age, area, region,
frequency and source) and the abbreviations of the analyses.  Its example,
its tables of codes and its list of abbreviations come directly from the
program and its data (`sources.xml`, `gloss.xml`), so the help cannot go
out of date.

In 2.12 the window and the web page got a better look.  The results are the
same text as in the command line, but each line is shown according to what
it is (the word looked up, an entry, a meaning, a form, a note), which
`layout.py` recognises from the layout of the results, without Tk, so the
online version can use it too.  The first word of an entry is a link, a
double click looks up any word, and the codes in brackets and the analyses
explain themselves when you hover the mouse over them, or tap them on a
phone.  The window also has menus, a find bar and a right-click menu.

Later I found that words with long marks were not understood: each marked
letter split the word, so amīcus was looked up as "am" and "cus".  The
same happened with breves, diaereses and the ligatures æ and œ.  Now,
before the search, the marks and accents are stripped from the line and
the ligatures are written ae and oe (`plain_letters` in `analyzer.py`), so
a text copied from a school edition works without changes.  Typed marks do
not yet help to choose between forms, but since 2.16 the results show the
long vowels themselves (see "8. What came from Collatinus").

The window, the terminal and the command line can also show the entries of
Logeion (logeion.uchicago.edu), the dictionaries of the University of
Chicago, instead of py-words' own ("Search in" in the window, F8 in the
terminal, `--logeion`).  Logeion does not analyse inflected forms, so
py-words analyses each word and asks Logeion for its lemmas, the first of
the principal parts of each entry found (and for the form itself, shown
only if it is a headword of Lewis and Short, like *arma*), and shows first
its own analysis of the word (the entries and the forms, as *dix-ī
1SG.PRF.ACT.IND*), without its meanings; the irregular pronouns, which
have no principal parts here, get their nominatives (*mihi*: *ego*;
*quae*: *qui* and *quis*).  The part that asks Logeion and renders its
entries (`logeion_*.py`) comes from py-logeion; the results are kept in
memory, wrapped to the width of the window or the terminal, and the links
in them to other words look those words up.  A list beside "Search in" (F5
in the terminal, `--dictionary` on the command line) shows only one of
Logeion's dictionaries, or all of them; changing it shows the results
again without asking Logeion.

The windows had to learn the scaling of high-resolution displays twice.  The
AppImage's Tk (8.6) ignores the scaling that the desktop gives to X11
programs (`Xft.dpi`), so its windows came out very small; since 3.11 they
read that scaling themselves.  The RPM's Tk (9) reads it, but it leaves the
sizes of the fonts to fontconfig, and on one of my laptops, at 200%, a rule
in my own fontconfig settings fixed its DPI at 96: the windows were scaled,
and their text was not.  Since 3.24 the windows start fontconfig with the
usual configuration plus one rule that sets the DPI of the desktop.

5. Other languages of the meanings
----------------------------------

WORDS gives its meanings in English.  To show them in other languages
without copying the dictionary, each language has its own file in
`data/languages/` (`es.xml` ...), with the meaning in that language of
each entry, irregular form and affix that it translates.  For this, each
entry, irregular form and affix got an `id`, a number that does not move
when others are added, moved or deleted, so a translation is not lost when
the dictionary changes; the editors keep the ids, and `words_check.py`
checks them.  What a language does not translate is shown in English,
marked `[en]`.

A language file can also translate the rest of the results: the grammar in
words (noun, 2nd declension), the labels, and the notes about spelling
tricks and compound tenses.  These texts are identified by their English,
which can be a pattern (`Word mod {1}/{2}`).  The search from the meanings
to Latin works in the language chosen and ignores the accents ("corazon"
finds "corazón").  You choose the language in all the programs (a list in
the window and on the web page, a key in the terminal, `--language` on the
command line), and the choice is remembered.  The dictionary editors edit
the meanings in English and, if one is chosen, in another language, and
save each one in its own file.

The interface (menus, buttons, messages and help) can also be in Spanish.
Every text in the programs passes through one function, `tr`, which looks
it up by its English in `data/interface/es.xml`; the language of the
interface is a separate setting from the language of the meanings.  A test
makes sure that every text is translated and that every translation is
used.  The Spanish of the interface was also written with the help of
Claude.

The Spanish translation ~~~~~~~~~~~~~~~~~~~~~~~

The whole dictionary was translated into Spanish (`es.xml`) with the help
of Claude, the large language model of Anthropic (the model Claude Opus
5.5, `claude-opus-5-5`), in October 2026, at the request and under the
direction of Nicolas Vaughan: the 39,592 entries, the 79 irregular forms,
the 343 prefixes, suffixes and enclitics, and the texts of the results.

It was made in batches, by meaning, so a meaning shared by several entries
was translated only once.  The conventions were decided at the start.  The
senses and their order were kept (separated by `;`), as were the source
codes and abbreviations (L+S, OLD, Ecc, PASS, GEN ...) and the Latin in
brackets, of which only the English side is translated.  "w/" becomes
"c/", BC and AD become "a. C." and "d. C.", and the measures are metric.
The English is followed closely, even where it is strange, and corrected
only where it is clearly wrong (for example, the capacities of the Hebrew
ephah and omer were exaggerated around thirty times).

A second revision read every translated entry together with its English
and corrected around 260 of them: repeated senses, ambiguous or wrong
words ("de nuevo" for "newly", "librería" for "bookcase"), and spelling
mistakes.  Like any translation of this size, it surely still has some
mistakes; the editors make them easy to correct.

Later the dictionary was compared with two more lists, also with the help
of Claude: the Latin-Spanish basic vocabulary of J. Echave-Sustaeta, which
corrected 321 entries and added 254, and the medieval word-list of R. E.
Latham, which added its medieval senses (2,444 entries), corrected 21
meanings, and added 1,140 missing words and parts of speech and 1,204
spelling variants, all with their Spanish meanings.  After that, 3,060
rare words of Lewis and Short's *A Latin Dictionary* that WORDS did not
have were added from the text of the Perseus Digital Library: their
grammar came from what Lewis and Short gives, each entry was kept only if
the analyzer reads its headword back, and the meanings were revised and
translated into Spanish.  Then, in the same way, 12,918 words and proper
names of the Latin-Spanish dictionary of R. de Miguel and the Marqués de
Morante (1867) were added, with their English meanings translated from the
Spanish.  Last, the Spanish meanings of the entries that De Miguel or
Echave-Sustaeta also have (50,846 of them) were rewritten in those
dictionaries' own words, and some 31,000 more words that the three new
sources still had were added, among them 16,995 medieval words of Latham,
12,000 words and names of De Miguel and 5,400 words and names of Lewis and
Short; the English meanings of the entries Lewis and Short has (30,601)
are now his definitions.  The dictionary now has 93,370 entries.  The
README tells how it was done.

6. Online
---------

After that, the dictionary went online, so it could be used without
installing anything.  It runs on a public server, at
<https://nivaca.pythonanywhere.com/>: the page that `words_web.py` serves,
whose WSGI application is the same program.  The searches are made by the
server, and each visitor keeps their own settings and earlier searches.

Later the Universidad de los Andes asked for two things on that page:
first its logo and legal notice at the foot, and then, in 3.33, its
notice of consent for cookies, from Usercentrics.  The second one needed
more care than the first.  The page has a strict Content-Security-Policy:
only scripts with the nonce of each answer run, and nothing is fetched
from other servers.  So the university's script gets the nonce, and the
policy of the public page lets it reach `*.usercentrics.eu`, and only
there.  I could not read Usercentrics' list of the servers it needs, so
the banner was checked in a real browser before the release.  The local
page keeps no cookies and needs no internet, and it shows no banner.

That check was not enough.  After 3.38 the university wrote again that
the banner did not show, and this time the console of the browser told
why: Usercentrics loads the parts of its script with `new Function`,
which a policy without `'unsafe-eval'` refuses; it then falls back on
`blob:` modules, but these look for its files on my own server, and the
banner never appears.  So the public page now allows `'unsafe-eval'`, the
one exception in its policy (scripts still need the nonce or come from
Usercentrics), and a headless Chrome showed the banner with no error in
the console.

7. A fuzzy search
-----------------

WORDS looks up a word as it was written, with u/v and i/j as the same
letter and with its spelling tricks (medieval spellings, syncope ...), but
a single typo is enough to find nothing.  The fuzzy search, the parameter
`fuzzy_search` (on unless you untick it), solves this: when a word of
three letters or more finds nothing, in either direction, the results for
its near spellings follow.  "amicuss" finds *amicus*, "freind" finds
"friend", and in Spanish "corazn" finds "corazón".

It does not add a search of its own; it runs the normal search on other
spellings, so the analysis of WORDS stays the same.  `fuzzy.edits` makes
the spellings one change away from the word: one letter less, one more,
one different, or two adjacent letters swapped.  For a Latin word of seven
letters this gives around 350, without j and v unless the word has them,
because these are looked up as i and u anyway.

From Latin, each spelling is looked up like any word, and it is kept only if
it is a dictionary word by itself, with stems and endings, irregular forms,
qu- pronouns and tackons, but without prefixes, suffixes or tricks (with
them, almost any string can be read as something).  These searches do not
use the cache, because a few hundred for each unknown word would fill it;
all together they take around ten milliseconds.  To Latin, a spelling is
kept if it is a word in the index of the meanings that finds entries of the
part of speech asked for.  The index keeps its words without capitals or
accents, so each one is written back as its meaning spells it.

The ones kept are ordered by their best entry (the most frequent from
Latin, the best ranked to Latin), and then by how common the mistake is:
first two letters swapped, or a letter doubled or not doubled.  The first
three are shown.  The session, through which all the programs search,
decides when to act: the setting is on, nothing was found, and the word is
neither a capitalised name (when unknown names are ignored) nor one of the
words that the search to Latin never looks for ("the", "la" ...).  The
results of the near spellings come after a note, `(near spellings:
amicus)` or `(near words: friend)`, as if they had been typed.  Words of
one or two letters are left out, because almost all of them are one change
away from another ("is": "as", "if", "in").

It can be turned off in all the programs: with its own box next to
"Meanings in" in the window and on the web page, from the list of
parameters in the `#` dialogue and with F3 in the terminal, or with
`--no-fuzzy` on the command line.

8. What came from Collatinus
----------------------------

Collatinus, by Yves Ouvrard and Philippe Verkerk, is another Latin
lemmatiser, with its own lemmas, inflection models and translations.  It
is under the GPL, so in 2.16 py-words changed from the MIT License to the
GPL (version 3 or later) so that it could take from it.  Its lemmas were
matched with the entries of the dictionary by the citation form, the part
of speech and, for nouns, the genitive and the gender; an entry claimed by
two lemmas was left out.  From this came, for a while, four new languages
of the meanings (French, German, Catalan and Galician); they were taken
out after 3.1, to keep only English and Spanish.

The second thing was the long vowels.  From the lemmas and models of
Collatinus I took the quantities of the stems of 20,297 entries
(`quantities.xml`) and of 731 endings (the attribute `long` in
`inflections.xml`), so the results show amīc-ōrum and am-ābat.  Collatinus
marks the weight of the syllables, for verse, so the marks before two
consonants were left out, except before ns and nf; and an ending was
marked only where nine out of ten of its forms agree.

Last, some ideas were written again in py-words: a more general reading
of the medieval spellings (michi, ecclesie, hystorie), the prodelision
of est (amatust), two words declined together that must agree
(rempublicam), six abbreviations and the form quaesumus.  The README
tells all of it in detail.

9. A user manual
----------------

The README had become long, and it mixes what a user needs with how the
program is made and released.  So in November 2026, after 3.25, I wrote a
user manual, in English and in Spanish (`docs/MANUAL_en.tex`,
`docs/MANUAL_es.tex`, and their PDFs), in LaTeX, with the same layout as the
manuals of my py-pdftools: the same preamble, the same tables, and an index.
It follows the order in which a user meets the program: installing it, the
four programs, searching, reading the results, the languages, Logeion, the
settings, the editors, the keys and the files it keeps.  The tables are the
most useful part: the codes in brackets letter by letter, the abbreviations
of the analyses, Logeion's dictionaries, the options of the command line and
the keys of each program.  Its examples were made by running the program
with an empty configuration, so they are what a new user sees; its pictures
are the screenshots of `docs/img/`.  The TeX ligatures, which the preamble
gives to every font, turned the `--` of the options into a dash in
the typewriter font, so the manuals turn them off for that font.

Then the README and the manual were also written in Medieval Latin
(`README_la.md`, `docs/MANUAL_la.tex`), in the plain prose of a
scholastic treatise and with its spelling (*e* for *ae*, *michi*,
*nichil*).  The vocabulary of computers had to be settled first, in a short
glossary that all the parts followed: *fenestra* for a window, *linea
mandatorum* for the command line, *fasciculus* for a file, *capsula* for
a folder, *articulus* for an entry of the dictionary.  babel's
`medievallatin` gives the manual its hyphenation and its captions.

10. A Latin interface
---------------------

After the Latin documents, the program itself learnt Latin: a third language
of the interface, `data/interface/la.xml`, beside English and Spanish.
Nothing in the code had to change for it, because `tr` reads whatever files
are in `data/interface/`; but its 692 texts had to be written, with the same
Medieval Latin as the documents.  The menus are *Dictionarium*, *Emendatio*,
*Aspectus* and *Auxilium*, the button is *Quere*, and the directions read
*Latine → Anglice*, with the names of the languages as adverbs.  The
placeholders (`{word}`, `%(value)s`) had to stay as they were, which a
script checked; the help screens of the terminal keep their columns; the bar
of keys at the foot of `words_tui.py` could not grow longer than the English
one, so *F7 exscribe* and *F5 sensus*; and the answer to a question is *i*
(*ita*) or *n*, while *y* still works.  There are no Latin meanings, so with
the Latin interface the meanings stay in English or Spanish, and
`tools/screenshots.py`, which sets both languages, now takes English
meanings for a language that has none.  The Latin README and manual were
then changed to name the Latin menus and to show Latin screenshots.

Later, in 3.28, the language of the interface also came into the main window
of each program, as on my web page: its code (EN, ES or LA), which in the
window and on the web page opens the list of the languages.  The web page
has a round button before the moon, made of an HTML `details` element, so it
needs no script; the window has a flat button beside the moon, with a menu;
the terminal version shows the code at the end of its top line.  On the web
page something went wrong: the page's rule for its `details` sections (a
line above, and space around) also applied to the button, which then sat
lower than the moon, under a short line.

11. A package for Debian and Ubuntu
------------------------------------

Since 3.10 there was a signed RPM for Fedora, but nothing for Debian, Ubuntu
and the systems derived from them, where the AppImage was the only choice.
So in 3.27 I added a `.deb` package that installs the same as the RPM: the
program in `/usr/share/py-words`, the `py-words` command, the four menu
entries, the icons and the documentation.  The difficulty was that I build
the releases on Fedora, where `dpkg-deb` is not at hand.  But a `.deb` is a
simple thing: an `ar` archive with a version line and two tar files, one for
the control data and one for the files.  So `packaging/build-deb.py` makes
it with Python's standard library alone, with every file owned by root and
dated to the commit, so that the same commit gives the same package.  It
compiles the modules at installation, as the RPM does at build time, and
removes the compiled files when the package is removed.  The package is not
signed inside, as Debian does not use that; instead it goes with a detached
OpenPGP signature, made with the same key as the RPM, and `tools/release.py`
builds it, signs it and attaches both files to each release.  The first
build failed: git writes the names with letters outside ASCII in quoted form
(`DESCRIPCI\303\223N_es.md`), so the script could not find the Spanish
description, and it now asks git for the names as they are.

12. Installers
--------------

On Windows and macOS, the program still needed a Python installed first,
and then `words_install.py` to put it in the menu; for many users of a
Latin dictionary that is too much.  So in 3.29 I made installers for the
three systems, each with a Python of its own, as the AppImage has.  The
Python comes from python-build-standalone, a project that publishes
Python builds meant to be moved anywhere, with Tk, for every system; one
fixed version is used, and its checksums are written in the script that
makes the installers (`tools/bundle-installer.py`), which checks each
download against them.  A small launcher, `launcher.py`, gives the
`py-words` command with the same commands as the AppImage and the
packages, and adds `py-words uninstall`.  For Windows I used Inno Setup,
which gives a normal setup program: for the user alone or for everyone,
in English or Spanish, with the Start menu, the PATH and an uninstaller.
For macOS the tools of Apple make a `.pkg` with three parts (the
application, the Terminal programs and the command), and for Linux the
installer is a shell script with a tar.gz after it, made with the
standard library, which installs for the user or, as root, for everyone,
and writes its own uninstaller.

The difficulty was that Inno Setup and Apple's tools only run on their own
systems, and I build the releases on Fedora.  So a workflow on GitHub makes
them on Windows and on macOS (on Apple silicon and on Intel), and also there
installs each one, tries it, and removes it again, before adding them to the
release.  The first Linux installer was 85 MB, because those Python builds
keep their debug symbols; the stripped builds that the project also
publishes brought it to 43 MB.  And in trimming that Python of what the
program does not use (the tests, IDLE, pip), I had at first removed its
whole `share` folder, where its curses keeps the descriptions of the
terminals; without them the full-screen terminal version would not start.
As in the packages, the installed dictionary is read-only, so that an update
cannot replace someone's edits.

A third problem appeared only later, on a real Windows computer: Logeion
could not be reached ("self-signed certificate in certificate chain").
Logeion's server sends the whole chain of its certificate, with the root,
SSL.com TLS RSA Root CA 2022, and Windows does not come with that root
installed; it downloads roots like it when its own verifier first needs
them, but the OpenSSL of Python only reads what is already in the store.
The tests on GitHub had not seen it: they try HTTPS with github.com, not
with Logeion.  Since 3.32 the connections to Logeion trust the certificates of
certifi, which the installers bring, as well as those of the system.

13. Every release signed
------------------------

The RPM was signed, and the `.deb` had its signature apart, but the zip,
the AppImage and the installers went out with nothing to show where they
came from, and so did the tag; the RPM, besides, was only made when the
release was asked for it.  Now `tools/release.py` always makes it, and a
release signs everything with the same key: a detached signature for each
file, a list of their SHA-256 sums with its own signature, and the tag,
signed by git.  A signature that nobody checks proves little, so
`tools/sign_release.py` checks each one before anything is published, the
way a user would, in a keyring of its own that holds only the public key
published with the files; a file changed after signing, or a published
key that is not the one that signed, stops the release.  Two things were
particular to this program.  The workflows on GitHub built the AppImage
and the installer for Linux again after the tag was pushed and replaced
the ones attached, and the new builds would not match their signatures;
they now keep the files that are already there.  And the installers for
Windows and macOS are made only on GitHub, after the release, so
`tools/release.py --installers`, which already copied them to Codeberg,
now signs them too, with a list of sums of their own.  The tests sign with
a key made for them, in a folder of their own, never with mine.

In December 2026, after 3.35, I stopped publishing the installers for
Windows and macOS.  Each run of those builds on GitHub took half an hour
or so, GitHub often had no Mac free, so that the release waited for one,
and most versions changed little for those systems.  For some days the
workflow ran only for the versions that needed new installers; then I
left them out of the releases altogether.  The workflow no longer starts
with the tag: I run it by hand, on a branch, only to see that the
installers are still made well, and what it makes stays with the run.
Whoever needs an installer for Windows or macOS makes it on that system,
from the source, with `tools/bundle-installer.py`, as the README
explains; nobody signs it.  So `--installers` went out of
`tools/release.py`, and the signing of the installer for Windows by
SignPath out of the workflow.  The installer for Linux is made here with the
other files, so it still comes with every release, signed.

Two more changes to `tools/release.py` came the same day.  It used tea to
make the release on Codeberg, but tea hung on the TLS handshake, gave its
JSON with broken keys and could not replace a file; the script now talks to
Codeberg's API itself, through `tools/codeberg.py` (taken from py-abbr),
with the same token.  And the RPM went to Copr only at the end, after the
releases were made; now it goes before the tag, and the script waits for
the build, which runs the tests again on each Fedora.  If it fails, nothing
reaches GitHub or Codeberg.

A few days later, still in December 2026, I gave up Codeberg altogether, for
this and my other projects.  py-words is now on GitHub only: the repository
there is the one that is pushed to, and the releases are made only there.
The repository on Codeberg is no longer kept up to date; `tools/release.py`
lost its step for Codeberg and its options for it, and `tools/codeberg.py`
went away.  The F-Droid repository of the Android app stayed on Codeberg's
pages until the end of that month, and then it moved to GitHub too.

14. Collatinus again: the most usual readings first
--------------------------------------------------

In 3.34 I read the code of Collatinus once more, this time for what its
analysis does that py-words did not.  The largest difference was in the
order of the results.  py-words listed the entries of a word in the order
of the dictionary, so suis gave the noun suus (his men) before the
possessive, and amor the verb before the noun; the frequency codes of
WORDS, from A to F, are too coarse to settle such cases.  Collatinus
orders them by counts that Philippe Verkerk made from the Latin texts
lemmatised by the LASLA of Liège, which Dominique Longrée and his team
entrusted to its authors: how often each lemma occurs, and how often
each kind of form (its tags, such as n31 for the accusative singular of a
noun).  I matched its lemmas with our entries as for the long vowels, and
had to add the genitive, the gender or the infinitive to tell homonyms
apart, since otherwise dico, dicare got the uses of dico, dicere, and
the poplar those of the people; 19,722 lemmas found their entries, and
the counts went into a new data file, `frequencies.xml`.  The new module
`usage.py` gives each entry its count times the share of the tags of its
forms, with the weights of Collatinus for the tags that have no gender
or person, and the median of its frequency code to an entry the LASLA
does not count.  The ordering itself had to go into `results.sweep`,
which sorted the forms of each finding by entry and so undid any order
given earlier.  The irregular forms still come first, and the qu-
pronouns keep their order by kind (relative, interrogative ...), which a
test asked for.  The counts are of classical texts, so they help less
with medieval Latin, where a word is often not counted at all.

Smaller things came from the same reading.  Collatinus also reads a
dative or ablative plural in -iis written with one i, as in gaudis and
conubis; py-words did this only for adjectives, and only when the word
was not found otherwise, but gaudis is also Gaudos and conubis co- +
nubis, so the reading was never reached.  It is now tried for every word,
and to keep it from inventing readings (urbis as a form of Urbius, patris
of patrius) it keeps only frequent entries, at least as frequent as the
best plain reading of the word.  Collatinus strips enclitics one after
another, so modoquest is modo + -que + est; py-words now does the same
when est is written -st.  Last, the counts gave a way of checking the
dictionary: of the 2,119 lemmas that occur at least a hundred times in
the texts of the LASLA, nearly all had an entry, but Aeneas (read only as
the adjective aeneus), Caelius and the archaic sanguen were missing, and
were added from Lewis and Short and De Miguel.  None of the code of
Collatinus was copied; I only read it, and wrote these things again in
Python.

15. A tagger, a vocabulary and the stress
-----------------------------------------

The same reading of Collatinus had pointed to three more tools, and in
3.35 I wrote them.  The first was its tagger, which chooses the reading
of each word from the words around it.  Its counts of sequences of three
tags, made from the texts of the LASLA, went into `frequencies.xml` with
the rest, and `tagger.py` follows a sentence from its start to its end,
keeping for each pair of final tags the best sequence so far.  I first
copied the way Collatinus weighs the tags, and it failed on the first
sentence I tried: in *Cum exercitu venit* it kept the conjunction, because
Collatinus shares out the weight of each word only among its own tags, so
that *exercitu*, with a single reading, could not speak against the
choice made for *cum*.  An ordinary hidden Markov model, with the counts
of three, two and one tag mixed and the end of the sentence counted,
chose the preposition, and the conjunction in *Cum venisset, dixit*.  Two
more things were needed.  The qu- pronouns, whose entries have the stem
qu and no principal parts, had no counts, so *qui* came out as the adverb;
they now take those of qui, quis and the compounds whose suffix their
meaning names.  And the tags of Collatinus give no case to a preposition,
so *in* takes the case of the word after it.  The readings that fit the
sentence only move to the top; nothing is hidden, and the parameter
`read_in_context` turns it off.

The second tool lists the vocabulary of a text: its lemmas, the most
frequent first, with their meanings and their forms.  Collatinus shares
an ambiguous form among its lemmas by their counts in the text; with the
tagger at hand, each word simply counts for its first reading, and is
counted as doubtful if it had others.  It is in every program: a menu
item and F5 in the window, a button on the web page, which is also what
the app for Android shows, `-V` on the command line, and a line that
starts with `~V` in any box of the search.

The third marks the stressed vowel, with the rule of the penult, as
Collatinus does (`show_stress`, off by default).  The difficulty was that
py-words does not know the length of every vowel: `quantities.xml` lists
only the stems that have a long vowel, so a stem missing from it may be all
short or may never have been matched.  I count it as short when its entry
was matched with a lemma of Collatinus for the counts, and otherwise mark
nothing; the same for the few endings whose length depends on the word.
Here a small bug taught me something about Python: an empty string is "in"
any string, so a final i after a vowel (diei) was first read as a consonant.

16. Windows in Qt
-----------------

Since the first version the windows had been made with Tk, because it
comes with Python and asks nothing more of the user.  That choice had a
price that grew with each version.  Tk draws its own widgets, plain and
grey; the dark mode needed colours set widget by widget, and some parts
(the check boxes, the scroll bars, the menus on Linux) never followed
them well.  On screens with scaling the Tk 8.6 of the AppImage came out
small, and needed its own code to read the scaling of the desktop.  So in
3.37 I wrote both windows again with Qt, through PySide6.

I first made them beside the old ones, with the same names for their
parts, so that the two could be compared and the tests moved over one by
one; when the new ones did everything the old ones did, they took their
names, and the Tk code was removed.  The modules kept their division:
`gui_theme.py` for the look, `gui_fonts.py` for the fonts,
`gui_results.py` for the results, `gui_settings.py` for the dialogue of
the settings.  The look is Qt's Fusion style with a palette in the
colours of the web page and a short style sheet: rounded fields, the main
button in the accent colour, and the dark mode, which now changes every
open window at once, as Qt repaints each widget with the new palette.
The tick of the check boxes was the one thing the style sheet could not
draw in the dark colours, and it is drawn once by the program as a small
image.  The results are written with a text cursor, not as HTML, so that
the text stays exactly that of the command line, and the styles, links
and explanations are formats on it.  The dictionary is still loaded and
searched in a thread of its own; a small object of Qt passes the results
back to the window, which Tk did with a timer.

Two things needed care.  PySide6, unlike Tk, is not in the standard
library, and I did not want the other programs to depend on it: only the
windows import it, and without it they say what to install and stop.
And the AppImage and the installers had to bring it.  I chose PySide6 6.9
and not the newest version, because its wheels run with glibc 2.28 and
macOS 12, against 2.34 and macOS 14 for 6.12; the tools for developers
that come in the wheels (Designer, lupdate and others, some 80 MB) are
left out, by their exact names, since a pattern like `designer*` would
also have removed QtDesigner on systems whose file names ignore case.
The tests of the windows now run on Qt's "offscreen" platform, so they
need no display, and `tools/screenshots.py` takes the window in the same
way.

The same day, the windows installed by the RPM crashed on my other
computer before showing anything: Python aborted, with no message.  There
pip had once put a PySide6 6.12 in my own folder, `~/.local`, incomplete
but with its shiboken6, and Python, which looks there first, loaded that
shiboken6 under the PySide6 6.11 of Fedora.  The two do not fit, and the
error is a fatal one, which no `except` can catch.  So in 3.38 the RPM
and the .deb start Python with `-s`, without the user's packages, since
everything they need comes from the system; and, run from the folder, the
windows first try PySide6 in a process of their own when there is one in
`~/.local`, and start again with `-s` if only that works.  In the same
version the windows of Tk came back, as a reserve: when PySide6 is not
installed, `words_gui.py` and `words_edit_gui.py` open the older windows
(`words_gui_tk.py`, `words_edit_gui_tk.py` and the modules `tk_*.py`,
taken back from 3.36 with their tests), and say so on the terminal.
The folder also became a project of uv: a `pyproject.toml` and a
`uv.lock`, without a package to build, since the program is a folder of
scripts run from where it is; `uv run words_gui.py` makes an environment
with Python 3.13 and PySide6 and opens the window there, which is the
easiest way to try the windows without touching the system's Python.
Since both kinds of windows were there again, I let them be chosen: the
Settings of the window have "Windows made with", Qt or Tk, kept in
`[appearance]` of `config.toml` and read by `words_gui.py` and
`words_edit_gui.py` when they start.  The moon of the window and the web
page wrote that section whole, with `dark_mode` alone, and would have
erased the choice; now they keep the other keys.

In 3.40 the Flatpak came back.  I had dropped it in 3.17, when it was
one more package to keep for few users; but it is the usual way to
install programs on many Linux systems, and the Qt windows made it much
simpler than before.  The old one built Tcl, Tk and `_tkinter` for the
freedesktop runtime, which has no Tk.  The new one stands on Qt's own
base for PySide6 apps on Flathub (`io.qt.PySide.BaseApp` 6.11) and on the
KDE runtime of the same Qt, whose Python is 3.13; the only module it
builds is py-words, copied as in the RPM.  So it has no Tk, and the
setting of the windows says Tk is not there.  `tools/bundle-flatpak.py`
writes it into `build/release/`, and `tools/release.py` signs and
publishes it with the rest.  The first test on an X display failed
before any window appeared: my session sets `QT_QPA_PLATFORM=wayland`,
and Flatpak passes it into the sandbox; on a real desktop that is right,
and without it Qt chose X11 by itself.

In 3.41 the Flatpak changed its name, so that it can go to Flathub.  It
was `io.github.nivaca.PyWords`, but Flathub takes the last part of an ID
of `io.github` as the name of the repository, as it is, and its checker
(`flatpak-builder-lint`) looked for `github.com/nivaca/pywords`, which
does not exist.  Now it is `io.github.nivaca.py-words`.  Flathub does
not allow renaming an application after it is accepted, so it had to be
done before.  For flatpak the Flatpak of 3.40 is another application,
which has to be uninstalled by hand.

In 3.42 I made the entries of Logeion easier to read.  The renderer
took every line break of an entry as a space, and only `<br>` broke a
line; but the DMLBS sends its entries as XML with
`xml:space="preserve"`, and there the line breaks mean something: each
sense begins on a line of its own, and its quotations on the next.
Shown as one paragraph, an entry of the DMLBS was a wall of text in
which the numbers of the senses were lost.  Now the breaks of an entry
that keeps them are kept.  The senses (`<s1>`) also stand apart, their
definitions in bold, and the quotations (`<q1>`) go below them, indented
and in italics, one group to a line: the letter of a group (b, c ...)
comes before it in the XML, and so does the full stop of the one before,
and both had to be moved into their groups.  Those stops came with two
em spaces (U+2003), which my first test of "only punctuation" did not
take for spaces.  Each article of Du Cange (`<dictScrap>`) became a
paragraph too; its line breaks only wrap the text, and are still
spaces.

In 3.43 the window learnt to wait in the background, as the window of
py-pdftools already did, with the same three settings.  Loading the
dictionary takes a few seconds, and most searches are a single word
looked up in passing; so, if the setting says so, closing the window
only hides it, and py-words stays in the system tray with the dictionary
loaded.  A new start of `words_gui.py` asks first, through a local socket
(in the user's runtime folder, which only the user can reach), whether
py-words is already there; if it is, it hands over its words and ends,
and the window that was waiting shows them.  Then Quit had two meanings,
and I kept both: Dictionary > Quit closes the window and leaves the
program in the tray, unless a second setting says it ends everything;
the tray's own Quit always ends it.  The third setting starts py-words at
login, without a window, as each desktop does it: a file in
`~/.config/autostart` on Linux, the key Run of the registry on Windows, a
launch agent on macOS.  The Flatpak needed two more permissions for
this, the tray of the desktop and that folder.  The windows made with Tk
do not have it.

The same version explains a failure of the web page on PythonAnywhere.
There a search in Logeion always ended with "Tunnel connection failed:
403 Forbidden".  The fault was not in py-words: the free accounts of
PythonAnywhere reach the internet through a proxy that lets only a list
of sites pass, and the address of Logeion's API is not on it.  The copy
of the Universidad de los Andes, on its own server, reaches Logeion
without trouble.  So the page now recognises this refusal and says where
the same search can be made, with a link to that copy.

17. A review of the interface
-----------------------------

For 3.44 I went through the five ways of using py-words (the window, the
windows of Tk, the terminal, the command line and the web page) looking
for what worked in one of them and not in the others, and for what could
go wrong without a word.  The first finding was that the same rules were
written several times.  Where to search, the dictionary of Logeion and
the direction of the search were decided by each interface on its own,
and they did not always agree: Logeion searches only from Latin, but one
interface could still ask it in English.  These rules went into one
module, `choices.py`.  The commands that begin with a tilde (`~V` for the
vocabulary, `~E` for English, and the others) had the same problem: the
command line understood them when typed, but not in a file of words, and
the terminal looked some of them up as Latin.  One reader of them,
`commands.py`, now serves all.  On the web page, each form had written its
hidden fields by hand; one function writes them now.

Then came the failures that left the user with nothing.  The editor of
the dictionary closed even when the save it asked for on closing had
failed, and the changes were lost; now it stays open.  The window, when
loading the dictionary again failed (after a save of the editor, or a
change of settings), was left without one; now it keeps the old
dictionary and says so.  In a very small terminal, a box of help or a
question made the terminal programs crash.  The background mode of 3.43,
on a desktop with no tray, left a program running that nobody could see
or close; now it waits half a minute for a tray to appear (at login it
can come late), and if none comes it ends.  A file of words that could
not be read ended in a traceback of Python, after the few seconds of
loading the dictionary; now it is checked before, in one line.

Logeion was slow for a line of several words, one page after the other,
and could not be stopped.  Now four pages are asked at once, the window
counts them in its status line, its Look up button becomes Stop, and Esc
stops the terminal.  Stopping needed some care: the threads that wait for
Logeion are daemons, so the program can end at once, and the results
shown before stay.  The window also got View > Back and Forward, the keys
of the terminal where they do not clash with its own (F2 the other
direction, F3 the settings, and so on), letters for its menus, different
in each language so that none repeats, and its size kept from one session
to the next.  The terminal took, as the command line, words to look up at
start and the options `-e`, `--logeion` and `--local`; the windows read
their options in one place, `arguments.py`, so `--help` gives their usage
and an unknown option is refused, while `-que` is still a word to look up.

On phones the web page was hard to use with a finger: a form needed a
long press to be looked up, and the buttons were small.  Now one tap is
enough, and the targets are bigger; long results wrap with a hanging
indent, as Logeion's entries already did.  Each page is made ten times
faster, because git was asked for the commit at every page.  A form sent
from a page left open after a restart of the server gave a bare "403
Forbidden"; now it goes back to its search with a message.  Every program
also starts a little faster: Python's garbage collector is paused while
the dictionary is read from its cache, and the reading went from 0.41 to
0.28 seconds.

Two problems with the DMLBS came at the end.  This dictionary files its
verbs under the infinitive, so the page of the lemma `indico` has only
"See: indicare, See: indicere", and that was all py-words showed.  Now a
dictionary that on a page only refers to others is replaced by its
entries on those pages, asked for in parallel.  And the line breaks of
its XML, which I kept in 3.42 to set the senses apart, also cut the
headword in odd places ("[CL]" under "indicare", a comma alone on its
line).  Since the senses and the quotations are already set apart by
their own elements, those breaks are now spaces, as in a browser.

In 3.45 the Help menu of the window got "What's new…", with the
notes of each version, the newest first.  They come from the list
"Version" of the README, the only notes that exist in the three
languages of the interface; but the packages install only the modules
and `data/`, not the READMEs.  So `tools/news.py` copies the three lists
into `data/news/` after the notes of a version are written, and a test
fails when a copy is behind its README.

In 3.46 the AppImage learnt to open on a new Ubuntu.  I had sent it to
the catalog of AppImages (appimage.github.io), whose test runs each one
on the oldest Ubuntu still supported, without network; there it ended
at once with "no Qt platform plugin could be initialized".  Since 6.5, the
plugin of Qt for X11 needs `libxcb-cursor` and seven other small
libraries that many systems do not install, and the AppImage counted on
the system for them; Fedora has them all, so I never saw it.  In a
container like the test's, the AppImage now carries them, from Debian 10
(built for glibc 2.28, like the rest of it), and loads each one only when
the system lacks it, from the `sitecustomize.py` of its Python, before Qt
starts.  `LD_LIBRARY_PATH` would have been simpler, but it passes to the
programs py-words opens, the browser among them, and would put these old
copies before the system's.  The first attempt crashed: `libxkbcommon-x11`
works only with the `libxkbcommon` of its own version, so the two come
together, or both from the system.  The packages are pinned by their
SHA256 sums, and their copyright notices go with them.

The installer for Linux (the `.run`) had the same fault, since it uses
the same wheels of Qt; 3.47 gives it the same libraries and the same
hook, in the `sitecustomize.py` of its own Python.  Trying it, I found
two smaller faults of the installer itself.  Its build said nothing for
forty seconds, and it was easy to run the installer before it was
written; now it names each step.  And when the answer to "Go on?" was
not a yes, or could not be read, the script ended in silence, as if it
had done nothing; now it says why it stops.

18. Wiktionary
--------------

In 3.48 I looked at Wiktionary, which has a Latin dictionary inside its
English edition and a much smaller one inside the Spanish edition, both
under CC BY-SA 4.0, which a program under the GPL 3 can use.  I did not
read the pages one by one: wiktextract, the program of Tatu Ylönen,
extracts every edition into structured data, and kaikki.org publishes
them, the Latin of the English edition in a file of 1.2 GB that holds
also every inflected form.  Kept as it streamed in, without its forms,
it came to some 47,000 lemmas of one word.

The first question was what py-words did not have.  Each lemma went through
the analyser: about 43,000 were read, 2,500 only as another part of speech
(*maga*, a witch, read only as an adjective), and some 3,800 not at all.
Half of these were proper names; of the rest, most are New Latin, many of
them epithets of plants and animals (*maculicollis*, *ohioensis*), some
medieval (*bredum*, a frying pan) and some classical but rare.  The Spanish
edition gave almost nothing new: of its 3,200 lemmas the program read all
but 54, mostly names.  Its value was elsewhere, in its Spanish, written by
people.

To make entries from the English edition, I used what Wiktionary gives of
each word: its declension or conjugation and gender, and the whole table of
its forms.  The stems cannot be read from the headword alone (the genitive
or the perfect decides), so for each word the program built every entry that
its endings allow (*bredum* as a neuter of the second declension, or of the
Greek type in -um ...), and checked each one against the table: the one kept
had to read at least nine in ten of the forms, with the right case and
number, and its headword.  A first run left out most nouns, because their
gender was not in the tags of the senses but in the template of the
headword; reading it there, and guessing it from the ending only when
absent, gave 1,560 words.  The meanings had to be adapted too: Wiktionary
writes the meaning of a relational adjective as the bare name of a place
("Tahiti"), so these became "of Tahiti", and its capitals had to be kept for
peoples (*Japanese*) and dropped for a sentence that begins with one.  Some
records turned out to be a second page of the same word, a misspelling or a
form, with an empty meaning, and they went out; two homographs became one
entry with both meanings.

The regression tests then showed the danger of rare words: *umber*,
Umbrian, made the *umbra* of the Aeneid also an adjective, and *ulter*
gave a new reading to *ultro*.  It was the same problem that the words
of Lewis and Short had had, and it got the same rule: a new word whose
forms are also forms of a frequent word (A to D) stays out.  That took
out 52 words, and left 1,503: 1,046 adjectives, 407 nouns, 43 verbs and 7
adverbs, with the new source code w.  A meaning longer than the 80
letters that `dictionary.xml` allows has its first senses there and
the whole of it in `data/languages/en.xml`, as the definitions of Lewis
and Short have.  Their Spanish meanings were translated from the
English, in four parts, and the doubtful ones read again; this also found
a few English meanings that were wrong ("purple-leafed" for
*prunifolius*, which is plum-leaved).

From the Spanish edition I took meanings only.  An entry whose Spanish
was a translation took the meaning of the Spanish Wiktionary when the
word is the dictionary form of that entry and no other of its part of
speech; this left out the pronouns and particles with many uses, where
Wiktionary gives only one (for *qui* it has only "cualquiera").  265
entries took it, and two of the new words; the results say
"(Wiktionary)" after them.  The dictionary now has 94,876 entries.

19. The entries of one dictionary
---------------------------------

With seven sources in one dictionary, I wanted in 3.49 to see what a
single one of them says: Lewis and Short alone, or De Miguel alone.
Logeion already had such a list beside "Search in"; now, with Local
chosen, the same list gives py-words' own dictionaries.  The data knew
already where each meaning came from, since the language files keep its
source (`source="m"` for De Miguel, `"S"` for Lewis and Short), and the
entries of WORDS are simply the first 39,338, those of the version 2.13,
before any other dictionary came in.  So the new module `dictionaries.py`
needed no new data.

The first version kept every entry and put the meaning of the dictionary
chosen first, also across languages: in English, De Miguel's Spanish
came with "[es]" before it.  It worked, but it mixed the languages, and I
preferred that each dictionary be offered only in the language it wrote
in: in English WORDS, Latham, Lewis and Short and Wiktionary; in Spanish
De Miguel, Echave-Sustaeta and Wiktionary.  When the language changes to
one that the dictionary chosen lacks, the results are those of all of
them, but the choice is kept, and it comes back with its language.

That showed a second problem.  In its own language, most of the meanings
of Lewis and Short, De Miguel and Wiktionary are already the ones shown,
so choosing one of them changed almost nothing.  The choice therefore
became a filter: only the entries of that dictionary, its own words and
those with a meaning taken from it, with its name after the meaning.
With Lewis and Short, *quia* loses its medieval entry.  The irregular
forms, the numerals and the entries of the program itself (*esse*) are
no dictionary's, and they stay.  The first filter said of every other
word "Wiktionary has no entry for quia.", and since Wiktionary gave only
1,503 words and Echave-Sustaeta 168 meanings, a sentence came out made
of these lines.  Now a word that the dictionary does not have at all
shows its usual entries; the filter acts only where it has something to
show.

The choice is made in the list of the window, of the web page (where a
visitor keeps it in a cookie), under the languages of F5 in the
terminal, with `~M` in interactive mode and with `--meanings-from` for
one run, and it is kept for the next start in `[search]`.  The search
from English or Spanish to Latin follows the same rule.

20. No more Flatpak in the releases
-----------------------------------

In 3.50 the Flatpak left the releases, as it did in my other programs on
the same day.  It had come back in 3.40, and each release built it, signed
it and attached it; but it is one more long build for every version, for
a form of the program that few install from a file, while the AppImage,
the installer for Linux, the .deb and the RPM do the same work.  So
`tools/release.py` makes it now only with `--flatpak` (in place of
`--no-flatpak`), and the three READMEs and the three manuals tell how to
make it from the source with `tools/bundle-flatpak.py`; 3.49 has the last
one.  Two new tests check that a release chooses no Flatpak unless it is
asked for one.

21. The documents, read again
-----------------------------

After fifty versions the documents had been written in pieces, each one
when something changed, and it showed.  For 3.51 I read them all from
beginning to end, and the help texts too, in English and in Spanish: I
shortened sentences, settled on one spelling, and took out the English
words that had entered the Spanish text.

What was worth more was to find what was no longer true.  The READMEs said
that the installer for Linux needs glibc 2.17, when since the windows are
of Qt it needs 2.28; they gave the old address of the F-Droid repository,
and described regression tests of settings removed in 3.2; and the manuals
said that there was no repository for Debian.

Testing
-------

The program has unit tests and regression tests (`tests/`), 600 in total,
that run with Python 3.13 (the oldest it supports) and with the latest
Python; `tools/test.py` runs them all at once, each class of tests in a
process of its own, in about two and a half minutes.  The regression tests
run the inputs inherited from the Ada version and compare the output with
expected files already reviewed.  The editors are tested by using them as a
user does, in a terminal and in a window (the windows drawn by Qt off
screen; a program that fills the terminal has up to 60 seconds to quit after
its last key: with every test running at once, the editor fell behind the
keys typed ahead, and 20 seconds were not always enough), and the languages
with a Spanish file of their own.  The online version was tried in a browser
controlled by a script (searches in both directions, the links of the
results, the Back button, dark mode, the Spanish interface, and the settings
that stay after reloading), from a local server and also on the site then
published.  The installers are tried on GitHub, each on its own system, by
installing them, running a search and removing them; the one for Linux is
also built, installed and removed by the tests, with a stand-in for its
Python.  The signing of a release is tested with a key made in the test, and
the order of the results with words whose most usual reading is known (suis,
amor, Aeneas, rosarum), in context (cum before an ablative or a
subjunctive), and the vocabulary and the stress with their own examples.
The background and its tray are tested with a second process that hands its
words to the window, and the refusal of Logeion with a stand-in for it, as
are its references, its progress and its Stop.  The entries of one
dictionary are tested with words whose dictionaries are known (*quia*,
*bredum*, *est*, *hausit*), in both directions and in each language, and in
the window, the terminal and the web page.  The program now has 61 files,
around 24,000 lines (the windows of Tk, kept as a reserve, are some 3,000 of
them).
