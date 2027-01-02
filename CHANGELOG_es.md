# Registro de cambios

Los cambios notables de py-words. Las versiones publicadas, con el zip, la
AppImage, los instaladores (desde la 3.29), el .deb firmado y el RPM
firmado, están en [GitHub](https://github.com/nivaca/py-words/releases); el
RPM para Fedora está también en Copr, en `nivaca/py-words`. El repositorio
empieza en la 2.13 (2026-10-22); las versiones anteriores se resumen al
final, sin fechas, a partir de la lista “Versiones” del README.

## Sin publicar

## 3.52 — 2027-01-01

- Tres significados en español (*ordinatrum*, *ordinatralis*, *ordinatraliter*)
  dicen “computador” en lugar de “ordenador”, como el resto del programa.

## 3.51 — 2027-01-01

- La documentación y la ayuda, revisadas en español y en inglés: oraciones
  más sucintas, comillas “ ” en todas partes, *la AppImage*, y *versión
  publicada*, *etiqueta* y *flujo de trabajo* en lugar de las palabras
  inglesas. Algunos mensajes que trataban de tú tratan ahora de usted. En
  inglés, una sola ortografía (la británica, con *-ise*) y sin
  contracciones.
- Datos que ya no valían, corregidos en los tres README y los tres
  manuales: el repositorio de F-Droid está en
  `https://nicolasvaughan.org/fdroid/repo`; el instalador de Linux necesita
  glibc 2.28 (no 2.17); los manuales dan el repositorio APT y la opción
  `--meanings-from`; `docs/DESCRIPTION.md` nombra el Wiktionary entre las
  fuentes.

## 3.50 — 2026-12-31

- **Las versiones ya no traen Flatpak** (el último está en la 3.49):
  `tools/release.py` lo hace solo con `--flatpak` (en lugar de
  `--no-flatpak`). Quien lo quiera lo hace desde el código con
  `tools/bundle-flatpak.py`, como explican los README y los manuales.

## 3.49 — 2026-12-28

- **Las entradas de un solo diccionario:** los resultados pueden mostrar
  solo las entradas de uno de los diccionarios con que se hizo py-words,
  cada uno ofrecido en su propio idioma (con los significados en inglés
  WORDS, Latham, Lewis y Short y el Wiktionary; en español De Miguel,
  Echave-Sustaeta y el Wiktionary): sus propias palabras y las que tienen un
  significado tomado de él, con ese significado y su nombre detrás (con
  Lewis y Short, `quia` pierde su entrada medieval); una palabra que no
  tiene en absoluto muestra sus entradas de siempre, y las formas
  irregulares se quedan. Se elige en la lista junto a “Buscar en” (que con
  Local muestra estos diccionarios, y con Logeion los de Logeion), bajo los
  idiomas de F5 en `words_tui.py`, con la nueva `~M` en el modo interactivo
  y con `--meanings-from` en la línea de comandos; se guarda para el próximo
  arranque (`meanings_from` en `[search]`, o en las cookies de un
  visitante). Módulo nuevo `dictionaries.py`, `tests/test_dictionaries.py`.
- `tools/release.py --no-zenodo` le pasa `--no-zenodo` al script de
  py-words para Android, que en la 3.48 aún intentó subir a Zenodo el
  depósito de la app, y se detuvo allí, antes del repositorio de F-Droid.

## 3.48 — 2026-12-28
- **1503 palabras del Wiktionary en inglés**, palabras raras, medievales
  y modernas (neolatinas) que el diccionario no tenía: 1046 adjetivos, 407
  sustantivos, 43 verbos y 7 adverbios, con el código de fuente nuevo `w`.
  Su gramática sale de las tablas de flexión del Wiktionary, tal como las
  extrae wiktextract (kaikki.org); cada una se quedó solo si el analizador
  lee al menos nueve de cada diez formas de su tabla con el caso y el
  número debidos, y no si alguna de sus formas es también forma de una
  palabra frecuente (así *umbra* no se lee como *umber*, “umbro”). Sus
  significados son los del Wiktionary; cuando uno pasa de 80 letras,
  `dictionary.xml` tiene sus primeros sentidos y
  `data/languages/en.xml` el significado entero, marcado “(Wiktionary)”.
  Sus significados en español se tradujeron del inglés. El diccionario
  tiene ahora 94 876 entradas.
- **Significados en español del Wiktionary en español** para 265 entradas
  cuyo español era solo una traducción del inglés (*citra*, *octies*,
  *contagium*), y para dos de las palabras nuevas; los resultados dicen
  “(Wiktionary)” después de ellos (`source="w"` en
  `data/languages/es.xml`).
- Los créditos (Acerca de, Ayuda > Fuentes y licencia), los README, los
  manuales y la lista de licencias nombran el Wiktionary, bajo CC BY-SA
  4.0.
- `tests/test_wiktionary.py`, nuevo.
- El depósito de Zenodo lleva el código de la etiqueta en un `.zip`
  (`py-words-VERSIÓN-source.zip`, hecho con `git archive`, con los
  manuales), con su firma, un `SHA256SUMS` firmado y la clave pública; antes
  era un `.tar.gz`. `dist/` ya no guarda una copia: el ZIP de la versión,
  que se guarda allí, tiene los mismos archivos. `tools/zenodo.py` sigue
  aceptando un depósito con `.tar.gz`, como los borradores de antes.

## 3.47 — 2026-12-17
- Instalador para Linux (.run): la ventana se abre en sistemas sin las
  bibliotecas de X11 que Qt necesita, como en la AppImage desde la 3.46 (en
  un Ubuntu 22.04 recién instalado py-words terminaba con “no Qt platform
  plugin could be initialized”): tools/bundle-installer.py pone las mismas
  bibliotecas de Debian 10 en x11-libs/ y el mismo gancho en el
  sitecustomize.py de su Python, y bin/py-words las señala (solo Linux
  x86_64).

## 3.46 — 2026-12-17
- AppImage: la ventana se abre en sistemas sin las bibliotecas de X11 que Qt
  6.5 y posteriores necesitan (un Ubuntu 22.04 recién instalado no tiene
  libxcb-cursor, libxcb-icccm, libxkbcommon-x11 y otras cinco; la AppImage
  terminaba con “no Qt platform plugin could be initialized”): las lleva, de
  Debian 10 (glibc 2.28), y carga cada una solo si el sistema no la tiene
  (packaging/appimage/x11_libs.py, al final del sitecustomize.py de su
  Python), con sus avisos de copyright; docs/LICENCIAS_es.md las enumera.

## 3.45 — 2026-12-15
- La ventana (Qt y Tk) tiene Ayuda > Novedades…: las notas de cada versión,
  la más reciente primero, en el idioma de la interfaz (news.py, desde
  data/news/, que tools/news.py copia de los README).

## 3.44 — 2026-12-15

- **Las órdenes `~` funcionan dondequiera que se escriban.**  Un archivo
  de palabras (`-f`, `@ARCHIVO`, o palabras por una tubería) hace ahora
  `~V TEXTO` (el vocabulario del texto), `~H` y `~A`, que se tomaban por
  una dirección; la terminal a pantalla completa (`words_tui.py`) hace
  `~E`, `~L`, `~G`, `~D` y `~H` como sus teclas, en lugar de buscarlas como
  latín, y allí `~V` da el vocabulario también con Logeion elegido.  Un
  solo lector para todas (nuevo `commands.py`).
- **Dónde se busca, el diccionario de Logeion y la dirección** se guardan
  en un solo lugar (nuevo `choices.py`), con las mismas reglas en la
  ventana, las ventanas de Tk, la terminal, la línea de comandos y la
  página web: Logeion solo busca desde el latín, y elegirlo guarda
  también esa dirección.
- El editor del diccionario (las dos ventanas) ya no se cierra cuando falla
  el guardado que se pide al cerrar: sigue abierto, con los cambios.
- La ventana (Qt y Tk) ya no se cierra cuando falla la nueva carga del
  diccionario (tras guardar en el editor, o al cambiar los ajustes):
  conserva el que tenía, y lo dice.
- Los programas de terminal a pantalla completa (words_tui.py y el editor
  words_edit.py) ya no se caen cuando un recuadro (la ayuda, las listas, las
  preguntas) se abre en una terminal muy pequeña, y sus recuadros siguen a
  la terminal cuando cambia de tamaño.
- El segundo plano en un escritorio sin bandeja del sistema ya no deja un
  programa invisible: espera 30 segundos una bandeja (al iniciar la sesión
  puede llegar después), y entretanto cerrar la ventana termina py-words; un
  arranque con --background sin bandeja alguna termina. El menú de la
  bandeja cambia con el idioma de la interfaz.
- words.py -f ARCHIVO (también con --vocabulary) con un archivo que no se
  puede leer lo dice en una línea, antes de cargar el diccionario, y termina
  con el estado 1, en lugar de una traza de Python.
- Página web: en una pantalla estrecha (un teléfono, la aplicación de
  Android) una línea larga de los resultados de py-words continúa dos
  espacios más adentro que la línea, como las entradas de Logeion, en lugar
  de volver al borde izquierdo.
- Página web: un cambio hecho mientras se ve el vocabulario (el idioma, la
  búsqueda aproximada, la fuente, los ajustes...) vuelve al vocabulario, no
  a los resultados de siempre, y uno hecho en los ajustes vuelve a ellos, no
  al principio de la página.
- Todos los programas arrancan más rápido: el diccionario se lee de su caché
  en unos 0,28 s en lugar de 0,41 s, con el recolector de basura de Python
  en pausa mientras se carga.
- La ventana (Qt) se abre con el tamaño que tenía al cerrarla la última vez,
  maximizada si lo estaba (width, height y maximized en [window] de
  config.toml).
- Logeion: sus páginas se piden de cuatro en cuatro, así que una línea de
  varias palabras llega mucho antes; la ventana las cuenta en su línea de
  estado (“Consultando Logeion… 2 de 5”) y su botón Buscar se vuelve
  Detener, y en words_tui.py Esc detiene la búsqueda; los resultados de
  antes se quedan.
- La ventana (Qt y Tk) tiene Ver > Atrás y Adelante (Alt+Izquierda,
  Alt+Derecha y, en Qt, los botones laterales del ratón): los últimos 50
  resultados mostrados, de nuevo, sin buscar.
- La ventana (Qt y Tk) tiene las teclas de words_tui.py donde no chocan: F2
  la otra dirección, F3 los ajustes, F4 el editor del diccionario, F6 el
  idioma de la interfaz, F7 copia todos los resultados, F8 este diccionario
  o Logeion, F9 borra el historial (nuevas entradas en los menús Diccionario
  y Editar). F5 sigue siendo allí el vocabulario.
- Página web en el teléfono: tocar una forma (arm-a) una vez la busca, un
  doble toque en una palabra de los significados la busca en lugar de
  ampliar la página, y los botones, las listas y las casillas son más
  grandes para tocarlos. Con el teclado, Tab llega a los códigos y los
  análisis y muestra qué significan.
- Teclado: los menús de la ventana (Qt y Tk) se abren con Alt y una letra,
  subrayada, elegida en cada idioma de modo que ninguna se repita; las
  ventanas del editor del diccionario tienen las teclas del editor de la
  terminal (F2 guardar, F3 aplicar, F4 nueva, F5 nueva como esta, F6 probar)
  y Ctrl+S, Ctrl+N y Ctrl+F, que en Qt muestran los botones al pasar el
  ratón.
- Opciones: words_tui.py acepta, como words.py, palabras para buscar
  enseguida, -e (del inglés al latín) y --logeion o --local, todo solo para
  esa vez; las ventanas responden a --help con su uso y rechazan una
  --opción desconocida en lugar de buscarla (una búsqueda que empieza con
  guion, como -que, sigue siendo una búsqueda).
- Página web: cada página se hace unas diez veces más rápido (0,9 ms en
  lugar de 9): a git se le pide el commit una vez, no en cada página, y los
  nombres de los idiomas de la interfaz se leen de nuevo solo cuando cambian
  sus archivos. Un formulario enviado desde una página abierta demasiado
  tiempo (tras reiniciarse el servidor) vuelve a su búsqueda con un mensaje,
  en lugar de un escueto “403 Forbidden”.
- Logeion: un diccionario que en la página de un lema solo remite a otras
  páginas muestra en su lugar las entradas de esas páginas. El DMLBS pone
  sus verbos en el infinitivo, así que indicare mostraba solo “See:
  indicare, See: indicere”; ahora muestra las dos entradas.
- Logeion: los lemas del DMLBS ya no se cortan en sitios raros (“affaitare,
  ~iare” con “[OF afaitier…]” y una coma sola en líneas aparte, “[CL]” bajo
  “indicare”): los saltos de línea de su XML son espacios, como en un
  navegador, y sus sentidos y sus citas siguen apartados.

## 3.43 — 2026-12-10

- **En segundo plano, en la bandeja del sistema** (la ventana hecha con
  Qt).  Tres ajustes nuevos en “Ajustes…”: “Seguir en segundo plano” deja
  py-words corriendo al cerrar la ventana, con su icono en la bandeja del
  sistema, y la ventana vuelve a abrirse al instante, también cuando se
  arranca otra vez `words_gui.py` (el nuevo arranque le pasa sus palabras
  al programa que corre); “Diccionario > Salir también termina el
  programa en segundo plano (y su icono en la bandeja)”; y “Empezar con
  la sesión, en la bandeja del sistema”.  Los dos primeros se guardan en
  `[window]` de `config.toml`.  Opciones nuevas `--background` (en la
  bandeja, sin ventana) y `--no-tray`.  El Flatpak puede ahora mostrar el
  icono (`org.kde.StatusNotifierWatcher`) y escribir en
  `~/.config/autostart`.  Nuevos `gui_tray.py` y `gui_autostart.py`, y
  pruebas.
- **Logeion en PythonAnywhere.**  Las cuentas gratuitas de allí solo
  pueden llegar a algunos sitios, y Logeion no es uno de ellos: su proxy
  lo rechaza (“Tunnel connection failed: 403 Forbidden”).  La página web
  ahora lo dice y enlaza la misma búsqueda en
  <https://py-words.uniandes.edu.co/>, la copia de la Universidad de los
  Andes, que sí llega a Logeion.

## 3.42 — 2026-12-10

- **Las entradas de Logeion se leen mejor.** Se conservan los saltos de
  línea de una entrada que los guarda (`xml:space="preserve"`, como el
  DMLBS). En el DMLBS cada sentido va aparte, con sus definiciones en
  negrita, y debajo sus citas, con sangría y en cursiva, un grupo (a, b,
  c ...) por línea. Cada artículo de Du Cange es un párrafo propio. Así
  en la ventana, la terminal, la línea de comandos y la página web, y en
  py-words para Android, que muestra la página web.
- El guion de publicación (`tools/release.py`) pone la etiqueta con la
  dirección principal de la clave de firma como la de quien etiqueta,
  para que GitHub la muestre como verificada; los commits conservan la
  suya. La clave publicada (`packaging/RPM-GPG-KEY-py-words`) tiene esa
  dirección primero y nicolasvaughan@proton.me después, para que las
  etiquetas anteriores se sigan verificando.

## 3.41 — 2026-12-04

- **El Flatpak se llama ahora `io.github.nivaca.py-words`** (en la 3.40
  era `io.github.nivaca.PyWords`), como lo pide Flathub: la última parte
  de un identificador de `io.github` es el nombre del repositorio, tal
  cual. Se ejecuta con `flatpak run io.github.nivaca.py-words`. Para
  flatpak, el de la 3.40 es otra aplicación; se quita con
  `flatpak uninstall --user io.github.nivaca.PyWords` (sus ajustes, en
  `~/.var/app/io.github.nivaca.PyWords/`, se pueden copiar antes a la
  carpeta nueva).

## 3.40 — 2026-12-03

- **De nuevo un Flatpak.** Cada versión trae `py-words-v.VERSIÓN.flatpak`,
  que se instala con `flatpak install --user` y se ejecuta con
  `flatpak run io.github.nivaca.PyWords` (con `cli`, `tui`, `web` ... como
  en la AppImage). El Flatpak de las 3.15–3.16 compilaba Tcl/Tk para las
  ventanas antiguas; este se apoya en la base de Qt para PySide6
  (`io.qt.PySide.BaseApp` 6.11) y el runtime de KDE del mismo Qt, con su
  Python 3.13. `tools/bundle-flatpak.py` lo hace en `build/release/` a
  partir de `packaging/flatpak/`, y `tools/release.py` lo construye, lo
  firma y lo publica con lo demás (`--no-flatpak` lo deja fuera). No está en
  Flathub.

## 3.39 — 2026-12-03

- **El aviso de cookies de la página pública vuelve a aparecer.** El
  script de Usercentrics, que pidió la universidad, carga sus partes con
  `new Function`, y la Content-Security-Policy de la página lo impedía,
  así que el aviso nunca se mostraba. La página pública permite ahora
  `'unsafe-eval'` en `script-src` (solo ahí: la local no tiene aviso).

## 3.38 — 2026-12-02

- **Las ventanas de Tk, de reserva.** Cuando PySide6 no está instalado,
  la ventana y el editor se abren en su forma antigua, hecha con Tk
  (`words_gui_tk.py`, `words_edit_gui_tk.py` y los módulos `tk_*.py`,
  como eran en la 3.36), y lo dicen en la terminal. Solo si falta también
  Tk se detienen, diciendo qué instalar. Sus pruebas volvieron con ellas.
- **Sin caídas con un PySide6 de pip.** Un PySide6 instalado con pip en
  la carpeta del usuario (`~/.local`) se cargaba junto con el del sistema,
  y Python abortaba al abrir las ventanas, sin mensaje alguno. El RPM y el
  .deb arrancan ahora Python sin los paquetes del usuario (`python3 -s`);
  desde la carpeta, las ventanas prueban primero PySide6 en un proceso
  aparte, y vuelven a arrancar sin esos paquetes cuando solo así
  funciona.
- **Un proyecto de uv.** La carpeta tiene un `pyproject.toml` y un
  `uv.lock`: `uv run words.py amicus`, `uv run words_gui.py` o `uv run
  python tools/test.py` hacen un entorno en `.venv`, con Python 3.13,
  PySide6 y certifi (y windows-curses en Windows), y ejecutan el programa
  en él. No se compila ni se instala nada: los scripts se ejecutan desde
  la carpeta, como antes.
- **Qt o Tk, a gusto.** Ajustes… en la ventana tiene una elección
  nueva, “Ventanas hechas con”: Qt (PySide6) o Tk. Vale para la ventana y
  el editor, se guarda en `[appearance]` de `config.toml` (`windows =
  "qt"` o `"tk"`) y se aplica desde el próximo arranque; el diálogo ofrece
  volver a arrancar enseguida. Si falta la elegida, se usa la otra. La
  luna y la página web, que también escriben `[appearance]`, conservan
  ahora esta clave.

## 3.37 — 2026-12-02

- **Las ventanas son de Qt.** La ventana del diccionario y la del editor
  se hacen ahora con Qt, mediante PySide6, en lugar de Tk. Conservan sus
  partes, menús, teclas y ajustes (compartidos con los otros programas,
  como antes), con un aspecto más cuidado: campos redondeados, el botón
  principal en el color de acento de la página web, casillas y botones de
  opción en esos mismos colores, y un modo oscuro que cambia a la vez
  todas las ventanas abiertas. En Windows y macOS el modo claro conserva
  el estilo propio del sistema. Los resultados conservan sus estilos,
  enlaces, explicaciones al pasar el ratón, doble clic y barra de
  búsqueda.
- PySide6 solo lo necesitan las ventanas: la línea de comandos, la
  pantalla completa de la terminal y la página web siguen usando solo la
  biblioteca estándar. Sin él, las ventanas dicen qué instalar y se
  cierran. El RPM necesita `python3-pyside6`; el .deb,
  `python3-pyside6.qtwidgets`; la AppImage y los instaladores traen
  PySide6 6.9 (sus ruedas funcionan con glibc 2.28 y macOS 12, sistemas
  más antiguos que los que piden las más nuevas), sin las herramientas
  de desarrollo de Qt.
- Las pruebas de las ventanas se ejecutan en la plataforma “offscreen” de
  Qt, así que no necesitan pantalla; `tools/screenshots.py` toma la
  ventana de la misma manera, sin el `import` de ImageMagick.

## 3.36 — 2026-12-01

- Los instaladores para Windows y macOS ya no se publican con las versiones.
  Quien necesite uno lo hace en ese sistema a partir del código fuente, con
  `tools/bundle-installer.py` (Python 3.13; Inno Setup en Windows, pkgbuild
  en macOS; sin firmar), que ahora los escribe en `build/installers/` y no
  en `dist/`. El flujo de trabajo `installers.yml` se corre solo a mano,
  para comprobar que se siguen haciendo bien. El instalador de Linux
  (`.run`) sigue llegando firmado con cada versión.
- Las versiones se publican solo en GitHub; ya no se publican en Codeberg.
  `tools/release.py` manda primero el RPM a Copr y espera la construcción, y
  solo entonces pone la etiqueta, la sube y publica la versión en GitHub, de
  modo que nada se publica si la construcción falla. El depósito de Zenodo
  enlaza solo la etiqueta en GitHub.
- “Línea de comandos”, no “línea de órdenes”, en los textos en español
  (la documentación, la interfaz, los comentarios y los manuales).
- Las pruebas le dan a un programa de pantalla completa hasta 60 segundos
  para salir después de su última tecla (antes 20): con todas las
  pruebas a la vez, el editor se quedaba atrás de las teclas escritas
  por adelantado.

## 3.35 — 2026-11-28

- **Leer en contexto.** En una línea de varias palabras, la lectura de
  cada palabra que cuadra con su frase va primero, como la elige el
  etiquetador de Collatinus: *cum* es la preposición en *Cum exercitu
  venit* y la conjunción en *Cum venisset, dixit*; *in* toma el caso de la
  palabra que la sigue. El nuevo módulo `tagger.py` usa las sucesiones de
  tres etiquetas que contó el LASLA (ahora también en
  `data/frequencies.xml`) en un modelo oculto de Márkov corriente; el
  nuevo parámetro `read_in_context` lo desactiva. Los pronombres en qu-
  (*qui*, *quis*, *quidam*...) tienen ahora también sus recuentos, y las
  entradas igual de usuales se ordenan por su código de frecuencia.
- **El vocabulario de un texto**, como lo da Collatinus: sus lemas, los
  más frecuentes primero, con sus significados y las formas en que
  aparecen, las palabras dudosas contadas y las desconocidas al final. En
  la ventana, “Vocabulario de las palabras” (F5) y “Vocabulario de un
  archivo…” en el menú Diccionario; en la página web (y en la app para
  Android), el botón “Vocabulario”; en la línea de comandos, `-V`
  (`--vocabulary`); en cualquier cuadro de búsqueda, una línea que empiece
  por `~V`. Nuevo módulo `vocabulary.py`.
- **El acento**: con el nuevo parámetro `show_stress` (desactivado por
  omisión), las formas muestran su vocal acentuada con un acento agudo
  (*dómin-us*, *am-ā́bat*), por la regla de la penúltima, como en
  Collatinus, donde se conoce la cantidad de la penúltima; si no, no se
  marca nada. Nuevo módulo `stress.py`.

## 3.34 — 2026-11-28

- El dativo y ablativo plural en -iis escrito con una sola i, como lo
  hacen a menudo los poetas y las inscripciones (*gaudis*, *conubis*,
  *auspicis* por *gaudiis*, *conubiis*, *auspiciis*), se lee también
  cuando la palabra se encuentra tal como está (*gaudis* es también
  Gaudos, y *conubis* co- + nubis), en los sustantivos de la 2.ª
  declinación y los adjetivos de la 1.ª/2.ª. Solo se conservan las
  entradas frecuentes, tan frecuentes como la mejor lectura de la palabra
  tal como está (así *urbis* no es Urbius). La idea viene de Collatinus.
- Se entiende *est* escrito *-st* después de un enclítico: *modoquest*
  es *modo* + *-que* + *est*, como en Collatinus.
- Tres palabras frecuentes que le faltaban al diccionario, halladas al
  compararlo con los lemas de Collatinus que más aparecen en los textos
  del LASLA: *Aeneas* (hasta ahora leída solo como *aeneus*), *Caelius* y
  el arcaico *sanguen* (sangre), con sus significados de Lewis y Short y
  De Miguel: 93 373 entradas.
- **Las lecturas más usuales primero.** Las entradas de una palabra se
  listan según las veces que aparecen en los textos latinos clásicos
  lematizados por el LASLA (Université de Liège), tal como las contó
  Philippe Verkerk para Collatinus: *suis* muestra *suus* antes que *sus*,
  *amor* el sustantivo antes que el verbo, *rosarum* rosa antes que rodo.
  Los recuentos de 22 829 entradas y de 88 clases de formas están en el
  nuevo archivo `data/frequencies.xml`; el nuevo módulo `usage.py` los
  pondera como lo hace Collatinus. Las formas irregulares siguen yendo
  primero, y los pronombres en qu- conservan su orden por clase.
  `words_check.py` y `words.xsd` conocen el nuevo archivo.
- Los créditos (“Acerca de”, la ayuda, el README, `docs/LICENCIAS_es.md`)
  dicen qué vino de Collatinus y del LASLA.

## 3.33 — 2026-11-27

- La página web pública (`--public`, `public_app`) muestra el aviso de
  consentimiento de cookies de la Universidad de los Andes (Usercentrics,
  con el identificador de configuración de la universidad), como lo pidió
  la universidad. Su script lleva el nonce de la página, y la
  Content-Security-Policy deja que la página llegue a
  `https://*.usercentrics.eu`. La página local no guarda cookies ni
  necesita internet, así que sigue sin él.
- `tools/release.py` hace y firma los archivos de la versión en
  `build/release/` (y el depósito de Zenodo en `build/zenodo/`), los
  publica desde allí y borra las dos carpetas al final; en `dist/` quedan
  solo el RPM, el zip y el código fuente más recientes.

## 3.32 — 2026-11-26

- Logeion no respondía desde el instalador para Windows (“certificate
  verify failed: self-signed certificate in certificate chain”). El
  servidor de Logeion manda la raíz de su cadena, SSL.com TLS RSA Root CA
  2022, que Windows no trae instalada: la baja solo cuando la necesita su
  propio verificador, y el de Python no la pide. Las conexiones con Logeion
  confían ahora en los certificados de certifi además de los del sistema.
  La comprobación de cada instalador en GitHub
  (`packaging/installer/check.py`) busca además certifi y hace una búsqueda
  en Logeion con el código del programa.

- El instalador para Windows se puede firmar con Authenticode por SignPath
  (firma de código gratuita para proyectos de código abierto, con el
  certificado de SignPath Foundation), desde
  `.github/workflows/installers.yml` en cada etiqueta, una vez que el
  proyecto sea aceptado allí; `CODE_SIGNING_POLICY.md` es su política, y el
  instalador dice ahora el nombre y la versión del producto.
- `tools/zenodo.py`: la descripción del depósito es ahora el README entero
  de la etiqueta, en HTML. El borrador recibe además el colaborador (el
  director del proyecto), los idiomas, el copyright, el repositorio en
  GitHub, el lenguaje de programación y el estado del desarrollo; estos
  últimos, por la API de registros de Zenodo, porque la de depósitos no los
  admite. El token puede guardarse en el llavero del escritorio
  (`secret-tool store --label="Zenodo token" service zenodo`) en vez de en
  `$ZENODO_TOKEN`; `tools/zenodo.py check-token` dice si hay uno.

- `tools/zenodo.py` prepara el depósito de una versión en Zenodo. `collect`
  deja en `dist/zenodo/` el árbol de la etiqueta como
  `py-words-VERSIÓN-source.tar.gz`, con su firma, un `SHA256SUMS` del
  depósito, firmado, y la clave pública, y comprueba cada firma con solo esa
  clave (`--packages` añade los archivos de la versión). `upload` lo sube a
  Zenodo como borrador, versión nueva del depósito si ya lo hay, y nunca lo
  publica. `tools/release.py` reúne ahora el depósito después de la etiqueta
  y lo sube como borrador, salvo con `--no-zenodo`. Los metadatos están en
  `.zenodo.json`.
- `tools/zenodo.py`: la descripción del depósito deja fuera la línea que
  lleva a los README en otras lenguas y la sección Screenshots, cuyas
  imágenes Zenodo no muestra.
- `tools/release.py` publica ahora cada versión en Zenodo
  (`tools/zenodo.py upload --publish`), en vez de dejar un borrador;
  `--zenodo-draft` todavía lo deja. `tools/zenodo.py publish` publica un
  borrador que ya está allí (por omisión, el que espera con el título del
  proyecto).

## 3.31 — 2026-11-24

- El README dice cómo tener py-words en Android (“En Android”): desde las
  versiones publicadas de la app, con Obtainium o desde su repositorio de
  F-Droid (`https://nivaca.codeberg.page/fdroid/repo`).
- tools/release.py encuentra también py-words para Android en
  `../../Android/py-words-android`, el nombre de la carpeta en algunos
  computadores; allí la app no se actualizaba con cada versión.
- Los flujos que añaden la AppImage y los instaladores a una versión
  esperan la que publica tools/release.py, y ya no la hacen ellos: en la
  3.30 la hicieron los dos a la vez, y la primera subida falló.

## 3.30 — 2026-11-22

- **Cada versión firmada**: además del RPM y del .deb, cada archivo
  publicado (el zip, la AppImage, los instaladores) trae su firma OpenPGP
  (`.asc`), con `SHA256SUMS` y su firma, y con la clave pública; la etiqueta
  de la versión va firmada también. `tools/release.py` hace ahora siempre el
  RPM firmado (`--no-rpm` lo omite) y comprueba cada firma con la clave
  publicada antes de publicar nada (`tools/sign_release.py`); `--installers`
  firma los de Windows y macOS. Los flujos de trabajo de GitHub ya no
  reemplazan la AppImage ni el instalador de Linux firmados. El README
  explica cómo comprobar una descarga.

## 3.29 — 2026-11-22

- **Instaladores para Windows, macOS y Linux**, cada uno con su propio
  Python 3.13 (de python-build-standalone, de una versión fija,
  comprobada por su SHA-256), así que no hace falta nada más
  (`tools/bundle-installer.py`, `packaging/installer/`):
  - Windows (`py-words-v.3.29-windows-x64-setup.exe`, Inno Setup): para
    el usuario sin permisos de administrador, o para todos; en inglés o
    en español; los cuatro programas en el menú Inicio, un acceso directo
    en el escritorio y la orden `py-words` en el PATH si se quiere; un
    desinstalador que pregunta si quitar también los ajustes.
  - macOS (`-macos-arm64.pkg`, `-macos-x86_64.pkg`): `py-words.app`, los
    tres programas de Terminal y la orden en `/usr/local/bin`, los dos
    últimos opcionales; `sudo py-words uninstall [--purge]` lo quita.
  - Linux (`-linux-x86_64.run`): un script de shell con el programa
    dentro, para el usuario (`~/.local`) o, con `sudo`, para todos
    (`/opt`, `/usr/local`); las cuatro entradas del menú, los iconos, la
    orden y un desinstalador; se comprueba a sí mismo antes de instalar.
  - Todos dan la orden `py-words` de la AppImage y los paquetes, más
    `py-words uninstall`, y dejan el diccionario de solo lectura, para
    que una actualización no borre lo editado.
- `.github/workflows/installers.yml` hace los instaladores en GitHub, cada
  uno en su sistema, instala cada uno, lo prueba (Tk, curses, HTTPS, una
  búsqueda) y lo quita, y los añade a la versión publicada de cada etiqueta.
- `tools/release.py` hace el instalador de Linux (`--no-installer` no lo
  hace), y `--installers` copia los de Windows y macOS de la versión
  publicada en GitHub a la de Codeberg.
- Pruebas de los instaladores (`tests/test_installer.py`); los manuales,
  los README y las listas de licencias los describen.

## 3.28 — 2026-11-21

- **El idioma de la interfaz en la ventana principal** de cada programa,
  como en la página web del autor: su código (EN, ES o LA), que abre la
  lista de los idiomas (cada uno en sí mismo, marcado el actual).  En la
  ventana está abajo a la derecha, junto a la luna, con su nombre en la
  línea de estado bajo el ratón; en la página web es un botón redondo
  justo antes de la luna, que funciona sin JavaScript y vuelve a la
  búsqueda, no a los ajustes.  `words_tui.py` muestra el código a la
  derecha de su línea de arriba; F6 lo cambia, como antes.
- Pruebas del botón de la ventana y del de la página web.

## 3.27 — 2026-11-21

- **Un paquete .deb para Debian, Ubuntu y sus derivados**
  (`packaging/build-deb.py`), adjunto a cada versión con una firma OpenPGP
  aparte (`.deb.asc`) hecha con la clave del RPM.  Instala lo mismo que el
  RPM (el programa en `/usr/share/py-words`, la orden `py-words`, los cuatro
  accesos del menú, los iconos y la documentación) y depende de
  `python3 (>= 3.13)` y `python3-tk`.  Se arma solo con la biblioteca
  estándar de Python (un archivo ar con dos tar.xz), así que se hace en
  Fedora, sin dpkg; como con el RPM, el más reciente se copia también en
  `dist/`.
- `tools/release.py` hace, firma y adjunta el .deb (`--no-deb` lo omite).
- `tests/test_build_deb.py` hace el paquete en una carpeta temporal,
  comprueba su formato y su contenido, y corre el programa que instala.

## 3.26 — 2026-11-21

- Un manual de usuario en PDF, en español, inglés y latín medieval
  (`docs/MANUAL_es.pdf`, `docs/MANUAL_en.pdf`, `docs/MANUAL_la.pdf`, con
  sus fuentes en LaTeX, que compone `latexmk`): la instalación, los cuatro
  programas, cómo leer los resultados, Logeion, los ajustes, los editores
  y las teclas, con tablas de los códigos, las abreviaturas, las opciones
  y las teclas, y un índice.  El RPM los instala.
- La interfaz puede estar también en latín medieval
  (`data/interface/la.xml`; “Latina” en “Idioma de la interfaz”,
  `--interface la`): los menús, botones, mensajes y ayuda.  Los
  significados siguen en inglés o en español.
- `README_la.md`: el README en latín medieval, con capturas en latín
  (`tools/screenshots.py` ahora también las toma).

## 3.25 — 2026-11-21

- `docs/LICENCES.md` y `docs/LICENCIAS_es.md` enumeran el software libre
  que usa py-words, con la licencia de cada uno: con qué funciona
  (Python, Tcl/Tk, ncurses), el código y los datos que incorporó (WORDS,
  Collatinus, py-logeion), lo que llevan o necesitan la AppImage y el
  RPM, y las herramientas con que se hace, se prueba y se publica.  Los
  README y las descripciones remiten a ellos, y el RPM los instala.
- `docs/DESCRIPCIÓN_es.md` ya no dice que el programa nunca necesita
  internet: Logeion sí lo necesita.

## 3.24 — 2026-11-20

- En una pantalla de alta resolución escalada al 200 %, el texto de las
  ventanas sigue la escala aunque fontconfig fije una resolución. Una
  regla de 96 DPI en la configuración de fontconfig del propio usuario
  dejaba el texto a la mitad de su tamaño con el Tk 9 del RPM; ahora las
  ventanas inician fontconfig con la configuración habitual más una
  regla que fija la resolución del escritorio.
- `packaging/build-rpm.sh` copia también el RPM más reciente en `dist/`,
  en lugar de los más viejos que haya allí.
- `docs/DESCRIPCIÓN_es.md` se ciñe a seis secciones (Análisis, Diseño,
  Implementación, Validación, Plataforma y Ambiente), de 4000 caracteres
  como máximo cada una, en tercera persona.

## 3.23 — 2026-11-18

- Cuando Logeion es la fuente, su diccionario es el DMLBS (el Dictionary
  of Medieval Latin from British Sources) mientras no se elija otro, en
  todos los programas; antes eran todos. Un diccionario ya elegido se
  conserva, y “All dictionaries” (“Todos los diccionarios”) sigue en la
  lista.
- En la página web, “Search in” (“Buscar en”) ofrece py-words o Logeion.

## 3.22 — 2026-11-18

- **La página web también puede mostrar las entradas de Logeion**, como
  ya podían la ventana, la terminal y la línea de comandos. “Search in”
  (“Buscar en”: Local o Logeion) y una lista de los diccionarios de
  Logeion están junto a “Meanings in” (“Significados en”). Cada palabra
  se analiza aquí primero, y su análisis va antes de las entradas de
  Logeion para sus lemas; los enlaces a otras palabras de Logeion las
  buscan en la página.
- Mientras tanto, la otra dirección, el idioma de los significados y la
  búsqueda aproximada quedan en gris, pues Logeion solo busca en latín.
- En un servidor público la elección es de cada visitante y se guarda en
  sus cookies, y a Logeion solo se le preguntan las primeras doce
  palabras de una búsqueda.
- El correo de contacto es ahora nicolasvaughan@proton.me.

## 3.21 — 2026-11-17

- La documentación ya no describe la versión que funcionaba en el
  navegador (Pyodide), que ya no existe: el apartado “Online” del README
  (“En línea” en `README_es.md`) y las descripciones de `docs/` hablan
  solo del servidor, <https://nivaca.pythonanywhere.com/>. El programa
  no cambia.

## 3.20 — 2026-11-14

- Se necesita Python 3.13 o posterior (antes, 3.11): lo dicen la
  verificación de `version.py`, el RPM, las pruebas en GitHub y los
  documentos. La AppImage lleva su propio Python 3.13, y todas las
  versiones de Fedora con soporte tienen uno más reciente.

## 3.19 — 2026-11-14

- La documentación y los comentarios del código están escritos de forma
  más llana, en inglés y en español; el código no cambió. Se corrigen
  datos que ya no valían: ya no hay sitio, la versión en el navegador se
  describe en pasado, y las 366 pruebas se corren con `tools/test.py`.

## 3.18 — 2026-11-13

- Con Logeion, cada palabra muestra primero su análisis, como lo da
  py-words pero sin sus significados (*dixi*: *dico, dicere, dixi,
  dictus*; *dix-ī 1SG.PRF.ACT.IND*), y luego las entradas de Logeion.
  Las entradas iguales salen una vez, con todas sus formas, y la página
  propia de una forma solo se muestra si Lewis y Short la tiene (*arma*,
  no *dixi*).
- La fuente, el diccionario de Logeion y la dirección elegidos por
  última vez se guardan para el próximo arranque de todos los programas
  (`[logeion]` y `[search]` en el archivo de configuración); `--local`,
  `--logeion`, `--dictionary` y `-e` los cambian para una ejecución.
- En el modo interactivo, `~G` cambia entre Local y Logeion y `~D` elige
  el diccionario de Logeion; también sirven en los archivos.
- En una terminal, los resultados más largos que la pantalla se abren en
  el paginador (`less`, o `$PAGER`), y los resultados de la línea de
  comandos y de `words_tui.py` salen en color (`colours.py`; `NO_COLOR`
  lo desactiva).
- El sitio de `nicolasvaughan.org/py-words/` ya no existe, ni su código
  (`pages/`); el diccionario en línea está en nivaca.pythonanywhere.com. El
  flujo de trabajo de GitHub solo corre las pruebas.
- `tools/test.py` ejecuta cada clase de pruebas en un proceso propio, en
  cerca de un minuto y medio en lugar de nueve. Las pruebas de la
  terminal esperan las respuestas de los programas en lugar de tiempos
  fijos.

## 3.17 — 2026-11-13

- **Logeion como segunda fuente.** La ventana (“Search in”, “Buscar en”:
  Local o Logeion), `words_tui.py` (F8) y la línea de comandos
  (`--logeion`) pueden mostrar, en lugar de las entradas de este
  diccionario, las de Logeion (logeion.uchicago.edu) para los lemas de
  las palabras. py-words analiza primero las palabras, pues Logeion no
  analiza las formas flexionadas. Una lista junto a “Buscar en” (F5 en
  la terminal, `--dictionary` en la línea de comandos) muestra solo uno
  de sus diccionarios (Lewis & Short, Gaffiot, Georges, Du Cange ...) o
  todos. Necesita internet.
- Mientras tanto, la otra dirección, el idioma de los significados, la
  búsqueda aproximada y el editor del diccionario quedan en gris.
- Ya no se hace el Flatpak, y la versión que funcionaba en el navegador
  ya no existe, ni su código (`pages/index.html`, `pages/app.js`,
  `pages/build.py --browser`).
- Las pruebas de las ventanas se ejecutan en una pantalla virtual propia
  (Xvfb), sin `xvfb-run`.
- Las listas de `words_tui.py` (F5, F6) muestran su título entero.

## 3.16 — 2026-11-13

- El texto seleccionado en los resultados de la ventana se puede leer.
  Se dibujaba con los colores de los resultados (un lema, en el modo
  claro, con el color mismo de la selección) y, donde los resultados no
  tenían el foco, en blanco sobre gris claro. Ahora es blanco sobre el
  color de la selección, en los dos modos.

## 3.15 — 2026-11-13

- La ventana tiene un menú Edit (Editar), con Cut, Copy y Paste (Cortar,
  Copiar y Pegar; Ctrl y X, C, V), para el cuadro de búsqueda y el de
  “Find in results” (“Buscar en los resultados”), o para copiar texto
  seleccionado en los resultados.
- En la terminal, F7 copia todos los resultados tal como son (sin
  cortarlos al ancho de la pantalla), con el programa de portapapeles
  del sistema (wl-copy, xclip, xsel, pbcopy, clip) o, si no lo hay, con
  la propia terminal (OSC 52). Cuando las teclas no caben en la última
  línea, como en 80 columnas, se omiten las que van entre F5 y F10, para
  que siempre se vean F1 y F10.
- El programa es también un Flatpak (`tools/bundle-flatpak.py`,
  `release.py --flatpak`), adjunto solo a las versiones 3.15 y 3.16. En el
  Flatpak el diccionario no se puede editar, y el programa lo dice.
- La versión que funcionaba en el navegador (Pyodide) ya no se publica:
  su dirección lleva también al servidor.

## 3.14 — 2026-11-13

- **La interfaz de terminal arranca en la AppImage.** El Python de la
  AppImage no podía leer cómo se describen la mayoría de las terminales (las
  de 256 colores, como en Fedora y en Debian 12 y posteriores), y el `tui`
  se detenía enseguida con “setupterm: could not find terminal”. Ahora la
  AppImage lleva esas descripciones en una forma que su ncurses puede leer.

## 3.13 — 2026-11-13

- Cada entrada se muestra una vez por palabra, con todas sus formas
  debajo. Las formas de un verbo y las de sus participios salían bajo
  dos copias de la entrada (*concito*: *concio* y *concieo* dos veces
  cada una), y lo mismo las entradas de WORDS que se muestran igual:
  *qui* tiene una por género y número (*quae* mostraba cada pronombre
  hasta tres veces), y una forma irregular, una por caso (*eadem*).

## 3.12 — 2026-11-13

- Las entradas de una misma palabra que tienen las mismas formas, como
  una palabra de WORDS y su sentido medieval de Latham (*subsisto*,
  *cura*), muestran esas formas una vez, tras la última de ellas, como
  hacía WORDS.
- 114 entradas mostraban en inglés la misma definición de Lewis y Short
  que otra entrada de la misma palabra (*subsisto*, *agmen*), porque la
  3.3 había pasado por alto copias que solo se distinguían por las
  mayúsculas. Ahora solo la tiene la entrada a la que pertenece, y las
  demás vuelven a tener sus propios significados.
- La clave con que se firma el RPM queda fijada en `packaging/build-rpm.sh`,
  que firma solo con ella y, si falta, explica cómo importarla;
  `release.py --rpm` la busca antes que nada. Al día siguiente la reemplazó
  una clave nueva, `8187 0643 CA22 1AF9 0C30 554E BE68 32CD 3599 4948`
  (ed25519, válida hasta 2029), cuya clave pública está en
  `packaging/RPM-GPG-KEY-py-words`.

## 3.11 — 2026-11-11

- En una pantalla de alta resolución con el escritorio escalado (al
  200 % en Plasma, por ejemplo), las ventanas de la AppImage salían muy
  pequeñas: su Tk 8.6 no hacía caso de la escala que el escritorio da a
  los programas X11 (`Xft.dpi`). Ahora las ventanas la leen, y su texto
  y su tamaño crecen con ella. El RPM, con el Tk 9 del sistema, ya
  estaba bien.
- `tools/release.py --rpm` envía también el RPM fuente firmado a Copr
  (`--no-copr` lo omite), y los RPM se firman siempre. Los README dan
  primero la instalación desde Copr.

## 3.10 — 2026-11-11

- **Un paquete RPM para Fedora** (`packaging/`), firmado y adjunto a cada
  versión con su clave pública. Instala el programa en
  `/usr/share/py-words`, la orden `py-words` (con las órdenes de la
  AppImage), los cuatro accesos del menú y el icono. `build-rpm.sh --sign`
  lo firma y se niega a empaquetar una clave privada, y
  `tools/release.py --rpm` lo construye y lo adjunta.
- La página web termina con el logo de la Universidad de los Andes
  (Facultad de Artes y Humanidades) y su aviso legal, como lo pidió la
  universidad.
- La antigua dirección del sitio, <https://nicolasvaughan.org/py-words/>,
  lleva a <https://nivaca.pythonanywhere.com/> con la búsqueda; la
  versión que funciona en el navegador está ahora en `browser/`.

## 3.9 — 2026-11-09

- `words_web.py` puede servir a todos: `public_app()` (la aplicación
  WSGI para un servidor web, como PythonAnywhere) y `--public` guardan
  los ajustes, los idiomas, el modo oscuro y las búsquedas anteriores de
  cada visitante en las cookies de su navegador, y no guardan nada en el
  servidor. Sin cookies, la página sigue el idioma del navegador.

## 3.8 — 2026-11-06

- En la ventana, cambiar el idioma de la interfaz ya no deja las partes
  de la ventana hechas antes atadas a los cambios del aspecto y de las
  fuentes, lo que daba errores tras cada cambio.
- Si el archivo de un idioma de la interfaz está mal, la ventana sigue
  en el idioma en que estaba y dice por qué en la barra de estado. Antes
  seguía en inglés sin decir nada.

## 3.7 — 2026-11-06

- `words_install.py --uninstall` quita en Linux solo los archivos
  `.desktop` y los iconos (`py-words.png` y `.svg`, en todos los tamaños
  instalados, incluso uno que el programa ya no tiene), y nada más.
  `icons/linux/uninstall.sh` quita lo mismo, por sus nombres exactos.
- Los títulos, la página web y los accesos del menú dicen “A Latin
  Dictionary” (“Un diccionario de latín” en español).

## 3.6 — 2026-11-05

- `words_install.py --only-gui` añade solo el acceso de la ventana al
  menú, y quita los otros tres si estaban.
- Los scripts que hacen el zip y la AppImage están ahora en `tools/`:
  `tools/bundle-zip.py` y `tools/bundle-appimage.py`.
- `tools/icons.py` hace todos los iconos de `icons/` a partir de
  `icons/py-words.svg`, con Inkscape y Pillow.

## 3.5 — 2026-11-03

- **Una AppImage para Linux**: un solo archivo, con un Python propio (con
  Tk), que funciona sin instalar nada. Abre la ventana, y un primer
  argumento elige otro programa (`cli`, `tui`, `web`, `edit` ...).
  `bundle-appimage.py` la hace, y un flujo de trabajo de GitHub la añade a
  la versión publicada de cada etiqueta que se sube.
- `bundle-zip.py` escribe el zip en `dist/`, y la AppImage va también
  ahí.
- El diccionario no se puede editar donde no se puede escribir en su
  carpeta de datos, como en la AppImage: “Edit dictionary…” (“Editar
  diccionario…”) aparece en gris, y los editores dicen por qué en vez de
  fallar al guardar.
- La versión se muestra en el título de la ventana y de los editores, y
  al empezar el modo interactivo.
- `tools/release.py` publica una versión en GitHub y en Codeberg.

## 3.4 — 2026-10-31

- Con las grafías medievales, la e de una palabra que se encuentra
  puede ser también ae u oe: *queruntur* da *queror*, y también
  *quaeruntur*, de *quaero*. Solo se añaden entradas frecuentes, y no
  para una e final, así que *esse*, *bene* o *ille* no dan nada más.
- Las ventanas se ven mejor. En Linux, el modo claro tiene los colores
  de la página web en lugar del tema gris sencillo de Tk; en los dos
  modos “Look up” (“Buscar”) va en el color de acento, las casillas
  tienen una marca de verificación y los resultados tienen más espacio.
- La ventana busca las palabras que se le dan en su línea de comandos
  (`python3 words_gui.py perspicio`; con `-e`, hacia el latín).
- Algunas palabras mostraban dos veces el mismo significado (*diligo*,
  *abnego*, *os*): una definición de De Miguel o de Lewis y Short se
  había dado a todas las entradas con las mismas raíces. Ahora solo la
  tiene la entrada a la que pertenece, y 1935 significados en español y
  1040 en inglés vuelven a ser los de sus propias entradas. El README
  pone esta corrección en la 3.3, pues se hizo antes de que cambiara el
  número de versión.
- En la búsqueda hacia el latín, los significados ya no muestran las
  barras (|) con que WORDS marca los sentidos adicionales de una
  palabra.
- También en la página web el commit de “About” (“Acerca de”) es un
  enlace. El README presenta krunner-py-words, que pone el diccionario
  en KRunner.

## 3.3 — 2026-10-26

- “About” (“Acerca de”; en la ventana, la terminal, la página web, `~A`
  y `--version`) da el commit del que viene el programa, como la
  dirección de ese commit en GitHub; en la ventana es un enlace con el
  hash corto. El zip y el sitio web lo llevan en un archivo `COMMIT`.
- El menú Help (Ayuda) de la ventana tiene “Web page” (“Sitio web”),
  que abre la página del proyecto en GitHub.
- Los documentos, “Acerca de”, la ayuda y `--help` dicen que WORDS fue
  el punto de partida, que su código y sus datos se rediseñaron, y que
  py-words incluye ahora un nuevo diccionario inglés (Lewis y Short) y
  dos nuevos diccionarios españoles (Echave-Sustaeta y De Miguel).

## 3.2 — 2026-10-25

Esta etiqueta incluye también la 3.1, que no tuvo una propia.

### Nuevo

- **El diccionario tiene 93 370 entradas.** Lewis y Short aportaron 6653
  palabras raras y 1783 nombres; el *Nuevo diccionario latino-español
  etimológico* (1867) de R. de Miguel, 25 149 palabras y nombres, y Latham,
  16 995 palabras medievales más.
- Los significados en español vienen de De Miguel (50 678, sus
  definiciones enteras, con su ortografía) y de Echave-Sustaeta (168)
  donde tienen la palabra; los otros 42 515 son traducciones. Los
  resultados nombran la fuente tras el significado: “(De Miguel)”.
- Los significados en inglés vienen de Lewis y Short (31 755) donde tienen
  la palabra y el sentido; los demás son los de WORDS. Los resultados dicen
  “(Lewis and Short)” tras ellos.
- En la 3.1, la versión en línea arranca con una barra de carga, y su
  zip es más pequeño (3,2 MB en lugar de 4,4): los significados en
  francés, alemán, catalán y gallego se descargaban solo cuando se
  elegía su idioma.

### Cambios

- Solo quedan el inglés y el español como idiomas de los significados;
  se quitaron los significados en francés, alemán, catalán y gallego,
  tomados de Collatinus.
- Los ajustes son 18 en lugar de 33, en tres grupos: algunos se
  volvieron uno, otros están ahora siempre activos, otros recibieron
  nombres más claros. Se fueron `show_examples`, `unknowns_only` y
  `word_list_check`. Los archivos de configuración con los nombres
  antiguos se siguen leyendo.
- Las variables de entorno son ahora `$PY_WORDS_DATADIR`,
  `$PY_WORDS_CONFIG`, `$PY_WORDS_HISTORY` y `$PY_WORDS_CACHE`; las
  antiguas `$WHITAKERS_WORDS_...` siguen funcionando.
- Iconos nuevos. Las pruebas de las ventanas se ejecutan con Xvfb.

## 3.0 — 2026-10-23

Esta etiqueta incluye también la 2.16, que no tuvo una propia; el nuevo
primer número señala los cambios de la 2.16.

### Nuevo

- **Las vocales largas.** Las formas las muestran en la raíz y en la
  desinencia (*amīc-ōrum*, *am-ābat*, *ros-ā*), a partir de los lemas y
  los modelos de Collatinus, de Yves Ouvrard y Philippe Verkerk. El
  nuevo archivo `data/quantities.xml` tiene las raíces, y las
  desinencias tienen un atributo `long` en `data/inflections.xml`; el
  parámetro `show_long_vowels` las oculta.
- Los significados pueden estar también en francés, alemán, catalán y
  gallego, tomados de los lemas de Collatinus.
- Las grafías medievales se reconocen de un modo más general (*michi*,
  *ecclesie*, *hystorie*), se entiende la prodelisión de est
  (*amatust*, *bonumst*), y dos palabras declinadas juntas
  (*rempublicam*) dan solo las formas que concuerdan. Se añadieron seis
  abreviaturas (*Agr.*, *Kalen.* ...) y la forma *quaesumus*: 44 386
  entradas.
- El programa dice de dónde viene su diccionario (WORDS, Latham,
  Echave-Sustaeta y Collatinus) y bajo qué licencia, en “About” (“Acerca
  de”), en una nueva última sección de la ayuda, “Sources and licence”
  (“Fuentes y licencia”), en el README y en `docs/`. Los diccionarios y
  las personas a quienes Collatinus agradece reciben aquí también el
  agradecimiento.

### Cambios

- **La licencia es ahora la Licencia Pública General de GNU, versión 3
  o posterior** (hasta la 2.15, la licencia MIT), para que py-words
  pueda tomar código y datos de Collatinus.
- Se quitaron los ajustes que escribían los archivos WORD.OUT, WORD.UNK
  y WORD.STA, junto con los archivos. `-o FILE` guarda los resultados en
  un archivo; un archivo de configuración que todavía tenga esos ajustes
  se lee sin quejas.
- El modo oscuro se elige con una luna (☾), que se vuelve un sol (☀)
  mientras la ventana o la página están oscuras, en lugar de la casilla
  “Dark mode” (“Modo oscuro”).
- El botón “Usual settings” se llama ahora “Default settings” (“Ajustes
  por defecto”).

## 2.15 — 2026-10-22

Esta etiqueta incluye también la 2.14.

- El diccionario se comparó con la lista de latín medieval de R. E.
  Latham, y ahora tiene 44 380 entradas (antes, 39 846), todas con sus
  significados en español: 2444 sentidos medievales de palabras que ya
  tenía, 21 significados corregidos, 1140 palabras y categorías
  gramaticales nuevas y 1204 variantes ortográficas, con el código de
  fuente M.
- En la 2.14, el diccionario se comparó con el vocabulario básico
  latín-español de J. Echave-Sustaeta: se corrigieron 321 entradas y se
  añadieron 254, en inglés y en español, con el nuevo código de fuente
  A.
- Una entrada puede tener varias fuentes (`source="O M"`), y los códigos
  las muestran con “+” (`[XXXCO+M]`); los editores del diccionario tienen
  un campo “otras fuentes”, y `words_check.py` revisa cada una.
- Los menús de la ventana siguen también el modo oscuro.
- `tools/screenshots.py` hace las imágenes del README.

## 2.13 — 2026-10-22

- Primera versión en este repositorio: py-words, un diccionario
  latín-inglés-latín y latín-español-latín, hecho a partir de WORDS, el
  programa de William Whitaker, con su código y sus datos rediseñados en
  Python. Analiza palabras latinas y encuentra el latín de palabras
  inglesas o españolas, en una ventana (`words_gui.py`), en la línea de
  comandos (`words.py`), a pantalla completa en la terminal
  (`words_tui.py`) y en un navegador web (`words_web.py`), con dos
  editores del diccionario.
- Los textos en español de los programas y del README tratan al usuario
  de usted, y no de tú.

## 1.0 a 2.12 — antes del 2026-10-22

Estas versiones son anteriores al repositorio y no tienen fechas.

- 2.12: la ventana es más fácil de leer: la palabra buscada va más
  grande, la forma de diccionario en negrita, y los códigos, las formas
  y las notas en otros colores. Un clic en la primera palabra de una
  entrada, o un doble clic en cualquier palabra, la busca; los códigos y
  los análisis se explican solos bajo el puntero. Tres menús en lugar de
  cuatro botones, un menú del botón derecho y Ctrl y F en los
  resultados. La página web tiene lo mismo, a partir de `layout.py`.
- 2.11: las palabras escritas con marcas de cantidad, breves, diéresis o
  las ligaduras æ y œ se leen bien (*amīcus* se buscaba como “am” y
  “cus”).
- 2.10: “Fuzzy search” (“Búsqueda aproximada”) es una casilla en la
  pantalla principal de la ventana y de la página web.
- 2.9: la versión en línea arranca más rápido, con la caché del
  diccionario guardada en el navegador (IndexedDB).
- 2.8: una ayuda en cada programa (`guide.py`): “Help” (“Ayuda”), F1,
  `~H` y `--guide`.
- 2.7: **una búsqueda aproximada**: cuando una palabra de tres letras o
  más no encuentra nada, la siguen los resultados de hasta tres grafías
  cercanas (“amicuss” encuentra *amicus*); `--no-fuzzy` la desactiva.
- 2.6: la versión en línea recoge una versión nueva en la visita
  siguiente.
- 2.5: el diccionario está en línea, en
  <https://nicolasvaughan.org/py-words/>, publicado en GitHub Pages con cada
  envío.
- 2.4: una primera versión que funciona en el navegador, sin servidor
  (Pyodide).
- 2.3: las capturas de pantalla del README en español muestran los
  programas en español.
- 2.2: modo oscuro para las ventanas y la página web.
- 2.1: **todo el diccionario en español**, traducido del inglés, y la
  interfaz en español (`data/interface/es.xml`). Los editores editan
  también los significados en otro idioma. `README_es.md`.
- 2.0: los significados pueden estar en otros idiomas además del
  inglés, un archivo por idioma en `data/languages/`; cada entrada,
  forma irregular y afijo tiene un `id` estable.
- 1.8: `words_web.py`, el diccionario en un navegador web desde un
  pequeño servidor local; el análisis está escrito en Python llano, sin
  las estructuras que conservaba del programa en Ada.
- 1.7: `words_tui.py`, el diccionario a pantalla completa en la
  terminal.
- 1.6: las búsquedas se recuerdan entre sesiones, y las comparten la
  línea de comandos y la ventana.
- 1.5: un diálogo “Settings…” (“Ajustes…”) en la ventana; el parámetro
  `use_glosses`.
- 1.4: los análisis se escriben con las abreviaturas de las Leipzig
  Glossing Rules (`GEN.PL`, `2SG.PRF.ACT.IND`), guardadas en
  `data/gloss.xml`.
- 1.3: formas de diccionario corregidas de los numerales con una sola
  raíz y de los ejemplos ingleses del subjuntivo; más pruebas de
  regresión.
- 1.2: los dos editores del diccionario comparten una sola
  implementación (`editor.py`), y se corrigen tres de sus errores.
- 1.1: los editores del diccionario ya no pierden cambios; los nombres
  de las fuentes se guardan en `data/sources.xml`.
- 1.0: primera versión pública: WORDS, el diccionario latino de William
  Whitaker, en Python, a partir de su versión en Ada, con sus datos en
  XML.
