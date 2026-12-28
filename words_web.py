#!/usr/bin/env python3
"""El diccionario en un navegador web: python3 words_web.py

Arranca un pequeño servidor web en este computador y abre el navegador en
él.  La página de búsqueda está en http://127.0.0.1:8000/; una búsqueda es
?q=amicus+est (del latín) o ?q=friend&lang=en (hacia el latín, desde el
idioma de los significados que dice lang=).

Los resultados son los de words.py; los ajustes, el archivo de configuración
y el historial de búsquedas se comparten con él, con la ventana y con la
terminal.  El diccionario se vuelve a leer cuando un editor lo cambia.

Solo este computador llega al servidor, salvo que --host diga otra cosa
(--host 0.0.0.0: cualquier computador que llegue a este).  No hay
contraseñas, y el diccionario no se puede editar desde el navegador.  En un
servidor abierto a todos (como PythonAnywhere), la aplicación es
public_app(): los ajustes, los idiomas, el aspecto y las búsquedas de cada
visitante se guardan en las cookies de su navegador, y nada en el servidor
(--public lo prueba aquí).

La ayuda de --help está en USAGE, en inglés, y se traduce donde se muestra.
"""

from version import check_python
check_python()          # (antes de los módulos que lo necesitan)

import argparse
import errno
import html
import ipaddress
import json
import os
import secrets
import socket
import sys
import threading
import webbrowser
from string import Template
from socketserver import ThreadingMixIn
from urllib.parse import parse_qs, quote, unquote, urlencode
from wsgiref.simple_server import WSGIRequestHandler, WSGIServer, make_server

import config
import dictionaries
import guide
import interface
import logeion
from logeion_api import entry_target
from logeion_render import Style
from logeion_text import styled_segments
from choices import Choices
from config import ConfigError
from helptext import HELP
from history import History
from layout import CODES, FORM_LINE, HEADWORD, analysis_of, kind_of
from interface import N_, tr
from lexicon import DICTIONARY, Lexicon, default_datadir
from session import Session
from settings import (COMMAND_LINE, DEPENDS, DEV_MODES, GROUPS, MODES,
                      ON_SCREEN, Settings, ensure_config, first_sentence,
                      label, section_of)
from version import NAME, VERSION, about
from xmldata import DataError

#  La ayuda de --help, en inglés: cada párrafo es la clave de su traducción
#  en data/interface/, así que un cambio aquí pide el mismo cambio allí
USAGE = """\
Starts a small web server on this computer and opens the browser at it:

    http://127.0.0.1:8000/                  the search page
    http://127.0.0.1:8000/?q=amicus+est     a search (Latin to English)
    http://127.0.0.1:8000/?q=friend&lang=en a search (English to Latin)

(lang= the language of the meanings, en or es ..., for a search from it
to Latin.)

The results are those of words.py; the settings, the configuration file
and the history of the searches are shared with it, the window and the
terminal.  The dictionary is read again when an editor changes it.

Only this computer can reach the server, unless --host says otherwise
(--host 0.0.0.0: every computer that can reach this one, as a phone on
the same network).  There are no passwords, so do that only on a network
you trust; the dictionary cannot be edited from the browser.

On a web server open to everyone (as PythonAnywhere), the application is
public_app(): each visitor's settings, languages, look and earlier
searches are kept in the cookies of their browser, and nothing is saved
on the server (--public tries it here).
"""

HOST = '127.0.0.1'
PORT = 8000
MAX_QUERY = 2000                # (characters of a search)
MAX_FORM = 100_000              # (bytes de un formulario enviado)
RECENT = 20                     # búsquedas anteriores listadas
ICON = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'icons',
                    'linux', 'icons', 'hicolor', '48x48', 'apps',
                    'py-words.png')
#  El pie de página que pide la Universidad de los Andes: su logo (un SVG
#  dibujado en currentColor, para que siga el tema) y su aviso legal
LOGO = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'icons',
                    'uniandes.svg')
#  La ventana de consentimiento de cookies que pidió la universidad
#  (Usercentrics), solo en la página pública: la local no guarda cookies
#  ni sale a internet.
CONSENT_SRC = 'https://app.usercentrics.eu/browser-ui/latest/loader.js'
CONSENT_ID = 'Lqn7YUJNI-tBas'
CONSENT_HOSTS = 'https://*.usercentrics.eu'
#  (its script loads its parts with new Function("return import(u)"),
#  which needs 'unsafe-eval'; refused, it falls back on blob: modules that
#  look for those parts on this server, and the banner never appears)
CONSENT_SCRIPTS = "'unsafe-eval'"
LOGO_LABEL = 'Universidad de los Andes · Facultad de Artes y Humanidades'
LEGAL = ('Universidad de los Andes | Vigilada Mineducación. Reconocimiento '
         'como universidad: Decreto 1297 del 30 de mayo de 1964. '
         'Reconocimiento de personería jurídica: Resolución 28 del 23 de '
         'febrero de 1949, Minjusticia. Acreditación institucional de alta '
         'calidad, 10 años: Resolución 000194 del 16 de enero del 2025.')

#  La página web del autor, enlazada arriba a la derecha de la página
HOME_PAGE = 'https://nicolasvaughan.org'

#  Los ajustes que ofrece la página: los de la ventana (la pausa y los
#  caracteres de las órdenes solo importan en la línea de comandos
#  interactiva)
SHOWN = tuple(n for n in MODES + DEV_MODES
              if n not in COMMAND_LINE + ON_SCREEN)

#  El modo público (véase public_app): lo que elige un visitante se
#  guarda en cookies (words_settings, words_language ...), por un año
COOKIE = 'words_'
COOKIE_AGE = 365 * 24 * 3600
VISITOR = SHOWN + ON_SCREEN             # (the settings in words_settings)
KEPT_SEARCH = 200                       # (no se guardan búsquedas más largas)
KEPT_SEARCHES = 2500                    # (characters of words_history)
TOKEN_LENGTH = 32

#  Logeion (véase logeion.py): las palabras de una búsqueda por las que
#  se le pregunta (las demás solo se analizan), y cuántas de sus páginas
#  se guardan en memoria (si son más, se sueltan todas)
LOGEION_WORDS = 12
#  The copy of the web page that may reach Logeion, for a server whose
#  network does not let it (see logeion.blocked)
LOGEION_ELSEWHERE = 'https://py-words.uniandes.edu.co/'
LOGEION_PAGES = 2000
#  (where __call__ leaves the words it asked Logeion for, for page())
ASKED = 'py_words.logeion'
#  Las entradas de Logeion las ajusta el navegador, no este programa
WIDE = 10_000
#  The classes of the ANSI codes of logeion_render.Style
LOGEION_CLASSES = {1: 'lg-b', 2: 'lg-d', 3: 'lg-i', 4: 'lg-t', 32: 'lg-x',
                   36: 'lg-s'}



def from_language(params: dict) -> str:
    """The language a search is in, if not Latin: lang= in PARAMS."""
    lang = params.get('lang', [''])[0]
    return '' if lang == 'la' else lang


def query_of(params: dict) -> str:
    """The search in PARAMS (q=), its spaces tidied."""
    return ' '.join(params.get('q', [''])[0][:MAX_QUERY].split())


def cookies_of(environ) -> dict[str, str]:
    """The cookies of this program that the browser sent."""
    jar = {}
    for part in environ.get('HTTP_COOKIE', '').split(';'):
        name, eq, value = part.strip().partition('=')
        if eq and name.startswith(COOKIE):
            jar.setdefault(name, unquote(value))
    return jar


def browser_language(environ, codes) -> str | None:
    """The first of the browser's languages (Accept-Language) among
    CODES."""
    for item in environ.get('HTTP_ACCEPT_LANGUAGE', '').split(','):
        code = item.split(';')[0].strip().lower().split('-')[0]
        if code in codes:
            return code
    return None


def esc(text: str) -> str:
    return html.escape(text, quote=True)


_logo = None


def footer_html() -> str:
    """The footer: the university's logo (inline, read once; left out if
    its file is missing) and its legal notice."""
    global _logo
    if _logo is None:
        try:
            with open(LOGO, encoding='utf-8') as f:
                svg = f.read().strip()
            _logo = svg.replace(
                '<svg ', f'<svg role="img" aria-label="{esc(LOGO_LABEL)}" ',
                1)
        except OSError:
            _logo = ''
    return f'<footer>{_logo}<p>{esc(LEGAL)}</p></footer>'


def about_html() -> str:
    """The credits (for <pre>), with the commit (a line 'Commit: URL') as
    a link that shows its short hash."""
    lines = []
    for line in about().split('\n'):
        if line.startswith('Commit: '):
            label, url = line.split(' ', 1)
            line = (f'{esc(label)} <a href="{esc(url)}" target="_blank" '
                    f'rel="noopener">{esc(url.rsplit("/", 1)[1][:7])}</a>')
        else:
            line = esc(line)
        lines.append(line)
    return '\n'.join(lines)


def link(query: str, lang: str = '', **more) -> str:
    """The address of the search for QUERY (in LANG, a language of the
    meanings; '': in Latin)."""
    params = {'q': query} if query else {}
    if lang:
        params['lang'] = lang
    params.update(more)
    return '/?' + urlencode(params) if params else '/'


class WebApp:
    """The dictionary as a WSGI application: WebApp(datadir) can be given to
    any WSGI server (see main)."""

    def __init__(self, datadir: str, hosts: set[str] | None = None,
                 public: bool = False):
        """HOSTS: the names the server may be reached by (None: any), so
        that other web sites cannot use it through their own names.
        PUBLIC: for everyone (see public_app), each visitor with their
        own settings and history, in cookies."""
        self.datadir = datadir
        self.hosts = hosts
        self.public = public
        settings = Settings()
        settings.load(datadir)
        #  los ajustes tal como se guardaron (se conservan para la línea de
        #  órdenes), y los que se usan aquí, sin pausa
        self.saved = settings.copy()
        settings.pause_in_screen_output = False
        self.mtime = self._mtime()
        self.session = Session(Lexicon.load(datadir), settings)
        #  (public: a whole request at a time, as the settings and the
        #  language of the interface are those of its visitor)
        self.lock = threading.RLock()
        #  público: los ajustes de un visitante sin cookies, y los de la
        #  solicitud (véase _visit)
        self.defaults = self.saved.copy()
        self.jar: dict[str, str] = {}
        self.outgoing: dict[str, str] = {}
        self.theme = 'system'
        self.secure = False
        #  sent with every form, so that only this page can change things
        self.token = secrets.token_urlsafe(24)
        self.message = self.session.notice
        self._help: dict[tuple, str] = {}   # (la ayuda, en HTML)
        #  (the explanations of the codes and analyses, by language)
        self._glosses: dict[str, dict[str, str]] = {}
        self._codes: dict[tuple, str] = {}
        #  Logeion: sus páginas, guardadas; en modo público, dónde busca un
        #  visitante sin cookies (según el archivo de configuración) y dónde
        #  busca el visitante de la solicitud (véase _visit)
        self.logeion = logeion.Logeion()
        self.defaults_of_source = Choices.saved()
        self.visitor = self._visitor_choices()

    def _mtime(self) -> float | None:
        try:
            return os.path.getmtime(os.path.join(self.datadir, DICTIONARY))
        except OSError:
            return None

    def _fresh(self):
        """Reads the dictionary again if it was changed since."""
        mtime = self._mtime()
        if mtime == self.mtime:
            return
        old = self.session
        self.session = Session(Lexicon.load(self.datadir), old.settings)
        self.mtime = mtime
        self.message = tr('The dictionary was changed, and read again.')

    # Las solicitudes ------------------------------------------------------

    def __call__(self, environ, start_response):
        self._ask_logeion(environ)
        if not self.public:
            return self._answer(environ, start_response)
        with self.lock:
            self._visit(environ)

            def respond(status, headers, exc_info=None):
                headers = [*headers, *(('Set-Cookie', c) for c in
                                       self.outgoing.values())]
                if exc_info is None:
                    return start_response(status, headers)
                return start_response(status, headers, exc_info)
            return self._answer(environ, respond)

    def _answer(self, environ, start_response):
        method = environ.get('REQUEST_METHOD', 'GET')
        path = environ.get('PATH_INFO') or '/'
        if not self._host_allowed(environ.get('HTTP_HOST', '')):
            return self._plain(start_response, '400 Bad Request',
                               tr('Unknown host name.'))
        routes = {'/': ('GET', self.page),
                  '/settings': ('POST', self.settings),
                  '/language': ('POST', self.choose_language),
                  '/interface': ('POST', self.choose_interface),
                  '/appearance': ('POST', self.choose_appearance),
                  '/fuzzy': ('POST', self.choose_fuzzy),
                  '/source': ('POST', self.choose_source),
                  '/history/clear': ('POST', self.clear_history),
                  '/icon.png': ('GET', self.icon)}
        if path not in routes:
            return self._plain(start_response, '404 Not Found',
                               tr('There is no such page.'))
        allowed, handler = routes[path]
        if method == 'HEAD' and allowed == 'GET':
            handler(environ, start_response)
            return [b'']
        if method != allowed:
            return self._plain(start_response, '405 Method Not Allowed',
                               tr('Use {method}.', method=allowed),
                               [('Allow', allowed)])
        if allowed == 'POST':
            #  un formulario solo vale si viene de esta página (su token):
            #  se comprueba aquí, una vez para todos
            form, ours = self._form(environ)
            if form is None:
                return self._plain(start_response, '403 Forbidden',
                                   tr('Reload the page and try again.'))
            if not ours:
                #  una página vieja (el servidor se reinició, o la cookie
                #  caducó): nada cambia, y se vuelve a su búsqueda, que
                #  dice por qué
                self.message = tr('The page was old, and nothing was '
                                  'changed: try again.')
                return self._back(start_response, form)
            return handler(form, start_response)
        return handler(environ, start_response)

    # Los visitantes (público) -----------------------------------------------

    def _visit(self, environ):
        """Takes the settings, languages, look and message of the visitor
        from their cookies (or the server's settings, with the languages
        of their browser)."""
        self.jar = jar = cookies_of(environ)
        self.outgoing = {}
        self.secure = (environ.get('wsgi.url_scheme') == 'https' or
                       environ.get('HTTP_X_FORWARDED_PROTO') == 'https')
        wanted = self.defaults.copy()
        for item in jar.get(COOKIE + 'settings', '').split('.'):
            name, _, value = item.partition(':')
            if name in VISITOR:
                setattr(wanted, name, value == '1')
        for child, parent in DEPENDS.items():
            if not getattr(wanted, parent):
                setattr(wanted, child, False)
        languages = self.session.lexicon.language_names()
        names = interface.names()
        code = jar.get(COOKIE + 'interface')
        if code is None:
            code = browser_language(environ, names)
            if code in languages and COOKIE + 'language' not in jar:
                wanted.language = code
        if code in names:
            wanted.interface = code
        code = jar.get(COOKIE + 'language')
        if code in languages:
            wanted.language = code
        changed = False
        for name in VISITOR + ('language', 'interface'):
            value = getattr(wanted, name)
            setattr(self.saved, name, value)
            if getattr(self.session.settings, name) != value:
                setattr(self.session.settings, name, value)
                changed = True
        if changed:
            self.session.settings_changed()
        if interface.code() != wanted.interface:
            interface.use(wanted.interface)
        theme = jar.get(COOKIE + 'theme')
        self.theme = theme if theme in ('dark', 'light') else 'system'
        self.visitor = self._visitor_choices(
            jar.get(COOKIE + 'source'), jar.get(COOKIE + 'dictionary'),
            jar.get(COOKIE + 'meanings_from'))
        self.message = jar.get(COOKIE + 'message', '')[:1000]
        if self.message:
            self._keep('message', None)

    def choices(self) -> tuple[str, str, str]:
        """Where the words are looked up, Logeion's dictionary and the
        dictionary of py-words whose entries are shown: public, as the
        visitor of the request chose (see _visit); if not, as the
        configuration file says (shared with the other programs)."""
        choices = self.visitor if self.public else Choices.saved()
        return choices.source, choices.dictionary, choices.meanings_from

    def _visitor_choices(self, source: str | None = None,
                         dictionary: str | None = None,
                         meanings_from: str | None = None) -> Choices:
        """A public visitor's choices: SOURCE, DICTIONARY and
        MEANINGS_FROM, from the cookies (or else those of the
        configuration file), kept in the cookies when they change."""
        default = self.defaults_of_source

        def store(name: str, value) -> str:
            #  (la dirección va en la dirección de la página, ?lang=)
            if name in ('source', 'dictionary', 'meanings_from'):
                self._keep(name, value)
            return ''
        return Choices(
            source if source in logeion.SOURCES else default.source,
            dictionary if dictionary in logeion.DICTIONARIES
            else default.dictionary, store=store,
            meanings_from=meanings_from
            if meanings_from in dictionaries.DICTIONARIES
            else default.meanings_from)

    def _ask_logeion(self, environ):
        """For a search in Logeion: its words analysed (as the visitor's
        settings say) and Logeion asked for their lemmas, outside the lock,
        so that other requests are not kept waiting for its answer; the
        words are left in ENVIRON for page()."""
        if (environ.get('PATH_INFO') or '/') != '/' or \
                environ.get('REQUEST_METHOD', 'GET') not in ('GET', 'HEAD') \
                or not self._host_allowed(environ.get('HTTP_HOST', '')):
            return
        params = parse_qs(environ.get('QUERY_STRING', ''))
        query = query_of(params)
        if not query or from_language(params) or params.get('v'):
            return                      # (el vocabulario no pide Logeion)
        with self.lock:
            if self.public:
                self._visit(environ)
            if self.choices()[0] != logeion.LOGEION:
                return
            self._fresh()
            self.session.reverse = False
            try:
                words = logeion.queries(self.session, query)
            except Exception:           # (page() shows it)
                return
        #  (sus páginas se sueltan cuando son demasiadas: un Logeion
        #  nuevo, pues otras solicitudes pueden estar usando aún el viejo)
        if len(getattr(self.logeion.client, '_cache', ())) > LOGEION_PAGES:
            self.logeion = logeion.Logeion()
        self.logeion.fetch(words[:LOGEION_WORDS])
        environ[ASKED] = (query, words)

    def _keep(self, name: str, value: str | None):
        """Sends the cookie words_NAME with VALUE (None: removes it)."""
        age = COOKIE_AGE if value is not None else 0
        self.outgoing[name] = (
            f'{COOKIE}{name}={quote(value or "", safe="")}; Path=/; '
            f'Max-Age={age}; SameSite=Lax; HttpOnly'
            f'{"; Secure" if self.secure else ""}')

    def _keep_settings(self, names):
        """Keeps, in the cookies, the settings NAMES changed."""
        s = self.saved
        if any(n in VISITOR for n in names):
            self._keep('settings', '.'.join(
                f'{n}:{int(getattr(s, n))}' for n in VISITOR
                if getattr(s, n) != getattr(self.defaults, n)) or None)
        for name in ('language', 'interface'):
            if name in names:
                self._keep(name, getattr(s, name))

    def _token(self) -> str:
        """The token the forms of the page send back: public, the
        visitor's (in a cookie, so that it works with several processes
        of the server)."""
        if not self.public:
            return self.token
        token = self.jar.get(COOKIE + 'token', '')
        if len(token) != TOKEN_LENGTH or not token.isascii() or \
                not all(c.isalnum() or c in '-_' for c in token):
            token = secrets.token_urlsafe(24)
            self.jar[COOKIE + 'token'] = token
            self._keep('token', token)
        return token

    def _history(self) -> History:
        """The earlier searches: public, the visitor's (in a cookie,
        oldest first)."""
        if not self.public:
            return History()
        history = History(None)
        try:
            items = json.loads(self.jar.get(COOKIE + 'history', '[]'))
        except ValueError:
            items = []
        if isinstance(items, list):
            history.items = [' '.join(i.split()) for i in items
                             if isinstance(i, str) and i.strip()][-RECENT:]
        return history

    def _keep_history(self, history: History):
        items = [i for i in reversed(history.recent(RECENT))
                 if len(i) <= KEPT_SEARCH]
        while items and len(quote(json.dumps(items), safe='')) > \
                KEPT_SEARCHES:
            del items[0]
        self._keep('history', json.dumps(items) if items else None)

    def _host_allowed(self, host: str) -> bool:
        if self.hosts is None:
            return True
        if host.startswith('['):                        # [::1]:8000
            name = host[1:host.find(']')]
        else:
            name = host.rsplit(':', 1)[0]
        return name.lower() in self.hosts

    def _form(self, environ) -> tuple[dict[str, list[str]] | None, bool]:
        """The fields of a form sent (None if it cannot be read), and
        whether it came from this page (its token)."""
        try:
            size = int(environ.get('CONTENT_LENGTH') or 0)
        except ValueError:
            return None, False
        if not 0 <= size <= MAX_FORM:
            return None, False
        body = environ['wsgi.input'].read(size).decode('utf-8', 'replace')
        form = parse_qs(body, keep_blank_values=True)
        token = form.get('token', [''])[0]
        return form, secrets.compare_digest(token.encode(),
                                            self._token().encode())

    @staticmethod
    def _plain(start_response, status: str, text: str, headers=()):
        start_response(status, [('Content-Type', 'text/plain; charset=utf-8'),
                                *headers])
        return [text.encode()]

    def state_fields(self, query: str, lang: str,
                     vocabulary: bool = False) -> str:
        """The hidden fields that every form of the page sends back: the
        token (see _form), and the search shown (QUERY, and LANG, the
        language it is in; VOCABULARY, if it is the vocabulary of QUERY),
        so that the page comes back to it."""
        fields = [('token', self._token()), ('q', query), ('lang', lang)]
        if vocabulary:
            fields.append(('v', '1'))
        return '\n'.join(f'<input type="hidden" name="{name}" '
                         f'value="{esc(value)}">' for name, value in fields)

    def _back(self, start_response, form: dict, **more):
        """Back to the search page (with the search the form came from;
        public, the message for it in a cookie)."""
        if self.public and self.message:
            self._keep('message', self.message)
            self.message = ''
        query = form.get('q', [''])[0]
        if query and form.get('v', [''])[0] == '1' and \
                not from_language(form):
            more.setdefault('v', '1')       # (the vocabulary, again)
        location = link(query, from_language(form), **more)
        if more.get('s'):
            #  de vuelta a los ajustes, no al principio de la página
            location += '#settings'
        start_response('303 See Other', [('Location', location)])
        return [b'']

    def help_html(self) -> str:
        """The help (see guide.py), as HTML, in the languages in use (made
        once for each)."""
        s = self.session.settings
        key = (interface.code(), s.language, s.use_glosses,
               id(self.session.lexicon))
        if key not in self._help:
            self._help[key] = guide.html(guide.blocks(
                self.session, guide.paragraphs(guide.WEB)))
        return self._help[key]

    # Las páginas ----------------------------------------------------------

    def page(self, environ, start_response):
        params = parse_qs(environ.get('QUERY_STRING', ''))
        query = query_of(params)
        reverse = bool(from_language(params))
        source, dictionary, meanings_from = self.choices()
        if reverse and source == logeion.LOGEION:
            #  (Logeion solo busca en latín: como en la ventana)
            self._keep_source({'source': logeion.LOCAL})
            source = logeion.LOCAL
        language = self.session.language
        history = self._history()
        if query:
            history.add(query)
            if self.public:
                self._keep_history(history)
            with self.lock:
                self._fresh()
                self.session.reverse = reverse
                self.session.meanings_from = meanings_from
                results = None
                if params.get('v') and not reverse:
                    #  (el vocabulario de las palabras, también con
                    #  Logeion elegido: vocabulary.py)
                    try:
                        text = self.session.vocabulary(query)
                    except Exception as e:      # show it, keep going
                        text = tr('(error: {error})', error=e)
                elif source == logeion.LOGEION:
                    try:
                        results = self.logeion_results(
                            self._asked(environ, query), dictionary,
                            query)
                    except Exception as e:
                        text = tr('(error: {error})', error=e)
                else:
                    try:
                        text = self.session.lookup(query)
                    except Exception as e:      # show it, keep going
                        text = tr('(error: {error})', error=e)
                if results is None:
                    results = self.results(text.rstrip('\n') or
                                           tr('(no results)'))
        else:
            results = self.welcome(language.code)
        on = source == logeion.LOGEION
        with self.lock:
            help_html = self.help_html()
        message, self.message = self.message, ''
        nonce = secrets.token_urlsafe(16)
        name = tr(language.name)
        texts, script = PAGE_TEXTS, SCRIPT_TEXTS
        if self.public:
            texts, script = PAGE_TEXTS | PUBLIC_TEXTS, \
                SCRIPT_TEXTS | PUBLIC_SCRIPT_TEXTS
        consent, hosts, scripts = '', '', ''
        if self.public:
            consent = (f'<script id="usercentrics-cmp" nonce="{nonce}"'
                       f' src="{CONSENT_SRC}"'
                       f' data-settings-id="{CONSENT_ID}" async></script>\n')
            hosts = ' ' + CONSENT_HOSTS
            scripts = ' ' + CONSENT_SCRIPTS
        body = PAGE.substitute(
            {key: esc(tr(text)) for key, text in texts.items()},
            **{key: json.dumps(tr(text)) for key, text in script.items()},
            html_lang=esc(interface.code()),
            title=esc(f'{query} – {NAME}' if query else
                      tr('{name}: A Latin Dictionary', name=NAME)),
            name=esc(NAME), version=esc(VERSION), about=about_html(),
            footer=footer_html(), consent=consent,
            home=esc(HOME_PAGE), home_name=esc(HOME_PAGE.split('//')[1]),
            query=esc(query), nonce=nonce,
            state=self.state_fields(
                query, language.code if reverse else 'la',
                bool(query and params.get('v')) and not reverse),
            la_checked='' if reverse else ' checked',
            en_checked=' checked' if reverse else '',
            #  (lo que Logeion no puede hacer, en gris)
            reverse_off=' disabled' if on else '',
            meanings_off=' disabled' if on else '',
            fuzzy_off=' disabled' if on else '',
            sources=self.source_options(source),
            dictionaries=self.dictionary_select(dictionary) if on
            else self.meanings_select(meanings_from, language.code),
            code=esc(language.code),
            to_language=esc(tr('Latin → {language}', language=name)),
            from_language=esc(tr('{language} → Latin', language=name)),
            placeholder=esc(tr('a word in {language} (and N, V, ADJ …)',
                               language=name))
            if reverse else esc(tr('Latin words or a line of Latin')),
            message=f'<p class="message">{esc(message)}</p>' if message
            else '',
            results=results,
            results_attrs=' data-to-latin="1"' if query and reverse else '',
            recent=self.recent(history,
                               language.code if reverse else ''),
            languages=self.language_options(language.code),
            interfaces=self.interface_options(),
            interface_code=esc(interface.code().upper()),
            interface_switch=self.interface_switch(),
            theme=self.theme_attribute(),
            dark_checked=' checked' if self.appearance() == 'dark' else '',
            fuzzy_checked=' checked' if self.saved.fuzzy_search else '',
            settings_open=' open' if params.get('s') else '',
            settings=self.settings_rows(),
            help=help_html)
        start_response('200 OK', [
            ('Content-Type', 'text/html; charset=utf-8'),
            ('Cache-Control', 'no-store'),
            ('Content-Security-Policy',
             f"default-src 'none'; img-src 'self'{hosts};"
             " style-src 'unsafe-inline';"
             f" script-src 'nonce-{nonce}'{hosts}{scripts};"
             + (f" connect-src{hosts}; font-src{hosts}; frame-src{hosts};"
                if hosts else '')
             + " form-action 'self';"
             " base-uri 'none'; frame-ancestors 'none'"),
            ('X-Content-Type-Options', 'nosniff'),
            ('Referrer-Policy', 'no-referrer')])
        return [body.encode()]

    def results(self, text: str) -> str:
        """The results as HTML (see layout.py): each line in an element of
        its kind, the words looked up in bold, each entry's first word a
        link to its search, and the codes and analyses explained by their
        title (and by the page's script, for a tap).  With the Pearse codes
        (a developer mode) the layout is different: shown as it is."""
        if self.session.settings.pearse_codes:
            return esc(text)
        code = interface.code()
        if code not in self._glosses:
            self._glosses[code] = guide.gloss_table(self.session)
        table = self._glosses[code]
        return ''.join(self._block(line, self._line(line, table))
                       for line in text.split('\n'))

    @staticmethod
    def _block(line: str, body: str) -> str:
        """LINE (as BODY) in a block that the browser wraps, its
        continuation two spaces further in than the line (on a phone, the
        meanings do not go back to the left edge)."""
        if not line.strip():
            return '<span class="ln"> </span>'
        hang = len(line) - len(line.lstrip(' ')) + 2
        return (f'<span class="ln" style="padding-left:{hang}ch;'
                f'text-indent:-{hang}ch">{body}</span>')

    def _table(self) -> dict[str, str]:
        """The explanations of the analyses, in the language in use."""
        code = interface.code()
        if code not in self._glosses:
            self._glosses[code] = guide.gloss_table(self.session)
        return self._glosses[code]

    def _line(self, line: str, table: dict[str, str]) -> str:
        """A line of the results, in an element of its kind."""
        kind = kind_of(line)
        if kind == 'blank':
            return ''
        if kind == 'word':
            body = f'<strong>{esc(line)}</strong>'
        elif kind == 'entry':
            body = self._entry(line)
        elif kind == 'form':
            body = self._form_line(line, table)
        else:
            body = esc(line)
        return f'<span class="k-{kind}">{body}</span>'

    def _asked(self, environ, query: str) -> list:
        """The words of QUERY with Logeion's pages: those __call__ asked
        for (or, if it did not, asked for now)."""
        asked = environ.get(ASKED)
        if asked is not None and asked[0] == query:
            return asked[1]
        words = logeion.queries(self.session, query)
        return self.logeion.fetch(words[:LOGEION_WORDS]) + \
            words[LOGEION_WORDS:]

    def logeion_results(self, words: list, dictionary: str,
                        query: str = '') -> str:
        """The results of Logeion (see logeion.render) as HTML: each line
        a block that the browser wraps, its continuation two spaces further
        in; the analysis as this program's results, the entries with
        Logeion's bold, italics and links (to a word of Logeion: its
        search here; others, in a new tab)."""
        table = self._table()
        lines = logeion.render(words, Style(True), WIDE, dictionary,
                               wrap_analysis=False)
        if len(words) > LOGEION_WORDS:
            lines += [(logeion.PAGE, ''), (logeion.PAGE, Style(True).dim(
                tr('(Logeion is asked only for the first {count} words.)',
                   count=LOGEION_WORDS)))]
        out = []
        for kind, line in lines:
            if not line.strip():
                out.append(self._block(line, ''))
                continue
            if kind == logeion.ANALYSIS:
                body = self._line(line, table)
            else:
                body = self._styled(line)
            block = self._block(line, body)
            if kind == logeion.HEAD:
                block = block.replace('class="ln"', 'class="ln k-word"', 1)
            out.append(block)
        if any(page.blocked for word in words for page in word.pages):
            out.append(self.logeion_elsewhere(query))
        return ''.join(out)

    @staticmethod
    def logeion_elsewhere(query: str) -> str:
        """Why Logeion is not reached from this server, and where it is:
        the copy of LOGEION_ELSEWHERE (the same search), and the programs
        for the desktop and for Android."""
        url = LOGEION_ELSEWHERE + ('?' + urlencode({'q': query})
                                   if query else '')
        host = LOGEION_ELSEWHERE.split('//', 1)[1].rstrip('/')
        #  (el texto, traducido, lleva el enlace en {site})
        text = esc(tr('The server of this page is not allowed to reach '
                      'Logeion.  Its entries are shown at {site} (with '
                      '"Search in" Logeion), and in py-words for the '
                      'desktop and for Android.',
                      site='\0')).replace(
            '\0', f'<a href="{esc(url)}">{esc(host)}</a>')
        return f'<p class="note">{text}</p>'

    @staticmethod
    def _styled(line: str) -> str:
        """A line of an entry of Logeion, its ANSI codes and links as
        HTML."""
        out = []
        for piece, codes, url in styled_segments(line):
            classes = ' '.join(LOGEION_CLASSES[c] for c in codes
                               if c in LOGEION_CLASSES)
            text = esc(piece)
            if classes:
                text = f'<span class="{classes}">{text}</span>'
            if url:
                target = entry_target(url)
                if target is not None:
                    text = f'<a href="{esc(link(target[0]))}">{text}</a>'
                elif url.startswith(('https://', 'http://')):
                    text = (f'<a href="{esc(url)}" target="_blank" '
                            f'rel="noopener">{text}</a>')
            out.append(text)
        return ''.join(out)

    def _entry(self, line: str) -> str:
        """An entry: its first word a link, its codes explained."""
        m = HEADWORD.match(line)
        head, rest = ('', line) if m is None else (line[:m.end()],
                                                     line[m.end():])
        if m is not None:
            word = m.group(1)
            head = f'  <a href="{esc(link(word))}">{esc(word)}</a>'
        pieces, at = [], 0
        for c in CODES.finditer(rest):
            pieces.append(esc(rest[at:c.start()]))
            key = (interface.code(), c.group(1))
            if key not in self._codes:
                self._codes[key] = guide.explain_codes(c.group(1),
                                                       self.datadir)
            title = esc(self._codes[key])
            pieces.append(f'<abbr class="codes" tabindex="0" title="{title}">'
                          f'{esc(c.group(0))}</abbr>')
            at = c.end()
        pieces.append(esc(rest[at:]))
        return head + ''.join(pieces)

    @staticmethod
    def _form_line(line: str, table: dict[str, str]) -> str:
        """A form: the form (whole, for a double click) and its analysis
        explained."""
        m = FORM_LINE.fullmatch(line)
        form, rest = m.group(2), m.group(4)
        out = (f'{m.group(1)}<span class="form" data-q="'
               f'{esc(form.replace("-", ""))}">{esc(form)}</span>'
               f'{m.group(3)}')
        analysis = analysis_of(rest)
        explained = guide.explain_analysis(analysis, table) if analysis \
            else ''
        if not explained:
            return out + esc(rest)
        return (out + f'<abbr class="an" tabindex="0" title="{esc(explained)}">'
                f'{esc(analysis)}</abbr>' + esc(rest[len(analysis):]))

    def welcome(self, language: str) -> str:
        """What the page shows before the first search, with examples to
        click."""
        links = [f'<a href="{esc(link(query, language if to_latin else ""))}"'
                 f'>{esc(label)}</a>'
                 for label, query, to_latin in guide.examples(language)]
        return (esc(tr('Type a Latin word or line, and press Enter.  '
                       '"Help" and "About", below, explain the results and '
                       'show the credits.')) + '\n\n' +
                esc(tr('Try, for example:')) + '  ' + '  ·  '.join(links))

    def language_options(self, current: str) -> str:
        """The choices of the pull-down of the languages of the
        meanings."""
        return ''.join(
            f'<option value="{esc(code)}"'
            f'{" selected" if code == current else ""}>{esc(tr(name))}'
            '</option>'
            for code, name in self.session.lexicon.language_names().items())

    @staticmethod
    def source_options(current: str) -> str:
        """The choices of "Search in": this dictionary (by the name of
        the program), or Logeion."""
        names = {logeion.LOCAL: NAME, logeion.LOGEION: tr(logeion.NAMES[
            logeion.LOGEION])}
        return ''.join(
            f'<option value="{esc(source)}"'
            f'{" selected" if source == current else ""}>'
            f'{esc(names[source])}</option>'
            for source in logeion.SOURCES)

    @staticmethod
    def dictionary_select(current: str) -> str:
        """The pull-down of Logeion's dictionaries (all, or one)."""
        options = ''.join(
            f'<option value="{esc(code)}"'
            f'{" selected" if code == current else ""}>'
            f'{esc(logeion.dictionary_name(code))}</option>'
            for code in logeion.DICTIONARIES)
        name = esc(tr("Logeion's dictionary"))
        return (f'<select name="dictionary" aria-label="{name}">'
                f'{options}</select>')

    @staticmethod
    def meanings_select(current: str, language: str) -> str:
        """The pull-down of py-words' dictionaries in LANGUAGE: whose
        meanings go first (all, or one)."""
        # (uno de otro idioma: todos, mientras tanto)
        current = dictionaries.effective(current, language)
        options = ''.join(
            f'<option value="{esc(code)}"'
            f'{" selected" if code == current else ""}>'
            f'{esc(dictionaries.name(code))}</option>'
            for code in dictionaries.available(language))
        name = esc(tr('Only the entries of this dictionary'))
        return (f'<select name="meanings_from" aria-label="{name}" '
                f'title="{name}">{options}</select>')

    @staticmethod
    def interface_switch() -> str:
        """The buttons of the list under the round button with the code
        of the language of the interface (EN, ES, LA): each language in
        itself, the current one marked."""
        current = interface.code()
        mark = ' aria-current="true"'
        return ''.join(
            f'<li><button name="interface" value="{esc(code)}" '
            f'lang="{esc(code)}"{mark if code == current else ""}>'
            f'{esc(name)}</button></li>'
            for code, name in interface.names().items())

    @staticmethod
    def interface_options() -> str:
        """The choices of the pull-down of the languages of the
        interface."""
        current = interface.code()
        return ''.join(
            f'<option value="{esc(code)}"'
            f'{" selected" if code == current else ""}>{esc(name)}</option>'
            for code, name in interface.names().items())

    def appearance(self) -> str:
        """The look of the page: 'dark' or 'light', as the setting
        dark_mode of the configuration file (shared with the windows) says,
        or 'system' if it says nothing (the browser follows the system).
        Public, as the visitor chose."""
        if self.public:
            return self.theme
        dark = config.section(APPEARANCE).get('dark_mode')
        return 'dark' if dark is True else 'light' if dark is False \
            else 'system'

    def theme_attribute(self) -> str:
        look = self.appearance()
        return '' if look == 'system' else f' data-theme="{look}"'

    def recent(self, history: History, lang: str) -> str:
        items = history.recent(RECENT)
        if not items:
            return f'<p class="note">{esc(tr("None yet."))}</p>'
        links = ''.join(f'<li><a href="{esc(link(item, lang))}">'
                        f'{esc(item)}</a></li>' for item in items)
        return f'<ul class="recent">{links}</ul>'

    def settings_rows(self) -> str:
        out = []
        for title, names in GROUPS:
            title = tr(title)
            rows = []
            for name in names:
                if name not in SHOWN:
                    continue
                parent = DEPENDS.get(name)
                off = parent is not None and not getattr(self.saved, parent)
                text = tr(HELP.get(name, ''))
                rows.append(
                    f'<label class="setting{" off" if off else ""}" '
                    f'title="{esc(text)}"><input type="checkbox" name="on" '
                    f'value="{name}"'
                    f'{" checked" if getattr(self.saved, name) else ""}'
                    f'{" disabled" if off else ""}>'
                    f'<span>{esc(label(name))}</span>'
                    f'<small>{esc(first_sentence(text))}</small></label>')
            out.append(f'<fieldset><legend>{esc(title)}</legend>'
                       f'{"".join(rows)}</fieldset>')
        return ''.join(out)

    def icon(self, environ, start_response):
        try:
            with open(ICON, 'rb') as f:
                data = f.read()
        except OSError:
            return self._plain(start_response, '404 Not Found',
                               tr('No icon.'))
        start_response('200 OK', [('Content-Type', 'image/png'),
                                  ('Cache-Control', 'max-age=86400')])
        return [data]

    # Changes --------------------------------------------------------------

    def settings(self, form, start_response):
        """The settings form: the boxes ticked are on, the others off
        (or all as usual)."""
        if form.get('usual'):
            usual = Settings()
            wanted = {name: getattr(usual, name) for name in SHOWN}
        else:
            on = set(form.get('on', []))
            wanted = {name: name in on for name in SHOWN}
        for child, parent in DEPENDS.items():
            if not wanted[parent]:
                wanted[child] = False
        self.change({name: value for name, value in wanted.items()
                     if getattr(self.saved, name) != value})
        return self._back(start_response, form, s='1')

    def choose_language(self, form, start_response):
        """The pull-down of the languages of the meanings."""
        code = form.get('language', [''])[0]
        if code in self.session.lexicon.language_names():
            self.change({'language': code})
            if self.session.notice:
                self.message = self.session.notice
        if from_language(form):         # (the search is in the language)
            form['lang'] = [self.session.language.code]
        return self._back(start_response, form)

    def choose_interface(self, form, start_response):
        """The pull-down of the languages of the interface (the meanings
        follow it, if the dictionary has the language)."""
        code = form.get('interface', [''])[0]
        if code in interface.names():
            interface.use(code)
            values = {'interface': code}
            if code in self.session.lexicon.language_names():
                values['language'] = code
            self.change(values)
            if from_language(form):     # (the search is in the language)
                form['lang'] = [self.session.language.code]
        #  (desde los ajustes, de vuelta con ellos abiertos; desde el botón
        #  de arriba, no)
        if 'switch' in form:
            return self._back(start_response, form)
        return self._back(start_response, form, s='1')

    def choose_appearance(self, form, start_response):
        """The "Dark mode" box: ticked, the page is dark, if not, light
        (kept, like the windows' dark mode, in the configuration file)."""
        if self.public:
            self.theme = 'dark' if 'dark' in form else 'light'
            self._keep('theme', self.theme)
            return self._back(start_response, form)
        try:
            #  (keeping the other keys of the section: windows)
            config.update(APPEARANCE, {**config.section(APPEARANCE),
                                       'dark_mode': 'dark' in form})
        except (OSError, ConfigError) as e:
            self.message = tr('The settings were not saved: {error}',
                              error=e)
        return self._back(start_response, form)

    def choose_fuzzy(self, form, start_response):
        """The "Fuzzy search" box (the setting fuzzy_search); the search
        is made again with it."""
        fuzzy = 'fuzzy' in form
        if fuzzy != self.saved.fuzzy_search:
            self.change({'fuzzy_search': fuzzy})
        return self._back(start_response, form)

    def choose_source(self, form, start_response):
        """"Search in" and the list of dictionaries beside it, Logeion's or
        py-words' own (only its entries): kept in the configuration
        file, shared with the other programs; public, in the visitor's
        cookies.  Logeion searches in Latin only."""
        values = {}
        source = form.get('source', [''])[0]
        if source in logeion.SOURCES:
            values['source'] = source
        code = form.get('dictionary', [''])[0]
        if code in logeion.DICTIONARIES:
            values['dictionary'] = code
        # el diccionario de py-words cuyas entradas se muestran
        code = form.get('meanings_from', [''])[0]
        if code in dictionaries.DICTIONARIES:
            values['meanings_from'] = code
        self._keep_source(values)
        if source == logeion.LOGEION:
            form['lang'] = ['la']
        return self._back(start_response, form)

    def _keep_source(self, values: dict[str, str]):
        """Keeps VALUES ('source', 'dictionary', 'meanings_from'): public,
        in the visitor's cookies; if not, in the configuration file."""
        choices = self.visitor if self.public else Choices.saved()
        for name, value in values.items():
            problem = choices.set_source(value) if name == 'source' \
                else choices.set_meanings_from(value) \
                if name == 'meanings_from' \
                else choices.set_dictionary(value)
            if problem:
                self.message = problem

    def change(self, values: dict[str, bool | str]):
        """Changes settings, applies them, and keeps them in the
        configuration file (as the window does; public, in the visitor's
        cookies)."""
        if not values:
            return
        with self.lock:
            for name, value in values.items():
                setattr(self.saved, name, value)
                setattr(self.session.settings, name, value)
            self.session.settings_changed()     # (language, cache)
            if self.public:
                self._keep_settings(values)
                return
            try:
                for section in {section_of(name) for name in values}:
                    self.saved.save(section, only=[
                        n for n in values if section_of(n) == section])
            except (OSError, ConfigError) as e:
                self.message = tr('The settings were not saved: {error}',
                                  error=e)

    def clear_history(self, form, start_response):
        if self.public:
            self._keep('history', None)
        else:
            History().clear()
        self.message = tr('The history of the searches is cleared.')
        return self._back(start_response, {'lang': form.get('lang', [''])})


#  Los textos de la página, por su lugar en ella ($t_look_up ...), y los
#  de su script (como cadenas de JavaScript)
PAGE_TEXTS = {
    't_tagline': N_('A Latin Dictionary'), 't_search': N_('Search'),
    't_look_up': N_('Look up'),
    't_vocabulary': N_('Vocabulary'),
    't_vocabulary_title': N_('The vocabulary of these words: their lemmas, '
                             'the most frequent first'), 't_meanings_in': N_('Meanings in'),
    't_change': N_('Change'), 't_earlier': N_('Earlier searches'),
    't_clear': N_('Clear history'), 't_settings': N_('Settings'),
    't_apply': N_('Apply'), 't_usual': N_('Default settings'),
    't_kept': N_('Changes are kept for next time, also for the command '
                 'line and the window.'),
    't_interface': N_('Language of the interface'), 't_about': N_('About'),
    't_dark': N_('Dark mode'), 't_help': N_('Help'),
    't_fuzzy': N_('Fuzzy search'), 't_search_in': N_('Search in'),
}
APPEARANCE = 'appearance'               # (the section of config.toml)
PUBLIC_TEXTS = {
    't_kept': N_('Changes are kept in this browser (in its cookies).'),
}

SCRIPT_TEXTS = {
    'j_forget': N_('Forget the earlier searches (also those of the window '
                   'and the command line)?'),
    'j_usual': N_('Go back to the default value of every setting?'),
}
PUBLIC_SCRIPT_TEXTS = {
    'j_forget': N_('Forget the earlier searches?'),
}

PAGE = Template("""<!doctype html>
<html lang="$html_lang"$theme>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>$title</title>
<link rel="icon" href="/icon.png">
$consent<style>
:root {
  --bg: #fbfaf7; --fg: #1d1d1b; --muted: #6b6a66; --line: #dcd9d2;
  --panel: #f1efe9; --accent: #8a2c1f; --focus: #c0573f;
  --form: #55534d; --analysis: #245a8a; --example: #3d6b2e;
  color-scheme: light;
}
@media (prefers-color-scheme: dark) {
  :root:not([data-theme=light]) {
    --bg: #1b1b1d; --fg: #e8e6e1; --muted: #9a9890; --line: #3a3a3e;
    --panel: #242428; --accent: #e8957f; --focus: #f0a58f;
    --form: #b8b4aa; --analysis: #8fb8e0; --example: #9cc98a;
    color-scheme: dark;
  }
}
:root[data-theme=dark] {
  --bg: #1b1b1d; --fg: #e8e6e1; --muted: #9a9890; --line: #3a3a3e;
  --panel: #242428; --accent: #e8957f; --focus: #f0a58f;
  --form: #b8b4aa; --analysis: #8fb8e0; --example: #9cc98a;
  color-scheme: dark;
}
* { box-sizing: border-box; }
body {
  margin: 0; background: var(--bg); color: var(--fg);
  font: 16px/1.5 system-ui, -apple-system, "Segoe UI", sans-serif;
}
.wrap { max-width: 64rem; margin: 0 auto; padding: 1rem; }
header { display: flex; align-items: baseline; gap: .6rem;
  flex-wrap: wrap; }
header h1 { font-size: 1.4rem; margin: 0; }
header h1 a { color: inherit; text-decoration: none; }
header span { color: var(--muted); }
header .name { display: flex; flex-direction: column; }
header a.home { font-size: .85rem; color: var(--muted);
  text-decoration: none; }
header a.home:hover { color: var(--accent); text-decoration: underline; }
a { color: var(--accent); }
form.search { display: flex; flex-wrap: wrap; gap: .5rem;
  margin: 1rem 0 .5rem; }
form.search input[type=search] {
  flex: 1 1 16rem; min-width: 0; font: inherit; padding: .5rem .7rem;
  color: var(--fg); background: var(--bg);
  border: 1px solid var(--line); border-radius: 6px;
}
button {
  font: inherit; padding: .45rem 1rem; border-radius: 6px;
  border: 1px solid var(--line); background: var(--panel);
  color: var(--fg); cursor: pointer;
}
button.primary { background: var(--accent); color: var(--bg);
  border-color: var(--accent); }
:focus-visible { outline: 2px solid var(--focus); outline-offset: 2px; }
.lang { display: flex; gap: 1rem; flex-basis: 100%; color: var(--muted); }
form.meanings { color: var(--muted); margin: 0 0 .5rem; }
/* dark mode: a moon makes the page dark, a sun light again (the box is
   there, unseen, for the keyboard and the form) */
#dark label { cursor: pointer; font-size: 1.25rem; line-height: 1; }
#dark input { position: absolute; opacity: 0; width: 1px; height: 1px; }
#dark .mode::before { content: "\\263E\\FE0E"; }
#dark input:checked + .mode::before { content: "\\2600\\FE0E"; }
#dark input:focus-visible + .mode { outline: 2px solid var(--focus);
  outline-offset: 2px; }
.unseen { position: absolute; width: 1px; height: 1px; overflow: hidden;
  clip-path: inset(50%); white-space: nowrap; }
.row { display: flex; flex-wrap: wrap; gap: 0 1.5rem; align-items: baseline; }
/* the language of the interface: a round button with its code (EN, ES,
   LA), that opens a short list of the languages, as on the author's
   page; it goes just before the moon */
.lang-menu { position: relative; margin: 0 -1rem .5rem 0;
  align-self: center; border-top: 0; padding: 0; }
.lang-menu summary { display: inline-flex; align-items: center;
  justify-content: center; width: 2rem; height: 2rem;
  border: 1px solid var(--line); border-radius: 50%; color: var(--muted);
  font-size: .75rem; font-weight: 700; letter-spacing: .03em;
  cursor: pointer; list-style: none; user-select: none; }
.lang-menu summary::-webkit-details-marker { display: none; }
.lang-menu summary:hover, .lang-menu[open] summary {
  color: var(--accent); border-color: var(--accent); }
.lang-menu ul { position: absolute; top: calc(100% + .4rem); left: 0;
  z-index: 10; min-width: 7.5rem; margin: 0; padding: .3rem 0;
  list-style: none; background: var(--bg); border: 1px solid var(--line);
  border-radius: 6px; box-shadow: 0 4px 14px rgba(0, 0, 0, .12); }
.lang-menu button { display: block; width: 100%; text-align: left;
  border: 0; border-radius: 0; background: none; color: var(--muted);
  padding: .3rem .9rem; font-size: .9rem; }
.lang-menu button:hover { color: var(--fg); background: var(--panel); }
.lang-menu button[aria-current] { color: var(--fg); font-weight: 700; }
select { font: inherit; color: var(--fg); background: var(--bg);
  border: 1px solid var(--line); border-radius: 6px; padding: .2rem .4rem; }
.message { background: var(--panel); border-left: 3px solid var(--accent);
  padding: .4rem .8rem; }
pre.results {
  font: 14px/1.45 ui-monospace, "DejaVu Sans Mono", Menlo, Consolas,
    monospace;
  white-space: pre-wrap; overflow-wrap: anywhere;
  background: var(--panel); border: 1px solid var(--line);
  border-radius: 6px; padding: .8rem 1rem; margin: .5rem 0 1rem;
}
pre.results a { text-decoration: none; }
/* (a double tap looks a word up, and does not zoom) */
pre.results { touch-action: manipulation; }
pre.results abbr:focus-visible { outline: 2px solid var(--accent);
  outline-offset: 1px; }
/* With a finger: things to tap at least 44 px (2.75rem) high */
@media (pointer: coarse) {
  button, select, input[type=search] { min-height: 2.75rem; }
  input[type=checkbox], input[type=radio] { width: 1.3rem;
    height: 1.3rem; }
  label { padding: .35rem 0; }
  .lang-menu button { padding-top: .6rem; padding-bottom: .6rem; }
}
pre.results a:hover { text-decoration: underline; }
pre.results .k-word strong { font-size: 1.12em; }
pre.results .k-entry { font-weight: 600; }
pre.results .k-note { color: var(--muted); font-style: italic; }
pre.results .k-detail { color: var(--muted); }
pre.results .k-form { color: var(--form); }
pre.results abbr { text-decoration: none; cursor: help; }
pre.results abbr.codes { color: var(--muted); font-weight: normal; }
pre.results abbr.an { color: var(--analysis); }
/* Each line of the results a block, wrapped by the browser */
pre.results .ln { display: block; }
pre.results .lg-b { font-weight: 600; }
pre.results .k-word .lg-b { font-size: 1.12em; }
pre.results .lg-i { font-style: italic; }
pre.results .lg-d { color: var(--muted); }
pre.results .lg-t { font-weight: 600; text-decoration: underline; }
pre.results .lg-s { color: var(--analysis); font-weight: 600; }
pre.results .lg-x { color: var(--example); }
label:has(:disabled) { opacity: .5; }
#tip { position: absolute; z-index: 10; max-width: 90vw;
  font: 13px/1.4 ui-monospace, "DejaVu Sans Mono", Menlo, Consolas,
    monospace; white-space: pre-wrap; color: var(--fg);
  background: var(--panel); border: 1px solid var(--line);
  border-radius: 6px; padding: .4rem .6rem;
  box-shadow: 0 2px 8px rgba(0, 0, 0, .25); }
details { border-top: 1px solid var(--line); padding: .6rem 0; }
summary { cursor: pointer; font-weight: 600; }
.recent { display: flex; flex-wrap: wrap; gap: .3rem .9rem;
  list-style: none; padding: 0; }
.note { color: var(--muted); }
fieldset { border: 1px solid var(--line); border-radius: 6px;
  margin: .8rem 0; }
legend { font-weight: 600; padding: 0 .3rem; }
.setting { display: grid; grid-template-columns: auto 1fr;
  column-gap: .5rem; padding: .25rem 0; cursor: pointer; }
.setting small { grid-column: 2; color: var(--muted); }
.setting.off { opacity: .5; cursor: default; }
.buttons { display: flex; gap: .5rem; flex-wrap: wrap; }
pre.about { color: var(--muted); font-size: .85rem;
  white-space: pre-wrap; }
.guide { max-width: 46rem; }
.guide h3 { font-size: 1.05rem; margin: 1.2rem 0 .3rem; }
.guide pre { font: 13px/1.4 ui-monospace, "DejaVu Sans Mono", Menlo,
  Consolas, monospace; background: var(--panel); overflow-x: auto;
  border: 1px solid var(--line); border-radius: 6px; padding: .5rem .8rem; }
.guide li { margin: .25rem 0; }
footer { border-top: 1px solid var(--line); margin-top: 1.5rem;
  padding-top: 1rem; color: var(--muted); font-size: .75rem;
  line-height: 1.4; }
footer svg { display: block; height: 3rem; width: auto; max-width: 100%;
  margin-bottom: .6rem; color: var(--fg); }
footer p { margin: 0; }
</style>
</head>
<body>
<div class="wrap">
<header><div class="name"><h1><a href="/">$name</a></h1>
<a class="home" href="$home" target="_blank" rel="noopener">$home_name</a>
</div>
<span>$version · $t_tagline</span>
</header>
<form class="search" method="get" action="/">
<input type="search" name="q" value="$query" placeholder="$placeholder"
  aria-label="$t_search" autofocus autocomplete="off">
<button class="primary">$t_look_up</button>
<button name="v" value="1" title="$t_vocabulary_title">$t_vocabulary</button>
<div class="lang">
<label><input type="radio" name="lang" value="la"$la_checked>
$to_language</label>
<label><input type="radio" name="lang" value="$code"$en_checked$reverse_off>
$from_language</label>
</div>
</form>
<div class="row">
<form class="meanings" method="post" action="/language">
$state
<label>$t_meanings_in
<select name="language"$meanings_off>$languages</select></label>
<noscript><button>$t_change</button></noscript>
</form>
<form class="meanings" id="fuzzy" method="post" action="/fuzzy">
$state
<label><input type="checkbox" name="fuzzy" value="1"$fuzzy_checked$fuzzy_off>
$t_fuzzy</label>
<noscript><button>$t_change</button></noscript>
</form>
<form class="meanings" id="source" method="post" action="/source">
$state
<label>$t_search_in <select name="source">$sources</select></label>
$dictionaries
<noscript><button>$t_change</button></noscript>
</form>
<details class="lang-menu" id="interface">
<summary title="$t_interface" aria-label="$t_interface">$interface_code</summary>
<form method="post" action="/interface">
$state
<input type="hidden" name="switch" value="1">
<ul>$interface_switch</ul>
</form>
</details>
<form class="meanings" id="dark" method="post" action="/appearance">
$state
<label title="$t_dark">
<input type="checkbox" name="dark" value="1"$dark_checked><span
class="mode" aria-hidden="true"></span><span class="unseen">$t_dark</span>
</label>
<noscript><button>$t_change</button></noscript>
</form>
</div>
$message
<pre class="results"$results_attrs>$results</pre>
<div id="tip" hidden></div>
<details open><summary>$t_earlier</summary>
$recent
<form id="clear" method="post" action="/history/clear">
$state
<button>$t_clear</button>
</form>
</details>
<details id="settings"$settings_open><summary>$t_settings</summary>
<form class="meanings" method="post" action="/interface">
$state
<label>$t_interface <select name="interface">$interfaces</select></label>
<noscript><button>$t_change</button></noscript>
</form>
<form method="post" action="/settings">
$state
$settings
<div class="buttons">
<noscript><button class="primary">$t_apply</button></noscript>
<button name="usual" value="1">$t_usual</button>
</div>
<p class="note">$t_kept</p>
</form>
</details>
<details id="help"><summary>$t_help</summary>
<div class="guide">
$help
</div></details>
<details><summary>$t_about</summary>
<pre class="about">$about</pre></details>
$footer
</div>
<script nonce="$nonce">
for (const box of document.querySelectorAll('#settings input[name=on]'))
  box.addEventListener('change', () => box.form.submit());
for (const select of document.querySelectorAll('select'))
  select.addEventListener('change', e => e.target.form.submit());
const switcher = document.getElementById('interface');
document.addEventListener('click', e => {   // (closed by a click outside)
  if (switcher.open && !switcher.contains(e.target)) switcher.open = false;
});
document.addEventListener('keydown', e => {
  if (e.key === 'Escape' && switcher.open) {
    switcher.open = false;
    switcher.querySelector('summary').focus();
  }
});
const dark = document.querySelector('#dark input[name=dark]');
if (!document.documentElement.dataset.theme)  // (as the system, till chosen)
  dark.checked = matchMedia('(prefers-color-scheme: dark)').matches;
dark.addEventListener('change', () => dark.form.submit());
const fuzzy = document.querySelector('#fuzzy input[name=fuzzy]');
fuzzy.addEventListener('change', () => fuzzy.form.submit());
for (const radio of document.querySelectorAll('input[name=lang]'))
  radio.addEventListener('change', () => {
    if (radio.form.q.value.trim()) radio.form.submit();
  });
//  The codes and analyses explain themselves: a tooltip (their title), and
//  a box on a tap, for the phones
const results = document.querySelector('pre.results');
const tip = document.getElementById('tip');
function showTip(abbr) {
  const box = abbr.getBoundingClientRect();
  tip.textContent = abbr.title;
  tip.hidden = false;
  //  (inside the screen, also on a phone)
  const left = Math.min(box.left, innerWidth - tip.offsetWidth - 8);
  tip.style.left = (scrollX + Math.max(8, left)) + 'px';
  tip.style.top = (scrollY + box.bottom + 4) + 'px';
}
//  With a finger, one tap on a form looks it up (a double tap would zoom
//  on some phones)
const finger = matchMedia('(pointer: coarse)').matches;
results.addEventListener('click', e => {
  const form = finger && e.target.closest('[data-q]');
  if (form) { lookUp(form.dataset.q, false); return; }
  const abbr = e.target.closest('abbr[title]');
  if (!abbr) { tip.hidden = true; return; }
  showTip(abbr);
});
//  (with the keyboard: Tab to a code or an analysis shows its box)
results.addEventListener('focusin', e => {
  if (e.target.matches('abbr[title]')) showTip(e.target);
});
results.addEventListener('focusout', () => { tip.hidden = true; });
document.addEventListener('keydown', e => {
  if (e.key === 'Escape') tip.hidden = true;
});
//  A double click looks a word up: a form whole (arm-a: arma), a word of
//  the meanings in Latin
results.addEventListener('dblclick', e => {
  const form = e.target.closest('[data-q]');
  const word = form ? form.dataset.q : String(getSelection()).trim();
  if (!/^\\p{L}{2,}$$/u.test(word)) return;  // (\\ and $$: Python)
  const line = e.target.closest('[class^="k-"]');
  const toLatin = !form && !!line &&
    (line.classList.contains('k-meaning') ||
     (line.classList.contains('k-word') && !!results.dataset.toLatin));
  lookUp(word, toLatin);
});
function lookUp(word, toLatin) {
  const search = document.querySelector('form.search');
  search.q.value = word;
  for (const radio of search.querySelectorAll('input[name=lang]'))
    radio.checked = (radio.value === 'la') !== toLatin;
  search.requestSubmit();
}
document.getElementById('clear').addEventListener('submit', e => {
  if (!confirm($j_forget)) e.preventDefault();
});
document.querySelector('[name=usual]').addEventListener('click', e => {
  if (!confirm($j_usual)) e.preventDefault();
});
</script>
</body>
</html>
""")


# El servidor --------------------------------------------------------------

class Server(ThreadingMixIn, WSGIServer):
    """Answers each request in its own thread (a browser may keep idle
    connections open, which would block a server that answers one at a
    time)."""
    daemon_threads = True


class Server6(Server):
    address_family = socket.AF_INET6


class QuietHandler(WSGIRequestHandler):
    def log_message(self, format, *args):
        pass


def is_loopback(host: str) -> bool:
    if host == 'localhost':
        return True
    try:
        return ipaddress.ip_address(host).is_loopback
    except ValueError:
        return False


def serve(app, host: str, port: int | None) -> WSGIServer:
    """A server for APP on HOST and PORT (None: the usual port, or any
    free one if it is taken)."""
    server_class = Server6 if ':' in host else Server
    try:
        return make_server(host, PORT if port is None else port, app,
                           server_class, QuietHandler)
    except OSError as e:
        if port is not None or e.errno != errno.EADDRINUSE:
            raise
    return make_server(host, 0, app, server_class, QuietHandler)


def address(host: str, port: int) -> str:
    """The address to open for a server on HOST and PORT."""
    if host in ('', '0.0.0.0'):
        host = '127.0.0.1'
    elif host == '::':
        host = '::1'
    if ':' in host:
        host = f'[{host}]'
    return f'http://{host}:{port}/'


def public_app(datadir: str | None = None,
               hosts: set[str] | None = None) -> WebApp:
    """The application for a web server open to everyone: each visitor
    has their own settings, languages, look and earlier searches, in the
    cookies of their browser, and nothing is saved on the server.  In the
    WSGI file of the server (such as PythonAnywhere's):

        import sys
        sys.path.insert(0, '/home/USER/py-words')
        from words_web import public_app
        application = public_app()

    DATADIR: as in words.py; HOSTS: the names of the site (None: any)."""
    datadir = datadir or default_datadir()
    if not os.path.isfile(os.path.join(datadir, DICTIONARY)):
        raise FileNotFoundError(tr('there is no {file} in {folder}',
                                   file=DICTIONARY, folder=datadir))
    return WebApp(datadir, hosts, public=True)


def main(argv=None):
    ensure_config()                 # (se crea en el primer inicio)
    interface.use_configured()
    interface.translate_argparse()
    parser = argparse.ArgumentParser(
        prog='words_web.py', description=tr('The WORDS dictionary in a web '
                                            'browser.'),
        epilog='\n\n'.join(tr(p) for p in USAGE.split('\n\n')),
        formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--host', default=HOST, metavar=tr('HOST'),
                        help=tr('the address to listen on (default: {host}, '
                                'only this computer)', host=HOST))
    parser.add_argument('--port', type=int, metavar=tr('PORT'),
                        help=tr('the port (default: {port}, or a free one)',
                                port=PORT))
    parser.add_argument('--no-browser', action='store_true',
                        help=tr('do not open the browser'))
    parser.add_argument('--public', action='store_true',
                        help=tr('as on a web server for everyone: each '
                                'visitor with their own settings and '
                                'history, in cookies'))
    parser.add_argument('--datadir', metavar=tr('DATADIR'),
                        help=tr('the folder with the data files (default: '
                                'as for words.py)'))
    args = parser.parse_args(argv)
    datadir = args.datadir or default_datadir()
    if not os.path.isfile(os.path.join(datadir, DICTIONARY)):
        sys.exit('words_web.py: ' + tr('there is no {file} in {folder}',
                                       file=DICTIONARY, folder=datadir))
    local = is_loopback(args.host)
    print(tr('Loading the dictionary…'), flush=True)
    try:
        app = WebApp(datadir, {'localhost', '127.0.0.1', '::1'}
                     if local else None, public=args.public)
    except DataError as e:
        sys.exit(f'words_web.py: {e}')
    try:
        server = serve(app, args.host, args.port)
    except OSError as e:
        sys.exit('words_web.py: ' + tr('cannot listen on {host} port '
                                       '{port}: {error}', host=args.host,
                                       port=args.port or PORT,
                                       error=e.strerror or e))
    url = address(args.host, server.server_port)
    print(tr('{name} {version} is at {url}  (Ctrl-C stops it)', name=NAME,
             version=VERSION, url=url))
    if not local:
        print(tr("Other computers can reach it too (at this computer's "
                 "address); there are no passwords."))
    if not args.no_browser:
        webbrowser.open(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print()
    finally:
        server.server_close()


if __name__ == '__main__':
    main()
