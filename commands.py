"""Las órdenes que empiezan por ~ y que se escriben en lugar de palabras:
~E y ~L (la dirección), ~G (este diccionario o Logeion), ~D (el
diccionario de Logeion), ~M (el diccionario de py-words cuyos significados
van primero), ~V (el vocabulario de un texto), ~H (la ayuda) y ~A (los
créditos).

Antes cada programa las leía a su manera: el modo interactivo, los
archivos (-f, @ARCHIVO) y el vocabulario por separado, y la terminal no
las conocía.  Aquí se leen una sola vez; cada programa decide qué hace con
ellas.
"""

from __future__ import annotations

from dataclasses import dataclass

MARK = '~'
#  Las letras de las órdenes
TO_LATIN, FROM_LATIN = 'E', 'L'
SOURCE, DICTIONARY, VOCABULARY = 'G', 'D', 'V'
MEANINGS = 'M'
HELP, ABOUT = 'H', 'A'
#  (~H y ~A van solas: con algo detrás no son órdenes conocidas)
ALONE = (HELP, ABOUT)
KNOWN = (TO_LATIN, FROM_LATIN, SOURCE, DICTIONARY, MEANINGS,
         VOCABULARY) + ALONE


@dataclass(frozen=True)
class Command:
    """A ~ command: its LETTER (one of KNOWN, or '' when it is not known)
    and what follows it (ARGUMENT: a dictionary for ~D and ~M, a text
    for ~V)."""
    letter: str
    argument: str = ''
    #  la letra escrita, aunque no se conozca (para decir qué hay)
    typed: str = ''


def parse(line: str) -> Command | None:
    """The command LINE gives, or None if it is not one (it does not
    start with ~)."""
    text = line.strip()
    if not text.startswith(MARK):
        return None
    typed = text[1:2].upper()
    argument = text[2:].strip()
    if typed not in KNOWN or (typed in ALONE and argument):
        return Command('', argument, typed)
    return Command(typed, argument, typed)


def is_vocabulary(line: str) -> bool:
    """Whether LINE asks for the vocabulary of a text (~V TEXT)."""
    command = parse(line)
    return command is not None and command.letter == VOCABULARY
