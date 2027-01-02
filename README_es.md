py-words
========

*(English: [README.md](README.md); Latine: [README_la.md](README_la.md))*

py-words es un diccionario latín-inglés-latín y latín-español-latín con
morfología flexiva.  WORDS, de William Whitaker, fue su punto de partida,
pero tanto el código como los datos se han rediseñado, y ahora incluye un
nuevo diccionario inglés (*A Latin Dictionary*, de Lewis y Short) y dos
nuevos diccionarios españoles (*Lengua latina. Vocabulario básico*, de J.
Echave-Sustaeta, y el *Nuevo diccionario latino-español etimológico*, de R.
de Miguel).  Analiza palabras latinas flexionadas (y líneas enteras de
latín) en sus formas y entradas de diccionario, con sus significados en
inglés o en español, y busca el latín de palabras inglesas o españolas.  Los
significados en español vienen de los diccionarios latín-español de De
Miguel y de Echave-Sustaeta dondequiera que tienen la palabra, y algunos del
Wiktionary en español; los demás, y el resto de los resultados en español,
se tradujeron del inglés (véase “Los significados en español”).  Pueden
añadirse otros idiomas.  Además de las entradas de WORDS y las de esos tres
diccionarios (las palabras raras y las definiciones en inglés de Lewis y
Short, las palabras raras y los nombres propios de De Miguel), el
diccionario tiene la lista de latín medieval de R. E. Latham y unas 1500
palabras raras, medievales y modernas del Wiktionary, y las vocales largas
vienen de Collatinus, de Lewis y Short y de De Miguel (véase “Fuentes”).  Es
software libre, bajo la Licencia Pública General de GNU (véase “Licencia”).

Lo escribí yo, Nicolas Vaughan (<nicolasvaughan@proton.me>), en 2026.
Empezó como una traducción fiel de la versión en Ada que se mantiene en
[mk270/whitakers-words](https://github.com/mk270/whitakers-words), y luego
lo rehíce en Python idiomático, con los mismos análisis, una salida más
fácil de leer y una línea de comandos moderna, y rehíce sus datos, de los
archivos de texto de columnas fijas del original a XML.  Basta con tener
Python 3.13 o posterior.  Y si no se quiere instalar nada, se puede usar en
línea: <https://nivaca.pythonanywhere.com/> (véase “En línea”).

[Nicolas Vaughan](https://artehum.uniandes.edu.co/profesores/nicolas-vaughan/)
es profesor asociado de Literatura de la Facultad de Artes y Humanidades
de la Universidad de los Andes, Bogotá, Colombia.

Capturas de pantalla
--------------------

La misma palabra, *perspicio*, en la ventana (`words_gui.py`, aquí en modo
oscuro):

![La ventana](docs/img/gui_es.png)

en la línea de comandos (`words.py`, interactivo):

![La línea de comandos](docs/img/cli_es.png)

en la terminal, a pantalla completa (`words_tui.py`):

![La terminal, a pantalla completa](docs/img/tui_es.png)

y en un navegador web (`words_web.py`):

![La página web](docs/img/web_es.png)

Estas doce imágenes (cuatro programas, tres idiomas: las latinas están en
[README_la.md](README_la.md)) se hacen con `python3 tools/screenshots.py`,
que ejecuta cada programa sin mostrarlo y las guarda en `docs/img/`.
Necesita Linux con PySide6, ImageMagick, tmux y Chrome; con `--help` verá
las opciones.

Instalación
-----------

### Qué se necesita

Los instaladores (véase “Instaladores”, más abajo), la AppImage y los
paquetes no necesitan nada más: los dos primeros traen su propio Python
y Qt, y los paquetes instalan lo que les hace falta.  Para ejecutar el
programa desde su carpeta hace falta Python 3.13 o posterior: la línea de
comandos, la versión de pantalla completa para la terminal y la página
web no usan nada fuera de la biblioteca estándar.  Las ventanas (el
diccionario y el editor) necesitan además PySide6, es decir, Qt para
Python:

    $ sudo dnf install python3-pyside6               # Fedora
    $ sudo apt install python3-pyside6.qtwidgets     # Debian, Ubuntu
    $ python3 -m pip install PySide6-Essentials      # en otros (Windows, macOS)

Sin él, las ventanas se abren en su forma antigua, hecha con Tk, si
Python lo tiene (`python3-tkinter` en Fedora, `python3-tk` en Debian y
Ubuntu); sin ninguno de los dos, dicen qué instalar.  Los demás programas
no necesitan ni uno ni otro.

Para ver qué Python tiene, ejecute `python3 --version`.  El Python que
trae macOS puede ser demasiado antiguo: en ese caso, instale uno más
reciente desde python.org o con Homebrew.  Con un Python más antiguo, el
programa lo dice y se detiene.

Las órdenes de abajo usan `python3`; en Windows hay que escribir
`python`.

### Obtener el programa

Clone el repositorio:

    $ git clone https://github.com/nivaca/py-words.git

o descárguelo como zip (en GitHub: “Code” y luego “Download ZIP”) y
descomprímalo donde quiera.  Esa carpeta es todo el programa: no hay que
compilar ni instalar nada, y se ejecuta ahí mismo:

    $ cd py-words                              # (o la carpeta descomprimida)
    $ python3 words.py amicus                  # una primera prueba
    $ python3 words_gui.py                     # la ventana

La carpeta es también un proyecto de [uv](https://docs.astral.sh/uv/)
(`pyproject.toml`, `uv.lock`).  Con uv no hay que instalar nada más a
mano: el primer `uv run` hace un entorno en `.venv`, con un Python 3.13 y
PySide6, y ejecuta el programa en él:

    $ uv run words.py amicus                   # la línea de comandos
    $ uv run words_gui.py                      # la ventana
    $ uv run python tools/test.py              # las pruebas

### Instaladores (Windows, macOS, Linux)

La manera más sencilla de instalar el programa es con el instalador de su
sistema.  Trae su propio Python 3.13 y Qt (PySide6), así que no hace
falta nada más.

| Sistema                                  | Archivo                                    |
|------------------------------------------|--------------------------------------------|
| Windows 10 o posterior (64 bits)         | `py-words-v.VERSIÓN-windows-x64-setup.exe` |
| macOS 11 o posterior, Apple silicon      | `py-words-v.VERSIÓN-macos-arm64.pkg`       |
| macOS 11 o posterior, Intel              | `py-words-v.VERSIÓN-macos-x86_64.pkg`      |
| Linux en x86-64 (glibc 2.28 o posterior) | `py-words-v.VERSIÓN-linux-x86_64.run`      |

El instalador para Linux viene con cada versión, en
[GitHub](https://github.com/nivaca/py-words/releases).  Los de Windows y
macOS no se publican: quien necesite uno lo hace, en ese sistema, a partir
del código (una copia del repositorio, o el `.tar.gz` de una versión
publicada; no el ZIP, que no trae `tools/` ni `packaging/`).  En su carpeta,
ejecute

    > python tools\bundle-installer.py          (Windows)
    $ python3 tools/bundle-installer.py         (macOS)

Necesita Python 3.13 o posterior, e internet la primera vez, para bajar el
Python que va dentro del instalador.  En Windows necesita además [Inno
Setup](https://jrsoftware.org/isinfo.php); en macOS, `pkgbuild` y
`productbuild`, que vienen con el sistema.  Hace el instalador para la
arquitectura de ese computador y lo deja en `build/installers/`; el final de
“Qué hay en cada sitio” da las demás opciones.  Un instalador hecho así no
lo firma nadie.  Si prefiere no hacerlo, ejecute el programa desde su
carpeta con Python, como se explicó arriba.

Cada uno instala el programa, las entradas del menú y la orden
`py-words`, que tiene las mismas órdenes que la AppImage (`py-words` abre
la ventana, `py-words cli amicus` busca una palabra, `py-words help`
muestra los demás programas), y una manera de quitarlo todo.  Una versión
más nueva reemplaza a la anterior.  Los ajustes, el historial y la caché
están en las carpetas del usuario, así que se conservan.  Como en los
paquetes, el diccionario del programa instalado no se puede editar,
porque una actualización lo reemplazaría; para editarlo, copie la carpeta
`data` y dé la copia como carpeta de datos.  Si antes usó
`words_install.py`, quite sus entradas con `python3 words_install.py
--uninstall`, o aparecerán junto a las del instalador.

**Windows.**  Ejecute el `.exe`.  Instala solo para usted, sin permisos
de administrador (en `%LOCALAPPDATA%\Programs\py-words`), a menos que en
su primera página elija instalar para todos los usuarios (en
`C:\Program Files\py-words`).  Habla inglés o español.  Añade la ventana
al menú Inicio y, si quiere, la línea de comandos, la versión de pantalla
completa en la terminal y la página web, un acceso directo en el
escritorio y la orden `py-words` en el PATH.  Se quita desde
“Aplicaciones instaladas” en la Configuración (o “Programas y
características”), y entonces pregunta si quitar también sus ajustes.  El
instalador no está firmado, así que SmartScreen puede advertir de él:
elija “Más información” y luego “Ejecutar de todas formas”.  También se
puede ejecutar sin preguntas:

    > py-words-v.3.52-windows-x64-setup.exe /VERYSILENT /CURRENTUSER /TASKS="terminal,path"

**macOS.**  Abra el `.pkg`.  Pone `py-words.app` (la ventana) en
Aplicaciones y, a menos que las deje fuera en “Personalizar”,
`py-words (CLI)`, `py-words (TUI)` y `py-words (Web)`, que se abren en
Terminal, y la orden `py-words` en `/usr/local/bin`.  El paquete no está
firmado por Apple, así que macOS lo rechaza la primera vez: en
Configuración del Sistema, “Privacidad y seguridad”, elija “Abrir de
todas formas” (en versiones anteriores, haga clic con Control sobre el
paquete en el Finder y elija “Abrir”).  Para quitarlo:

    $ sudo py-words uninstall [--purge]

(o `sudo /Applications/py-words.app/Contents/Resources/uninstall.sh`;
`--purge` quita además sus ajustes, su historial y la caché).

**Linux.**  El archivo `.run` es un script de shell con el programa
dentro:

    $ sh py-words-v.3.52-linux-x86_64.run

Ejecutado como usuario normal, instala solo para usted, en
`~/.local/share/py-words`, con la orden en `~/.local/bin`; con `sudo`,
instala para todos, en `/opt/py-words`, con la orden en `/usr/local/bin`.
Añade las cuatro entradas del menú y los iconos.  Primero dice qué va a
hacer y pregunta; `--yes` no pregunta nada, `--prefix` y `--bindir` eligen
otras carpetas, `--only-gui` añade solo la entrada de la ventana y
`--help` muestra las demás opciones.  Antes de instalar se comprueba a sí
mismo (`--check` solo hace eso).  `py-words uninstall` lo quita (con
`sudo` si se instaló para todos) y pregunta si quitar también sus ajustes.
Solo necesita `sh`, `tar` y `gzip`, que tiene cualquier Linux.  El
instalador habla inglés o español, según el idioma del entorno.

### Una AppImage (Linux)

En Linux hay también una AppImage, un solo archivo que trae su propio
Python y Qt (PySide6), así que no hace falta nada más; funciona en
sistemas con glibc 2.28 o posterior (de 2018 en adelante).  Descargue
`py-words-v.VERSIÓN-x86_64.AppImage` de las
[Releases](https://github.com/nivaca/py-words/releases) de GitHub,
hágala ejecutable y ejecútela:

    $ chmod +x py-words-v.3.52-x86_64.AppImage
    $ ./py-words-v.3.52-x86_64.AppImage                # la ventana
    $ ./py-words-v.3.52-x86_64.AppImage cli amicus     # la línea de comandos
    $ ./py-words-v.3.52-x86_64.AppImage help           # los demás programas

El primer argumento elige el programa: `gui` (por omisión), `cli`, `tui`,
`web`, `edit`, `edit-gui`, `check` o `convert`; los argumentos que siguen
van al programa.  Un enlace a la AppImage con el nombre de uno de los
programas (`words`, `words_tui`...) ejecuta ese.  En la AppImage no se puede
escribir, así que la edición del diccionario está desactivada: “Editar
diccionario…” aparece en gris en la ventana, F4 en la versión de terminal
dice por qué, y `edit` y `edit-gui` se detienen con un mensaje.  Para
editarlo, copie la carpeta `data` en otro sitio y dé la copia como carpeta
de datos (en la configuración, con `--datadir` o con `$PY_WORDS_DATADIR`).
`words_install.py` no va en ella; herramientas como AppImageLauncher o Gear
Lever la añaden al menú.

### Un Flatpak (Linux)

Hay también un Flatpak, un solo archivo `py-words-v.VERSIÓN.flatpak`.
Las [Releases](https://github.com/nivaca/py-words/releases) lo traen
hasta la 3.49; después se hace desde el código con `python3
tools/bundle-flatpak.py` (véase “Qué hay en cada sitio”).  Funciona con
el Qt (PySide6) del runtime de KDE de Flathub, que `flatpak` descarga la
primera vez; no está en Flathub mismo.  Instálelo para su usuario y
ejecútelo:

    $ flatpak install --user build/release/py-words-v.3.52.flatpak
    $ flatpak run io.github.nivaca.py-words                # la ventana
    $ flatpak run io.github.nivaca.py-words cli amicus     # la línea de comandos
    $ flatpak run io.github.nivaca.py-words help           # los demás programas

El primer argumento elige el programa, como en la AppImage; las cuatro
entradas del menú se instalan con él.  Como en la AppImage, el diccionario
no se puede editar ahí, y no tiene Tk, así que las ventanas son siempre de
Qt.  Sus ajustes están en
`~/.var/app/io.github.nivaca.py-words/config/py-words`, aparte de los de las
demás formas del programa.  Un archivo más nuevo se hace y se instala sobre
el viejo de la misma manera; `flatpak uninstall io.github.nivaca.py-words`
lo quita.

### Un paquete RPM (Fedora)

En Fedora (y otros sistemas con paquetes RPM) el programa se puede
instalar como paquete, que usa el Python y el PySide6 del sistema y añade los
cuatro accesos del menú y el icono.  Lo más sencillo es desde
[Copr](https://copr.fedorainfracloud.org/coprs/nivaca/py-words/), así
`dnf upgrade` trae cada versión nueva:

    $ sudo dnf copr enable nivaca/py-words
    $ sudo dnf install py-words

O descargue `py-words-VERSIÓN-1.fc45.noarch.rpm` y
`RPM-GPG-KEY-py-words` de las
[Releases](https://github.com/nivaca/py-words/releases) de GitHub (el
paquete va firmado; importe su clave una vez) e instálelo:

    $ sudo rpm --import RPM-GPG-KEY-py-words
    $ sudo dnf install ./py-words-3.52-1.fc45.noarch.rpm

Funciona en cualquier Fedora con Python 3.13 o posterior, sea cual sea
el número `fc` de su nombre.  O hágalo desde la carpeta del programa (un
clon de git):

    $ sudo dnf install rpm-build python3-devel desktop-file-utils
    $ packaging/build-rpm.sh
    $ sudo dnf install build/rpm/RPMS/noarch/py-words-*.rpm

Después `py-words` lo inicia, con las mismas órdenes que la AppImage:

    $ py-words                    # la ventana
    $ py-words cli amicus         # la línea de comandos
    $ py-words help               # los demás programas

El programa va en `/usr/share/py-words`, donde no se puede escribir, así
que la edición del diccionario está desactivada como en la AppImage
(para editarlo, copie la carpeta `data` y dé la copia como carpeta de
datos).  La configuración, el historial y la caché están en las carpetas
del usuario, como siempre.  Si antes ejecutó `words_install.py`,
ejecute `python3 words_install.py --uninstall`, o se verán sus accesos en
lugar de los del paquete.

El paquete se hace con los archivos de la carpeta tal como están, con commit
o sin él.  Los paquetes que usted hace no van firmados, así que `dnf` avisa
de que omitió la comprobación OpenPGP; `packaging/build-rpm.sh --sign` los
firma con la clave del proyecto (`SIGNING_KEY` en el script; `--sign=CLAVE`
para otra), para lo que hace falta `rpm-sign`, y exporta la clave pública
como `build/rpm/RPM-GPG-KEY-py-words`, que los demás importan una vez antes
de instalar: `sudo rpm --import RPM-GPG-KEY-py-words`.  Las versiones
publicadas van firmadas con la clave del autor, de huella
`8187 0643 CA22 1AF9 0C30 554E BE68 32CD 3599 4948` (desde la 3.11; las
anteriores, con `1C16 55FF C029 6282 8A87 315E E750 A4F9 6998 9DA6`); hay
una copia en `packaging/RPM-GPG-KEY-py-words`.  `packaging/COPR.org` explica
cómo publicarlo en Copr, de Fedora.

### Un paquete .deb (Debian, Ubuntu)

En Debian, Ubuntu y los sistemas derivados de ellos hay también un
paquete, que, como el RPM, usa el Python y el PySide6 del sistema y añade los
cuatro accesos del menú y el icono.  Descargue
`py-words_VERSIÓN-1_all.deb` de las
[Releases](https://github.com/nivaca/py-words/releases) de GitHub e
instálelo:

    $ sudo apt install ./py-words_3.52-1_all.deb

Necesita Python 3.13 o posterior (Debian 13, Ubuntu 25.04 o posteriores);
`apt` instala con él `python3-pyside6.qtwidgets`.  La firma va aparte:
`py-words_VERSIÓN-1_all.deb.asc` es una firma OpenPGP hecha con la misma
clave que el RPM, y se comprueba así:

    $ gpg --import RPM-GPG-KEY-py-words
    $ gpg --verify py-words_3.52-1_all.deb.asc py-words_3.52-1_all.deb

O añada, una vez, el repositorio APT de mis programas
([github.com/nivaca/apt](https://github.com/nivaca/apt)), firmado con la
misma clave; entonces `apt upgrade` le trae cada versión nueva:

    $ sudo curl -fsSLo /usr/share/keyrings/nivaca-archive-keyring.gpg \
        https://github.com/nivaca/apt/releases/download/stable/nivaca-archive-keyring.gpg
    $ echo "deb [signed-by=/usr/share/keyrings/nivaca-archive-keyring.gpg] https://github.com/nivaca/apt/releases/download/stable ./" \
        | sudo tee /etc/apt/sources.list.d/nivaca.list
    $ sudo apt update && sudo apt install py-words

Después `py-words` lo inicia, como con el RPM, y `sudo apt remove
py-words` lo quita.  Para hacerlo desde la carpeta del programa (un clon
de git), en cualquier sistema y sin más que Python:

    $ python3 packaging/build-deb.py [--sign[=CLAVE]]

Eso escribe `build/deb/py-words_VERSIÓN-1_all.deb` y lo copia en
`build/release/`.

### En Android

[py-words para Android](https://github.com/nivaca/py-words-android) lleva
el programa y sus datos, con un Python propio, y funciona en el teléfono
sin internet; en sus ajustes puede mostrar en cambio la página web.
Necesita Android 10 o posterior, en un dispositivo ARM de 64 bits.  Cada
versión de py-words trae consigo una versión de la app.  La app se
instala de tres maneras, todas con el mismo APK firmado, así que
cualquiera de ellas actualiza a las otras:

- desde las versiones publicadas de la app, en
  [GitHub](https://github.com/nivaca/py-words-android/releases):
  descargue `py-words-android-VERSIÓN.apk` y ábralo en el teléfono;
- con [Obtainium](https://github.com/ImranR98/Obtainium), añadiendo la
  app con la dirección `https://github.com/nivaca/py-words-android`;
- con F-Droid (o Droid-ify, Neo Store), añadiendo el repositorio
  `https://nicolasvaughan.org/fdroid/repo`, cuya clave tiene la huella
  `E930B855E234BD2DE4F083D454DA0195549005D91A89309F9A3E5510D71E2E46`.  La
  página <https://nicolasvaughan.org/fdroid/>, abierta en el teléfono, lo
  añade de un toque.

### Cómo comprobar una descarga

Desde la versión siguiente a la 3.29, cada archivo publicado va firmado con
la clave del autor, la misma que firma el RPM: cada uno trae su firma
OpenPGP aparte, `ARCHIVO.asc`, y la versión tiene además `SHA256SUMS`, con
la suma SHA-256 de cada archivo, y su firma, `SHA256SUMS.asc`.  La etiqueta
de la versión se firma con la misma clave.  Para comprobar una descarga,
importe la clave una vez y luego compruebe la firma del archivo, o su suma:

    $ gpg --import RPM-GPG-KEY-py-words
    $ gpg --verify py-words-v.3.52.zip.asc py-words-v.3.52.zip
    $ gpg --verify SHA256SUMS.asc SHA256SUMS && sha256sum -c --ignore-missing SHA256SUMS

El RPM lleva además su firma dentro: después de
`sudo rpm --import RPM-GPG-KEY-py-words`, `rpm -K` la comprueba.  En un
clon, `git tag -v vVERSIÓN` comprueba la etiqueta.  Son firmas OpenPGP, no
las que buscan Windows y macOS, así que los avisos descritos en
“Instaladores” siguen apareciendo.

### Un acceso en el menú

Si quiere abrir el programa desde el menú de aplicaciones, ejecute una
vez

    $ python3 words_install.py

Eso añade cuatro accesos, con el icono del programa: la ventana, la línea
de comandos, la versión de pantalla completa para la terminal (estas dos en
una terminal) y la versión web (su servidor se ejecuta en una terminal y
se abre el navegador).  Dónde quedan depende del sistema:

* Linux (y otros sistemas con menús freedesktop): el menú de
  aplicaciones, como archivos `.desktop` e iconos en `~/.local/share`;
* Windows: el menú Inicio, como accesos directos;
* macOS: `~/Applications`, como cuatro pequeñas aplicaciones.

Para añadir solo el acceso de la ventana, ponga `--only-gui` (los otros
tres se quitan, si estaban de antes):

    $ python3 words_install.py --only-gui

No hacen falta permisos de administrador.  Los accesos abren el programa
desde su carpeta, así que si la mueve tendrá que volver a ejecutar el
script.

### Actualizar

Con git, basta un `git pull` en la carpeta; si no, vuelva a descargar el
programa y cambie la carpeta por la nueva.  Si editó el diccionario,
guarde antes una copia de `data/dictionary.xml` (con git, haga un commit).
Los accesos del menú siguen funcionando mientras la carpeta no se mueva.

### Desinstalar

    $ python3 words_install.py --uninstall     # quita los accesos del menú

y después borre la carpeta.  El programa guarda además una caché, que
también puede borrar: `~/.cache/py-words` en Linux,
`~/Library/Caches/py-words` en macOS, `%LOCALAPPDATA%\py-words` en
Windows; el archivo de configuración, si se creó (véase “Ajustes y
archivos”); y el historial de búsquedas (véase “Uso”).

Qué hay en cada sitio
---------------------

    words.py            el diccionario (línea de comandos e interactivo)
    meanings.py         lo mismo, mostrando solo formas de diccionario y significados
    words_gui.py        el diccionario en una ventana
    words_tui.py        el diccionario en la terminal, a pantalla completa
    words_web.py        el diccionario en un navegador web
    words_edit.py       editar el diccionario en la terminal
    words_edit_gui.py   editar el diccionario en una ventana
    words_check.py      revisar los archivos de datos tras editarlos a mano
    words_convert.py    convertir datos del formato de texto original a XML
    words_install.py    añadir el programa al menú de aplicaciones
    *.py                el resto del programa, que usan los anteriores
    data/               el diccionario y los demás archivos de datos
    icons/              los iconos del programa
    packaging/          los paquetes RPM y .deb: el spec, build-rpm.sh,
                        build-deb.py, los accesos del menú y la orden
                        py-words; installer/, las piezas de los
                        instaladores (no van en el zip)
    tests/              las pruebas (no hacen falta para usar el programa)
    tools/              scripts para hacer el zip, la AppImage, los
                        instaladores, los iconos, las capturas y las
                        versiones publicadas (no van en el zip)

Para llevarlo a otro sitio, copie la carpeta o haga un zip del programa:

    $ python3 tools/bundle-zip.py [-o CARPETA] [--tests]

Eso escribe `build/release/py-words-v.3.52.zip` (con la versión del
programa; `-o` da otra carpeta), con el programa dentro de una carpeta del
mismo nombre.  Lleva los programas, los datos, los iconos y los documentos,
y un archivo `COMMIT` con el commit del que se hizo, que muestra “Acerca
de”.  Deja fuera los archivos ocultos (`.git`...), lo que se genera al usar
o editar el programa (`__pycache__`, archivos `.bak`, WORD.OUT...), lo que
está en la carpeta sin ser parte del programa (`dist/`, `local-only/`,
`tools/`, `packaging/`, `build/`, el `TAGS` de un editor) y las pruebas, a
menos que ponga `--tests`.

En Linux, la AppImage (véase “Una AppImage”) se hace con

    $ python3 tools/bundle-appimage.py [-o CARPETA] [--python APPIMAGE]
          [--python-version VERSIÓN] [--appimagetool APPIMAGE]

Eso escribe `build/release/py-words-v.3.52-x86_64.AppImage` (`-o` da otra
carpeta), con los mismos archivos que el zip (menos `words_install.py`), un
Python propio con PySide6, y la entrada del menú y los iconos.  El Python
(Python 3.13, de
[python-appimage](https://github.com/niess/python-appimage)), las ruedas de
PySide6 (las mismas de los instaladores) y
[appimagetool](https://github.com/AppImage/appimagetool) se descargan la
primera vez y se guardan en `~/.cache/py-words-build`; `--python` y
`--appimagetool` dan otros en su lugar.  El flujo de trabajo
`.github/workflows/appimage.yml` la hace en GitHub, y la añade a la versión
publicada de cada etiqueta que se sube.

El Flatpak (véase “Un Flatpak”), que ya no viene en las versiones
publicadas, se hace con

    $ python3 tools/bundle-flatpak.py [-o CARPETA] [--install]

Eso escribe `build/release/py-words-v.3.52.flatpak` con el manifiesto
`packaging/flatpak/io.github.nivaca.py-words.yml` y los archivos del zip,
sobre la base de Qt para PySide6 (`io.qt.PySide.BaseApp`) y el runtime de
KDE del mismo Qt.  Necesita `flatpak-builder` y, una vez, `flatpak
install --user flathub org.kde.Sdk//6.11 io.qt.PySide.BaseApp//6.11`;
trabaja en `build/flatpak/`.

Los instaladores (véase “Instaladores”) se hacen con

    $ python3 tools/bundle-installer.py [--system linux|windows|macos]
          [--arch ARQ] [-o CARPETA] [--python TARBALL] [--no-extras]
          [--stage-only]

Para este sistema, a menos que `--system` y `--arch` digan otra cosa, eso
escribe `build/installers/py-words-v.3.52-linux-x86_64.run` o su equivalente
de Windows o de macOS (`-o` da otra carpeta; en `build/installers/` se
borran los instaladores de versiones anteriores para el mismo sistema).
Cada uno lleva los archivos del zip (menos `words_install.py`), un Python
propio y `packaging/installer/launcher.py`, que es la orden `py-words`.  El
Python es Python 3.13, de
[python-build-standalone](https://github.com/astral-sh/python-build-standalone),
de una versión fija cuyas sumas de comprobación están en el script; sin las
pruebas, IDLE, pip ni los archivos para compilar extensiones.  Lleva además
[certifi](https://pypi.org/project/certifi/) (los certificados para Logeion,
junto a los del sistema: estos pueden no estar donde ese Python los busca, y
a Windows le faltan algunas raíces hasta que las baja), PySide6 para las
ventanas (la versión 6.9, cuyas ruedas corren en más sistemas que las más
nuevas: glibc 2.28 en Linux, macOS 12; sin Designer ni las demás
herramientas de Qt) y, para Windows,
[windows-curses](https://pypi.org/project/windows-curses/).  Todo se
descarga la primera vez, se comprueba y se guarda en
`~/.cache/py-words-build`; `--python` da otro Python, y `--no-extras` deja
fuera los demás.

El instalador de Linux (`packaging/installer/install.sh` seguido de un
tar.gz) se puede hacer en cualquier sistema.  El de Windows necesita [Inno
Setup](https://jrsoftware.org/isinfo.php)
(`packaging/installer/py-words.iss`), y el de macOS, `pkgbuild` y
`productbuild` (`packaging/installer/macos/`), así que se hacen en esos
sistemas; `--stage-only` solo arma la carpeta de un instalador, para
revisarla.  El flujo de trabajo `.github/workflows/installers.yml` hace los
cuatro en GitHub, cada uno en su sistema, los instala, los prueba y los
quita.  Se corre solo a mano, en una rama, para comprobar que se siguen
haciendo bien, y los guarda solo como artefactos de la ejecución: ninguno de
los de Windows y macOS se publica.

Los iconos de `icons/` se hacen todos a partir de `icons/py-words.svg` con

    $ python3 tools/icons.py [--svg ARCHIVO] [-o CARPETA] [--dry-run]

que dibuja cada tamaño con Inkscape (el Flatpak, si lo hay) y arma el
`.ico` con Pillow y el `.icns` como lo hace `words_install.py`.

Una versión se publica en GitHub, con sus archivos, con

    $ python3 tools/release.py [--redo] [--notes TEXTO | --notes-file ARCHIVO]
          [--no-build] [--no-appimage] [--flatpak] [--no-installer] [--no-deb]
          [--no-rpm | --no-copr] [--no-android] [--dry-run] [--yes]

Necesita `gh` (GitHub) y `main` sin cambios por confirmar.  Hace el zip, la
AppImage, el instalador de Linux (`--no-installer` lo omite), el Flatpak
solo con `--flatpak`, el .deb firmado (con `packaging/build-deb.py --sign`;
`--no-deb` lo omite) y el RPM firmado (con `packaging/build-rpm.sh --sign`;
`--no-rpm` lo omite).  Después firma cada archivo, escribe `SHA256SUMS` y lo
firma, y comprueba cada firma con solo la clave pública que se publica,
`packaging/RPM-GPG-KEY-py-words` (`tools/sign_release.py`; véase “Cómo
comprobar una descarga”); si una no se comprueba, se detiene antes de
publicar nada.  Pone al commit la etiqueta `vVERSIÓN`, firmada con la misma
clave, y la comprueba, sube `main` y la etiqueta, y publica la versión en
GitHub (o conserva la que haya), a la que adjunta los archivos, sus firmas y
la clave pública, que reemplazan a los del mismo nombre.  Muestra las
órdenes y pregunta antes de ejecutarlas; `--dry-run` solo las muestra.  Si
la etiqueta está en otro commit se detiene, a menos que `--redo` la mueva, y
entonces la versión se publica de nuevo.  Antes de la etiqueta envía el RPM
a Copr y espera la construcción (`copr-cli build py-words`; `--no-copr` lo
omite): si falla, no se publica nada.  `--rpm`, que antes añadía el RPM,
se sigue aceptando y no cambia nada.  Los instaladores de Windows y de macOS
no forman parte de lo que se publica: quien necesite uno lo hace en ese
sistema (véase “Instaladores”).  Todo, salvo el RPM, se hace en
`build/release/` (y el depósito para Zenodo en `build/zenodo/`), y las dos
carpetas se borran cuando todo está publicado: aquí solo quedan, en `dist/`,
el RPM (también en `build/rpm/`) y el zip, el más nuevo de cada uno.  Al
final, si hay un clon de py-words para Android en
`../../Android/py-words-android` o `../../android/py-words-android` (o donde
diga `PY_WORDS_ANDROID`), corre su
`tools/update-py-words.py --tag vVERSIÓN`, que pone esta versión en la app y
publica la app; pregunta por su cuenta antes de hacer nada.  `--no-android`
lo omite.

Uso
---

    $ python3 words.py rem acu tetigisti
    $ python3 words.py                         # interactivo
    $ python3 words_gui.py                     # una ventana
    $ python3 words_gui.py perspicio           # una ventana que la busca
    $ python3 words_gui.py -e mirar            # una ventana, al latín
    $ python3 words_tui.py                     # pantalla completa, en una terminal
    $ python3 words_web.py                     # en un navegador web
    $ python3 words.py --logeion arma          # las entradas de Logeion
    $ python3 words.py --dictionary ls arma    # las de Lewis y Short

`words_tui.py` es como la ventana, pero en la terminal: una línea de
búsqueda (Arriba y Abajo traen las búsquedas anteriores), los resultados
debajo (RePág y AvPág los desplazan) y las teclas a la vista en la última
línea: F2 alterna entre latín al inglés e inglés al latín, F3 lista los
ajustes (Espacio cambia uno), F4 abre el editor del diccionario, F5 elige el
idioma de los significados (con Logeion, su diccionario), F6 el de la
interfaz (su código, EN, ES o LA, está a la derecha de la línea de arriba),
F7 copia todos los resultados, F8 busca en este diccionario o en Logeion
(véase “Logeion”), F9 borra el historial, F1 muestra la ayuda y F10 sale.
Las órdenes `~` del modo interactivo valen también en su línea de búsqueda
(`~E`, `~L`, `~G`, `~D`, `~V TEXTO`, `~H`).  Como `words.py`, acepta
palabras para buscar enseguida, `-e` para buscar del inglés al latín, y
`--logeion` o `--local`, todo solo para esa vez (`words_tui.py --help`).
Comparte los ajustes y el historial con `words.py` y la ventana.  (En
Windows necesita el paquete windows-curses.)

`words_web.py` arranca un pequeño servidor web y abre el navegador en
`http://127.0.0.1:8000/` (o en otro puerto, si ese está ocupado).  La página
tiene un cuadro de búsqueda de latín al inglés o de inglés al latín, el
idioma de los significados, los resultados como en la ventana (la primera
palabra de cada entrada enlaza con su propia búsqueda), las búsquedas
anteriores y todos los ajustes.  Cada búsqueda tiene su propia dirección,
como `http://127.0.0.1:8000/?q=amicus+est` (`&lang=en` para inglés al
latín), así que se puede guardar en marcadores.  Comparte los ajustes y el
historial con los demás programas, y relee el diccionario cuando un editor
lo cambia.  Solo se puede entrar desde este equipo, a menos que `--host`
diga otra cosa (con `--host 0.0.0.0` se puede usar desde un teléfono en la
misma red); como no hay contraseñas, hágalo solo en una red de confianza.
El diccionario no puede editarse desde el navegador.  Su luna (☾), junto a
“Significados en”, la oscurece, y luego el sol (☀) la vuelve a aclarar
(hasta que se usa por primera vez, la página sigue al sistema); es el mismo
ajuste que el de la ventana.  Justo antes de la luna, un botón redondo con
el código del idioma de la interfaz (EN, ES o LA) abre la lista de los
idiomas.  `--port` elige el puerto y `--no-browser` no abre el navegador;
Ctrl-C detiene el servidor.

Los resultados de la página se ven como en la ventana: la forma de
diccionario en negrita y como enlace, los códigos y las notas en gris, los
análisis en azul.  Si pone el puntero sobre los códigos entre corchetes o
sobre un análisis (GEN.PL), o los toca en el teléfono, un recuadro explica
qué significan.  Un doble clic en cualquier palabra la busca (una palabra de
los significados se busca en latín), y antes de la primera búsqueda hay unos
ejemplos para hacer clic.  Todo esto funciona también en la versión en
línea.  En el teléfono, tocar una forma (arm-a) una vez la busca, y un doble
toque en una palabra de los significados no amplía la página; con el
teclado, Tab llega a los códigos y los análisis y muestra su recuadro.

Los créditos (los autores, las fuentes y la traducción al español) solo
aparecen cuando se piden: “Acerca de” en la ventana y al pie de la página web,
F1 en `words_tui.py`, `~A` en la línea de comandos interactiva y
`--version`.

### En segundo plano, en la bandeja del sistema

La ventana puede quedar lista, de modo que se abra al instante, sin cargar
otra vez el diccionario.  En “Ajustes…”, “Seguir en segundo plano” deja
py-words corriendo al cerrar la ventana, con su icono en la bandeja del
sistema (donde el escritorio la tiene).  Donde no la tiene
(o aún no, 30 segundos después del arranque), cerrar la ventana termina
py-words, como antes.  Un clic en el icono vuelve a
mostrar la ventana, y lo mismo hace arrancar otra vez `words_gui.py`: el
nuevo arranque le pasa sus palabras (`words_gui.py amicus`) al programa
que corre y termina enseguida.  El menú del icono tiene “Abrir la ventana”
y “Salir de py-words”.  Con “Diccionario > Salir también termina el
programa en segundo plano”, Ctrl+Q lo termina también; si no, Ctrl+Q solo
cierra la ventana.  “Empezar con la sesión, en la bandeja del sistema”
arranca py-words sin ventana al iniciar la sesión (un archivo en
`~/.config/autostart` en Linux, la clave Run del registro en Windows, un
agente de launchd en macOS), para que también la primera búsqueda sea
rápida; activa el primer ajuste, y desactivar ese lo desactiva a él.  Los
dos primeros se guardan en `[window]` de `config.toml` (`background` y
`quit_ends_all`).  `words_gui.py --background` arranca en la bandeja, sin
ventana, y `--no-tray` abre esta vez una ventana propia, aparte del
programa en segundo plano.  Solo la ventana hecha con Qt tiene esto.
La misma sección guarda el tamaño de la ventana al cerrarla la última vez
(`width`, `height`, `maximized`), para el próximo arranque.

### El vocabulario de un texto

En lugar del análisis de cada palabra, py-words puede listar el
vocabulario de un texto, como lo hace Collatinus: sus lemas, del más
frecuente en él al menos, cada uno con su significado (cortado hacia los
noventa caracteres) y las formas en que aparece.  Cada palabra cuenta para
su primera lectura, la más usual en su frase (véase “Leer en contexto”);
una palabra que pudiera ser también otra entrada se cuenta además como
dudosa, y las palabras desconocidas se listan al final.

    $ python3 words.py --language es -V Gallia est omnis divisa in partes tres
    Vocabulario: 7 palabras, 7 lemas
      divido, dividere, divisi, divisus  verbo, 3.ª conjugación  ×1
        Separar, dividir (muy frec. y muy clás.), membra; rasgar, nubĭla; …
          divisa
      ...

En la ventana es “Vocabulario de las palabras” en el menú Diccionario
(F5), para lo que hay en el cuadro de búsqueda, donde se puede pegar un
párrafo entero, y “Vocabulario de un archivo…”; en la página web y en la
app para Android, el botón “Vocabulario”; en la línea de comandos, `-V` (o
`--vocabulary`) con palabras o con un archivo (`-f`); y, en cualquier
cuadro de búsqueda, una línea que empiece por `~V`.

### Ayuda

Todos los programas traen una ayuda que explica cómo buscar y cómo leer
los resultados: qué quiere decir cada línea, los códigos entre corchetes
que siguen a cada entrada ([XXXBO]; véase “Los códigos entre corchetes”)
y las abreviaturas de los análisis, con un ejemplo sacado del
diccionario.  En la ventana es “Ayuda” (o F1); en la página web, “Ayuda”
al pie; en `words_tui.py`, F1; en la línea de comandos interactiva, `~H`,
y `python3 words.py --guide` la imprime.  Sale en el idioma de la
interfaz.

Hay además un manual de usuario, en PDF, con todo esto y más: cómo
instalar el programa, la ventana y los otros tres programas, cómo leer los
resultados (con tablas de los códigos y de las abreviaturas), Logeion, los
ajustes y los editores del diccionario, las teclas y dónde se guarda cada
cosa.  Es [docs/MANUAL_es.pdf](docs/MANUAL_es.pdf) (en inglés,
[docs/MANUAL_en.pdf](docs/MANUAL_en.pdf); en latín medieval,
[docs/MANUAL_la.pdf](docs/MANUAL_la.pdf)).  Su fuente es
`docs/MANUAL_es.tex`, que `latexmk` compone con LuaLaTeX en `docs/`; sus
imágenes son las de `docs/img/` (véase “Capturas de pantalla”).

### Las entradas de un solo diccionario

El diccionario de py-words se hizo con varios: WORDS, la lista de latín
medieval de Latham, Lewis y Short, De Miguel, Echave-Sustaeta y el
Wiktionary (véase “Fuentes”).  De ordinario los resultados muestran las
entradas de todos.  Pueden mostrar solo las de uno: sus propias palabras
y aquellas cuyo significado se tomó de él, cada una con ese significado y
el nombre del diccionario detrás.  Una palabra que no tiene en absoluto
muestra sus entradas de siempre, pues el Wiktionary dio solo 1503
palabras y Echave-Sustaeta 168 significados, y un texto quedaría casi
vacío.  Las formas irregulares y los numerales, que no son de ningún
diccionario, se quedan.

Cada diccionario se ofrece en el idioma en que escribió: con los
significados en inglés, WORDS, Latham, Lewis y Short y el Wiktionary; en
español, De Miguel, Echave-Sustaeta y el Wiktionary.  Con Lewis y Short,
*quia* pierde su entrada medieval; con WORDS, *amicus* muestra el breve
“friend, ally, disciple; …” de Whitaker en lugar de la definición de
Lewis y Short.  Las entradas de un diccionario son las que dio (en
`dictionary.xml`) y las que tienen un significado tomado de él en
`data/languages/` (el `source` de un `<meaning>`); para WORDS, las 39 338
entradas que vinieron de él.  Si el idioma de los significados cambia a
uno en que el diccionario elegido no escribió, los resultados vuelven a
mostrar todas las entradas, y la elección regresa con su idioma.

Para elegirlo: en la ventana y en la página web, la lista junto a “Buscar
en”, que, con Local (py-words) elegido, da estos diccionarios, o “Todos
los diccionarios”, lo de siempre; en `words_tui.py`, bajo los idiomas de
F5; en la línea de comandos interactiva, `~M` con un código o un nombre
(`~M miguel`, `~M "De Miguel"`), o `~M` solo para una lista numerada.
Los códigos son `all`, `words`, `latham`, `ls`, `miguel`, `echave` y
`wiktionary`.  La elección se guarda para el próximo arranque de
cualquiera de los programas (`meanings_from` en la sección `[search]` del
archivo de configuración; en un servidor público, en las cookies de cada
visitante), y `--meanings-from` la cambia para una ejecución:

    $ python3 words.py --meanings-from ls -m quia
    quia
      quia  conjunction  [XXXAX]
        because; that; (Lewis and Short)

(Con todos, sigue un segundo *quia*, medieval: “that (in indirect
statement) (bibl.)”.)  La búsqueda del inglés o del
español al latín muestra también solo las entradas de ese diccionario.

### Logeion

La ventana, `words_tui.py`, la línea de comandos y la página web
(`words_web.py`) también pueden mostrar, en lugar de las entradas de este
diccionario, las de [Logeion](https://logeion.uchicago.edu), los
diccionarios latinos y griegos de la Universidad de Chicago: Lewis y Short,
el Elementary de Lewis, Georges, Gaffiot, el DMLBS, Du Cange y otros, con la
definición breve, la frecuencia y ejemplos de su corpus.  En la ventana es
“Buscar en” (Local o Logeion), encima de la dirección; en la página web,
“Buscar en” (py-words o Logeion), junto a “Significados en”; en
`words_tui.py`, F8; en la línea de comandos interactiva, `~G`.  La última
elección hecha en cualquiera de ellos se guarda para el próximo arranque de
todos (`source` en la sección `[logeion]` del archivo de configuración), y
también el diccionario de Logeion (véase más abajo) y la dirección, del
latín al inglés o al revés (`to_latin` en `[search]`): los programas
empiezan como se dejaron.  En la línea de comandos, `--logeion`, `--local` y
`--dictionary` los cambian para una ejecución, sin guardarlos.  Necesita
internet.  Sus páginas se piden de cuatro en cuatro; mientras llegan, la
ventana las cuenta en su línea de estado y su botón “Buscar” se vuelve
“Detener”, y en `words_tui.py` Esc detiene la búsqueda.  Un diccionario que
en la página de un lema solo remite a otras páginas (el DMLBS pone los
verbos en el infinitivo: *indico* dice solo “See: indicare, See: indicere”)
muestra en su lugar las entradas de esas páginas.

Logeion no analiza las formas flexionadas, así que las palabras se
analizan aquí primero, y a Logeion se le piden sus lemas: la primera de
las partes principales de cada entrada encontrada (*dixit*: *dico*;
*est*: *edo* y *sum*; *mihi*: *ego*).  También se pide la forma tal como
se escribió, pero solo se muestra cuando es un lema propio en Lewis y
Short (*arma*, cuyo lema aquí es *armum*; no *dixi*, que otros
diccionarios tienen solo para remitir a *dico*).  Cada palabra muestra
primero su análisis, como lo da este programa pero sin sus significados
(las entradas y las formas, con sus explicaciones en la ventana; cada
entrada solo con su forma de diccionario y su categoría, sin los
códigos, marcas y números que acompañan a los significados de este
programa, y las entradas iguales una vez, con todas sus formas: las
cuatro de *dico*, las ocho de *quae*), y luego las páginas de Logeion de
sus lemas:

    $ python3 words.py --logeion arma
    arma  →  armum, armo
      armum, armi  sustantivo, 2.ª declinación, neutro
        arm-a          NOM.PL
        arm-a          VOC.PL
        arm-a          ACC.PL
      armo, armare, armavi, armatus  verbo, 1.ª conjugación, transitivo
        arm-ā          2SG.PRS.ACT.IMP

    arma

    Short definition
      • arma, weapons; implements, outfit, instruments, tools

    Lewis & Short
      arma, ōrum, n. ...

Logeion solo busca en latín: mientras está elegido, la otra dirección, el
idioma de los significados, la búsqueda aproximada y “Editar
diccionario…” (el editor edita este diccionario, no Logeion) quedan en
gris en la ventana y en la página web, y F4 en `words_tui.py` lo dice.

En la página web, la lista junto a “Buscar en” elige el diccionario de
Logeion.  El servidor le pregunta a Logeion solo por las primeras doce
palabras de una búsqueda; las demás se analizan, pero no se buscan allí.
El navegador ajusta las entradas al ancho de la página, y sus enlaces a
otras palabras las buscan en la página; los demás enlaces se abren en una
pestaña nueva.  En un servidor para todos (`public_app()`), la fuente y el
diccionario son de cada visitante y se guardan en las cookies de su
navegador, como los demás ajustes; el archivo de configuración del
servidor no se toca.

En la línea de comandos interactiva, `~G` cambia entre Logeion y este
diccionario, y `~D` elige el diccionario de Logeion: `~D gaffiot`, o `~D`
solo para una lista numerada (activa Logeion, como `--dictionary`).
Ambos se guardan para el próximo arranque, como `~E` y `~L` guardan la
dirección; el comienzo de la sesión dice qué fuente se usa.  Las líneas
`~E`, `~L`, `~G` y `~D DICC` de un archivo (`-f`, `@`) los cambian solo
mientras se lee.

Las entradas pueden ser las de todos los diccionarios de Logeion, o las de
uno solo; mientras no se elija otro, es el DMLBS (el Dictionary of
Medieval Latin from British Sources).  Para elegirlo: en la ventana, la
lista junto a “Buscar en” (disponible cuando se elige Logeion); en
`words_tui.py`, F5 (que, con Logeion, elige el diccionario en lugar del
idioma de los significados); en la línea de comandos, `--dictionary` con su
código o su nombre (`--dictionary ls`, `--dictionary "Du Cange"`; no
necesita `--logeion`, y `--dictionaries` los lista).  Se puede elegir
Lewis & Short (`ls`), el Elementary de Lewis (`lewis`), Georges, Gaffiot
2016 (`gaffiot`), el DMLBS (`dmlbs`), LaNe, Du Cange (`ducange`),
Lana-Michelone (`lana`), Frieze-Dennison para Virgilio (`frieze`) y el
Latino-Sinicum (`sinicum`).  La definición breve, la frecuencia y los
ejemplos del corpus se muestran con cualquiera; un lema que el diccionario
no tiene dice cuáles lo tienen.  Cambiar de diccionario vuelve a mostrar
los resultados enseguida, sin consultar a Logeion, y se guarda para la
próxima vez (`dictionary` en `[logeion]`).  Sus entradas se ajustan al
ancho de la ventana o de la terminal; en la ventana, sus enlaces a otras
palabras las buscan, y los demás enlaces se abren en el navegador.  Las
páginas se guardan mientras el programa está abierto, así que una palabra
que se vuelve a pedir se muestra enseguida.  La parte del programa que
consulta Logeion y muestra sus entradas (`logeion_*.py`) viene de mi
programa [py-logeion](https://github.com/nivaca/py-logeion).

### En línea

El diccionario también está en línea, sin nada que instalar, en
<https://nivaca.pythonanywhere.com/>: la página de `words_web.py`, en un
servidor para todos (véase más abajo), donde cada visitante tiene sus
propios ajustes y búsquedas anteriores.  Allí no se llega a Logeion (las
cuentas gratuitas de PythonAnywhere solo llegan a algunos sitios); la página
lo dice, con un enlace a la misma búsqueda en
<https://py-words.uniandes.edu.co/>, la copia de la Universidad de los
Andes, donde sí se llega a Logeion.

El programa entero puede también funcionar en un servidor web para todos
(las búsquedas las hace el servidor, y no hay nada que descargar).  Su
aplicación WSGI es entonces `public_app()`, y cada visitante tiene sus
propios ajustes, idiomas de los significados y de la interfaz, modo oscuro y
búsquedas anteriores, guardados en las cookies de su navegador; nada de esto
se guarda en el servidor.  Sin cookies, la página está en el idioma del
navegador, si hay uno para él.  En PythonAnywhere, por ejemplo (una
aplicación web con “Manual configuration”), su archivo WSGI es:

    import sys
    sys.path.insert(0, '/home/USUARIO/py-words')
    from words_web import public_app
    application = public_app(hosts={'USUARIO.pythonanywhere.com'})

(`hosts`: los nombres del sitio; sin él, cualquiera.)  `python3
words_web.py --public` prueba este modo en su computador.  Las búsquedas
forman parte de la dirección de la página, así que el servidor puede
guardarlas en sus registros.

### En KRunner (KDE Plasma)

En KDE Plasma 6, un ayudante aparte,
[krunner-py-words](https://github.com/nivaca/krunner-py-words), pone el
diccionario en KRunner (Alt+Espacio): escriba `la amicorum`, o `la ~e amigo`
para el latín de una palabra, y las entradas aparecen mientras escribe, cada
una con su significado y sus formas.  Intro copia los resultados, y una
acción abre la búsqueda en línea.  Usa este programa (en la carpeta
`py-words` junto a la suya, si no se dice otra) y sus ajustes, y tiene una
pequeña ventana de ajustes propia (`la ?`): el prefijo `la`, los idiomas de
los significados y de la interfaz, y cuántos resultados mostrar.  Necesita
las bibliotecas de D-Bus de Python (python3-dbus y python3-gobject); su
README explica cómo instalarlo.

### El idioma de la interfaz

Los programas hablan inglés, español o latín medieval: sus menús, botones,
etiquetas, mensajes y ayuda, los ajustes y lo que significan, los editores
del diccionario, el verificador y los comentarios del archivo de
configuración.  El idioma se elige con el botón de su código (EN, ES o LA),
abajo a la derecha de la ventana y arriba en la página web, con “Idioma de
la interfaz” en los Ajustes de la ventana y de la página web, con F6 en
`words_tui.py` o al final del diálogo `#` de `words.py` (`--interface es` o
`--interface la` usan otro solo para una ejecución).  La elección se guarda
en el archivo de configuración (el ajuste `interface`, `en` salvo que diga
otra cosa), así que todos los programas empiezan en ese idioma, también la
próxima vez; un programa que guarda otro ajuste lo deja como está.  La
ventana y la página web cambian al instante.  No hay significados en latín,
así que con la interfaz latina los significados siguen en inglés o en
español, como estaban, y también las notas de los resultados, como
“(unknown)”.

Al cambiar el idioma de la interfaz cambia también el de los significados,
si el diccionario lo tiene (español: los significados en español; inglés:
los ingleses).  Después se pueden elegir los significados por separado
(véase “Los idiomas de los significados”): la interfaz puede estar en
español con los significados en inglés, o al revés.  Las traducciones están
en `data/interface/es.xml`, un `<text>` por cada texto de los programas, con
el inglés (`<en>`) y su traducción (`<tr>`); puede añadirse otro idioma con
un archivo propio (`fr.xml` ...), y lo que no traduzca se muestra en inglés.

En Windows, escriba `python` en lugar de `python3`; `pythonw words_gui.py`
abre la ventana sin consola.

En las ventanas, Ctrl y + o − agrandan o achican el texto, y Ctrl y 0
restablece el tamaño habitual (Command en lugar de Ctrl en macOS).
“Fuente…”, en el menú Ver y en los Ajustes de la ventana (y en la ventana
del editor), elige las fuentes: una de ancho fijo para los resultados, cuyas
columnas deben alinearse, y otra para el resto de la ventana.  La luna (☾)
de abajo a la derecha de la ventana oscurece al instante las ventanas (el
diccionario, sus diálogos y el editor), y luego el sol (☀) las vuelve a
aclarar.  A su lado, el código del idioma de la interfaz (EN, ES o LA) abre
la lista de los idiomas.  Ambas elecciones se recuerdan en el archivo de
configuración (véase “Ajustes y archivos”). Para abrir el programa desde el
menú de aplicaciones, véase “Instalación” más arriba.

La ventana tiene cuatro menús: Diccionario (el editor del diccionario, los
Ajustes y Salir), Editar (cortar, copiar y pegar), Ver (buscar en los
resultados, el tamaño del texto, las fuentes y el modo oscuro) y Ayuda (la
ayuda y los créditos).  Los resultados son el mismo texto que en la línea de
comandos, pero más fácil de recorrer con la vista: la palabra buscada va más
grande, la forma de diccionario en negrita, y los códigos, las formas y las
notas en otros colores.  Un clic en la primera palabra de una entrada la
busca, y un doble clic busca cualquier palabra (una palabra de los
significados se busca en latín).  Si pone el puntero sobre los códigos entre
corchetes o sobre un análisis (GEN.PL), un recuadro explica qué significan.
Con el botón derecho se copia o se busca una palabra, y Ctrl y F buscan un
texto en los resultados.  Con el modo de desarrollo pearse_codes activado,
los resultados se muestran tal cual, sin colores, porque su disposición es
otra.

    words.py                          interactivo
    words.py amicus est               buscar palabras (una línea de latín)
    words.py -f in.txt [-o out.txt]   cada línea de un archivo ('-': entrada estándar)
    words.py -e friend [--pos N]      inglés al latín
    words.py -V ... | -V -f in.txt    el vocabulario de las palabras, o de un archivo
    words.py -m ...                   solo formas de diccionario y significados
                                      (lo mismo que `meanings.py ...`)
    words.py --no-glosses ...         análisis en palabras, no en abreviaturas
    words.py --no-fuzzy ...           sin grafías cercanas si no hay resultados
    words.py --language es ...        los significados en otro idioma
    words.py --languages              listar los idiomas de los significados
    words.py --meanings-from ls ...   solo las entradas de un diccionario
    words.py --interface es ...       la interfaz en otro idioma
    words.py --datadir DIR ...        los archivos de datos en DIR
    words.py --guide                  la ayuda: cómo leer los resultados
    words.py --config                 crear/mostrar el archivo de configuración
    words.py --clear-history          olvidar las búsquedas anteriores
    words.py --help

Los archivos de datos se buscan con `--datadir`, luego en
`$PY_WORDS_DATADIR`, luego en la carpeta del archivo de
configuración y luego en la carpeta `data` junto al programa.

En el modo interactivo se busca cada línea, salvo que empiece por uno de
estos:

    ~E / ~L    inglés al latín / latín al inglés
    ~G         Logeion o este diccionario (véase "Logeion")
    ~D [DICC]  el diccionario de Logeion (solo: una lista para elegir)
    ~M [DICC]  solo las entradas de un diccionario (véase "Las entradas de
               un solo diccionario"; solo: una lista)
    ~V TEXTO   el vocabulario de TEXTO: sus lemas, los más frecuentes primero
    @ARCHIVO   buscar cada línea de ARCHIVO
    #          cambiar los parámetros
    !          cambiar los modos de desarrollo
    ~A         acerca de: la versión y los créditos
    ?          ayuda

Dos líneas vacías seguidas, o Ctrl-D, terminan.  Ctrl-C no termina:
detiene lo que se está haciendo (una larga lista de resultados, un
archivo, un diálogo, que entonces no guarda nada), y el programa espera la
línea siguiente; fuera del modo interactivo, termina el programa.  Un
archivo dado con `-f` o `@` también puede cambiar de dirección con líneas
`~E` y `~L`, y de fuente con `~G` y `~D DICC`.

En una terminal, los resultados más largos que la pantalla (una línea
larga de latín, las entradas de Logeion, un archivo) se abren en el
paginador del sistema, como hacen `git` y `man`: `less`, o el que diga
`$PAGER`.  RePág y AvPág (o Espacio y `b`) y las flechas los desplazan,
`/` busca un texto, `g` y `G` van al principio y al final, y `q` vuelve
(en el modo interactivo, al indicador `=>`, con lo mostrado en la
pantalla).  `less` recibe las opciones `FRX` salvo que `$LESS` dé
otras.  Los resultados más cortos, y los que se escriben en un archivo o
una tubería, se imprimen como siempre.  El modo de desarrollo
`pause_in_screen_output` lo desactiva; donde no hay paginador (como
suele pasar en Windows), el modo interactivo hace en cambio una pausa
tras cada pantalla (“-- más (Intro) --”).

En una terminal los resultados salen además en color, como en la
ventana: la palabra buscada en negrita, las entradas en negrita con su
lema en rojo y sus códigos atenuados, los análisis de las formas en azul
y las notas atenuadas; las entradas de Logeion tienen los suyos (títulos
en cian, ejemplos en verde).  Son los colores de la propia terminal, así
que siguen su tema claro u oscuro.  `words_tui.py` muestra los mismos
colores.  Los resultados que se escriben en un archivo o una tubería
salen sin color, y `NO_COLOR=1` (véase <https://no-color.org>) desactiva
los colores.

Las búsquedas se recuerdan, también entre sesiones: en el modo interactivo,
Arriba y Abajo las traen de vuelta, y en la ventana las lista el cuadro
donde se escriben las palabras (Abajo abre la lista, las más recientes
primero).  La línea de comandos y la ventana las comparten.  Se guardan, las
últimas 1000, en `$XDG_STATE_HOME/py-words/history` en Linux (normalmente
`~/.local/state/py-words`), en `~/Library/Application Support/py-words` en
macOS y en `%LOCALAPPDATA%\py-words` en Windows (`$PY_WORDS_HISTORY` indica
otro archivo; si está vacía, no se guarda nada).
`words.py --clear-history`, o “Borrar historial” en los Ajustes de la
ventana, las olvida.

La salida
---------

Después de cada palabra aparece lo que puede ser (aquí con los
significados en español):

    laudatus
      laudo, laudare, laudavi, laudatus  verbo, 1.ª conjugación  [XXXAX]
        recomendar; alabar, aprobar, ensalzar; invocar, nombrar; pronunciar un elogio de;
        laudat-us      PRF.PASS.PTCP.NOM.SG.M
        participio + est  3SG.PRF.PASS.IND
          participio perfecto pasivo + verbo “ser” => sistema de perfecto pasivo

De cada entrada del diccionario se muestran sus partes principales y su
gramática, sus códigos entre corchetes (véase más abajo; el parámetro
show_codes los oculta), su significado y las formas que puede ser la
palabra, como raíz-desinencia.  Un prefijo, sufijo o enclítico hallado en
la palabra, o un truco necesario para hallarla (un cambio de grafía, un
perfecto sincopado, dos palabras escritas como una ...), tiene una línea
propia, seguida de lo que se halló con él.  Una palabra que no se
encuentra se marca “(desconocida)”, y “(no se muestran las formas menos
probables)” indica que trim_output omitió algo.  Con los significados en
otro idioma, el resto también está en ese idioma, en la medida en que su
archivo lo traduce (`sustantivo, 2.ª declinación, masculino`; véase “Los
idiomas de los significados”).

Una forma muestra sus vocales largas, en la raíz y en la desinencia,
cuando se conocen: amīc-ōrum, rēg-is, am-ābat, ros-ā (el parámetro
show_long_vowels las oculta).  Las raíces vienen de
`data/quantities.xml` y las desinencias de `data/inflections.xml`, ambos
hechos a partir de Collatinus (véase “Las vocales largas” más abajo).
Las marcas que se escriben en una palabra se siguen quitando antes del
análisis, así que rosā muestra todas las lecturas de rosa.

Las entradas de una palabra van de la más usual a la menos, según las veces
que aparecen en los textos clásicos lematizados por el LASLA de Lieja, tal
como las contó Collatinus: suis muestra suus antes que sus, amor el
sustantivo antes que el verbo, Aeneas el héroe antes que aeneus (véase “Las
lecturas más usuales primero” más abajo).

### Los códigos entre corchetes

Las cinco letras entre corchetes que siguen a una entrada, como el
`[XXXBO]` de *amicus, amici*, dicen cuándo, dónde, con qué frecuencia y
según qué autoridad se usa la palabra.  Por orden: época, área (el tema
al que pertenece), región, frecuencia y fuente.  Una X quiere decir que
no hay nada particular que señalar.  Así, `[XXXBO]` se lee: de cualquier
época, de cualquier tema, de todas partes, frecuente, y tomada del Oxford
Latin Dictionary.  Las letras son:

* Época: X en uso en todas las épocas; A arcaico; B antiguo (antes del
  periodo clásico); C clásico; D tardío (después del 200); E posterior
  (después del 600); F medieval (después del 1000); G erudito (Renacimiento
  y después); H moderno.
* Área: X general; A agricultura, plantas, animales, la tierra; B biología,
  medicina, el cuerpo; D teatro, música, las artes; E la Iglesia, la Biblia;
  G gramática, retórica, lógica, literatura, escuela; L derecho, gobierno,
  dinero, títulos; P poesía; S ciencia, filosofía, matemáticas, medidas; T
  técnica, arquitectura, agrimensura; W guerra, el ejército, la marina; Y
  mitología.
* Región: X en todas partes; A África; B Britania; C China; D Escandinavia;
  E Egipto; F Francia, la Galia; G Alemania; H Grecia; I Italia, Roma; J
  India; K los Balcanes; N los Países Bajos; P Persia; Q el Oriente Próximo;
  R Rusia; S Hispania; U Europa oriental.
* Frecuencia: X desconocido; A muy frecuente; B frecuente; C común; D menos
  frecuente; E poco común; F muy raro; I solo en inscripciones; M solo en
  grafitos; N solo en Plinio.
* Fuente: X general o desconocida; A Echave-Sustaeta, Lengua latina,
  vocabulario básico; B Beeson, Medieval Latin; C Cassell's
  Latin Dictionary; D Adams, Latin Sexual Vocabulary; E Stelten,
  Ecclesiastical Latin; F Deferrari, St. Thomas Aquinas; G Gildersleeve and
  Lodge, Latin Grammar; H Collatinus (Ouvrard); I Leverett, Lexicon; J
  Bracton, De Legibus; K Calepinus Novus (Licoppe); L Lewis, Elementary
  Latin Dictionary; M Latham, Medieval Word List; N Nelson, word list; O
  Oxford Latin Dictionary; P Souter, Later Latin; Q otros diccionarios; R
  Plater and White, Vulgate grammar; S Lewis and Short; T hallada en una
  traducción; U Du Cange; V Blatt, Saxo; W conjetura de Whitaker; Y
  provisional; Z enviada por un usuario; y, en minúscula, m De Miguel,
  Nuevo diccionario latino-español.

Si se conoce la época, también se escribe con palabras tras los códigos, y
lo mismo la frecuencia cuando es menor o más rara (`arcaico`, `menos
frecuente`...).  Los nombres de las fuentes salen de `data/sources.xml`.

Una entrada puede tener más de una fuente: entonces las demás van tras las
cinco letras, cada una después de un `+`.  Por ejemplo, `[XXXBO+A]`, de
*tectum*, se lee como antes, y el significado procede también de
Echave-Sustaeta (A).

### Las abreviaturas de los análisis

Los análisis de las formas se escriben con abreviaturas de glosado, como en
las [Leipzig Glossing
Rules](https://www.eva.mpg.de/lingua/resources/glossing-rules.php): las
categorías se separan con puntos, y la persona y el número se escriben
juntos (`2SG.PRF.ACT.IND` es 2.ª persona singular perfecto activo
indicativo).  Las abreviaturas son las de la [lista de abreviaturas de
glosado](https://en.wikipedia.org/wiki/List_of_glossing_abbreviations); las
marcadas con * no están entre las estándar de Leipzig:

* Caso: NOM nominativo, GEN genitivo, DAT dativo, ACC acusativo, ABL
  ablativo, VOC vocativo, LOC locativo
* Número: SG singular, PL plural
* Género: M masculino, F femenino, N neutro, C* común (masculino o
  femenino)
* Persona: 1 primera persona, 2 segunda persona, 3 tercera persona
* Tiempo: PRS presente, IMPF* imperfecto, FUT futuro, PRF perfecto, PLUP*
  pluscuamperfecto, FUT.PRF* futuro perfecto
* Voz: ACT* activa, PASS pasiva
* Modo: IND indicativo, SBJV subjuntivo, IMP imperativo, INF infinitivo,
  PTCP participio
* Otras formas verbales: SUP* supino
* Grado: POS* positivo, CMPR* comparativo, SPRL* superlativo
* Numerales: CARD* numeral cardinal, ORD* numeral ordinal, DISTR numeral
  distributivo, MULT* numeral multiplicativo (adverbio numeral)

Están en `data/gloss.xml`, y ahí se pueden cambiar.  Con el parámetro
`use_glosses` desactivado (“Usar glosas” en los Ajustes de la ventana;
`--no-glosses` en la línea de comandos, para una ejecución), o sin ese
archivo, los análisis se escriben en palabras (“genitivo plural”, “2.ª
persona singular perfecto activo indicativo”).

### Búsqueda aproximada

En principio, una palabra se busca tal como se escribe (aunque con u/v e i/j
como la misma letra, y con los trucos ortográficos de WORDS), así que una
errata no encuentra nada.  Para eso está la búsqueda aproximada.  Cuando una
palabra de tres letras o más sigue sin encontrar nada, prueba las palabras
que están a un cambio de ella (una letra de menos, una de más, una cambiada
o dos letras vecinas intercambiadas) y muestra los resultados de hasta tres,
primero las de las entradas más frecuentes y las erratas más probables:

    amcius
      (desconocida)
      (grafías cercanas: amicus, aecius, amicius)

    amicus
      amicus, amici  sustantivo, 2.ª declinación, masculino  [XXXBO]
      ...

La búsqueda hacia el latín hace lo mismo con las palabras de los
significados, y de paso encuentra otras formas de una palabra: “amgio”
encuentra “amigo”, “corazn” encuentra “corazón” y, en inglés, “freind”
encuentra “friend” y “wolfs”, “wolf” (`(palabras cercanas: ...)`).  Las
palabras que sí encuentran algo se muestran como siempre.  Lo mismo las
que llevan mayúscula inicial cuando se ignoran los nombres desconocidos,
y las que la búsqueda hacia el latín nunca busca (“la”, “los”...).

Es el parámetro `fuzzy_search`, que está activado salvo que se desmarque:
la casilla “Búsqueda aproximada” junto a “Significados en”, en la ventana
y en la página web; F3 en `words_tui.py`; el diálogo `#`; o
`--no-fuzzy` en la línea de comandos, para una sola ejecución.

Ajustes y archivos
------------------

Los parámetros (`#`) y los modos de desarrollo (`!`) vienen del programa
original; `?` en sus diálogos explica cada uno.  En la ventana, “Ajustes…”
los muestra todos, con lo que hace cada uno; un cambio ahí se aplica al
instante.  Los parámetros son de dos clases.  Qué muestran los resultados:
show_dictionary_forms, show_only_meanings, use_glosses, show_long_vowels,
show_stress, show_codes, explain_codes (la época y la frecuencia en
palabras), trim_output y trim_medieval.  Cómo se buscan las palabras:
fuzzy_search, use_affixes, use_tricks, medieval_spellings, read_compounds,
read_in_context, ignore_unknown_names y near_entries.  Los modos de
desarrollo son show_entry_source, pearse_codes y pause_in_screen_output.  En
la 3.2 se fueron tres más: show_examples (los ejemplos de glosas en inglés),
unknowns_only y word_list_check.

Hasta la 3.1 había 33, muchos solo para probar el propio WORDS.  Ahora
algunos se volvieron uno (show_age y show_frequency son explain_codes;
show_dictionary y show_dictionary_line, show_entry_source), otros se
quitaron, porque quedan siempre como solían estar (los prefijos, sufijos y
enclíticos, la síncopa, las dos palabras escritas como una, y omitir las
formas arcaicas y poco comunes con trim_output), y los demás recibieron
nombres más claros (do_fixes es use_affixes, do_tricks es use_tricks, etc.).
Un archivo de configuración con los nombres viejos se lee como antes, y se
vuelve a escribir con los nuevos; los viejos WORD.MOD y WORD.MDV pueden
conservar sus nombres.  Se guardan, con las fuentes de las ventanas y (si se
quiere) la carpeta de datos, en un archivo de configuración, `config.toml`:

| Sistema | Archivo de configuración                                   |
|---------|------------------------------------------------------------|
| Linux   | `$XDG_CONFIG_HOME/py-words/config.toml` (normalmente `~/.config/py-words`) |
| macOS   | `~/Library/Application Support/py-words/config.toml`       |
| Windows | `%APPDATA%\py-words\config.toml`                           |

(`$PY_WORDS_CONFIG` indica otra carpeta.)  El programa lo escribe
cuando se guardan los ajustes en el diálogo `#` o `!` o cambian las
fuentes;

    $ python3 words.py --config

lo crea con los ajustes actuales y muestra dónde está.  Es texto plano,
con un comentario para cada ajuste (en el idioma de la interfaz), y puede
editarse a mano:

    [data]
    folder = ""              # vacío: la carpeta data junto al programa

    [parameters]
    trim_output = true
    show_codes = true
    language = "en"          # el idioma de los significados
    interface = "en"         # el idioma de la interfaz
    ...

    [developer]
    pearse_codes = false
    start_file_character = "@"
    ...

    [fonts]
    text_size = 13

    [appearance]
    dark_mode = true         # ventanas y página web oscuras (false: claras)

Se puede omitir cualquier ajuste, y entonces toma su valor por defecto.
Cuando el programa reescribe el archivo conserva los valores, pero no los
comentarios que usted haya añadido.

Los archivos de ajustes del programa original, WORD.MOD (los parámetros)
y WORD.MDV (los modos de desarrollo), se siguen leyendo si los hay, en la
carpeta actual o en la del programa, pero el archivo de configuración
tiene prioridad.

El programa original podía escribir también los resultados, las palabras
desconocidas y algunas estadísticas en los archivos WORD.OUT, WORD.UNK y
WORD.STA.  Quité esos ajustes: para guardar los resultados en un
archivo, use `-o ARCHIVO` o redirija la salida (`words.py -f texto.txt >
resultados.txt`).  Un archivo de configuración que todavía los
tenga se lee sin quejas, y se le quitan cuando se vuelve a guardar.

Los archivos de datos
---------------------

| Archivo (en `data/`) | Contenido                                  |
|----------------------|--------------------------------------------|
| `dictionary.xml`     | el diccionario, una `<entry>` por palabra  |
| `inflections.xml`    | las desinencias flexivas                   |
| `uniques.xml`        | formas irregulares que no se forman con una raíz |
| `addons.xml`         | prefijos, sufijos y enclíticos (tackons)   |
| `sources.xml`        | los nombres de las fuentes (diccionarios ...) |
| `gloss.xml`          | las abreviaturas de glosado de los análisis |
| `quantities.xml`     | las vocales largas de las raíces de las entradas |
| `frequencies.xml`    | cuántas veces aparecen las entradas en los textos del LASLA |
| `special.xml`        | (opcional) un segundo diccionario, especial |
| `languages/`         | los idiomas de los significados, un archivo por idioma |
| `interface/`         | los idiomas de la interfaz, un archivo por idioma (se usan los que están junto al programa) |
| `news/`              | las notas de “Versiones” de cada README (Ayuda > Novedades…); las copia `tools/news.py` |

Cada entrada indica su fuente con un código de una letra (`source="O"`), o
con varios separados por espacios, el principal primero (`source="O M"`: el
Oxford Latin Dictionary, y también Latham); la X, general o desconocida, va
sola.  Las entradas que citan a Latham en su significado, “(Latham)”, tienen
su código M entre sus fuentes.  `sources.xml` dice qué representa cada
código, por ejemplo:

    <source code="O" name="Oxford Latin Dictionary"/>
    <source code="U" name="Du Cange"/>

Los editores muestran estos nombres al elegir la fuente principal; las
demás se escriben como letras en el campo “otras fuentes” (`M A`).
`words_check.py` avisa de las entradas cuyo código no figura en la lista.
Para añadir una fuente, basta darle ahí una letra libre.

`words.xsd` describe su formato, de modo que un editor de XML puede
revisarlos mientras se escribe.  Los códigos gramaticales son los de los
archivos originales; una entrada de `dictionary.xml` se ve así:

    <entry id="3014" pos="N" decl="2 1" gender="M" kind="P" age="X"
      area="X" geo="X" freq="B" source="O">
      <stem>amic</stem>
      <stem>amic</stem>
      <meaning>friend, ally, disciple; loved one; patron; counselor/courtier (to a prince);</meaning>
    </entry>

Ojo, el orden de los elementos importa.  Los editores y el conversor escriben
el diccionario con esta disposición (cada `<meaning>` debe ocupar una
sola línea).

El `id` de una entrada (y de una forma irregular o un afijo) es un número
que no cambia cuando se añaden, mueven o borran entradas: las traducciones
de los significados se refieren a él.  Cada uno se usa una sola vez en su
archivo (`words_check.py` informa de un id usado dos veces); los editores
conservan el id de una entrada modificada y dan a una nueva el siguiente
número libre.  Un id omitido se toma como la posición en el archivo.

### Los idiomas de los significados

Los significados están en inglés, pero pueden añadirse otros idiomas, un
archivo por idioma en `data/languages/`, con el código del idioma como
nombre (`es.xml`):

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

* `<meaning>`: el significado de la entrada de `dictionary.xml`
  (`entry`), de `special.xml` (`special`), de la forma irregular
  (`unique`) o del afijo (`addon`) con ese id, o de *esse*, que viene
  incorporado en el programa.  Un idioma no tiene que traducirlo todo: lo
  que omite se muestra en inglés, marcado `[en]`.
* `<noise>` y `<common>`: para la búsqueda desde el idioma hacia el latín
  (`~E`, `-e`), las palabras que nunca se buscan y las que dicen poco de
  una entrada cuando forman parte de una frase más larga (solo se buscan
  en entradas de las categorías gramaticales de `pos`).  Las palabras se
  comparan sin mayúsculas ni tildes: “corazon” encuentra “corazón”.
* `<numeral>`: lo que significa una forma de un numeral, según su tipo
  (`CARD`, `ORD`, `DIST`, `ADVERB`; `X` para una forma que no es
  numeral), con `{n}` para su valor.
* `<text>`: el resto de los resultados en el idioma, según su inglés
  (`en`): la gramática en palabras (sustantivo, 2.ª declinación, genitivo
  plural), las etiquetas (prefijo, numeral romano, ortografía) y las notas
  sobre trucos y tiempos compuestos.  El inglés puede ser un patrón, con
  `{1}`, `{2}` ... para sus partes, que también se traducen si son a su
  vez textos (`{1} {2} participle`: `participio {1} {2}`).  Lo que no se
  traduce se muestra en inglés, sin marca.  Las abreviaturas de glosado
  (`GEN.PL`) son las mismas en todos los idiomas.

`en.xml` es el inglés, el idioma de los archivos de datos
(`reference="yes"`): no tiene `<meaning>`, solo las listas de palabras y
los numerales.

El idioma se elige con la lista desplegable “Significados en” de la ventana
y de la página web, o con F5 en `words_tui.py`; la elección se guarda para
la próxima vez (el ajuste `language` del archivo de configuración, `en`
salvo que diga otra cosa).  `--language es` usa otro para una ejecución de
`words.py`, y `--languages` lista los que hay.  La búsqueda hacia el latín
(`~E`, la segunda dirección en la ventana, F2) se hace desde el idioma
elegido.  `words_check.py` también revisa los archivos de idioma y avisa de
los significados de ids que no existen.

### Las vocales largas

`data/quantities.xml` da las raíces de una entrada con sus vocales largas
marcadas, o `-` donde no se conocen:

    <stems entry="3014">amīc amīc</stems>
    <stems entry="2870">am am amāv amāt</stems>

Lo hice a partir de los lemas y los modelos de Collatinus (`lemmes.la`,
`lem_ext.la`, `modeles.la`): emparejé cada lema de Collatinus con
nuestras entradas por su forma de cita, su categoría y, en los
sustantivos, su genitivo y su género (un nombre propio solo va con un
nombre propio, y cuando dos lemas reclaman la misma entrada no se usa
ninguno), y las raíces de la entrada se buscaron entre las que construye
el modelo del lema.  Se emparejaron unas 30 000 entradas, y
20 297 de ellas tienen alguna vocal larga.  Collatinus marca la cantidad
de las sílabas, para escandir versos, así que marca también las vocales
que solo son largas por posición (cōrd por cor, cordis); por eso se
quitaron las marcas ante dos consonantes (o x o z), y una vocal larga
allí por naturaleza (rēx, āctum) no se marca.  Solo ante ns y nf las
conservé, porque allí una vocal siempre es larga (amāns, īnfāns).
Tampoco se marcan los diptongos (ae, au, oe).  `words_check.py`
comprueba que cada raíz marcada tenga las letras de la raíz de su
entrada; una raíz cambiada después en el diccionario simplemente pierde
sus marcas.

Las desinencias se marcan en `data/inflections.xml`, con el atributo
`long` (`ending="abat" long="ābat"`).  Construí todas las formas que los
modelos de Collatinus dan para los lemas emparejados, con sus
cantidades, y puse cada una junto a la desinencia de py-words que hace
la misma forma de la misma entrada; una desinencia recibió las marcas en
que coinciden al menos nueve de cada diez de sus formas.  Así se
marcaron 731 desinencias.  Algunas quedan sin marcar porque su cantidad
depende de la palabra: el ablativo -e o -ī de los adjetivos de la 3.ª
declinación, -imur en legimur y audīmur, -ei en diēī y reī.

### El acento

Con el parámetro show_stress (desactivado salvo que se marque), las formas
muestran también su vocal acentuada, con un acento agudo: dómin-us,
amī́c-us, am-ā́bat, amīc-ṓrum.  `stress.py` aplica la regla de la
penúltima, como lo hace Collatinus: una palabra de dos sílabas lleva el
acento en la primera; una más larga, en la penúltima si es pesada (una
vocal larga, un diptongo, o una vocal ante dos consonantes, pero no ante
una muda seguida de l o r: ténebrae) y si no en la anterior.  La cantidad
de las vocales sale de las marcas de `quantities.xml` y de
`inflections.xml`; las raíces sin marca allí cuentan como breves cuando
su entrada se emparejó con un lema de Collatinus (véase “Las lecturas más
usuales primero”), pues Collatinus conoce la cantidad de cada vocal.
Donde aún no se conoce la de la penúltima (una entrada no emparejada, o
una de las desinencias cuya cantidad depende de la palabra, como -imur y
el -ei de diēī), no se marca nada: el programa no adivina.

### Las lecturas más usuales primero

`data/frequencies.xml` dice cuántas veces aparecen 22 785 entradas en los
textos latinos lematizados por el LASLA (Laboratoire d'Analyse Statistique
des Langues Anciennes, Université de Liège), que abarcan casi todo el latín
clásico, y cuántas veces aparece allí cada clase de forma: las 88 etiquetas
de Collatinus, donde n31 es el acusativo singular de un sustantivo y v21 un
presente de subjuntivo.

    <tag name="n31" count="91444"/>
    <uses entry="3014" count="1371"/>

Los recuentos los hizo para Collatinus Philippe Verkerk (`lemmes.la`,
`tags.la`), con los textos que Dominique Longrée y el LASLA le confiaron.
Emparejé sus lemas con nuestras entradas como para las vocales largas,
por la forma canónica y la categoría, y por el genitivo y el género (o
el infinitivo) donde dos entradas comparten la forma canónica: dico,
dicere y dico, dicare; populus, el pueblo, y populus, el álamo.  19 734
lemas hallaron sus entradas.  Luego `usage.py` ordena las entradas de una
palabra como lo hace Collatinus.  Una entrada vale su recuento por la
parte que las etiquetas de sus formas tienen entre las de su categoría,
un tercio de ella para los adjetivos, pronombres y participios (sus
etiquetas no tienen género) y la mitad o la cuarta parte para los verbos
(las suyas no tienen persona); una entrada que el LASLA no cuenta vale la
mediana de las entradas contadas de su código de frecuencia.  Las formas
irregulares van primero, como antes, y los pronombres en qu- conservan
su orden por clase.  Son recuentos de textos clásicos: a una palabra
medieval suelen faltarle, y entonces solo habla por ella su código de
frecuencia.

### Leer en contexto

Una palabra sola se ordena como arriba, fuera de contexto.  En una línea
de varias palabras, py-words mira además las palabras que rodean a cada
una, como lo hace el etiquetador de Collatinus (el parámetro
read_in_context, activado salvo que se desmarque): en *Cum exercitu
venit* cum va primero como preposición, y en *Cum venisset, dixit* como
conjunción; qui tras Troiae es el pronombre relativo, no el adverbio; e
in va primero con acusativo en *in partes tres* y con ablativo en *in
urbe manet*.  `tagger.py` da a cada lectura de cada palabra su etiqueta,
y las sucesiones de tres etiquetas que contó el LASLA (también en
`data/frequencies.xml`, 111 399) dicen qué etiqueta sigue mejor a las dos
anteriores.  La frase (hasta un . ; : ? o !) se lee de principio a fin, y
gana la sucesión de etiquetas más probable (una búsqueda de Viterbi, con
las cuentas de tres, dos y una etiqueta mezcladas, para que una sucesión
nunca vista siga siendo posible).  En un punto difiere de Collatinus:
Collatinus pondera las etiquetas de cada palabra solo entre sí, de modo
que una palabra con una sola lectura no puede hablar contra lo elegido
para la anterior; aquí las probabilidades son las de un modelo oculto de
Márkov corriente, y el final de la frase cuenta también.  No se oculta
nada: las lecturas que cuadran con la frase solo van primero, y una marca
(un enclítico, un truco) sigue delante de lo que encontró.  Es una
conjetura hecha con estadísticas de textos clásicos, a menudo acertada,
a veces no.

### Los significados en español

Los significados en español (`data/languages/es.xml`) se tradujeron del
inglés del diccionario con ayuda de Claude, el modelo de lenguaje de
Anthropic (el modelo Claude Opus 5.5, `claude-opus-5-5`), en octubre de
2026, a petición y bajo la dirección de Nicolas Vaughan.  Abarcan todo el
diccionario: las 39 592 entradas, las 79 formas irregulares, los 343
prefijos, sufijos y enclíticos, y el resto de los resultados (la
gramática en palabras, las etiquetas y las notas sobre trucos).  Una
segunda pasada por cada entrada traducida corrigió unas 260.

También en octubre de 2026 se comparó el diccionario, entrada por
entrada, con el vocabulario básico latín-español de J. Echave-Sustaeta
(*Lengua latina. Vocabulario básico*): unas 1870 voces, con las palabras
derivadas de ellas.  Se hizo con ayuda de Claude, el modelo de lenguaje
de Anthropic (el modelo Claude Opus 5.5, `claude-opus-5-5`), a petición
y bajo la dirección de Nicolas Vaughan.  Cuando el vocabulario da un
sentido que nuestra entrada no tenía, se añadió en español y también en
inglés; si el significado inglés ya estaba lleno (80 caracteres), los
sentidos nuevos van en una entrada nueva que lo continúa (su significado
empieza con `|`).  A veces solo al español le faltaba un sentido que el
inglés sí tenía, y entonces solo cambió el español; además se corrigieron
unos pocos significados equivocados (por ejemplo, *opus est*, “es
necesario”).  Así se corrigieron 321 entradas y se añadieron 254: 249
continuaciones y 5 palabras nuevas (*consularis*, el excónsul;
*recitatio*; el sustantivo *ornatus*; *timiditas*; *inrisus*).  Todas
tienen el código de fuente A, Echave-Sustaeta: tras su propia fuente,
cuando tenían una distinta de X (`source="O A"`), o sola.

Más tarde, en octubre de 2026, se comparó también el diccionario con la
*Revised Medieval Latin Word-List from British and Irish Sources* de R.
E. Latham.  Se hizo con ayuda de Claude, el modelo de lenguaje de
Anthropic (el modelo Claude Opus 5.5, `claude-opus-5-5`), a petición y
bajo la dirección de Nicolas Vaughan, en dos pasos.  Primero, para las
palabras que el diccionario ya tenía, se añadieron los sentidos
medievales de Latham que faltaban en nuestras entradas, cada uno en una
entrada nueva tras las antiguas, como hace WORDS con los sentidos
medievales (2444 entradas).  Se añadieron otras 61 entradas donde Latham
usa una palabra como otra categoría gramatical (el sustantivo
*coronatus*, clérigo tonsurado), y se corrigieron 21 significados
(*humiditas* tenía los significados de *humilitas*).  Después se
añadieron 1079 palabras que el diccionario no tenía: las que Latham
marca como frecuentes (\*), y también las dudosas (†) y las de glosarios
(‡) que tienen un significado claro.  Su gramática se dedujo de su
forma.  Por último, se añadieron 1204 variantes ortográficas que Latham
da para estas palabras (y para palabras que el diccionario ya tenía),
cada una con el significado de su palabra; se dejaron fuera las
variantes muy cortas, que se confundirían con palabras latinas comunes,
y las líneas que el texto escaneado de la lista dejó ilegibles.
Todas estas entradas tienen el código de fuente M, Latham, una época
según la fecha más antigua que él da y una frecuencia según sus marcas
(C para las frecuentes, F para las dudosas); sus significados en español
se tradujeron en el mismo trabajo.  Con ellas el diccionario tiene
44 380 entradas.

Por último, también en octubre de 2026, añadí las palabras raras de *A
Latin Dictionary* de Lewis y Short (Oxford, 1879) que WORDS no tenía, a
partir del texto digital de la Perseus Digital Library (CC BY-SA 4.0;
véase “Fuentes”).  De sus 51 600 entradas, unas 21 000 palabras
ordinarias no estaban en nuestro diccionario, pero casi 10 000 de ellas
el programa ya las leía (participios, compuestos, otras grafías) y casi
8000 son solo remisiones (*v. ab*).  Para el resto, la gramática se tomó
de lo que da Lewis y Short (el genitivo o las partes principales, el
género, la conjugación), y el significado de las glosas en cursiva de
sus primeros sentidos, en nuestro estilo breve; luego se probó cada
entrada nueva, y solo se conservó si el analizador lee su lema como su
forma de diccionario.  Los significados se revisaron uno por uno y se
tradujeron al español con ayuda de Claude (el modelo Claude Opus 5.5,
`claude-opus-5-5`), a petición y bajo la dirección de Nicolas Vaughan;
se dejaron fuera unas 460 palabras cuya gramática o significado no
estaban claros, 26 nombres y títulos, y también 31 que solo añadían una
lectura extraña a una palabra frecuente (*nome*, una úlcera, leía
*nomen* como su acusativo).  Así se añadieron 3060
entradas, con el código de fuente S (el que WORDS ya daba a Lewis y
Short), una época según las notas de Lewis y Short (ante-class. B,
post-class. D, tardío o eclesiástico E), un área según sus notas de
materia, y la frecuencia E, o F para las palabras atestiguadas una sola
vez.  1566 de ellas tienen además las vocales largas del lema de Lewis y
Short (`data/quantities.xml`).  Con ellas el diccionario tiene 47 446
entradas.

Luego, todavía en octubre de 2026, añadí las palabras y los nombres
propios del *Nuevo diccionario latino-español etimológico* de Raimundo
de Miguel y el Marqués de Morante (Leipzig, 1867) que WORDS no tenía, a
partir de un texto digital del libro.  De sus 60 000 lemas, 44 000 son
palabras ordinarias, pero solo 2800 de ellas no estaban en nuestro
diccionario ni las leía ya el programa (participios, compuestos, otras
grafías); de sus 16 000 nombres propios faltaban 14 600.  Como con Lewis
y Short, la gramática se tomó de lo que da De Miguel (el genitivo o las
partes principales, el género), cada entrada nueva se conservó solo si
el analizador lee su lema como su forma de diccionario, y unas 520 se
dejaron fuera porque solo añadían una lectura extraña a una palabra
frecuente (las formas activas de algunos deponentes, como *loquo*, que
da De Miguel, se conservaron).  Los significados en español se
abreviaron de los del propio De Miguel, y los ingleses se tradujeron de
ellos, con ayuda de Claude (el modelo Claude Opus 5.5,
`claude-opus-5-5`), a petición y bajo la dirección de Nicolas Vaughan;
entonces se dejaron fuera otras 69 entradas, y 228 nombres que en
realidad eran palabras comunes que el programa ya leía.  Así se
añadieron 12 918 entradas, 1813 palabras y 11 105 nombres (los pueblos,
ciudades, ríos y personas del mundo antiguo, y algunos posteriores), con
el código de fuente m (en minúscula, porque todas las mayúsculas estaban
ocupadas), la época F o H cuando De Miguel marca una palabra como
medieval o moderna, y la frecuencia E.  5966 de ellas tienen además las
vocales largas del lema de De Miguel (`data/quantities.xml`).  Con ellas
el diccionario tiene 60 364 entradas.

Por último, quise que los significados en español vinieran, en lo
posible, de los dos diccionarios latín-español y no de una traducción.
Para cada entrada que también tiene De Miguel (unas 27 000), se puso su
definición junto a nuestro inglés, y el significado en español se
reescribió con sus propias palabras, con ortografía moderna y solo los
sentidos que corresponden a esa entrada; donde De Miguel tiene otro
sentido u otra palabra de la misma grafía, se quedó la traducción.  Las
575 entradas de Echave-Sustaeta que De Miguel no cubre recibieron su
glosa, en pocas palabras.  Luego revisé lo que las tres fuentes nuevas
aún tenían y nuestro diccionario no: 847 palabras y nombres más de De
Miguel cuya gramática la primera pasada no pudo resolver, 59 palabras
raras más de Lewis y Short y 8897 palabras medievales de Latham
(derivados y grafías de las palabras ya tomadas, cada una con su glosa,
su época y su marca).  Cada una se conservó solo si el analizador la
lee, y no si añadía una lectura a una palabra frecuente.  Todo esto se
hizo con ayuda de Claude (el modelo Claude Opus 5.5, `claude-opus-5-5`),
a petición y bajo la dirección de Nicolas Vaughan.  Una segunda
revisión mostró que esto no bastaba: el analizador de las líneas de De
Miguel había perdido las definiciones de una sola palabra
(“Ciudadano.”, leída como abreviatura de un autor), y unos 16 000 lemas
se habían dejado fuera porque el programa ya podía leerlos, aunque solo
como forma de otra palabra o con un sufijo (*portentosus* como
*portentum* + -osus).  Así que cada entrada se comparó otra vez con la
línea entera de De Miguel, 11 384 de esos lemas recibieron entradas
propias, y 413 entradas recibieron el sentido de De Miguel cuando era
otro sentido de la misma palabra.  La misma revisión mostró el mismo
hueco en Lewis y Short y en Latham, así que 1596 palabras más de Lewis
y Short y 8098 palabras medievales más de Latham recibieron entradas
propias.  Ahora el diccionario tiene 91 245 entradas; 50 678
significados en español vienen de De Miguel y 168 de Echave-Sustaeta,
y los otros 40 399 siguen siendo traducciones (sobre todo palabras y
sentidos medievales que De Miguel no tiene).

Al principio los significados tomados de De Miguel se abreviaron a nuestro
estilo, pero preferí sus definiciones enteras.  Así que ahora un significado
en español tomado de De Miguel es su definición tal como la escribió, con su
ortografía de 1867 (*ú*, *razon*): todo lo que sigue al lema, la gramática y
la etimología, sin los ejemplos (tras “—”) ni los nombres de los autores que
cita; sus sentidos, que él termina con punto, se separan con “;” como los
nuestros.  Y los resultados dicen de dónde viene un significado en español,
tras él: “(De Miguel)” o “(Echave-Sustaeta)”.  La búsqueda desde el español
no distingue tildes, así que *corazón* encuentra su *corazon*.  En
`data/languages/es.xml` un significado tomado de un diccionario lleva su
código de fuente (`<meaning entry="12" source="m">`); uno sin él es una
traducción.  Cuando usted cambia un significado en los editores, el código
desaparece, pues el texto ya no es el del diccionario.

Lo mismo se hizo con el inglés y Lewis y Short.  Cada entrada que ellos
tienen (30 601) muestra su definición: las glosas en cursiva de sus
sentidos, sin las citas, los ejemplos latinos ni las notas de gramática, y
tras ella los resultados dicen “(Lewis and Short)”.  Una entrada toma su
definición solo si comparte palabras con la nuestra, así que un sentido
medieval u otro conserva su propio significado.  Estas definiciones están en
`data/languages/en.xml` (`source="S"`), y los significados de WORDS siguen
en `data/dictionary.xml`: la búsqueda desde el inglés mira en los dos.
También se añadieron sus nombres propios y las palabras cuya gramática
difiere de la nuestra; en total, 8436 entradas vienen de ellos (6653
palabras y 1783 nombres), y el diccionario tiene 93 373 entradas.

En la 3.3 se corrigió un error de estas dos importaciones.  Una
definición de De Miguel o de Lewis y Short se había dado a todas las
entradas con las mismas raíces: así, un sentido medieval de Latham
(*diligo* “desear”), los sentidos adicionales de una palabra en WORDS, e
incluso otra palabra que se escribe igual (*os, ossis* “hueso” mostraba
la definición de *os, oris* “boca”) tenían la misma definición que la
entrada principal, y los resultados la mostraban dos veces.  Ahora solo
la conserva la entrada a la que pertenece (aquella cuyo significado
propio comparte más palabras con ella, o si no la principal), y las
demás vuelven a tener sus propios significados: en español la
traducción que tenían antes (1935 entradas), en inglés el de WORDS o el
de Latham (1040).  Ahora 48 744 significados en español vienen de De
Miguel y 169 de Echave-Sustaeta, y los otros 44 872 son traducciones.
En la 3.12 se hizo lo mismo con 114 definiciones inglesas que la 3.3
había pasado por alto, porque las copias solo se diferenciaban en las
mayúsculas (*subsisto*, *agmen*, *cura*).

En la 3.48 llegó el Wiktionary.  Comparé el diccionario con las entradas
latinas del Wiktionary en inglés (unos 47 000 lemas de una palabra, en
los datos que wiktextract extrae para kaikki.org): py-words leía unos
43 000, y unos 3800 no los leía en absoluto, la mitad de ellos nombres
propios.  De los demás, las palabras cuya gramática dejan clara las
tablas de flexión del Wiktionary recibieron entradas propias.  Para cada
una, el programa probó las declinaciones o conjugaciones que permiten
sus terminaciones, y se quedó con aquella cuyas raíces leen al menos
nueve de cada diez formas de la tabla con el caso y el número debidos;
una palabra quedó fuera si alguna de sus formas es también forma de una
palabra frecuente (como *umber*, “umbro”, con cuyo *umbra* se habría
leído algo más que la sombra).  Así se añadieron 1503 entradas (1046
adjetivos, 407 sustantivos, 43 verbos y 7 adverbios; 586 de ellas
neolatinas, muchas epítetos de plantas y animales, y 98 medievales), con
el código de fuente w y los significados del Wiktionary.  Cuando un
significado no cabía en las 80 letras de `dictionary.xml`, allí están
sus primeros sentidos y el significado entero está en
`data/languages/en.xml`, tras el cual los resultados dicen
“(Wiktionary)”.  Sus significados en español se tradujeron del inglés.
El Wiktionary en español es mucho menor (unos 3200 lemas latinos de una
palabra) y apenas tenía palabras que le faltaran a py-words, pero su
español lo escribieron personas: 265 entradas cuyo español era solo una
traducción, y dos de las palabras nuevas, tomaron su significado, y los
resultados dicen “(Wiktionary)” después de él.  Una entrada lo tomó solo
cuando la palabra es la forma de diccionario de esa entrada y de ninguna
otra de su categoría.  Ahora el diccionario tiene 94 876 entradas; 48 745
significados en español vienen de De Miguel, 168 de Echave-Sustaeta y
267 del Wiktionary, y los otros 45 687 son traducciones.

La traducción sigue de cerca el inglés: conserva los sentidos y su orden
(separados por `;`), los códigos de fuente y las abreviaturas (L+S, OLD,
Ecc, PASS, GEN ...) y el latín entre corchetes (`[domi => en casa]`);
“w/” se escribe “c/”, y las medidas se dan en el sistema métrico.  Donde
el inglés está equivocado, por lo general se sigue.  Una traducción de
este tamaño seguramente tiene errores; pueden corregirse con los editores
del diccionario (véase “Editar el diccionario”) o en el propio archivo.

Leer los archivos tarda cerca de medio segundo, así que el programa guarda
lo leído en una caché (en `~/.cache/py-words` en Linux,
`~/Library/Caches/py-words` en macOS, `%LOCALAPPDATA%\py-words` en Windows)
y se usa mientras los archivos no cambien; un inicio posterior tarda
alrededor de un cuarto de segundo.  La caché guarda como mucho cuatro
carpetas de datos.  `$PY_WORDS_CACHE` indica otra carpeta para ella; si está
vacía, no hay caché.  Borrar la caché es siempre seguro.

Editar el diccionario
---------------------

Hay dos editores para añadir, corregir y borrar entradas de
`data/dictionary.xml`:

    $ python3 words_edit_gui.py      # una ventana
    $ python3 words_edit.py          # en la terminal

La ventana también se abre con “Editar diccionario…” en la ventana
principal; el editor de terminal es un programa de pantalla completa
(teclas de función o Ctrl, que se muestran abajo; en Windows necesita el
paquete windows-curses).  En ambos:

* se busca una entrada por una forma latina (“amicorum”), una raíz o una
  palabra de su significado;
* se corrige, se añade una nueva (desde cero o “como esta”) o se borra.
  Los campos dependen de la categoría gramatical, y los códigos se eligen
  de listas que los explican;
* la vista previa muestra la entrada como la mostrará WORDS (amicus,
  amici  sustantivo, 2.ª declinación, masculino) y cualquier problema;
  “probar una palabra” muestra qué hace WORDS con una palabra con el
  diccionario editado;
* los significados también pueden editarse en otro idioma: se elige con
  “Significados en” en la ventana, F7 en la terminal (o `--language es`);
  empieza siendo el idioma del archivo de configuración.  El formulario
  tiene entonces el significado en inglés y en ese idioma; uno vacío deja
  la entrada sin traducir (se muestra su significado en inglés).  La
  lista, la búsqueda, la vista previa y “probar una palabra” usan ese
  idioma.

Un cambio en una entrada se lleva al diccionario con “Aplicar cambios”
(F3 en la terminal); “Guardar” (F2) también aplica la entrada mostrada
antes de escribir el archivo, y elegir otra entrada, empezar una nueva o
cerrar el editor mientras la entrada mostrada tiene cambios no aplicados
pregunta si aplicarlos.  Nada se escribe hasta que se guarda.  Al guardar
también se escriben los significados cambiados en el idioma elegido en su
archivo (`languages/es.xml`), y borrar una entrada quita sus significados
de todos los archivos de idioma.  La primera vez que se guarda en una
sesión se conservan los archivos originales como archivos `.bak`.

También se pueden editar los archivos a mano: copie la entrada de una
palabra parecida en `data/dictionary.xml`, cámbiela y luego ejecute

    $ python3 words_check.py

que informa, con números de línea, de lo que WORDS no puede leer (XML mal
formado, códigos desconocidos, raíces con caracteres que no son letras) y
de las entradas que probablemente no hacen lo que se pretendía (una
declinación sin desinencias, una raíz que falta, un significado largo, un
duplicado).  WORDS mismo se detiene con el archivo y la línea del primer
error.

Los datos en el formato de texto original (DICTLINE.GEN, INFLECTS.LAT,
UNIQUES.LAT, ADDONS.LAT) se convierten con

    $ python3 words_convert.py SRC [DEST]

Cómo funciona
-------------

| Módulo        | Función                                                       |
|---------------|---------------------------------------------------------------|
| `model.py`    | los códigos gramaticales y los registros (Entry, Form, Inflection ...) |
| `xmldata.py`  | lectura y escritura de los archivos de datos                  |
| `lexicon.py`  | los datos, indexados: raíces, desinencias, formas irregulares, afijos |
| `analyzer.py` | análisis de una palabra: raíces + desinencias, pronombres qu-, afijos, enclíticos, tiempos compuestos |
| `tricks.py`   | otras grafías, síncopa, numerales romanos, dos palabras como una |
| `usage.py`    | las lecturas más usuales primero, según los recuentos del LASLA |
| `tagger.py`   | leer en contexto: la lectura de cada palabra que cuadra con su frase |
| `vocabulary.py` | el vocabulario de un texto: sus lemas, los más frecuentes primero |
| `stress.py`   | la vocal acentuada de una forma, por la regla de la penúltima |
| `fuzzy.py`    | las grafías cercanas, para la búsqueda aproximada             |
| `results.py`  | los resultados: orden, recorte y agrupación                   |
| `languages.py`| los idiomas de los significados: los significados y textos de cada uno |
| `reverse.py`  | la búsqueda desde el idioma de los significados hacia el latín |
| `forms.py`    | partes principales, gramática en palabras, ejemplos de glosas |
| `render.py`   | el texto de los resultados                                    |
| `layout.py`   | qué es cada línea de los resultados (para la ventana y la página) |
| `settings.py` | los parámetros y modos de desarrollo, y sus archivos          |
| `session.py`  | una sesión: los ajustes, el idioma                            |
| `editor.py`   | la edición del diccionario: lo que comparten los dos editores |
| `config.py`   | el archivo de configuración, config.toml                      |
| `interface.py`| el idioma de la interfaz: tr() traduce sus textos             |
| `guide.py`    | la ayuda (“Ayuda”): cómo buscar y leer los resultados         |
| `helptext.py` | la ayuda de los ajustes (`?` en los diálogos `#` y `!`)       |
| `version.py`  | el nombre, la versión y los créditos, y el Python necesario   |
| `history.py`  | el historial de búsquedas                                     |
| `choices.py`  | dónde se busca, el diccionario de Logeion y la dirección      |
| `commands.py` | las órdenes `~` que se escriben en lugar de palabras          |
| `arguments.py` | lo que reciben las ventanas al abrirse                      |
| `news.py`     | Ayuda > Novedades…: las notas de las versiones, de `data/news/` |
| `gui_fonts.py`| las fuentes de las ventanas (Qt): zoom, el diálogo “Fuente…”  |
| `gui_results.py` | los resultados en la ventana: estilos, enlaces, explicaciones, búsqueda |
| `gui_theme.py`| el aspecto claro u oscuro de las ventanas, el icono, las preguntas |
| `gui_settings.py` | el diálogo “Ajustes…” de la ventana                       |
| `gui_tray.py` | la ventana en segundo plano, con su icono en la bandeja      |
| `gui_autostart.py` | arrancar en la bandeja al iniciar la sesión            |
| `tk_*.py`, `words_*_tk.py` | las ventanas antiguas, con Tk, cuando falta PySide6 |
| `words.py`    | la línea de comandos, el modo interactivo y los diálogos de ajustes |
| `tui.py`      | lo que comparten los dos programas de pantalla completa para la terminal |
| `words_*.py`, `meanings.py` | los demás programas (véase más arriba)          |

Para analizar una palabra, el programa la parte en todas las raíces y
desinencias posibles, busca las raíces en el diccionario y se queda con las
combinaciones cuya gramática concuerda (la declinación, el género, el número
de raíz ...).  Si así no sale nada, prueba prefijos y sufijos, enclíticos
(-que, -ne ...) y, para las palabras desconocidas, los trucos.  Todo se
busca tratando u/v e i/j como la misma letra.  Antes, a la línea se le
quitan las marcas de cantidad y las demás tildes, y æ y œ se escriben ae y
oe (`plain_letters` en `analyzer.py`): así amīcus, ămīcŭs y AMĪCUS son todas
amicus, y cælum es caelum.  Como el diccionario no registra la cantidad de
las vocales, las marcas no sirven para elegir entre formas (rosā muestra
todas las lecturas de rosa).

Los trucos de WORDS cambian una sola cosa cada vez, así que una palabra
medieval con dos cambios, como hystorie por historiae, no se encontraba.
Con los trucos medievales, `tricks._medieval_spellings` compara ahora las
raíces y desinencias de la palabra con las del diccionario según
`model.medieval_fold`, que escribe e por ae y oe, i por y, f por ph, nada
por h, ci por ti ante vocal, mn por mpn y consonantes simples por las dobles
(solo en las raíces).  Así se encuentran hystorie, phylosophia, dyabolus,
ecclesie e ympnus, y también michi y nichil (ch leída como h).  Se queda con
las grafías de las entradas más frecuentes.  Una palabra que se encuentra
tal cual puede ser aún una grafía medieval con e por ae u oe: queruntur es
una forma de queror, pero también puede ser quaeruntur, de quaero.  Por eso
`tricks.diphthongs` lee cada e de una palabra encontrada (salvo una final)
también como ae y como oe, y añade lo que encuentra; solo se queda con las
entradas frecuentes, y sin nombres, para que esse no sea también essae, ni
eum Aea.  Además, una -st final puede representar est tras vocal, m o s
(amatust, factumst, bonast, opust: amatus est, factum est, bona est, opus
est); esto lo hace `Analyzer.prodelision`, y un participio hallado así forma
el tiempo compuesto con ese est.  Tomé las dos ideas de Collatinus, pero el
código es nuevo.  Dos palabras declinadas juntas y escritas como una
(rempublicam, reipublicae, rerumpublicarum, usumfructum) se leen ahora con
las formas de ambas que concuerdan en caso, número y (salvo si las dos son
sustantivos) género, en lugar de todas las formas de cada una.  De las
listas pequeñas de Collatinus vinieron también cinco abreviaturas de
praenomina que el diccionario no tenía (Agr., Opet., Sert., Vol., Vop.),
Kalen. por las calendas, y el irregular quaesumus.

La búsqueda aproximada hace la búsqueda de siempre con otras grafías.
`fuzzy.edits` genera todas las que están a un cambio de la palabra (unas 350
para una palabra de siete letras).  Desde el latín,
`Analyzer.near_spellings` se queda con las que son palabras del diccionario
por sí mismas: raíces y desinencias, formas irregulares, pronombres *qu-* y
enclíticos, pero sin prefijos, sufijos ni trucos, porque con ellos casi
cualquier cadena acaba siendo algo.  Las ordena por su entrada más frecuente
y luego por lo habitual de la errata (primero las letras intercambiadas y
las duplicadas o sin duplicar).  Hacia el latín, `ReverseIndex.near` se
queda con las palabras del índice que encuentran entradas de la categoría
pedida, ordenadas por su mejor entrada, y `reverse.spelled` les devuelve las
tildes (“corazon” se muestra como “corazón”).  Ninguna de estas consultas
pasa por la caché.  Cuesta unos diez milisegundos por palabra latina
desconocida, y menos de uno en la búsqueda hacia el latín.  `Session` decide
cuándo usarla (el ajuste está activado, no se encontró nada, la palabra
tiene al menos tres letras y no es un nombre ignorado ni una palabra que la
búsqueda hacia el latín se salta) y muestra los resultados de las grafías
cercanas tras la nota `(grafías cercanas: ...)`, como si se hubieran
escrito, sin contarlas como palabras de la línea.

Cambios respecto del programa original
--------------------------------------

Los análisis son los del programa original; en un corpus de 134 000
palabras generadas, más del 99 % salen iguales.  Las diferencias son
deliberadas:

* la disposición de la salida y la línea de comandos son nuevas;
* se corrigen errores que solo explica la estructura en Ada del original:
  raíces emparejadas con entradas del diccionario sin relación y de la
  misma longitud, resultados atribuidos al enclítico equivocado,
  resultados duplicados, un afijo mostrado sin los resultados a los que
  pertenecía, numerales romanos mal formados (CCD) leídos como números,
  una regla ortográfica (prefijos asimilados como ad- en appono) que nunca
  podía aplicarse, la voz de la perifrástica activa, formas irregulares
  sin categoría gramatical, caídas con algunas líneas;
* se usa el enclítico -cumque en los adjetivos, que el original leía mal
  de ADDONS.LAT y por eso nunca usaba;
* no hay límites fijos en el número de resultados;
* el índice inglés se construye a partir de los significados con una
  lectura más simple, con la misma clasificación; la mayoría de las
  búsquedas dan los mismos resultados;
* desaparecen los modos de desarrollo que no hacían nada (NO_MEANINGS,
  DO_I_FOR_J, DO_U_FOR_V, NO_SCREEN_ACTIVITY, UPDATE_LOCAL_DICTIONARY,
  UPDATE_MEANINGS, MINIMIZE_OUTPUT, IGNORE_UNKNOWN_CAPS), así como el
  diccionario local DICT.LOC, que el original nunca logró cargar.

Pruebas
-------

    $ python3 tools/test.py                    # todas, a la vez (2–3 minutos)
    $ python3 tools/test.py test_cli test_editor.TranslationTests
    $ python3 -m unittest discover -s tests    # todas, una tras otra
    $ uv run python tools/test.py              # todas, en el entorno de uv

`tools/test.py` ejecuta cada clase de pruebas en un proceso propio,
tantas a la vez como procesadores tenga el equipo (`-j` lo cambia), así
que el conjunto tarda más o menos lo que su clase más lenta; `-v` muestra
cada clase al terminar, y la salida de las clases que fallan va al
final.  Las pruebas comparten una caché del diccionario propia (nunca la
del usuario), hecha una vez, y las de `words_tui.py` y del editor de
terminal esperan las respuestas del programa en lugar de tiempos fijos.

El conjunto tiene las pruebas unitarias y las pruebas de regresión de
`tests/regression`, que comparan la salida de algunas entradas (entre ellas
735 versos de la *Eneida*) con la salida esperada.  Algunas pruebas de
regresión activan opciones con un `config.toml` propio: las formas de
diccionario de todo tipo (`50_forms`), los modos de desarrollo
(`60_developer_modes`) y los resultados sin formas de diccionario
(`70_no_dictionary_forms`).  Tras un cambio deliberado en la salida,
regenere los archivos esperados con `UPDATE_GOLDEN=1` y revíselos con
`git diff`.

Las pruebas de las ventanas se ejecutan fuera de la vista, como hace
`tools/screenshots.py`: Qt las dibuja en su plataforma “offscreen”, así
que no se ve nada en la pantalla, y la escala y las fuentes del
escritorio no cambian los resultados.  Sin PySide6 se omiten;
`PY_WORDS_TEST_DISPLAY=screen` usa la pantalla, para verlas.

Versiones
---------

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

La versión en Ada
-----------------

Las fuentes en Ada, sus archivos de compilación y los datos en su formato
de texto original no están en este repositorio; están en el original,
[mk270/whitakers-words](https://github.com/mk270/whitakers-words), cuyo
[sitio web](http://mk270.github.io/whitakers-words/operational.html)
documenta el programa original.  `words_convert.py` convierte los
archivos de datos del formato original a XML.

Antecedentes
------------

WORDS lo escribió el coronel William Whitaker (USAF, retirado), que murió
en 2010.  La versión en Ada de la que partió py-words es una versión
depurada de su programa, mantenida como ejercicio de preservación
digital.  Su léxico no registra la cantidad de las vocales; py-words la
toma de Collatinus.

Fuentes
-------

El diccionario de py-words viene de estas obras:

- WORDS, de William Whitaker (1936-2010): el punto de partida del programa,
  sus análisis, sus desinencias y formas irregulares, y las entradas
  originales del diccionario, en la versión en Ada que se mantiene en
  [mk270/whitakers-words](https://github.com/mk270/whitakers-words).
  Whitaker hizo su diccionario a partir de muchos otros (el Oxford Latin
  Dictionary, Lewis y Short, Du Cange…), que nombran los códigos de fuente
  de las entradas (`data/sources.xml`).
- R. E. Latham, *Revised Medieval Latin Word-List from British and Irish
  Sources* (Londres: Oxford University Press para la British Academy,
  1965): 2444 sentidos medievales de palabras que el diccionario ya
  tenía, 21 significados corregidos, 1140 palabras nuevas y 1204
  variantes ortográficas, y después 16 995 palabras medievales más,
  derivados y grafías (código de fuente M; véase “Los significados en
  español”).
- J. Echave-Sustaeta, *Lengua latina. Vocabulario básico*: 321 entradas
  corregidas y 254 añadidas, en inglés y en español, y los significados
  en español de 168 entradas que De Miguel no cubre (código de fuente A;
  véase “Los significados en español”).
- C. T. Lewis y C. Short, *A Latin Dictionary* (Oxford: Clarendon Press,
  1879): 6653 palabras raras y 1783 nombres que WORDS no tenía (código de
  fuente S), con las vocales largas de sus lemas, y las definiciones
  inglesas de 30 601 entradas (véase “Los significados en español”).  Text
  provided under a CC BY-SA license by Perseus Digital Library,
  <http://www.perseus.tufts.edu>, with funding from The National Endowment
  for the Humanities.  Data accessed from
  <https://github.com/PerseusDL/lexica/> on 23 October 2026.  (Es la mención
  que pide Perseus, que se deja en inglés.)  La licencia de este texto, CC
  BY-SA 4.0, permite usarlo en un programa bajo la GPL versión 3, como
  py-words.
- R. de Miguel y el Marqués de Morante, *Nuevo diccionario
  latino-español etimológico* (Leipzig: F. A. Brockhaus, 1867): 25 149
  palabras y nombres propios que WORDS no tenía, en español y en
  inglés (código de fuente m), con las vocales largas de 12 756 de sus
  lemas, y los significados en español de 48 744 entradas en total
  (véase “Los significados en español”).  El libro es de dominio
  público.
- Wiktionary, el diccionario libre (<https://en.wiktionary.org>,
  <https://es.wiktionary.org>), de sus colaboradores, bajo la licencia
  Creative Commons Atribución-CompartirIgual (CC BY-SA 4.0): 1503
  palabras raras, medievales y modernas de la edición inglesa, con su
  gramática y sus significados en inglés (código de fuente w), y los
  significados en español de 267 entradas, de la edición española (véase
  “Los significados en español”).  Los datos se tomaron de kaikki.org,
  donde wiktextract, de Tatu Ylönen
  (<https://github.com/tatuylonen/wiktextract>, licencia MIT), los extrae
  de los volcados del Wiktionary (edición inglesa del 1 de octubre de
  2026), el 28 de diciembre de 2026: Tatu Ylonen, “Wiktextract: Wiktionary
  as Machine-Readable Structured Data”, *Proceedings of the 13th
  Conference on Language Resources and Evaluation* (LREC 2022), pp.
  1317-1325.  No se usó el código de wiktextract, solo sus datos.  Como
  con Lewis y Short, la CC BY-SA 4.0 permite usar estos datos en un
  programa bajo la GPL versión 3.
- Collatinus 11, de Yves Ouvrard y Philippe Verkerk
  (<https://outils.biblissima.fr/collatinus/>), bajo la GPL de GNU: las
  vocales largas de las raíces y las desinencias, seis abreviaturas y la
  forma quaesumus (código de fuente H), la idea de algunos trucos (la
  prodelisión de est, también tras un enclítico como en modoquest; -iis
  escrito -is; dos palabras declinadas juntas), los recuentos de los textos
  del LASLA y la manera de ordenar con ellos las lecturas, el etiquetador
  que las elige en contexto, el vocabulario de un texto y el acento por la
  regla de la penúltima (véanse “Las vocales largas”, “El acento”, “Las
  lecturas más usuales primero”, “Leer en contexto” y “El vocabulario de un
  texto”; el código de Collatinus solo se leyó, y todo esto se escribió de
  nuevo en Python), y la lista de lemas frecuentes con la que se vio que
  faltaban Aeneas, Caelius y sanguen.  Hasta la 3.1 py-words tenía también
  significados en francés, alemán, catalán y gallego tomados de Collatinus;
  después los quité, para quedarme solo con el inglés y el español.

- El LASLA (Laboratoire d'Analyse Statistique des Langues Anciennes,
  Université de Liège, <http://web.philo.ulg.ac.be/lasla/>), cuyos textos
  latinos lematizados, que Dominique Longrée y su equipo confiaron a los
  autores de Collatinus, dieron los recuentos de `data/frequencies.xml`.

Collatinus, a su vez, agradece a otros su léxico (en “Remerciements”, la
última página de su guía), y como esos datos están ahora en py-words, yo
también se lo agradezco.  Su léxico se hizo con ayuda de los diccionarios de
F. Gaffiot (el *Gaffiot 2016* de Gérard Gréco), de Gérard Jeanneau, de Du
Cange (por la École nationale des chartes) y de Lewis y Short (los datos de
la Perseus Digital Library), y del lematizador de William Whitaker; su
extensión (`lem_ext.la`, que py-words usa) la hizo Philippe Verkerk
cotejando diccionarios digitales.  Las frecuencias de sus lemas vienen de
los textos lematizados del LASLA de la Universidad de Lieja (Dominique
Longrée y Gérald Purnelle).  Muchos errores se corrigieron gracias a Pede
Certo (Emanuela Colombi y Luigi Tessarolo) y a Jean-Paul Woitrain.

Los significados en español traducidos, las comparaciones con Latham y
con Echave-Sustaeta, los significados en español reescritos a partir de
De Miguel y de Echave-Sustaeta y los significados ingleses de De Miguel
se hicieron con ayuda de Claude, el modelo de lenguaje de Anthropic
(véase “Los significados en español”).

Política de firma de código (Code signing policy)
-------------------------------------------------

Hasta diciembre de 2026, el instalador para Windows de algunas versiones se
firmaba con Authenticode, cuando GitHub lo hacía a partir de este
repositorio.  Desde entonces las versiones no traen instalador para Windows,
y el que cualquiera haga a partir del código no va firmado; los archivos
publicados llevan solo las firmas OpenPGP de “Cómo comprobar una descarga”.
Qué se firma, los papeles del equipo y la política de privacidad (el
programa va a internet solo cuando se elige Logeion como fuente de las
entradas) están en [CODE_SIGNING_POLICY.md](CODE_SIGNING_POLICY.md).

Licencia
--------

py-words se distribuye bajo la Licencia Pública General de GNU (GPL),
versión 3 o (a su elección) cualquier versión posterior (véase
[LICENCE.txt](LICENCE.txt)): cualquiera puede usarlo, copiarlo,
modificarlo y redistribuirlo, también con fines comerciales, pero un
programa modificado o mayor que lo incluya debe distribuirse bajo la
misma licencia, con su código fuente.  Los avisos de copyright reconocen
a Nicolas Vaughan (<nicolasvaughan@proton.me>, 2026) por el programa en Python
y a William A. Whitaker (1936-2010) por WORDS y los datos de su
diccionario.  Hasta la versión 2.15, py-words se distribuía bajo la
licencia MIT; la cambié por la GPL para que el programa pueda incluir
código de Collatinus, de Yves Ouvrard y Philippe Verkerk, que también
está bajo la GPL.  El permiso original de Whitaker, que admite cualquier
uso de su programa y sus datos (así que también bajo la GPL), dice (en
su inglés original):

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

El resto del software libre que usa py-words, con la licencia de cada
uno, está en [docs/LICENCIAS_es.md](docs/LICENCIAS_es.md): Python y su
biblioteca estándar, Qt y PySide6, ncurses, lo que llevan o necesitan la
AppImage y el RPM, y las herramientas con que se hace, se prueba y se
publica py-words.
