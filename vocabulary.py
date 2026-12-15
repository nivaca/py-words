"""El vocabulario de un texto: sus lemas, de los más frecuentes en él a los
menos, con lo que significan y las formas en que aparecen.

Es la «lista de lemas» de Collatinus (Lemmatiseur::frequences), escrita de
nuevo.  Cada palabra del texto se cuenta para su primera lectura, la más
usual en su frase (véanse usage.py y tagger.py); si tenía otras, se cuenta
además como dudosa.  Las palabras desconocidas se listan al final.  Las
líneas tienen la forma de los resultados (véase layout.py), así que la
ventana y la página web las muestran igual: el lema es un enlace a su
búsqueda.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass, field

import commands
import logeion
from forms import principal_parts, describe_part
from interface import tr
from model import Entry, Unique
from render import Renderer
from results import Reading, WordResult
from tagger import is_mark

#  Lo más largo que se muestra de un significado
MEANING_LENGTH = 90

@dataclass
class Item:
    """A lemma of the text: how many words are of it (DOUBTFUL of them
    could also be another), and in which forms."""
    head: str
    meaning: str
    count: int = 0
    doubtful: int = 0
    forms: Counter = field(default_factory=Counter)
    #  cómo se escribió cada forma la primera vez (Gallia, no gallia)
    spelt: dict = field(default_factory=dict)


def _source(reading: Reading) -> Entry | Unique | None:
    for p in reading.forms:
        if p.entry is not None:
            return p.entry
        if isinstance(p.source, Unique):
            return p.source
    return None


def _key(thing: Entry | Unique, render: Renderer) -> tuple[str, str]:
    """The lemma line of THING (an entry, or an irregular form), and its
    meaning, short."""
    t = render.t
    if isinstance(thing, Entry):
        #  (los pronombres sin partes principales, por su nominativo: qui)
        name = principal_parts(thing, t) or logeion.lemma(thing)
        head = '  '.join(w for w in (name, describe_part(thing.part, t))
                         if w)
        meaning = render.shown_meaning(thing)
    else:
        head = thing.word
        meaning = render.meaning(thing)
    meaning = meaning.strip()
    if len(meaning) > MEANING_LENGTH:
        cut = meaning.rfind(';', 0, MEANING_LENGTH)
        meaning = meaning[:cut + 1 if cut > 0 else MEANING_LENGTH] + ' …'
    return head, meaning


def gather(results: list[WordResult], render: Renderer) -> tuple[
        dict[str, Item], Counter]:
    """The lemmas of the words of RESULTS, and the unknown words."""
    items: dict[str, Item] = {}
    unknown: Counter = Counter()
    for r in results:
        sources = []
        for reading in r.readings:
            if is_mark(reading):
                continue
            s = _source(reading)
            if s is not None and _key(s, render)[0] not in \
                    [_key(x, render)[0] for x in sources]:
                sources.append(s)
        if not sources:
            unknown[r.word.lower()] += 1
            continue
        head, meaning = _key(sources[0], render)
        item = items.setdefault(head, Item(head, meaning))
        item.count += 1
        item.doubtful += len(sources) > 1
        item.forms[r.word.lower()] += 1
        item.spelt.setdefault(r.word.lower(), r.word)
    return items, unknown


def text(results: list[WordResult], render: Renderer) -> str:
    """The vocabulary of RESULTS (the words of a text, analysed) as the
    lines of the results."""
    items, unknown = gather(results, render)
    words = sum(i.count for i in items.values()) + sum(unknown.values())
    lines = [tr('Vocabulary: {words} words, {lemmas} lemmas',
                words=words, lemmas=len(items))]
    for item in sorted(items.values(),
                       key=lambda i: (-i.count, i.head.lower())):
        count = f'×{item.count}'
        if item.doubtful:
            count += ' ' + tr('({n} doubtful)', n=item.doubtful)
        lines.append(f'  {item.head}  {count}')
        if item.meaning:
            lines.append(f'    {item.meaning}')
        forms = ', '.join(item.spelt[w] if n == 1
                          else f'{item.spelt[w]} ({n})'
                          for w, n in sorted(item.forms.items(),
                                             key=lambda x: (-x[1], x[0])))
        lines.append(f'      {forms}')
    if unknown:
        lines.append('  (' + tr('unknown: {words}', words=', '.join(
            w if n == 1 else f'{w} ({n})'
            for w, n in sorted(unknown.items()))) + ')')
    return '\n'.join(lines)


def is_command(line: str) -> bool:
    """Whether LINE asks for the vocabulary (~V followed by a text)."""
    return commands.is_vocabulary(line)


def without_command(line: str) -> str:
    """The text of a line ~V TEXT."""
    command = commands.parse(line)
    return command.argument if command is not None else line.strip()
