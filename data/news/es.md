- 3.52:
  - Tres significados en español (*ordinatrum*, *ordinatralis*,
    *ordinatraliter*) dicen “computador” en lugar de “ordenador”.
- 3.51:
  - La documentación y la ayuda, revisadas en español y en inglés, y
    corregidos los datos que ya no valían: la dirección del repositorio de
    F-Droid, la glibc que necesita el instalador de Linux (2.28) y, en los
    manuales, el repositorio APT y `--meanings-from`.
  - Algunos mensajes en español que trataban de tú tratan ahora de usted.
- 3.50:
  - Las versiones ya no traen Flatpak (el último está en la 3.49):
    quien lo quiera lo hace desde el código con
    `tools/bundle-flatpak.py`, y `tools/release.py` lo hace solo con
    `--flatpak`.
- 3.49:
  - Los resultados pueden mostrar solo las entradas de uno de los
    diccionarios con que se hizo py-words (WORDS, Latham, Lewis y Short
    y el Wiktionary en inglés; De Miguel, Echave-Sustaeta y el Wiktionary
    en español): la lista junto a “Buscar en” con Local, F5 en la
    terminal, `~M` y `--meanings-from`.  Una palabra que no tiene muestra
    sus entradas de siempre.
- 3.48:
  - 1503 palabras raras, medievales y modernas del Wiktionary en inglés,
    con sus significados (código de fuente w): el diccionario tiene
    94 876 entradas.
  - Significados en español del Wiktionary en español para 265 entradas
    cuyo español era solo una traducción; los resultados dicen
    “(Wiktionary)”.
- 3.47:
  - El instalador para Linux (`.run`) abre la ventana en sistemas sin las
    bibliotecas de X11 que Qt necesita, como la AppImage desde la 3.46.
  - Su compilación nombra cada paso, y el instalador dice por qué se
    detiene cuando la respuesta a su pregunta no es un sí.
- 3.46:
  - La AppImage se abre en sistemas sin las bibliotecas de X11 que Qt 6.5
    y posteriores necesitan (un Ubuntu 22.04 recién instalado no tiene
    `libxcb-cursor` ni otras siete): las lleva, y usa cada una solo si el
    sistema no la tiene.
- 3.45:
  - La ventana (Qt y Tk) tiene Ayuda > Novedades…, con las notas de cada
    versión, la más reciente primero, en el idioma de la interfaz.
- 3.44:
  - Logeion: se piden cuatro páginas a la vez, con la cuenta en la barra
    de estado de la ventana, y una búsqueda se puede detener (Detener, o
    Esc en la terminal).  El DMLBS muestra las entradas de sus verbos, que
    pone en el infinitivo, en lugar de “See: indicare”, y sus lemas ya no
    se cortan en sitios raros.
  - La ventana tiene Ver > Atrás y Adelante, las teclas de `words_tui.py`
    (F2 a F9), letras para sus menús, y abre con su último tamaño; las
    ventanas del editor tienen las teclas de `words_edit.py`.
  - Las órdenes con `~` funcionan en los archivos de palabras y en
    `words_tui.py`, que además acepta palabras que buscar y `-e`,
    `--logeion` y `--local`.
  - La página web es más fácil de usar en el teléfono (un toque busca una
    forma) y se hace diez veces más rápido.
  - Si falla el guardado del editor o la recarga del diccionario, ya no se
    pierde trabajo; las terminales pequeñas y los escritorios sin bandeja
    ya no dejan un programa roto u oculto.
- 3.43:
  - La ventana puede seguir en segundo plano, con su icono en la bandeja
    del sistema, y se abre entonces al instante, también al arrancarla
    otra vez; Diccionario > Salir puede cerrar solo la ventana, y
    py-words puede empezar con la sesión, en la bandeja (tres ajustes
    nuevos; `--background` y `--no-tray`).
  - En PythonAnywhere, donde no se llega a Logeion, la página web lo dice
    y enlaza la misma búsqueda en py-words.uniandes.edu.co.
- 3.42:
  - Las entradas de Logeion se leen mejor: el DMLBS conserva sus saltos
    de línea, cada sentido aparte y sus citas debajo, con sangría, un
    grupo (a, b, c ...) por línea; cada artículo de Du Cange es un
    párrafo.
- 3.41:
  - El identificador del Flatpak es `io.github.nivaca.py-words` (era
    `io.github.nivaca.PyWords`), como lo pide Flathub; el Flatpak de la
    3.40 se quita con `flatpak uninstall --user io.github.nivaca.PyWords`.
- 3.40:
  - De nuevo un Flatpak (`py-words-v.3.40.flatpak` entre los archivos de la
    versión), ahora sobre la base de Qt para PySide6 y el runtime de KDE;
    `tools/bundle-flatpak.py` lo hace, y `tools/release.py` lo firma y lo
    publica.
- 3.39:
  - El aviso de cookies de la página web pública vuelve a aparecer: su
    script necesita `'unsafe-eval'` en la Content-Security-Policy de la
    página.
- 3.38:
  - Sin PySide6, las ventanas se abren en su forma antigua, con Tk
    (`words_gui_tk.py`, `words_edit_gui_tk.py`).
  - Un PySide6 instalado con pip en `~/.local` ya no hace caer las
    ventanas: el RPM y el .deb arrancan Python sin los paquetes del
    usuario, y desde la carpeta las ventanas vuelven a arrancar así cuando
    hace falta.
  - La carpeta es un proyecto de uv (`pyproject.toml`, `uv.lock`):
    `uv run words_gui.py` hace su entorno, con PySide6, y abre la
    ventana.
  - Ajustes… en la ventana: “Ventanas hechas con” Qt (PySide6) o Tk,
    para la ventana y el editor, desde el próximo arranque
    (`windows` en `[appearance]` de `config.toml`).
- 3.37:
  - Las ventanas (el diccionario y su editor) se hacen con Qt, mediante
    PySide6, en lugar de Tk: las mismas ventanas, ajustes y teclas, con
    un aspecto más cuidado (campos redondeados, el botón principal en el
    color de la página web, un modo oscuro que cambia todas las ventanas
    a la vez). El RPM y el .deb necesitan PySide6; la AppImage y los
    instaladores lo traen.
- 3.36:
  - Los instaladores para Windows y macOS ya no se publican: se hacen en
    ese sistema a partir del código fuente, con
    `tools/bundle-installer.py`, que los escribe en `build/installers/`.
  - Las versiones se publican solo en GitHub, ya no en Codeberg;
    `tools/release.py` manda primero el RPM a Copr y no publica nada si
    falla la construcción.
  - “Línea de comandos”, no “línea de órdenes”, en los textos en español.
- 3.35:
  - Leer en contexto: en una línea, la lectura de cada palabra que cuadra
    con su frase va primero (`tagger.py`, con las sucesiones de etiquetas
    del LASLA contadas para Collatinus; parámetro read_in_context).
  - El vocabulario de un texto: sus lemas, los más frecuentes primero
    (`-V`, `~V`, “Vocabulario de las palabras” en la ventana, el botón
    “Vocabulario” en la página web y en la app para Android).
  - El acento, marcado en las formas con el parámetro show_stress.
- 3.34:
  - Las lecturas más usuales primero: las entradas de una palabra se ordenan
    según las veces que aparecen en los textos latinos del LASLA, tal como
    las contó Collatinus (`data/frequencies.xml`, `usage.py`; véase “Las
    lecturas más usuales primero”).
  - -iis escrito -is (gaudis, conubis) se lee también cuando la palabra
    se encuentra de otro modo; modoquest es modo + -que + est.
  - Se añadieron al diccionario Aeneas, Caelius y sanguen.
- 3.33:
  - La página web pública muestra el aviso de consentimiento de cookies
    de la Universidad de los Andes (Usercentrics); la página local sigue
    sin él.
  - Los archivos de cada versión se hacen en `build/release/`; en `dist/`
    quedan solo el RPM, el zip y el código fuente más recientes.
- 3.32:
  - Logeion responde desde el instalador para Windows: las conexiones con
    él confían en los certificados de certifi además de los del sistema
    (a Windows le faltaba la raíz que manda el servidor de Logeion).
  - Cada versión se publica en Zenodo (`tools/zenodo.py`), con el README
    entero como descripción.
- 3.31:
  - “En Android”, en “Instalación”: cómo tener py-words para Android
    (desde sus versiones publicadas, con Obtainium o desde su repositorio
    de F-Droid).
  - `tools/release.py` encuentra también py-words para Android en
    `../../Android/py-words-android`.
  - Los flujos que añaden la AppImage y los instaladores a una versión
    esperan la que publica `tools/release.py`.
- 3.30:
  - Cada versión firmada: cada archivo publicado (el zip, la AppImage, los
    instaladores, el .deb, el RPM) trae su firma OpenPGP (`.asc`), con
    `SHA256SUMS` y su firma, y con la clave pública; la etiqueta va firmada
    también.  `tools/release.py` comprueba cada firma con la clave publicada
    antes de publicar nada.  Véase “Cómo comprobar una descarga”.
- 3.29:
  - Instaladores para Windows, macOS y Linux, cada uno con un Python
    propio, así que no hace falta nada más: un programa de instalación
    para Windows (Inno Setup; para el usuario o para todos, menú Inicio,
    PATH, desinstalador), un `.pkg` para macOS (Apple silicon e Intel; la
    ventana, los programas de Terminal y la orden `py-words`) y un `.run`
    para Linux (para el usuario o, con `sudo`, para todos; entradas del
    menú, orden, desinstalador).  Véase “Instaladores (Windows, macOS,
    Linux)”.
  - `tools/bundle-installer.py` los hace; el flujo de trabajo
    `.github/workflows/installers.yml` los hace en GitHub, instala y prueba
    cada uno en su sistema, y los añade a la versión publicada.
    `tools/release.py` hace el de Linux, y `--installers` copia los demás a
    Codeberg.
- 3.28:
  - El código del idioma de la interfaz (EN, ES o LA) aparece en la
    ventana principal de cada programa, como en la página web del autor:
    abajo a la derecha de la ventana, junto a la luna, y en la página web
    como un botón redondo antes de la luna; un clic abre la lista de los
    idiomas.  En `words_tui.py` el código está a la derecha de la línea de
    arriba, y F6 lo cambia.
- 3.27:
  - Un paquete .deb para Debian, Ubuntu y sus derivados
    (`packaging/build-deb.py`), adjunto a cada versión con su firma OpenPGP
    (`.deb.asc`, con la clave del RPM).  Instala lo mismo que el RPM y se
    hace solo con la biblioteca estándar de Python, así que se puede hacer
    en Fedora.  Véase “Un paquete .deb (Debian, Ubuntu)”.
  - `tools/release.py` lo hace, lo firma y lo adjunta (`--no-deb` no).
- 3.26:
  - Un manual de usuario en PDF, en español, inglés y latín medieval
    (`docs/MANUAL_es.pdf`, `MANUAL_en.pdf`, `MANUAL_la.pdf`, con sus
    fuentes en LaTeX): la instalación, los cuatro programas, cómo leer los
    resultados, Logeion, los ajustes, los editores y las teclas, con
    tablas de los códigos, las abreviaturas, las opciones y las teclas.
    El RPM los instala.
  - La interfaz puede estar también en latín medieval (“Latina” en
    “Idioma de la interfaz”, `--interface la`): los menús, botones,
    mensajes y ayuda.  Los significados siguen en inglés o en español.
  - El README en latín medieval, `README_la.md`, con capturas en latín.
- 3.25:
  - `docs/LICENCIAS_es.md` (y `docs/LICENCES.md`, en inglés) enumera el
    software libre que usa py-words, con la licencia de cada uno: con qué
    funciona, el código que incorporó, lo que llevan o necesitan la
    AppImage y el RPM, y las herramientas con que se hace.  El RPM
    instala los dos.
- 3.24:
  - En una pantalla de alta resolución escalada al 200 %, el texto de las
    ventanas sigue la escala aunque fontconfig fije una resolución (una
    regla de 96 DPI en la configuración de fontconfig del usuario lo
    dejaba a la mitad de su tamaño con el Tk 9 del RPM).
- 3.23:
  - El diccionario de Logeion es el DMLBS mientras no se elija otro, en
    todos los programas (antes, todos los diccionarios); una elección ya
    hecha se conserva.
  - En la página web, “Buscar en” ofrece py-words o Logeion.
- 3.22:
  - La página web también puede mostrar las entradas de Logeion: “Buscar
    en” (Local o Logeion) y, junto a ella, el diccionario de Logeion,
    como en la ventana.  En un servidor para todos son de cada
    visitante, en sus cookies.  Véase “Logeion”.
- 3.21:
  - La documentación ya no describe la versión que funcionaba en el
    navegador (Pyodide), que ya no existe: el apartado “En línea” del
    README y las descripciones de docs/.  El programa no cambia.
- 3.20:
  - Se necesita Python 3.13 o posterior (antes, 3.11), como en los
    demás programas del autor.  La AppImage lleva su propio Python 3.13
    y todas las Fedora compatibles tienen uno más reciente, así que solo
    afecta a quien use el zip con un Python más antiguo.
- 3.19:
  - La documentación y los comentarios del código se leen de forma más
    llana y natural, en inglés y en español; el programa es el mismo.
    Se corrigen datos que ya no valían: ya no hay sitio, la versión en
    el navegador se describe en pasado y las pruebas (366) se corren con
    `tools/test.py`.
- 3.18:
  - Con Logeion, cada palabra muestra primero su análisis, como lo da
    este programa pero sin sus significados (*dixi*: *dico, dicere,
    dixi, dictus*, *dix-ī 1SG.PRF.ACT.IND*), y luego las entradas de
    Logeion.  Cada entrada muestra solo su forma de diccionario y su
    categoría, y las entradas iguales salen una vez con todas sus formas
    (las cuatro de *dico*, las ocho de *quae*).  La página propia de una
    forma solo se muestra si Lewis y Short la tiene (*arma*, no *dixi*).
  - La fuente, el diccionario de Logeion y la dirección elegidos por
    última vez se guardan para el próximo arranque de todos los
    programas (`[logeion]` y `[search]` en el archivo de configuración);
    `--local`, `--logeion`, `--dictionary` y `-e` los cambian para una
    ejecución.
  - En el modo interactivo, `~G` cambia entre Local y Logeion
    (“~G: Local → Logeion”) y `~D` elige el diccionario de Logeion;
    también sirven en los archivos.
  - En una terminal, los resultados más largos que la pantalla se abren
    en el paginador (`less`, o `$PAGER`), y los resultados de la línea de
    comandos y de `words_tui.py` salen en color (`NO_COLOR` lo desactiva).
  - El sitio de `nicolasvaughan.org/py-words/` ya no existe, ni su
    código (`pages/`); el diccionario en línea está en
    nivaca.pythonanywhere.com.
  - Las pruebas se ejecutan a la vez con `tools/test.py` (cerca de un
    minuto y medio en lugar de nueve).
- 3.17:
  - Logeion como segunda fuente (véase “Logeion”): la ventana (“Buscar
    en”: Local o Logeion), `words_tui.py` (F8) y la línea de comandos
    (`--logeion`) pueden mostrar, en lugar de las entradas de este
    diccionario, las de Logeion para los lemas de las palabras, que se
    analizan aquí primero (Logeion no analiza las formas flexionadas).
    Una lista junto a “Buscar en” (F5 en la terminal, `--dictionary` en
    la línea de comandos) muestra solo uno de sus diccionarios, o todos.
    Mientras tanto, la otra dirección, el idioma de los significados, la
    búsqueda aproximada y el editor del diccionario quedan en gris.
  - Ya no se hace el Flatpak, y la versión que funcionaba en el
    navegador ya no existe, ni su código (`pages/index.html`,
    `pages/app.js`, `pages/build.py --browser`).
  - Las pruebas de las ventanas se ejecutan en una pantalla virtual
    propia (Xvfb), sin `xvfb-run` y fuera de la vista.
  - Las listas de `words_tui.py` (F5, F6) muestran su título entero.
- 3.16:
  - El texto seleccionado en los resultados de la ventana se puede leer:
    se dibujaba con los colores de los resultados (un lema, en el modo
    claro, con el color mismo de la selección) y, donde los resultados
    no tenían el foco, en blanco sobre gris claro.  Ahora es blanco sobre
    el color de la selección, en los dos aspectos.
- 3.15:
  - La ventana tiene un menú Editar, con Cortar, Copiar y Pegar (Ctrl y
    X, C, V), para el cuadro de búsqueda y el de “Buscar en los
    resultados”, o para copiar texto seleccionado en los resultados.
  - En la terminal, F7 copia todos los resultados, tal como son (sin
    cortar al ancho de la pantalla), con el programa de portapapeles del
    sistema (wl-copy, xclip, xsel, pbcopy, clip) o, si no, con la propia
    terminal.  Cuando las teclas no caben en la última línea (como en 80
    columnas), se omiten las que van entre F5 y F10, para que siempre se
    vean F1 (la ayuda, que las enumera todas) y F10 (salir).
  - El programa es también un Flatpak, un solo archivo adjunto a las
    versiones 3.15 y 3.16 (después ya no se hace).
  - La versión que funcionaba en el navegador (Pyodide) ya no se
    publica: su dirección lleva también al servidor, y `pages/build.py`
    solo la construye con `--browser`.
- 3.14:
  - La interfaz de terminal arranca en la AppImage.  El Python de la
    AppImage no podía leer cómo se describen la mayoría de las terminales
    (las de 256 colores, como en Fedora y en Debian 12 y posteriores), y el
    `tui` se detenía enseguida con “setupterm: could not find terminal”.
    Ahora la AppImage lleva esas descripciones en una forma que puede leer.
- 3.13:
  - Cada entrada se muestra una vez por palabra, con todas sus formas
    debajo.  Las formas de un verbo y las de sus participios salían bajo
    dos copias de la entrada (*concito*: *concio* y *concieo* dos veces
    cada una), y lo mismo las entradas de WORDS que se muestran igual:
    *qui* tiene una por género y número (*quae* mostraba cada pronombre
    hasta tres veces), y una forma irregular una por caso (*eadem*).
- 3.12:
  - Las entradas de una misma palabra que tienen las mismas formas, como
    una palabra de WORDS y su sentido medieval de Latham (*subsisto*,
    *cura*), muestran esas formas una vez, tras la última de ellas, como
    hacía WORDS, en lugar de tras cada una.
  - 114 entradas mostraban en inglés la misma definición de Lewis y
    Short que otra entrada de la misma palabra (*subsisto*, *agmen*):
    ahora solo la tiene la entrada a la que pertenece, y las demás
    vuelven a tener sus propios significados (véase “Los significados
    en español”).
- 3.11:
  - En una pantalla de alta resolución con el escritorio escalado (por
    ejemplo al 200 % en Plasma), las ventanas de la AppImage salían muy
    pequeñas: su Tk (8.6) no hacía caso de la escala que el escritorio da
    a los programas X11 (`Xft.dpi`).  Ahora las ventanas la leen, y su
    texto y su tamaño crecen con ella.  (El RPM, con el Tk 9 del sistema,
    ya estaba bien.)
  - `tools/release.py --rpm` envía también el RPM firmado a Copr
    (`--no-copr` lo omite).
- 3.10:
  - Un paquete RPM para Fedora (`packaging/`), firmado, que se publica con
    cada versión, con su clave pública: instala el programa en
    `/usr/share/py-words`, la orden `py-words` (con las órdenes de la
    AppImage), los cuatro accesos del menú y el icono.  Véase “Un paquete
    RPM (Fedora)”.
  - La página web termina con el logo de la Universidad de los Andes
    (Facultad de Artes y Humanidades) y su aviso legal.
  - La antigua dirección del sitio, <https://nicolasvaughan.org/py-words/>,
    lleva a <https://nivaca.pythonanywhere.com/> con la búsqueda; la
    versión que funciona en el navegador está ahora en `browser/`.
    Véase “En línea”.
- 3.9:
  - `words_web.py` puede servir a todos: `public_app()` (la aplicación
    WSGI para un servidor web, como PythonAnywhere) y `--public` guardan
    los ajustes, idiomas, modo oscuro y búsquedas anteriores de cada
    visitante en las cookies de su navegador, y no guardan nada en el
    servidor.  Sin cookies, la página sigue el idioma del navegador.
    Véase “En línea”.
- 3.8:
  - En la ventana, cambiar el idioma de la interfaz ya no deja las
    partes de la ventana hechas antes atadas a los cambios del aspecto
    y de las fuentes, lo que daba errores tras cada cambio.
  - Si el archivo de un idioma de la interfaz está mal, la ventana sigue
    en el idioma en que estaba y dice por qué en la barra de estado
    (antes seguía en inglés sin decir nada).
- 3.7:
  - `words_install.py --uninstall` quita en Linux solo los archivos
    `.desktop` y los iconos (`py-words.png` y `.svg`, en todos los tamaños
    instalados, incluso uno que el programa ya no tiene), y nada más.
  - `icons/linux/uninstall.sh` quita lo mismo: los cuatro accesos y los
    iconos, por sus nombres exactos.
  - Los títulos, la página web y los accesos del menú dicen “Un
    diccionario de latín” (en inglés, “A Latin Dictionary”).
- 3.6:
  - `words_install.py --only-gui` añade solo el acceso de la ventana (y
    quita los otros tres, si estaban de antes); `--uninstall` quita los
    accesos, como antes.
  - Los scripts que hacen el zip y la AppImage están ahora en `tools/`:
    `tools/bundle-zip.py` y `tools/bundle-appimage.py`.
  - `tools/icons.py` hace todos los iconos de `icons/` a partir de
    `icons/py-words.svg`, con Inkscape y Pillow.
- 3.5:
  - Una AppImage para Linux: un solo archivo, con un Python propio (con Tk),
    que funciona sin instalar nada.  Abre la ventana, y un primer argumento
    elige otro programa (`cli`, `tui`, `web`, `edit`...).  Véase “Una
    AppImage (Linux)”.
  - `bundle-appimage.py` la hace, y un flujo de trabajo
    (`.github/workflows/appimage.yml`) la hace en GitHub y la añade a la
    versión publicada de cada etiqueta que se sube.
  - `bundle-zip.py` escribe el zip en `dist/` (que crea si hace falta),
    a menos que `-o` dé otra carpeta, y deja `dist/` fuera de él;
    `bundle-appimage.py` escribe la AppImage también ahí.
  - El diccionario no se puede editar donde no se puede escribir en su
    carpeta de datos, como en la AppImage: “Editar diccionario…” aparece
    en gris, y los editores dicen por qué en vez de fallar al guardar.
  - La versión del programa se muestra en el título de la ventana y de
    los editores, y al empezar el modo interactivo (la versión de
    terminal y la página web ya la mostraban).
  - `tools/release.py` publica una versión en GitHub y en Codeberg.
- 3.4:
  - Con las grafías medievales, la e de una palabra que se encuentra
    puede ser también ae u oe: queruntur da queror, y también
    quaeruntur, de quaero (y celum, caelum y coelum).  Solo se añaden
    entradas frecuentes, y no para una e final, así que esse, bene o
    ille no dan nada más.
  - Las ventanas se ven mejor: en Linux, el modo claro tiene los
    colores de la página web (era el tema gris de Tk; Windows y macOS
    conservan el suyo), y en los dos modos “Buscar” va en el color de
    acento, las casillas tienen una marca de verificación, el botón del
    modo oscuro no tiene borde, los resultados tienen más espacio entre
    las líneas y alrededor, y los controles están mejor espaciados.
  - La ventana busca las palabras que se le dan en la línea de comandos
    (`python3 words_gui.py perspicio`; con `-e`, al latín).
- 3.3:
  - “Acerca de” (en la ventana, la terminal, la página web, `~A` y
    `--version`) da el commit del que viene el programa, como la dirección
    de ese commit en GitHub; en la ventana y en la página web es un enlace
    con el hash corto.  El zip y el sitio web lo llevan en un archivo
    `COMMIT` (que hacen `bundle-zip.py` y `pages/build.py`); un clon del
    repositorio se lo pregunta a git.
  - El menú Ayuda de la ventana tiene “Sitio web”, que abre la página
    del proyecto en GitHub.
  - El README presenta krunner-py-words, un ayudante aparte que pone el
    diccionario en KRunner (véase “En KRunner”).
  - Algunas palabras mostraban dos veces el mismo significado
    (*diligo*, *abnego*, *os*): una definición de De Miguel o de Lewis y
    Short se había dado a todas las entradas con las mismas raíces.
    Ahora solo la tiene la entrada a la que pertenece, y 1935
    significados en español y 1040 en inglés vuelven a ser los de sus
    propias entradas (véase “Los significados en español”).
  - En la búsqueda hacia el latín, los significados ya no muestran las
    barras (|) con que WORDS marca los sentidos adicionales de una
    palabra.
  - Los documentos, “Acerca de”, la ayuda y `--help` dicen que WORDS
    fue el punto de partida, que su código y sus datos se rediseñaron, y
    que py-words incluye ahora un nuevo diccionario inglés (Lewis y
    Short) y dos nuevos diccionarios españoles (Echave-Sustaeta y De
    Miguel).
- 3.2:
  - El diccionario tiene ahora 93 370 entradas.  Lewis y Short aportaron
    6653 palabras raras y 1783 nombres, el *Nuevo diccionario latino-español
    etimológico* (1867) de R. de Miguel 25 149 palabras y nombres, y Latham
    16 995 palabras medievales más (véase “Los significados en español”).
  - Los significados en español vienen de De Miguel (50 678, sus
    definiciones enteras, con su ortografía) y de Echave-Sustaeta (168)
    donde tienen la palabra; los otros 42 515 son traducciones.  En
    `data/languages/es.xml` un significado así lleva su fuente
    (`source="m"`), y los resultados la dicen tras el significado: “(De
    Miguel)”.
  - Los significados en inglés vienen de Lewis y Short (31 755, sus
    definiciones hechas con sus glosas) donde tienen la palabra y el
    sentido; los demás son los de WORDS.  Están en `data/languages/en.xml`
    (`source="S"`), y los resultados dicen “(Lewis and Short)” tras ellos.
  - Solo quedan el inglés y el español como idiomas de los significados;
    se quitaron los significados en francés, alemán, catalán y gallego de
    Collatinus.
  - Los ajustes son 18 en lugar de 33, en tres grupos (véase “Ajustes y
    archivos”): algunos se volvieron uno, otros están siempre activos, otros
    recibieron nombres más claros.  Se fueron los ejemplos de glosas en
    inglés (show_examples), unknowns_only y word_list_check.  Los archivos
    de configuración con los nombres antiguos se siguen leyendo.
  - Las variables de entorno son ahora `$PY_WORDS_DATADIR`,
    `$PY_WORDS_CONFIG`, `$PY_WORDS_HISTORY` y `$PY_WORDS_CACHE`; las
    antiguas `$WHITAKERS_WORDS_...` siguen funcionando.
  - En la página web, el enlace a nicolasvaughan.org está bajo el nombre
    del programa, a la izquierda.
- 3.1:
  - La versión en línea arranca con una barra de carga.  La descarga de
    `py-words.zip` la mueve según sus bytes, y las demás etapas (cargar
    Python, descomprimir, leer el diccionario) según lo que tardaron en
    la última visita en ese navegador; mientras Python lee el
    diccionario, la barra avanza con una transición de CSS, que el
    navegador anima aunque la página esté ocupada.  Tras una versión
    nueva, cuando la caché se rehace, cuenta con el tiempo más largo de
    esa primera lectura.
  - El zip en línea es más pequeño (3,2 MB en lugar de 4,4): los
    significados en francés, alemán, catalán y gallego se descargan solo
    la primera vez que se elige su idioma.  El zip guarda solo el
    comienzo de esos archivos, con sus nombres para la lista
    “Significados en” (`pages/build.py`; una prueba nueva comprueba lo
    que escribe).
- 3.0:
  - El nuevo primer número señala, con estos cambios, los de la 2.16: la
    Licencia Pública General de GNU y los datos de Collatinus.
  - El programa dice ahora de dónde viene su diccionario: WORDS, de
    William Whitaker; la *Revised Medieval Latin Word-List* de R. E.
    Latham; *Lengua latina. Vocabulario básico* de J. Echave-Sustaeta, y
    Collatinus, de Yves Ouvrard y Philippe Verkerk.  Estas fuentes, y la
    Licencia Pública General de GNU (versión 3 o posterior), están en
    “Acerca de” (en la ventana, la terminal, la página web, `~A` y
    `--version`), en una nueva última sección de la ayuda, “Fuentes y
    licencia”, en una nueva sección “Fuentes” de este README y al
    comienzo de las descripciones de `docs/`.
  - Los diccionarios y las personas a quienes Collatinus agradece su
    léxico y sus traducciones reciben aquí también el agradecimiento: los
    diccionarios de Gaffiot, Jeanneau, Du Cange y Lewis y Short, la
    extensión del léxico de Philippe Verkerk, el LASLA de Lieja, Pede
    Certo, Jean-Paul Woitrain, José Luis Redrejo y Philipp Roelli (véase
    “Fuentes”).  Los archivos tomados de Collatinus (`fr.xml`, `de.xml`,
    `ca.xml`, `gl.xml`, `quantities.xml`) los nombran en su primer
    comentario.
  - El modo oscuro se elige ahora con una luna (☾), que se vuelve un sol
    (☀) mientras la ventana o la página están oscuras, en lugar de la
    casilla “Modo oscuro”.  No necesita imágenes: son dos letras que
    tienen las fuentes habituales.
  - En la interfaz en inglés, el botón “Usual settings” de los Ajustes se
    llama ahora “Default settings” (en español ya era “Ajustes por
    defecto”), y su pregunta habla ahora del valor por defecto.
- 2.16:
  - py-words se distribuye ahora bajo la Licencia Pública General de
    GNU, versión 3 o posterior (hasta la 2.15, la licencia MIT), para
    poder tomar código y datos de Collatinus, de Yves Ouvrard y Philippe
    Verkerk (véase “Licencia”).
  - Los significados pueden estar también en francés, alemán, catalán y
    gallego (`--language fr`, o la lista “Significados en”), tomados de
    los lemas de Collatinus: 23 044 entradas en francés, 6301 en alemán,
    7624 en catalán y 7699 en gallego; lo demás se muestra en inglés
    (véase “Los significados tomados de Collatinus”).
  - Las formas muestran sus vocales largas, en la raíz y en la
    desinencia (amīc-ōrum, am-ābat, ros-ā), a partir de los lemas y los
    modelos de Collatinus; el parámetro show_long_vowels las oculta
    (véase “Las vocales largas”).  El nuevo archivo `data/quantities.xml`
    tiene las raíces, y las desinencias tienen un atributo `long` en
    `data/inflections.xml`.
  - Las grafías medievales se reconocen de un modo más general (michi,
    ecclesie, hystorie), se entiende la prodelisión de est (amatust,
    bonumst), y dos palabras declinadas juntas (rempublicam) dan solo
    las formas que concuerdan.  Se añadieron seis abreviaturas (Agr.,
    Kalen.…) y la forma quaesumus: el diccionario tiene ahora 44 386
    entradas.
  - Se quitaron los ajustes que escribían los archivos WORD.OUT, WORD.UNK
    y WORD.STA, junto con los archivos (have_output_file,
    write_output_to_file, write_unknowns_to_file, have_statistics_file,
    write_statistics_file e include_unknown_context).  Para guardar los
    resultados en un archivo está `-o ARCHIVO`; un archivo de
    configuración que todavía tenga esos ajustes se lee sin quejas.
- 2.15:
  - El diccionario se comparó con la lista de latín medieval de R. E.
    Latham, y ahora tiene 44 380 entradas (antes, 39 846), todas con sus
    significados en español (véase “Los significados en español”).  De
    ella vinieron 2444 sentidos medievales de palabras que el diccionario
    ya tenía, 21 significados corregidos, 1140 palabras y categorías
    gramaticales nuevas y 1204 variantes ortográficas.  Estas entradas
    tienen el código de fuente M, Latham.
- 2.14:
  - El diccionario se comparó con el vocabulario básico latín-español de
    J. Echave-Sustaeta: se corrigieron 321 entradas y se añadieron 254, en
    inglés y en español (véase “Los significados en español”).
  - Una entrada puede tener ahora varias fuentes (`source="O M"`), y los
    códigos las muestran con “+” (`[XXXCO+M]`); los editores del
    diccionario tienen un campo “otras fuentes” para ellas, y
    `words_check.py` revisa cada una.  El nuevo código de fuente A es
    Echave-Sustaeta.
  - Los menús de la ventana (la barra de menús, sus menús y el menú del
    botón derecho) siguen ahora también el modo oscuro.
  - `tools/screenshots.py` hace las imágenes de este README.
- 2.13:
  - Los textos en español de los programas y del README tratan al usuario
    de usted, y no de tú (por ejemplo, “Escriba una palabra… y pulse
    Intro”, “Haga doble clic”, “Pruebe, por ejemplo:”).
- 2.12:
  - La ventana es más fácil de leer y de usar.  Los resultados son el
    mismo texto, pero más fáciles de recorrer con la vista: la palabra
    buscada va más grande, la forma de diccionario en negrita, y los
    códigos, las formas y las notas en otros colores, también en modo
    oscuro.  Un clic en la primera palabra de una entrada la busca, y
    también un doble clic en cualquier palabra (una palabra de los
    significados se busca en latín, y arm-a busca arma).  Si pone el
    puntero sobre los códigos entre corchetes o sobre un análisis (GEN.PL),
    un recuadro explica qué significan.  El botón derecho abre un menú
    (Copiar, Buscar), y Ctrl y F buscan un texto en los resultados.
  - La ventana tiene ahora tres menús, Diccionario, Ver y Ayuda, en lugar
    de los cuatro botones de antes, y antes de la primera búsqueda muestra
    unos ejemplos para hacer clic.
  - La página web (también la versión en línea) tiene lo mismo: los
    colores, las explicaciones de los códigos y los análisis (también
    tocándolos, en el teléfono), el doble clic y los ejemplos.
  - Qué es cada línea de los resultados, la ventana y la página lo toman
    ahora de `layout.py`, que no necesita Tk.
  - La página web tiene un pequeño enlace a mi página (nicolasvaughan.org)
    arriba a la derecha; se abre en una pestaña nueva, para que el
    diccionario siga abierto.
  - En español, los botones para volver a las fuentes y a los ajustes de
    siempre dicen ahora “Fuentes por defecto” y “Ajustes por defecto”.
  - Se corrigió un aviso de Python al arrancar `words_web.py` (`"\p" is
    an invalid escape sequence`).
- 2.11:
  - Las palabras escritas con marcas de cantidad ya se leen bien.  Antes,
    cada letra con marca partía la palabra en trozos: amīcus se buscaba
    como “am” y “cus”, y lo mismo pasaba con las breves (ămīcŭs), la
    diéresis (poëta) y las ligaduras æ y œ (cælum).  Ahora las marcas se
    quitan antes de buscar, y æ y œ se escriben ae y oe, así que amīcus
    es amicus y cælum es caelum, en todos los programas.  Como el
    diccionario no registra la cantidad de las vocales, rosā sigue
    mostrando todas las lecturas de rosa.  Véase “Cómo funciona”.
  - La ayuda ya no pide escribir las palabras sin marcas de cantidad.
- 2.10:
  - “Búsqueda aproximada” salió de los Ajustes y pasó a la pantalla
    principal de la ventana y de la página web, como una casilla junto a
    “Significados en”.  Marcarla o desmarcarla repite la búsqueda.  En
    `words_tui.py` (F3) y en la línea de comandos interactiva (`#`) sigue
    entre los ajustes.
- 2.9:
  - La versión en línea arranca más rápido.  El programa se descarga a la
    vez que Python, y la caché del diccionario se guarda en el navegador
    (IndexedDB), así que solo la primera visita, y la primera tras una
    versión nueva, leen el XML.  Las visitas siguientes tardan cerca de
    1,4 segundos en lugar de 2,1, y la primera hasta 2 segundos menos.
    Véanse “En línea” y “Cómo funciona”.
- 2.8:
  - Una ayuda en todos los programas (“Ayuda” y F1 en la ventana, “Ayuda”
    al pie de la página web, F1 en `words_tui.py`, `~H` y `--guide` en la
    línea de comandos) sobre cómo buscar y cómo leer los resultados, con
    lo que significan los códigos entre corchetes (`[XXXBO]`) y las
    abreviaturas de los análisis.  Véanse “Ayuda” y “Los códigos entre
    corchetes”.
  - Los README explican ahora los códigos entre corchetes, y ya no dicen
    que solo aparecen con show_dictionary_codes (que de todos modos está
    activado).
- 2.7:
  - Una búsqueda aproximada: a una palabra de tres letras o más que no
    encuentra nada, desde el latín o hacia él, le siguen los resultados
    de hasta tres grafías cercanas (*amicuss* encuentra *amicus*, “amgio”
    encuentra “amigo”).  Es el parámetro `fuzzy_search`, activado salvo
    que se desmarque (“Búsqueda aproximada” en los Ajustes, `--no-fuzzy`
    en la línea de comandos).  Véanse “Búsqueda aproximada”, y “Cómo
    funciona” para los detalles.
  - `bundle-zip.py` también omite `local-only/` y el `TAGS` de un editor.
- 2.6:
  - La versión en línea recoge una versión nueva en la visita siguiente:
    el navegador pregunta ahora al servidor si su copia del programa está
    al día, en lugar de quedarse con ella hasta 10 minutos.
- 2.5:
  - El diccionario está en línea, en <https://nicolasvaughan.org/py-words/>.
    Un flujo de trabajo (`.github/workflows/pages.yml`) corre las pruebas,
    construye el sitio y lo publica en GitHub Pages con cada envío a `main`.
  - La versión en línea funciona desde una carpeta del servidor (como en
    GitHub Pages), y su dirección vuelve a la página inicial junto con la
    página.
  - `bundle-zip.py` omite el sitio construido (`site/`).
  - Los documentos describen la versión en línea (“En línea”, “Cómo
    funciona” y las descripciones de `docs/`).
- 2.4:
  - Una primera versión que funciona en el navegador, sin servidor
    (gracias a Pyodide): `python3 pages/build.py` escribe un sitio
    estático en `site/`, que cualquier servidor web puede alojar (GitHub
    Pages...).
- 2.3:
  - Las capturas de pantalla del README en español muestran los programas
    en español.
- 2.2:
  - Modo oscuro para las ventanas y la página web: una casilla “Modo
    oscuro” en la ventana (abajo a la derecha) y en la página (junto a
    “Significados en”), un solo ajuste que se guarda en el archivo de
    configuración.
  - Cambiar el idioma de la interfaz cambia también el de los
    significados, si el diccionario lo tiene; el mensaje inicial cambia
    con él.
  - `bundle-zip.py` hace el zip de la distribución,
    `py-words-v.VERSION.zip`.
  - La ventana es tan ancha como lo necesitan sus botones, para que
    ninguno quede cortado con fuentes grandes; “Significados en” está
    debajo de la dirección (latín → inglés ...).
  - Capturas de pantalla de los cuatro programas en los README.
- 2.1:
  - Todo el diccionario en español: los significados de cada entrada,
    forma irregular y afijo, traducidos del inglés con ayuda de Claude
    (Claude Opus 5.5, de Anthropic; véase “Los significados en español”).
  - Un idioma también puede traducir el resto de los resultados (la
    gramática en palabras, las etiquetas, las notas sobre trucos y tiempos
    compuestos) con elementos `<text>`; el español lo hace.
  - La interfaz puede estar en español: los menús, botones, mensajes y
    ayuda de todos los programas, los ajustes, los editores y el
    verificador (“Idioma de la interfaz” en los Ajustes de la ventana y de
    la página web, F6 en `words_tui.py`, el diálogo `#` o `--interface` en
    `words.py`, o el ajuste `interface`, que se guarda en el archivo de
    configuración).  Las traducciones están en `data/interface/es.xml`.
  - Los editores del diccionario editan también los significados en un
    idioma además del inglés (“Significados en” en la ventana, F7 o
    `--language` en la terminal) y los guardan en su archivo; borrar una
    entrada quita sus significados de los archivos de idioma.
  - Los créditos ya no se muestran al iniciar los programas, solo a
    petición (“Acerca de”, F1 en `words_tui.py`, `~A`, `--version`).
  - `words.py`: `~A` en el modo interactivo muestra los créditos; Ctrl-C
    detiene lo que se está haciendo en lugar de terminar el programa.
  - El botón “Fuente…” de la ventana está en su diálogo de Ajustes.
  - Un programa que guarda un ajuste ya no restablece los demás como
    estaban cuando se inició (otro programa puede haberlos cambiado).
  - El README en español: `README_es.md`.
- 2.0:
  - Los significados pueden estar en otros idiomas además del inglés: un
    archivo por idioma en `data/languages/` (`es.xml` ...), con los
    significados que traduce; lo que omite se muestra en inglés, marcado
    `[en]`.  `en.xml` contiene las listas de palabras en inglés de la
    búsqueda hacia el latín y los significados de los numerales, que
    estaban en el programa.
  - El idioma se elige con una lista desplegable “Significados en” en la
    ventana y en la página web, F5 en `words_tui.py` o `--language` (y se
    listan con `--languages`) en `words.py`; se guarda en el archivo de
    configuración.  La búsqueda hacia el latín se hace desde el idioma
    elegido y encuentra las palabras sin sus tildes (“corazon”:
    “corazón”).
  - Cada entrada, forma irregular y afijo tiene un `id`, que no cambia
    cuando se añaden o mueven otras; las traducciones se refieren a él.
    Los editores conservan los ids, y `words_check.py` los revisa, junto
    con los archivos de idioma.
  - `words_tui.py`: F1 vuelve a mostrar todas las teclas.
- 1.8:
  - `words_web.py`: el diccionario en un navegador web, desde un pequeño
    servidor web en este equipo (solo con la biblioteca estándar de
    Python): un cuadro de búsqueda con el historial de búsquedas, ambas
    direcciones, enlaces de cada entrada a su propia búsqueda y todos los
    ajustes.  `words_install.py` le añade un acceso en el menú.
  - El análisis está escrito en Python llano, sin las estructuras que
    conservaba del programa en Ada; los resultados son los mismos.
- 1.7:
  - `words_tui.py`: el diccionario en la terminal, a pantalla completa,
    con una línea de búsqueda y su historial, resultados desplazables y
    teclas para la dirección (F2), los ajustes (F3), el editor del
    diccionario (F4) y borrar el historial (F9).  `words_install.py` le
    añade un acceso en el menú.
- 1.6:
  - Las búsquedas se recuerdan entre sesiones, y las comparten la línea de
    comandos (Arriba y Abajo en el modo interactivo) y la ventana (la lista
    del cuadro donde se escriben las palabras).  `--clear-history`, o
    “Borrar historial” en los Ajustes de la ventana, las olvida.
  - Las opciones de la ventana (Recortar los resultados, Ejemplos ...)
    están solo en el diálogo de Ajustes, que las tiene todas.
- 1.5:
  - La ventana tiene un diálogo “Ajustes…” con todos los parámetros y
    modos de desarrollo de la línea de comandos, cada uno con lo que hace;
    los cambios se aplican al instante y se guardan en el archivo de
    configuración.
  - El nuevo parámetro `use_glosses` (activado por omisión) elige entre
    abreviaturas de glosado y palabras en los análisis: “Usar glosas” en
    los Ajustes de la ventana, el diálogo `#` o `--glosses` /
    `--no-glosses` en la línea de comandos.
- 1.4:
  - Los análisis de las formas se escriben con abreviaturas de glosado,
    como en las Leipzig Glossing Rules: `GEN.PL` (antes “genitive
    plural”), `2SG.PRF.ACT.IND` (antes “2nd person singular perfect active
    indicative”).  Las abreviaturas se guardan en `data/gloss.xml`, que
    `words_check.py` revisa; sin ese archivo, los análisis van en
    palabras.
- 1.3:
  - Se corrigieron las formas de diccionario de los numerales con una
    sola raíz: *centensimus, centensima, centensimum* (antes
    *centensim*), *biseni, bisenae, bisena*, *ambo, ambae, ambo*.
  - Se corrigieron los ejemplos ingleses del subjuntivo: “let us ~”
    (antes “let us may/must/should ~”) y el pasivo “I may/must/should be
    ~ed” (antes “I may/must/should ~”).
  - Más pruebas de regresión: formas de diccionario de todo tipo con los
    ejemplos en inglés, los modos de desarrollo y las opciones que omiten
    formas de diccionario o palabras conocidas.  Cada prueba de regresión
    puede fijar sus propias opciones, en un `config.toml` propio.
- 1.2:
  - Los dos editores del diccionario comparten una sola implementación de
    la edición de una entrada (aplicar cambios, preguntar antes de
    perderlos, guardar), en `editor.py`, para que se comporten igual.
  - Corregido: tras “Aplicar cambios”, el editor en ventana listaba la
    entrada dos veces (la vieja y la nueva); su botón no decía “Añadir al
    diccionario” con una entrada nueva; y borrar desde la lista en el
    editor de terminal no preguntaba por los cambios no aplicados de la
    entrada en edición.
- 1.1:
  - Los editores del diccionario ya no pierden cambios: “Guardar” (F2)
    aplica la entrada en edición antes de escribir el archivo, y elegir
    otra entrada, empezar una nueva o cerrar el editor mientras la entrada
    tiene cambios no aplicados pregunta si aplicarlos.
  - Los nombres de las fuentes (Oxford Latin Dictionary, Du Cange ...) se
    guardan en `data/sources.xml`, donde pueden cambiarse o ampliarse.
    `words_check.py` revisa el archivo y avisa de las entradas cuyo código
    de fuente no figura en él.
- 1.0: primera versión pública.
