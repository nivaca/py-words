"""Dónde se buscan las palabras, con qué diccionario de Logeion y en qué
dirección: las tres elecciones que comparten todos los programas (la línea
de comandos, la terminal, las ventanas y la página web).

Cada programa las tenía por su cuenta, con reglas que no siempre eran las
mismas.  Aquí son una sola: Logeion solo se busca en latín (elegirlo deja
la dirección hacia el idioma de los significados), y cada cambio se guarda
para el próximo arranque, en config.toml ([logeion] y [search]) o, en la
página pública, donde diga quien la usa (las cookies del visitante).
"""

from __future__ import annotations

from collections.abc import Callable

import logeion
from session import save_to_latin, saved_to_latin

#  Keeps one choice ('source', 'dictionary' or 'to_latin') and returns ''
#  or why it could not be kept
Store = Callable[[str, object], str]


def config_store(name: str, value) -> str:
    """The usual store: the configuration file, shared by the programs."""
    if name == 'source':
        return logeion.save_source(value)
    if name == 'dictionary':
        return logeion.save_dictionary(value)
    return save_to_latin(bool(value))


class Choices:
    """SOURCE (logeion.LOCAL or LOGEION), DICTIONARY (the code of Logeion's
    dictionary shown) and TO_LATIN (the direction), kept with STORE when
    they change."""

    def __init__(self, source: str = logeion.LOCAL,
                 dictionary: str = logeion.DEFAULT_DICTIONARY,
                 to_latin: bool = False, store: Store | None = None):
        self.source = source if source in logeion.SOURCES \
            else logeion.LOCAL
        self.dictionary = dictionary if dictionary in logeion.DICTIONARIES \
            else logeion.DEFAULT_DICTIONARY
        #  (con Logeion, siempre desde el latín)
        self.to_latin = bool(to_latin) and not self.logeion
        self.store = store or config_store

    @classmethod
    def saved(cls, to_latin: bool | None = None) -> Choices:
        """The choices last kept by any of the programs; TO_LATIN, if
        given, instead of the direction kept (words given at start)."""
        return cls(logeion.saved_source(), logeion.saved_dictionary(),
                   saved_to_latin() if to_latin is None else to_latin)

    @property
    def logeion(self) -> bool:
        return self.source == logeion.LOGEION

    def _keep(self, *names: str) -> str:
        """Keeps NAMES; the first problem, or ''."""
        for name in names:
            problem = self.store(name, getattr(self, name))
            if problem:
                return problem
        return ''

    def set_source(self, source: str) -> str:
        """Searches in SOURCE from now on (kept); Logeion only from
        Latin.  Returns '' or why it could not be kept."""
        self.source = source if source in logeion.SOURCES \
            else logeion.LOCAL
        if self.logeion and self.to_latin:
            self.to_latin = False
            return self._keep('source', 'to_latin')
        return self._keep('source')

    def toggle_source(self) -> str:
        """The other source (this dictionary or Logeion)."""
        return self.set_source(logeion.LOCAL if self.logeion
                               else logeion.LOGEION)

    def set_dictionary(self, code: str) -> str:
        """Shows Logeion's dictionary CODE (kept); unknown codes are
        ignored.  Returns '' or why it could not be kept."""
        if code not in logeion.DICTIONARIES:
            return ''
        self.dictionary = code
        return self._keep('dictionary')

    def set_to_latin(self, to_latin: bool) -> str:
        """The direction (kept); with Logeion, only from Latin.  Returns ''
        or why it could not be kept."""
        self.to_latin = bool(to_latin) and not self.logeion
        return self._keep('to_latin')

    def save(self) -> str:
        """Keeps all three, as they are now."""
        return self._keep('source', 'dictionary', 'to_latin')
