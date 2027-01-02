- 3.52:
  - Tres significationes Hispanicae (*ordinatrum*, *ordinatralis*,
    *ordinatraliter*) “computador” dicunt pro “ordenador”.
- 3.51:
  - Documenta et auxilium Anglice et Hispanice recensita sunt, et vetera
    correcta: locus repositorii F-Droid, glibc quam institutor pro Linux
    requirit (2.28), et in manualibus repositorium APT et
    `--meanings-from`.
- 3.50:
  - Editiones iam Flatpak non habent (ultimum in 3.49 est): qui eum
    vult ex fonte facit per `tools/bundle-flatpak.py`, et
    `tools/release.py` eum solum cum `--flatpak` facit.
- 3.49:
  - Inventa possunt solos articulos unius ex dictionariis ostendere ex
    quibus py-words factum est (WORDS, Latham, Lewis et Short et
    Wiktionarium Anglice; De Miguel, Echave-Sustaeta et Wiktionarium
    Hispanice): index iuxta "Quere in" cum Hic, F5 in terminali, `~M` et
    `--meanings-from`.  Verbum quod non habet articulos suos solitos
    ostendit.
- 3.48:
  - 1.503 verba rara, mediei evi et recentia ex Wiktionario Anglico, cum
    significationibus suis (nota fontis w): dictionarium habet 94.876
    articulos.
  - Significationes Hispanice ex Wiktionario Hispanico pro 265 articulis
    quorum Hispanicum sola translatio erat; inventa dicunt
    "(Wiktionary)".
- 3.47:
  - Installator pro Linux (`.run`) fenestram aperit in systematibus sine
    bibliothecis X11 quas Qt requirit, sicut AppImage ab editione 3.46.
  - Eius constructio unumquemque gradum nominat, et installator dicit cur
    desistat cum responsio ad eius interrogationem non est affirmativa.
- 3.46:
  - AppImage aperitur in systematibus sine bibliothecis X11 quas Qt 6.5
    et posteriores requirunt (Ubuntu 22.04 recens installatum caret
    `libxcb-cursor` et septem aliis): eas secum fert, et unamquamque
    adhibet solum si systema ea caret.
- 3.45:
  - Fenestra (Qt et Tk) habet Auxilium > Quid novi…, cum notis cuiusque
    versionis, novissima prima, in lingua interfaciei.
- 3.44:
  - Logeion: quattuor pagine simul petuntur, numero in linea status
    fenestre ostenso, et inquisitio sisti potest (Siste, vel Esc in
    terminali).  DMLBS articulos verborum suorum, que sub infinitivo
    ponit, ostendit loco "See: indicare", et lemmata eius non iam locis
    miris franguntur.
  - Fenestra habet Aspectus > Retro et Porro, claves `words_tui.py` (F2
    ad F9), litteras menuum suorum, et magnitudine ultima aperitur;
    fenestre editoris claves `words_edit.py` habent.
  - Mandata cum `~` in archivis verborum et in `words_tui.py` valent,
    quod etiam verba querenda et `-e`, `--logeion` et `--local` accipit.
  - Pagina interretialis in telephono facilius adhibetur (unus tactus
    formam querit) et decies celerius fit.
  - Si servatio editoris vel dictionarii renovatio deficit, labor non iam
    perditur; terminalia parva et mense sine alveolo programma fractum
    vel occultum non iam relinquunt.
- 3.43:
  - Fenestra in recessu currere potest, cum icone in alveolo systematis,
    et tunc statim aperitur, etiam iterum incepta; Dictionarium > Exi
    fenestram tantum claudere potest, et py-words cum sessione incipere
    potest, in alveolo (tres optiones nove; `--background` et
    `--no-tray`).
  - In PythonAnywhere, ubi Logeion attingi non potest, pagina
    interretialis id dicit et eandem inquisitionem in
    py-words.uniandes.edu.co nectit.
- 3.42:
  - Lemmata Logeion facilius leguntur: DMLBS fines versuum suos servat,
    quisque sensus seorsum et citationes eius infra, introrsum positae,
    singuli greges (a, b, c ...) in singulis versibus; quisque articulus
    Du Cange paragraphus est.
- 3.41:
  - Nomen Flatpak est `io.github.nivaca.py-words` (erat
    `io.github.nivaca.PyWords`), ut Flathub postulat; Flatpak editionis
    3.40 tollitur per `flatpak uninstall --user io.github.nivaca.PyWords`.
- 3.40:
  - Iterum Flatpak (`py-words-v.3.40.flatpak` in editionibus), nunc super
    basim Qt pro PySide6 et ambitum KDE; `tools/bundle-flatpak.py` eum
    facit, et `tools/release.py` signat et edit.
- 3.39:
  - Monitum de crustulis in pagina interretiali publica iterum apparet:
    scriptum eius `'unsafe-eval'` in Content-Security-Policy pagine
    requirit.
- 3.38:
  - Sine PySide6, fenestre aperiuntur in forma sua antiquiore, per Tk
    (`words_gui_tk.py`, `words_edit_gui_tk.py`).
  - PySide6 per pip in `~/.local` institutum fenestras iam non frangit:
    RPM et .deb Python sine fasciculis usoris incipiunt, et ex capsula
    fenestre ita denuo incipiunt cum opus est.
  - Capsula est inceptum uv (`pyproject.toml`, `uv.lock`):
    `uv run words_gui.py` ambitum suum facit, cum PySide6, et fenestram
    aperit.
  - Optiones… in fenestra: "Fenestre facte per" Qt (PySide6) vel Tk,
    pro fenestra et editore, ab initio proximo (`windows` in
    `[appearance]` fasciculi `config.toml`).
- 3.37:
  - Fenestre (dictionarium et editor eius) fiunt per Qt, mediante
    PySide6, loco Tk: eedem fenestre, optiones et claves, aspectu
    nitidiore (campi rotundati, globulus principalis colore pagine
    interretialis, modus obscurus qui omnes fenestras simul mutat). RPM
    et .deb PySide6 requirunt; AppImage et institutores id secum ferunt.
- 3.36:
  - Institutores pro Windows et macOS iam non eduntur: in illo systemate
    ex fonte fiunt, per `tools/bundle-installer.py`, quod eos in
    `build/installers/` scribit.
  - Editiones solum in GitHub sunt, non iam in Codeberg;
    `tools/release.py` RPM primo ad Copr mittit et nihil edit si
    construere non potest.
- 3.35:
  - Lectio in contextu: in linea, lectio cuiusque verbi que cum sententia
    congruit primo loco venit (`tagger.py`, ex seriebus notarum LASLA pro
    Collatino numeratis; parametrum read_in_context).
  - Vocabularium textus: lemmata eius, frequentissima primo loco (`-V`,
    `~V`, "Vocabulary of the words" in fenestra, bulla "Vocabulary" in
    pagina interretiali et in applicatione pro Android).
  - Accentus, in formis notatus cum parametro show_stress.
- 3.34:
  - Lectiones usitatiores primo loco: articuli vocis ordinantur secundum
    quotiens in textibus Latinis LASLA occurrunt, ut Collatinus eos
    numeravit (`data/frequencies.xml`, `usage.py`; vide "De lectionibus
    usitatioribus primo loco").
  - -iis scriptum -is (gaudis, conubis) legitur etiam cum vox aliter
    invenitur; modoquest est modo + -que + est.
  - Aeneas, Caelius et sanguen dictionario addita sunt.
- 3.33:
  - Pagina interretialis publica monitum de consensu crustulorum
    Universitatis de los Andes ostendit (Usercentrics); pagina localis
    sine eo manet.
  - Fasciculi cuiusque editionis in `build/release/` fiunt; in `dist/`
    soli RPM, zip et fons novissimi manent.
- 3.32:
  - Logeion ex institutore pro Windows iam attingitur: conexiones cum eo
    certificatis certifi confidunt necnon eis systematis (Windows radice
    carebat quam servitrum Logeion mittit).
  - Quelibet editio in Zenodo editur (`tools/zenodo.py`), cum toto README
    pro descriptione.
- 3.31:
  - "De py-words in Android", sub "Quomodo programma habeatur": quomodo
    py-words pro Android habeatur (ex editionibus eius, per Obtainium,
    vel ex repositorio eius F-Droid).
  - `tools/release.py` py-words pro Android etiam in
    `../../Android/py-words-android` invenit.
  - Processus qui AppImage et institutores editioni addunt editionem
    exspectant quam `tools/release.py` edit.
- 3.30:
  - Unaqueque editio signata: unusquisque fasciculus editus (zip,
    AppImage, institutores, .deb, RPM) subscriptionem suam OpenPGP
    (`.asc`) habet, cum `SHA256SUMS` et subscriptione eius, et cum clave
    publica; signum versionis etiam signatur.  `tools/release.py`
    unamquamque subscriptionem clave publicata probat antequam aliquid
    edatur.  Vide "Quomodo fasciculus acceptus probetur".
- 3.29:
  - Institutores pro Windows, macOS et Linux, quisque cum proprio Python,
    ita quod nichil aliud requiritur: programma instituendi pro Windows
    (Inno Setup; pro usore vel pro omnibus, tabella Initii, PATH,
    remotor), `.pkg` pro macOS (Apple silicon et Intel; fenestra,
    programmata Terminalis et mandatum `py-words`) et `.run` pro Linux (pro
    usore vel, cum `sudo`, pro omnibus; loci in tabella, mandatum,
    remotor).  Vide "De institutoribus (Windows, macOS, Linux)".
  - `tools/bundle-installer.py` eos facit; processus
    `.github/workflows/installers.yml` eos facit in GitHub, unumquemque in
    systemate suo instituit et probat, et editioni addit.
    `tools/release.py` facit illum pro Linux, et `--installers` ceteros ad
    Codeberg transfert.
- 3.28:
  - Nota lingue interfaciei (EN, ES vel LA) ostenditur in fenestra
    principali cuiusque programmatis, sicut in pagina interretiali
    auctoris: in parte dextra inferiore fenestre, iuxta lunam, et in
    pagina interretiali ut bulla rotunda ante lunam; ictus indicem
    linguarum aperit.  In `words_tui.py` nota est ad dexteram linee
    superioris, et F6 eam mutat.
- 3.27:
  - Fasciculus .deb pro Debian, Ubuntu et eis derivatis
    (`packaging/build-deb.py`), editionibus affixus cum subscriptione sua
    OpenPGP (`.deb.asc`, clave ipsius RPM).  Eadem instituit que RPM, et
    fit sola bibliotheca communi Python, ita ut fieri possit in Fedora.
    Vide "De fasciculo .deb (Debian, Ubuntu)".
  - `tools/release.py` ipsum facit, signat et affigit (`--no-deb` non).
- 3.26:
  - Manuale usuarii in PDF, Latine, Anglice et Hispanice
    (`docs/MANUAL_la.pdf`, `MANUAL_en.pdf`, `MANUAL_es.pdf`, cum fontibus
    suis LaTeX): institutio, quattuor programmata, quomodo inventa
    legantur, Logeion, optiones, editores et claves, cum tabulis notarum,
    abbreviationum, optionum et clavium.  RPM ea instituit.
  - Interfacies etiam Latina mediei evi esse potest ("Latina" in "Lingua
    interfaciei", `--interface la`): tabelle, bulle, nuntii et auxilium.
    Significationes manent Anglice vel Hispanice.
  - Hic liber Latine, `README_la.md`, cum imaginibus Latinis.
- 3.25:
  - `docs/LICENCES.md` (et `docs/LICENCIAS_es.md`, Hispanice) enumerat
    programmata libera quibus py-words utitur, cum licentia uniuscuiusque:
    in quibus currit, codicem quem in se recepit, que AppImage et RPM
    secum ferunt vel requirunt, et instrumenta quibus fit.  RPM utrumque
    instituit.
- 3.24:
  - In pagina visuali magne resolutionis, ad 200% aucta, textus
    fenestrarum augmentum sequitur etiam quando fontconfig DPI figit
    (regula 96 in optionibus fontconfig usuarii eum ad dimidiam
    magnitudinem reducebat cum Tk 9 ipsius RPM).
- 3.23:
  - Dictionarium Logeion est DMLBS, donec aliud eligatur, in omnibus
    programmatibus (antea erant omnia); electio iam facta servatur.
  - In pagina interretiali, "Quere in" offert py-words vel Logeion.
- 3.22:
  - Pagina interretialis etiam articulos Logeion ostendere potest:
    "Quere in" (Local vel Logeion) et, iuxta, dictionarium Logeion,
    sicut in fenestra.  In servitro publico sunt uniuscuiusque
    visitatoris, in crustulis (cookies) eius.  Vide "De Logeion".
- 3.21:
  - Documenta iam non describunt versionem que in navigatro currebat
    (Pyodide), que sublata est: "In interreti" huius README et
    descriptiones in docs/.  Ipsum programma non mutatur.
- 3.20:
  - Requiritur Python 3.13 vel posterior (antea 3.11), sicut in ceteris
    programmatibus auctoris.  AppImage suum Python 3.13 secum fert, et
    omnis Fedora sustentata recentius habet, ita quod soli illi tanguntur
    qui zip cum Python antiquiore currunt.
- 3.19:
  - Documenta et commentarii codicis simplicius et magis proprie
    leguntur, Anglice et Hispanice; programma idem est.  Corriguntur que
    obsoleta erant: nullus iam est situs, versio in navigatro in tempore
    preterito describitur, et probationes (366) cum `tools/test.py`
    currunt.
- 3.18:
  - Cum Logeion, unumquodque verbum primo ostendit analysim suam, sicut
    hoc programma eam dat sed sine significationibus (*dixi*: *dico,
    dicere, dixi, dictus*, *dix-ī 1SG.PRF.ACT.IND*), et deinde articulos
    Logeion.  Unusquisque articulus tantum formam dictionarii et partem
    orationis ostendit, et articuli similes semel veniunt cum omnibus
    formis suis (quattuor ipsius *dico*, octo ipsius *quae*).  Pagina
    propria forme ostenditur tantum si Lewis et Short eam habent
    (*arma*, non *dixi*).
  - Fons, dictionarium Logeion et directio ultimo electa servantur cum
    proxime quodlibet programma incipit (`[logeion]` et `[search]` in
    fasciculo configurationis); `--local`, `--logeion`, `--dictionary` et
    `-e` ea mutant pro una executione.
  - In modo interactivo, `~G` alternat inter Local et Logeion ("~G:
    Local → Logeion") et `~D` dictionarium Logeion eligit; etiam in
    fasciculis operantur.
  - In terminali, inventa longiora quam area visualis in paginatore
    aperiuntur (`less`, vel `$PAGER`), et inventa linee mandatorum et
    ipsius `words_tui.py` sunt colorata (`NO_COLOR` hoc tollit).
  - Situs apud `nicolasvaughan.org/py-words/` sublatus est cum codice suo
    (`pages/`); dictionarium in interreti est apud
    nivaca.pythonanywhere.com.
  - Probationes simul currunt cum `tools/test.py` (circa minutum et
    dimidium loco novem).
- 3.17:
  - Logeion ut fons secundus (vide "De Logeion"): fenestra ("Quere in":
    Local vel Logeion), `words_tui.py` (F8) et linea mandatorum
    (`--logeion`) possunt ostendere, loco articulorum huius dictionarii,
    articulos Logeion pro lemmatibus verborum, que hic primo analysantur
    (Logeion formas flexas non analysat).  Index iuxta "Quere in" (F5 in
    terminali, `--dictionary` in linea mandatorum) unum tantum ex
    dictionariis eius ostendit, vel omnia.  Interim altera directio,
    lingua significationum, inquisitio approximata et editor dictionarii
    colore griseo obscurantur.
  - Flatpak iam non fit, et versio que in navigatro currebat sublata
    est, cum codice suo (`pages/index.html`, `pages/app.js`,
    `pages/build.py --browser`).
  - Probationes fenestrarum in area visuali virtuali propria currunt
    (Xvfb), sine `xvfb-run` et extra conspectum.
  - Indices ipsius `words_tui.py` (F5, F6) totum titulum suum ostendunt.
- 3.16:
  - Textus selectus in inventis fenestre legi potest: pingebatur in
    coloribus inventorum (lemma, in modo claro, eodem colore quo selectio),
    et ubi inventa non erant in foco, album in griseo claro.  Nunc est
    album in colore selectionis, in utroque aspectu.
- 3.15:
  - Fenestra habet tabellam Emendatio, cum Excide, Transcribe et Insere
    (Ctrl et X, C, V), pro capsa inquisitionis et capsa "Find in results",
    vel ad textum in inventis selectum copiandum.
  - In terminali, F7 omnia inventa copiat, sicut sunt (non ad latitudinem
    aree visualis precisa), per programma tabule communis systematis
    (wl-copy, xclip, xsel, pbcopy, clip) vel aliter per ipsum terminale.
    Quando claves in ultima linea non capiuntur (sicut in 80 columnis),
    ille inter F5 et F10 omittuntur, ita quod F1 (auxilium, quod omnes
    enumerat) et F10 (exire) semper videantur.
  - Programma est etiam Flatpak, unus fasciculus editionibus 3.15 et 3.16
    adiunctus (post eas iam non fit).
  - Versio que in navigatro currebat (Pyodide) iam non publicatur: eius
    inscriptio etiam ad servitrum dirigit, et `pages/build.py` eam
    construit tantum cum `--browser`.
- 3.14:
  - Interfacies terminalis in AppImage incipit.  Python in AppImage non
    poterat legere quomodo pleraque terminalia se describunt (illa cum
    256 coloribus, sicut in Fedora et Debian 12 et posterioribus), et
    `tui` statim cessabat cum "setupterm: could not find terminal".
    AppImage nunc illas descriptiones fert in forma quam legere potest.
- 3.13:
  - Articulus semel pro unoquoque verbo ostenditur, cum omnibus formis
    suis sub eo.  Forme proprie verbi et participia eius sub duobus
    exemplaribus articuli veniebant (*concito*: *concio* et *concieo* bis
    unumquodque), et similiter articuli WORDS qui idem ostendunt: *qui*
    unum habet pro unoquoque genere et numero (*quae* unumquodque
    pronomen usque ad ter ostendebat), et forma irregularis unum pro
    unoquoque casu (*eadem*).
- 3.12:
  - Articuli eiusdem verbi qui easdem formas habent, sicut verbum WORDS
    et sensus eius medievalis ex Latham (*subsisto*, *cura*), illas
    formas semel ostendunt, post ultimum eorum, sicut WORDS faciebat,
    loco post unumquemque.
  - 114 articuli Anglice ostendebant eandem definitionem Lewis et Short
    quam alius articulus eiusdem verbi (*subsisto*, *agmen*): nunc solus
    articulus ad quem pertinet eam habet, et ceteri iterum suas proprias
    significationes habent (vide "De significationibus Hispanicis").
- 3.11:
  - In pagina visuali magne resolutionis cum scriptorio aucto (verbi
    gratia ad 200% in Plasma), fenestre ipsius AppImage valde parve
    exibant: Tk eius (8.6) ignorabat augmentum quod scriptorium
    programmatibus X11 dat (`Xft.dpi`).  Nunc fenestre id legunt, et
    textus earum et magnitudo cum eo crescunt.  (RPM, cum Tk 9 systematis,
    iam recte se habebat.)
  - `tools/release.py --rpm` etiam RPM signatum ad Copr mittit
    (`--no-copr` hoc omittit).
- 3.10:
  - Fasciculus RPM pro Fedora (`packaging/`), signatus, editionibus
    adiunctus cum clave sua publica: instituit programma in
    `/usr/share/py-words`, mandatum `py-words` (cum mandatis ipsius
    AppImage), quattuor loca in tabella et iconem.  Vide "De fasciculo RPM
    (Fedora)".
  - Pagina interretialis finitur cum signo Universitatis de los Andes
    (Facultatis Artium et Humanitatum) et eius nota legali.
  - Inscriptio pristina situs, <https://nicolasvaughan.org/py-words/>,
    ad <https://nivaca.pythonanywhere.com/> cum inquisitione dirigit;
    versio que in navigatro currit nunc est in `browser/`.  Vide "In
    interreti".
- 3.9:
  - `words_web.py` omnibus servire potest: `public_app()` (applicatio WSGI
    pro servitro interretiali, sicut PythonAnywhere) et `--public`
    servant optiones, linguas, modum obscurum et inquisitiones priores
    uniuscuiusque visitatoris in crustulis navigatri eius, et nichil in
    servitro servant.  Sine crustulis, pagina linguam navigatri sequitur.
    Vide "In interreti".
- 3.8:
  - In fenestra, mutatio lingue interfaciei iam non relinquit partes
    fenestre prius constructas ligatas mutationibus aspectus et typorum
    litterarum, que post unamquamque mutationem errores dabant.
  - Si fasciculus lingue interfaciei vitiosus est, fenestra manet in
    lingua in qua erat et dicit quare in linea status (antea Anglice
    procedebat sine verbo).
- 3.7:
  - `words_install.py --uninstall` in Linux removet tantum loca
    `.desktop` et icones (`py-words.png` et `.svg`, in omni magnitudine
    que instituta est, etiam ea quam programma iam non habet), et nichil
    aliud.
  - `icons/linux/uninstall.sh` eadem removet: quattuor loca et icones,
    per nomina eorum exacta.
  - Tituli, pagina interretialis et loca in tabella dicunt "A Latin
    Dictionary" (Hispanice, "Un diccionario de latín").
- 3.6:
  - `words_install.py --only-gui` solum locum fenestre addit (et alia tria
    removet, si iam aderant); `--uninstall` loca removet, sicut antea.
  - Scripta que zip et AppImage faciunt nunc sunt in `tools/`:
    `tools/bundle-zip.py` et `tools/bundle-appimage.py`.
  - `tools/icons.py` omnes icones in `icons/` facit ex
    `icons/py-words.svg`, cum Inkscape et Pillow.
- 3.5:
  - AppImage pro Linux: unus fasciculus, cum Python suo proprio (cum Tk),
    qui sine ulla institutione currit.  Fenestram aperit, et primum
    argumentum aliud programma eligit (`cli`, `tui`, `web`, `edit`
    ...).  Vide "De AppImage (Linux)".
  - `bundle-appimage.py` eam facit, et cursus operis
    (`.github/workflows/appimage.yml`) eam in GitHub facit et editioni
    uniuscuiusque signi (tag) impulsi addit.
  - `bundle-zip.py` zip in `dist/` scribit (si opus est, factam), nisi
    `-o` aliam capsulam det, et `dist/` ex eo omittit;
    `bundle-appimage.py` etiam AppImage ibi scribit.
  - Dictionarium emendari non potest ubi in capsula datorum eius scribi
    non potest, sicut in AppImage: "Emenda dictionarium…" colore griseo
    obscuratur, et editores dicunt quare, loco deficiendi quando servant.
  - Versio programmatis ostenditur in titulo fenestre et editorum, et in
    initio modi interactivi (versio terminalis et pagina interretialis
    eam iam ostendebant).
  - `tools/release.py` editionem in GitHub et Codeberg facit.
- 3.4:
  - Cum orthographiis medievalibus, e verbi quod invenitur etiam ae vel
    oe esse potest: queruntur dat queror, et etiam quaeruntur, ipsius
    quaero (et celum caelum et coelum).  Soli articuli frequentes
    adduntur, et non pro e finali, ita quod esse, bene vel ille nichil
    amplius dant.
  - Fenestre melius apparent: in Linux, modus clarus habet colores
    pagine interretialis (erat thema griseum simplex ipsius Tk; Windows et
    macOS sua retinent), et in utroque modo "Quere" est in colore
    accentus, capse notandi notam habent, bulla modi obscuri marginem non
    habet, inventa plus spatii habent et inter lineas, et instrumenta
    equalius distant.
  - Fenestra querit verba data in linea mandatorum sua
    (`python3 words_gui.py perspicio`; cum `-e`, in Latinum).
- 3.3:
  - "De programmate" (in fenestra, terminali, pagina interretiali, `~A` et
    `--version`) dat commissionem (commit) ex qua programma venit, et
    inscriptionem illius commissionis in GitHub; in fenestra et pagina
    interretiali est nexus cum hash brevi.  Zip et situs interretialis id
    ferunt in fasciculo `COMMIT` (facto per `bundle-zip.py` et
    `pages/build.py`); exemplar repositorii git interrogat.
  - Tabella Help fenestre habet "Pagina interretialis", que paginam proiecti in
    GitHub aperit.
  - Hoc README presentat krunner-py-words, adiutorium separatum quod
    dictionarium in KRunner ponit (vide "In KRunner (KDE Plasma)").
  - Quedam verba eandem significationem bis ostendebant (*diligo*,
    *abnego*, *os*): definitio De Miguel vel Lewis et Short data erat
    omni articulo cum eisdem radicibus.  Nunc solus articulus ad quem
    pertinet eam habet, et 1.935 significationes Hispanice et 1.040
    Anglice iterum sunt articulorum propriorum (vide "De significationibus
    Hispanicis").
  - In inquisitione in Latinum, significationes iam non ostendunt
    lineolas (|) quibus WORDS sensus ulteriores verbi notat.
  - Documenta, "De programmate", auxilium et `--help` dicunt quod WORDS fuit
    punctum initii, quod codex et data eius denuo designata sunt, et quod
    py-words nunc includit novum dictionarium Anglicum (Lewis et Short) et
    duo nova Hispanica (Echave-Sustaeta et De Miguel).
- 3.2:
  - Dictionarium nunc habet 93.370 articulos.  Lewis et Short dederunt
    6.653 verba rara et 1.783 nomina, *Nuevo diccionario latino-español
    etimológico* (1867) R. de Miguel 25.149 verba et nomina, et Latham
    16.995 alia verba medievalia (vide "De significationibus
    Hispanicis").
  - Significationes Hispanice veniunt ex De Miguel (50.678, definitiones
    eius integre, in orthographia eius) et ex Echave-Sustaeta (168) ubi
    verbum habent; cetere 42.515 sunt translationes.  In
    `data/languages/es.xml` talis significatio fontem suum fert
    (`source="m"`), et inventa id dicunt post significationem: "(De
    Miguel)".
  - Significationes Anglice veniunt ex Lewis et Short (31.755, definitiones
    eorum ex glossis eorum facte) ubi verbum et sensum habent; cetere
    sunt WORDS.  Sunt in `data/languages/en.xml` (`source="S"`), et
    inventa post eas dicunt "(Lewis and Short)".
  - Sole lingua Anglica et Hispanica manent ut lingue significationum;
    significationes Gallice, Theotonice, Catalanice et Gallaice ex
    Collatino sublate sunt.
  - Sunt 18 optiones loco 33, in tribus gregibus (vide "De optionibus et
    fasciculis"): quedam unum facte sunt, quedam nunc semper agunt, alie
    nomina clariora acceperunt.  Glosse exemplares Anglice
    (show_examples), unknowns_only et word_list_check sublata sunt.
    Fasciculi configurationis cum nominibus antiquis adhuc leguntur.
  - Variabiles ambitus nunc sunt `$PY_WORDS_DATADIR`,
    `$PY_WORDS_CONFIG`, `$PY_WORDS_HISTORY` et `$PY_WORDS_CACHE`;
    antique `$WHITAKERS_WORDS_...` adhuc operantur.
  - In pagina interretiali, nexus ad nicolasvaughan.org est sub nomine
    programmatis, a sinistra.
- 3.1:
  - Versio in interreti incipit cum virga onerationis.  Tractio ipsius
    `py-words.zip` eam per bytes suos movet, et cetera stadia (onerare
    Python, explicare, dictionarium legere) per tempus quod in ultima
    visitatione in illo navigatro duraverunt; dum Python dictionarium
    legit, virga per transitionem CSS movetur, quam navigatrum animat
    etiam quando pagina occupata est.  Post novam versionem, quando cella
    denuo fit, tempus longius illius prime lectionis expectat.
  - Zip in interreti minor est (3,2 MB loco 4,4): significationes Gallice,
    Theotonice, Catalanice et Gallaice trahuntur tantum prima vice qua
    lingua earum eligitur.  Zip retinet tantum initium horum
    fasciculorum, cum nominibus eorum pro indice "Significationes"
    (`pages/build.py`; nova probatio examinat quod scribit).
- 3.0:
  - Novus numerus primus notat, cum his mutationibus, illas versionis
    2.16: GNU General Public License et data Collatini.
  - Programma nunc dicit unde dictionarium eius veniat: WORDS, Guillelmi
    Whitaker; *Revised Medieval Latin Word-List* R. E. Latham; *Lengua
    latina. Vocabulario básico* J. Echave-Sustaeta; et Collatinus, Yvonis
    Ouvrard et Philippi Verkerk.  Hi fontes, et GNU General Public License
    (versio 3 vel posterior), sunt in "De programmate" (in fenestra,
    terminali, pagina interretiali, `~A` et `--version`), in nova ultima
    parte auxilii, "Fontes et licentia", in nova parte "Fontes" huius
    README, et in initio descriptionum in `docs/`.
  - Dictionaria et persone quibus Collatinus gratias agit pro lexico et
    translationibus suis hic quoque gratias accipiunt: dictionaria
    Gaffiot, Jeanneau, Du Cange et Lewis et Short, extensio lexici
    Philippi Verkerk, LASLA Leodiensis, Pede Certo, Jean-Paul Woitrain,
    José Luis Redrejo et Philipp Roelli (vide "Fontes").  Fasciculi ex
    Collatino sumpti (`fr.xml`, `de.xml`, `ca.xml`, `gl.xml`,
    `quantities.xml`) eos in primo commentario suo nominant.
  - Modus obscurus nunc eligitur luna (☾), que sol (☀) fit dum fenestra
    vel pagina obscura est, loco capse "Modus obscurus".  Imaginibus non
    indiget: sunt due littere quas typi litterarum usitati habent.
  - Bulla "Usual settings" optionum nunc est "Optiones primitive", et eius
    questio de valoribus prestitutis querit.
- 2.16:
  - py-words nunc distribuitur sub GNU General Public License, versione 3
    vel posteriore (usque ad 2.15, MIT License), ita quod codicem et data
    ex Collatino, Yvonis Ouvrard et Philippi Verkerk, sumere possit (vide
    "De licentia").
  - Significationes etiam Gallice, Theotonice, Catalanice et Gallaice esse
    possunt (`--language fr`, vel index "Significationes"), sumpte ex
    lemmatibus Collatini: 23.044 articuli Gallice, 6.301 Theotonice, 7.624
    Catalanice et 7.699 Gallaice; reliquum Anglice ostenditur (vide "The
    meanings from Collatinus").
  - Forme vocales longas suas ostendunt, in radice et in terminatione
    (amīc-ōrum, am-ābat, ros-ā), ex lemmatibus et exemplaribus Collatini;
    parametrum show_long_vowels eas occultat (vide "De vocalibus
    longis").  Novus fasciculus `data/quantities.xml` radices habet, et
    terminationes habent attributum `long` in `data/inflections.xml`.
  - Orthographie medievales modo generaliore agnoscuntur (michi,
    ecclesie, hystorie), prodelisio ipsius est intelligitur (amatust,
    bonumst), et duo verba simul declinata (rempublicam) solas formas
    concordantes dant.  Sex abbreviationes (Agr., Kalen. ...) et forma
    quaesumus addite sunt: dictionarium nunc habet 44.386 articulos.
  - Optiones que fasciculos WORD.OUT, WORD.UNK et WORD.STA scribebant
    sublate sunt, cum fasciculis (have_output_file, write_output_to_file,
    write_unknowns_to_file, have_statistics_file, write_statistics_file
    et include_unknown_context).  Ad inventa in fasciculo servanda est
    `-o FILE`; fasciculus configurationis qui has optiones adhuc habet
    sine querela legitur.
- 2.15:
  - Dictionarium comparatum est cum indice verborum medievalium R. E.
    Latham, et nunc habet 44.380 articulos (39.846 antea), omnes cum
    significationibus suis Hispanicis (vide "De significationibus
    Hispanicis").  Dedit 2.444 sensus medievales verborum que
    dictionarium habebat, 21 significationes correctas, 1.140 nova verba
    et partes orationis, et 1.204 variationes orthographie.  Hi articuli
    notam fontis M, Latham, habent.
- 2.14:
  - Dictionarium comparatum est cum vocabulario fundamentali Latino-
    Hispanico J. Echave-Sustaeta: 321 articuli correcti sunt et 254
    additi, Anglice et Hispanice (vide "De significationibus
    Hispanicis").
  - Articulus nunc plures fontes habere potest (`source="O M"`), et note
    eos cum "+" ostendunt (`[XXXCO+M]`); editores dictionarii habent
    campum "alii fontes" pro eis, et `words_check.py` unumquemque
    examinat.  Nova nota fontis A est Echave-Sustaeta.
  - Tabelle fenestre (virga tabellarum, tabelle eius et tabella clici
    dextri) nunc etiam modum obscurum sequuntur.
  - `tools/screenshots.py` imagines huius README facit.
- 2.13:
  - Textus Hispanici programmatum et ipsius README usuarium alloquuntur
    cum "usted" et non cum "tú" (verbi gratia "Escriba una palabra… y
    pulse Intro", "Haga doble clic", "Pruebe, por ejemplo:").
- 2.12:
  - Fenestra facilior est ad legendum et utendum.  Inventa sunt idem
    textus, sed oculis clarius disposita: verbum quesitum maius est,
    forma dictionarii in litteris crassis, et note, forme et annotationes
    alios colores habent, etiam in modo obscuro.  Clicus in primo verbo
    articuli id querit, et similiter duplex clicus in quolibet verbo
    (verbum significationum in Latino queritur, et arm-a querit arma).
    Si murem super notas inter uncos vel super analysim (GEN.PL) tenes,
    parva capsa explicat quid significent.  Est tabella clici dextri
    (Copy, Look up), et Ctrl et F textum in inventis invenit.
  - Fenestra nunc tres tabellas habet, Dictionary, View et Help, loco
    quattuor bullarum quas habebat, et ante primam inquisitionem
    quedam exempla ad clicandum ostendit.
  - Pagina interretialis (etiam versio in interreti) eadem habet:
    colores, explicationes notarum et analysium (etiam tactu, in
    telephono), duplicem clicum et exempla.
  - Fenestra et pagina nunc sumunt quid sit unaqueque linea inventorum ex
    `layout.py`, quod Tk non indiget.
  - Pagina interretialis habet parvum nexum ad paginam meam
    (nicolasvaughan.org) in summo a dextra; in nova tabula aperitur, ita
    quod dictionarium apertum maneat.
  - Hispanice, bulle ad typos litterarum et optiones usitatas redeundum
    nunc dicunt "Fuentes por defecto" et "Ajustes por defecto".
  - Monitio Python cum `words_web.py` incipit (`"\p" is an invalid
    escape sequence`) correcta est.
- 2.11:
  - Verba cum notis longitudinis scripta nunc recte leguntur.  Antea
    unaqueque littera notata verbum in partes dividebat: amīcus querebatur
    ut "am" et "cus", et idem accidebat cum brevibus (ămīcŭs), diaeresibus
    (poëta) et ligaturis æ et œ (cælum).  Nunc note ante inquisitionem
    tolluntur, et æ et œ scribuntur ae et oe, ita quod amīcus est amicus
    et cælum est caelum, in omnibus programmatibus.  Dictionarium
    longitudinem vocalium non registrat, ita quod rosā omnes lectiones
    ipsius rosa ostendit, sicut antea.  Vide "Quomodo operetur".
  - Auxilium iam non dicit verba sine notis longitudinis esse scribenda.
- 2.10:
  - "Inquisitio approximata" iam non est in Settings: nunc est in area
    principali fenestre et pagine interretialis, ut capsa iuxta
    "Significationes".  Quando eam notas vel denotas, inquisitio denuo fit.
    In `words_tui.py` (F3) et in linea mandatorum interactiva (`#`) adhuc
    inter optiones est.
- 2.9:
  - Versio in interreti citius incipit.  Programma nunc trahitur eodem
    tempore quo Python, et cella dictionarii in navigatro servatur
    (IndexedDB), ita quod sola prima visitatio, et prima post novam
    versionem, XML legunt.  Sequentes visitationes durant circa 1,4
    secunda loco 2,1, et prima usque ad 2 secunda minus.  Vide "In
    interreti" et "Quomodo operetur".
- 2.8:
  - Liber auxilii in unoquoque programmate ("Auxilium" et F1 in fenestra,
    "Auxilium" in pede pagine interretialis, F1 in `words_tui.py`, `~H` et
    `--guide` in linea mandatorum), de modo querendi et inventa legendi,
    una cum eo quod note inter uncos significant (`[XXXBO]`) et
    abbreviationibus analysium.  Vide "De auxilio" et "De notis inter
    uncos".
  - Documenta README nunc notas inter uncos explicant, et iam non dicunt
    notas apparere tantum cum show_dictionary_codes (quod utique agit).
- 2.7:
  - Inquisitio approximata: quando verbum trium litterarum vel plurium
    nichil invenit, ex Latino vel in Latinum, inventa trium orthographiarum
    vicinarum ad summum post id veniunt ("amicuss" invenit *amicus*,
    "freind" invenit "friend").  Est parametrum `fuzzy_search`, agens nisi
    id denotes ("Inquisitio approximata" in Settings, `--no-fuzzy` in linea
    mandatorum).  Vide "De inquisitione approximata", et "Quomodo operetur"
    pro singulis.
  - `bundle-zip.py` etiam omittit `local-only/` et `TAGS` editoris.
- 2.6:
  - Versio in interreti novam versionem in proxima visitatione capit:
    navigatrum nunc servitrum interrogat an exemplar suum programmatis
    sit recens, et iam non id retinet usque ad 10 minuta.
- 2.5:
  - Dictionarium est in interreti, apud <https://nicolasvaughan.org/py-words/>.
    Cursus operis (`.github/workflows/pages.yml`) probationes currit,
    situm construit et in GitHub Pages publicat ad unumquemque impulsum
    in `main`.
  - Versio in interreti ex capsula in servitro operatur (sicut in GitHub
    Pages), et inscriptio eius ad paginam initialem una cum pagina
    redit.
  - `bundle-zip.py` situm constructum (`site/`) omittit.
  - Documenta versionem in interreti describunt ("In interreti",
    "Quomodo operetur", et descriptiones in `docs/`).
- 2.4:
  - Prima versio que in navigatro operatur, sine servitro (gratia
    Pyodide): `python3 pages/build.py` situm staticum in `site/` scribit,
    quem quodlibet servitrum interretiale hospitari potest (GitHub Pages
    ...).
- 2.3:
  - Imagines fenestrarum README Hispanici programmata Hispanice
    ostendunt.
- 2.2:
  - Modus obscurus pro fenestris et pro pagina interretiali: capsa "Dark
    mode" in fenestra (infra a dextra) et in pagina (iuxta "Meanings
    in"), cum una optione in fasciculo configurationis servata.
  - Quando lingua interfaciei mutatur, etiam lingua significationum
    mutatur, si dictionarium eam habet; nuntius in initio cum ea mutatur.
  - `bundle-zip.py` zip distributionis facit, `py-words-v.VERSION.zip`.
  - Fenestra tam lata est quam bulle eius requirunt, ita quod nulla
    preciditur cum typis magnis; "Significationes" est sub directione (Latin
    → English ...).
  - Imagines quattuor programmatum in documentis README.
- 2.1:
  - Dictionarium integrum Hispanice: significationes omnis articuli,
    forme irregularis et affixi, ex Anglico translate cum auxilio Claude
    (Claude Opus 5.5, Anthropic; vide "De significationibus Hispanicis").
  - Lingua etiam reliquum inventorum transferre potest (grammaticam
    verbis, titulos, annotationes de artificiis et temporibus compositis),
    cum `<text>`; lingua Hispanica id facit.
  - Interfacies Hispanice esse potest: tabelle, bulle, nuntii et
    auxilium omnium programmatum, optiones, editores et examinator
    ("Lingua interfaciei" in Settings fenestre et pagine
    interretialis, F6 in `words_tui.py`, dialogus `#` vel `--interface` in
    `words.py`, vel optio `interface`, in fasciculo configurationis
    servata).  Translationes sunt in `data/interface/es.xml`.
  - Editores dictionarii etiam significationes in lingua alia quam
    Anglica emendant ("Significationes" in fenestra, F7 vel `--language` in
    terminali), et eas in fasciculum eius servant; deletio articuli
    significationes eius ex fasciculis linguarum removet.
  - Note auctorum iam non ostenduntur cum programmata incipiunt, sed
    tantum cum eas petis ("De programmate", F1 in `words_tui.py`, `~A`,
    `--version`).
  - `words.py`: `~A` in modo interactivo notas auctorum ostendit; Ctrl-C
    sistit quod programma agit loco id finiendi.
  - Bulla "Typi litterarum…" fenestre est in dialogo Settings eius.
  - Programma quod optionem servat iam non reponit ceteras sicut erant
    quando incepit (forte aliud programma eas mutavit).
  - README Hispanice: `README_es.md`.
- 2.0:
  - Significationes in linguis aliis quam Anglica esse possunt: unus
    fasciculus pro unaquaque lingua in `data/languages/` (`es.xml` ...),
    cum significationibus quas transfert; quod omittit Anglice
    ostenditur, notatum `[en]`.  `en.xml` habet indices verborum
    Anglicorum inquisitionis in Latinum et significationes numeralium,
    que antea erant in programmate.
  - Linguam eligis indice "Significationes" in fenestra et in pagina
    interretiali, F5 in `words_tui.py`, vel `--language` (et
    `--languages` eas enumerat) in `words.py`; in fasciculo
    configurationis servatur.  Inquisitio in Latinum ex lingua electa
    procedit, et verba sine accentibus invenit ("corazon": "corazón").
  - Unusquisque articulus, forma irregularis et affixum habet `id`, quod
    non mutatur quando alia adduntur vel moventur; translationes eo
    utuntur.  Editores ids servant, et `words_check.py` ea et fasciculos
    linguarum examinat.
  - `words_tui.py`: F1 iterum omnes claves ostendit.
- 1.8:
  - `words_web.py`: dictionarium in navigatro interretiali, ex parvo
    servitro interretiali in hoc computatro (cum sola bibliotheca
    usitata Python): capsa inquisitionis cum historia inquisitionum,
    ambe lingue, nexus ex unoquoque articulo ad propriam inquisitionem
    eius, et omnes optiones.  `words_install.py` locum in tabella pro eo
    addit.
  - Analysis scribitur in Python communi, sine structuris quas ex
    programmate Ada retinebat; inventa eadem sunt.
- 1.7:
  - `words_tui.py`: dictionarium in terminali, in tota area visuali, cum
    linea ad querendum et historia eius, inventis que volvuntur, et
    clavibus pro lingua (F2), optionibus (F3), editore dictionarii (F4)
    et ad historiam delendam (F9).  `words_install.py` locum in tabella
    pro eo addit.
- 1.6:
  - Inquisitiones inter sessiones memorantur, et linea mandatorum (Up et
    Down in modo interactivo) et fenestra (index capse ubi verba scribis)
    eas communicant.  `--clear-history`, vel "Dele historiam" in Settings
    fenestre, eas obliviscitur.
  - Optiones fenestre (Trim output, Examples ...) sunt tantum in dialogo
    Settings, qui omnes habet.
- 1.5:
  - Fenestra habet dialogum "Optiones…" cum omnibus parametris et modis
    elaboratoris linee mandatorum, unumquodque cum eo quod facit;
    mutationes statim applicantur et in fasciculo configurationis
    servantur.
  - Novum parametrum `use_glosses` (per se agens) eligit inter
    abbreviationes glossarum et verba in analysibus: "Glossis uti" in
    Settings fenestre, dialogus `#` vel `--glosses` / `--no-glosses` in
    linea mandatorum.
- 1.4:
  - Analyses formarum scribuntur abbreviationibus glossarum, sicut in
    Leipzig Glossing Rules: `GEN.PL` (antea, "genitive plural"),
    `2SG.PRF.ACT.IND` (antea, "2nd person singular perfect active
    indicative").  Abbreviationes servantur in `data/gloss.xml`, et
    `words_check.py` eum examinat; sine illo fasciculo analyses sunt
    verbis.
- 1.3:
  - Correcte sunt forme dictionarii numeralium cum una tantum radice:
    *centensimus, centensima, centensimum* (antea, *centensim*), *biseni,
    bisenae, bisena*, *ambo, ambae, ambo*.
  - Correcta sunt exempla Anglica subiunctivi: "let us ~" (antea, "let us
    may/must/should ~"), et passivum "I may/must/should be ~ed" (antea,
    "I may/must/should ~").
  - Plures probationes regressionis: forme dictionarii omnis generis cum
    exemplis Anglicis, modi elaboratoris, et optiones que formas
    dictionarii vel verba nota omittunt.  Unaqueque probatio regressionis
    suas optiones habere potest, in suo `config.toml`.
- 1.2:
  - Duo editores dictionarii unam implementationem communicant ad
    articulum emendandum (mutationes applicare, interrogare antequam
    amittantur, servare), in `editor.py`, ita quod eodem modo operantur.
  - Correctum: post "Applica mutationes", editor in fenestra articulum bis
    enumerabat (antiquum et novum); bulla eius non dicebat "Add to the
    dictionary" cum novo articulo; et deletio ex indice in editore
    terminali non interrogabat de mutationibus non applicatis articuli
    qui emendabatur.
- 1.1:
  - Editores dictionarii iam non amittunt mutationes: "Serva" (F2)
    applicat articulum qui emendatur antequam fasciculum scribat, et si
    alium articulum eligis, novum incipis vel editorem claudis quando
    articulus mutationes non applicatas habet, interrogat an eas applicare
    velis.
  - Nomina fontium (Oxford Latin Dictionary, Du Cange ...) servantur in
    `data/sources.xml`, ubi ea mutare vel nova addere potes.
    `words_check.py` fasciculum examinat, et monet de articulis cum nota
    fontis que ibi non est.
- 1.0: prima versio publica.
