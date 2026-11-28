"""El etiquetador: elige, entre las lecturas de cada palabra de una frase,
la que mejor cuadra con las de las palabras vecinas, y la pone primero.

Es el etiquetador de Collatinus (Tagueur, de Philippe Verkerk), escrito
de nuevo en Python a partir de su descripción (NOTES_Tagger.md) y de su
código, que solo se leyó.  Cada lectura tiene una etiqueta (usage.tag:
n31, el acusativo singular de un sustantivo).  Una palabra da a cada una
de sus etiquetas una probabilidad, la de usage.py fuera de contexto; y
las sucesiones de tres etiquetas que contó el LASLA (data/frequencies.xml)
dicen cuál sigue mejor a las dos anteriores.  La frase se recorre de
izquierda a derecha: para cada par final de etiquetas se guarda la
sucesión más probable (un Viterbi), y al final queda la mejor.  Como en
Collatinus, el peso de una etiqueta tras un par es su probabilidad por
(4 × las veces que el LASLA vio el trío + 1), repartido entre las
etiquetas de la palabra; las palabras desconocidas no cuentan, y un
enclítico (-que, -ne, -ve, est, -cum) añade su propia etiqueta.
"""

from __future__ import annotations

import math
import re
from collections import defaultdict

from model import Pos, Case
from results import Reading, WordResult, AFFIX_POS
from usage import Usage, tag

SENTENCE = 'snt'
#  Las etiquetas de los enclíticos en Collatinus
#  (u por v: -ve es ue)
ENCLITIC_TAGS = {'que': 'ce ', 'ue': 'ce ', 'ne': 'de ', 'est': 'v11',
                 'cum': 're '}
#  Cuánto pesan, al mezclarlas, las cuentas de tres etiquetas, de dos y de
#  una
LAMBDAS = (0.6, 0.3, 0.1)
#  Las puntuaciones que terminan una frase
STRONG = '.;:!?'


def is_mark(reading: Reading) -> bool:
    """Whether READING is the line of an affix or a trick, not a word."""
    return reading.pos in AFFIX_POS or reading.pos == Pos.X


def has_tag(reading: Reading, t: str) -> bool:
    return not is_mark(reading) and any(tag(p.form) == t
                                        for p in reading.forms)


def sentence_ends(text: str) -> list[bool]:
    """For each word of TEXT (as analyzer.split_line finds them, in plain
    letters), whether a sentence ends after it: a word followed by . ; :
    ! or ?, but not a short capitalized word with a period, which is an
    abbreviation (M., Cn., Kal.)."""
    out = []
    for m in re.finditer(r'[A-Za-z]+\.?', text):
        w = m.group()
        rest = text[m.end():].lstrip()
        end = rest[:1] in STRONG and rest[:1] != ''
        if w.endswith('.'):
            end = not (w[0].isupper() and len(w) <= 4)
        out.append(end)
    return out


class Tagger:
    """Chooses the readings of the words of a sentence in their context."""

    def __init__(self, usage: Usage, sequences: dict[tuple[str, ...], int]):
        self.usage = usage
        self.sequences = sequences
        #  lo que vale una forma irregular (no tiene entrada que contar):
        #  lo de una entrada muy frecuente
        self.irregular = max(usage.usual.values(), default=1)
        self._pairs = self._singles = self._starts = None
        self._total = 1

    def __bool__(self) -> bool:
        return bool(self.sequences) and bool(self.usage)

    def word_tags(self, result: WordResult) -> tuple[dict[str, float],
                                                     str | None]:
        """The tags of RESULT, each with how probable it is out of context
        (they add up to 1), and the tag of its enclitic, if it has one."""
        scores: dict[str, float] = defaultdict(float)
        seen = set()
        enclitic = None
        for reading in result.readings:
            if reading.pos == Pos.TACKON and enclitic is None and \
                    reading.source is not None:
                fix = getattr(reading.source, 'fix', '').lower()
                enclitic = ENCLITIC_TAGS.get(
                    fix.replace('-', '').replace('v', 'u'))
            if is_mark(reading):
                continue
            for p in reading.forms:
                t = tag(p.form)
                if t is None or (p.id, t) in seen:
                    continue
                seen.add((p.id, t))
                e = p.entry
                uses = self.usage.entry_uses(e) if e is not None \
                    else self.irregular
                scores[t] += uses * self.usage.share(t)
        total = sum(scores.values())
        if not total:
            return {}, enclitic
        return {t: s / total for t, s in scores.items()}, enclitic

    def count(self, *tags: str) -> int:
        return self.sequences.get(tags, 0)

    def _counts(self):
        """The counts of pairs and of single tags, from those of the
        sequences (made the first time they are needed)."""
        if self._pairs is None:
            pairs: dict[tuple[str, str], int] = defaultdict(int)
            singles: dict[str, int] = defaultdict(int)
            for seq, n in self.sequences.items():
                if len(seq) == 3:
                    pairs[seq[1:]] += n
                    singles[seq[2]] += n
                else:
                    pairs[seq] += n
            self._pairs, self._singles = pairs, singles
            self._total = sum(singles.values()) or 1
            #  lo que suman los tríos y los pares que empiezan igual
            starts: dict[tuple[str, ...], int] = defaultdict(int)
            for seq, n in self.sequences.items():
                starts[seq[:-1]] += n
            for pair, n in pairs.items():
                starts[('*', pair[0])] += n
            self._starts = starts
        return self._pairs, self._singles

    def transition(self, before: tuple[str, ...], t: str) -> float:
        """How probable tag T is after the tags BEFORE (one or two):
        the counts of three tags, of two and of one, mixed."""
        pairs, singles = self._counts()
        p1 = (singles.get(t, 0) + 1) / (self._total + len(singles) + 1)
        last = before[-1]
        below = self._starts.get(('*', last), 0)
        p2 = pairs.get((last, t), 0) / below if below else p1
        if len(before) == 2:
            below = self._starts.get(before, 0)
            p3 = self.count(*before, t) / below if below else p2
        else:
            p3 = p2
        return LAMBDAS[0] * p3 + LAMBDAS[1] * p2 + LAMBDAS[2] * p1

    def emission(self, t: str, p: float) -> float:
        """How well a word fits tag T, if P is how probable T is for it
        out of context: P divided by how frequent T is in general."""
        _, singles = self._counts()
        prior = (singles.get(t, 0) + 1) / (self._total + 1)
        return p / prior

    def best(self, sentence: list[WordResult]) -> list[str | None]:
        """The tag chosen for each word of SENTENCE (None for a word
        that is unknown, or has nothing to choose): the most probable
        sequence of tags (Viterbi), from the start of the sentence to its
        end."""
        words = [self.word_tags(r) for r in sentence]
        #  {las dos últimas etiquetas: (log de la probabilidad, elegidas)}
        states: dict[tuple[str, ...], tuple[float, list]] = {
            (SENTENCE,): (0.0, [])}
        for n, (probs, enclitic) in enumerate(words):
            if not probs:
                continue
            new: dict[tuple[str, ...], tuple[float, list]] = {}
            for state, (score, path) in states.items():
                for t, p in probs.items():
                    q = score + math.log(self.transition(state, t)) + \
                        math.log(self.emission(t, p))
                    nxt = (state[-1], t)
                    if enclitic:
                        q += math.log(self.transition(nxt, enclitic))
                        nxt = (t, enclitic)
                    if nxt not in new or q > new[nxt][0]:
                        new[nxt] = (q, path + [(n, t)])
            states = new
        if len(states) < 2 and not any(p for _, p in states.values()):
            return [None] * len(sentence)
        _, path = max(((score + math.log(self.transition(state, SENTENCE)),
                        path) for state, (score, path) in states.items()),
                      key=lambda v: v[0])
        chosen: list[str | None] = [None] * len(sentence)
        for n, t in path:
            chosen[n] = t
        return chosen

    def apply(self, results: list[WordResult],
              ends: list[bool]) -> list[WordResult]:
        """RESULTS (the words of a line, ENDS saying after which a
        sentence ends) with the readings of each word that fit its
        sentence first; the rest keep their order."""
        out = []
        start = 0
        for i in range(len(results)):
            if i == len(results) - 1 or (i < len(ends) and ends[i]):
                sentence = results[start:i + 1]
                if len(sentence) > 1:
                    tags = self.best(sentence)
                    for k, (r, t) in enumerate(zip(sentence, tags)):
                        after = next((x for x in tags[k + 1:] if x), None)
                        out.append(reorder(r, t, case_of(t, after)))
                else:
                    out.extend(sentence)
                start = i + 1
        return out


def case_of(t: str | None, after: str | None) -> Case | None:
    """The case that a preposition (tag T) takes, if the word after it
    (tag AFTER) has one that a preposition can take."""
    if t != 'r  ' or after is None or after[0] not in 'napmw':
        return None
    return {'3': Case.ACC, '6': Case.ABL}.get(after[1])


def reorder(result: WordResult, t: str | None,
            case: Case | None = None) -> WordResult:
    """RESULT with the readings that have tag T first, within each run of
    readings between two marks (a mark stays before what it found); for
    a preposition, those of CASE first among them."""
    if t is None:
        return result

    def key(r: Reading) -> tuple:
        right_case = case is not None and any(
            p.form.case == case for p in r.forms)
        return (not has_tag(r, t), not right_case)
    readings = result.readings
    out: list[Reading] = []
    run: list[Reading] = []
    for r in readings + [None]:
        if r is None or is_mark(r):
            out += sorted(run, key=key)
            run = []
            if r is not None:
                out.append(r)
        else:
            run.append(r)
    if out == readings:
        return result
    return WordResult(result.word, out, result.notes, result.trimmed)
