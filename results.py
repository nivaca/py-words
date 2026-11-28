"""Lo que el análisis encuentra para una palabra, y cómo se ordenan,
recortan y agrupan los hallazgos para mostrarlos.

Un `Parse` es una forma de una palabra: un tema, una terminación y lo que
forman.  El analizador devuelve objetos `Found`: formas halladas juntas,
con las *marcas* de cómo se hallaron (un prefijo, sufijo o enclítico en
la palabra, o un truco como un cambio de grafía o una forma sincopada),
que se muestran antes de ellas.
"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass, field, replace
from enum import IntEnum, auto

from model import (Pos, Number, Gender, Tense, Voice, Mood, Age,
                    Freq, Decl, VerbKind, Form, Inflection, Entry, Unique,
                    Prefix, Suffix, Tackon, NO_INFLECTION)
from settings import Settings
from forms import principal_parts, describe_part


class Origin(IntEnum):
    """Where a parse comes from (in this order: findings are listed by
    origin, the last first)."""
    NONE = auto()
    ADDON = auto()      # un prefijo, sufijo o tackon (una marca)
    TRICK = auto()      # un cambio de grafía, dos palabras ... (una marca)
    SYNCOPE = auto()    # a syncopated form (a mark)
    ROMAN = auto()      # un numeral romano
    COMPOUND = auto()   # a compound with esse, or an adverb made from an ADJ
    GENERAL = auto()    # el diccionario general
    SPECIAL = auto()    # el diccionario especial
    UNIQUE = auto()     # an irregular form


TRICK_ORIGINS = (Origin.TRICK, Origin.SYNCOPE, Origin.COMPOUND)
AFFIX_POS = (Pos.TACKON, Pos.PREFIX, Pos.SUFFIX)

Source = Entry | Unique | Prefix | Suffix | Tackon | None


@dataclass(frozen=True, slots=True)
class Parse:
    stem: str                       # o, en la marca de un truco, su etiqueta
    infl: Inflection
    origin: Origin
    source: Source = None

    @property
    def form(self) -> Form:
        return self.infl.form

    @property
    def id(self) -> int:
        return self.source.id if self.source is not None else 0

    @property
    def entry(self) -> Entry | None:
        return self.source if isinstance(self.source, Entry) else None

    @property
    def meaning(self) -> str:
        if isinstance(self.source, (Entry, Unique)):
            return self.source.meaning
        return ''


def from_dictionary(origin: Origin) -> bool:
    return origin in (Origin.GENERAL, Origin.SPECIAL)


def mark(addon: Prefix | Suffix | Tackon) -> Parse:
    """The mark of an affix found on a word."""
    pos = {Prefix: Pos.PREFIX, Suffix: Pos.SUFFIX,
           Tackon: Pos.TACKON}[type(addon)]
    return Parse(addon.fix, Inflection(Form(pos)), Origin.ADDON, addon)


def trick_mark(label: str, origin: Origin = Origin.TRICK) -> Parse:
    """The mark of a trick needed to find a word."""
    return Parse(label, NO_INFLECTION, origin)


@dataclass(frozen=True, slots=True)
class Found:
    """Forms of a word found together, and the marks (affixes, tricks) of
    how they were found, shown before them."""
    parses: tuple[Parse, ...]
    marks: tuple[Parse, ...] = ()


def found(parses) -> list[Found]:
    """PARSES as findings (none if there are none)."""
    parses = tuple(parses)
    return [Found(parses)] if parses else []


def marked(m: Parse, findings: list[Found]) -> list[Found]:
    """FINDINGS, found with the mark M (it goes before their own)."""
    if not findings:
        return [Found((), (m,))]
    first, *rest = findings
    return [Found(first.parses, (m,) + first.marks)] + rest


def chain(*parts: list[Found]) -> list[Found]:
    """The findings of PARTS, one after the other.  Forms without marks of
    their own join the finding before them, and marks without forms the
    finding after them, as they are shown."""
    out: list[Found] = []
    for part in parts:
        for f in part:
            if not f.parses and not f.marks:
                continue
            if out and not f.marks:
                out[-1] = Found(out[-1].parses + f.parses, out[-1].marks)
            elif out and not out[-1].parses:
                out[-1] = Found(f.parses, out[-1].marks + f.marks)
            else:
                out.append(f)
    return out


def parses_of(findings: list[Found]) -> list[Parse]:
    """The forms of FINDINGS, without the marks."""
    return [p for f in findings for p in f.parses]


def shown(findings: list[Found]) -> list[Parse]:
    """Marks and forms, in the order they are shown."""
    return [p for f in findings for p in f.marks + f.parses]


@dataclass(slots=True)
class Reading:
    """Forms of one word: a dictionary entry, an irregular form, an affix
    or a trick, with the stems and endings that make them."""
    origin: Origin
    source: Source
    forms: list[Parse] = field(default_factory=list)

    @property
    def pos(self) -> Pos:
        return self.forms[0].form.pos


@dataclass(slots=True)
class WordResult:
    word: str
    readings: list[Reading] = field(default_factory=list)
    #  Las explicaciones de los trucos, por origen (varios trucos de la
    #  misma clase comparten la última explicación, como en el programa
    #  original)
    notes: dict[Origin, str] = field(default_factory=dict)
    trimmed: bool = False

    @property
    def unknown(self) -> bool:
        return not self.readings


# ---------------------------------------------------------------------------
#  Orden y recorte

_DIC_STEMS = ('dic', 'duc', 'fac', 'fer')


def allowed(p: Parse, settings: Settings) -> bool:
    """Whether a parse from the dictionary is a possible word."""
    if not from_dictionary(p.origin):
        return True
    f = p.form
    ok = True
    if f.pos == Pos.V:
        kind = p.source.part.kind if p.source.part.pos == Pos.V else None
        if f.decl == Decl(3, 1) and f.tvm == (Tense.PRES, Voice.ACTIVE,
                                               Mood.IMP) \
                and f.person == 2 and f.number == Number.S \
                and not p.infl.ending:
            # dic, duc, fac, fer: the only short imperatives
            ok = p.stem[-3:] in _DIC_STEMS
        if f.mood == Mood.IMP and not (
                (f.tense == Tense.PRES and f.person == 2) or
                (f.tense == Tense.FUT and f.person in (2, 3))):
            ok = False
        if kind == VerbKind.IMPERS and f.person != 3:
            ok = False
        if kind == VerbKind.DEP:
            if f.voice == Voice.ACTIVE and f.mood == Mood.INF and \
                    f.tense == Tense.FUT:
                ok = True
            elif f.voice == Voice.ACTIVE and \
                    Mood.IND <= f.mood <= Mood.INF:
                ok = False
        if kind == VerbKind.SEMIDEP and Mood.IND <= f.mood <= Mood.IMP and (
                (f.voice == Voice.PASSIVE and
                 Tense.PRES <= f.tense <= Tense.FUT) or
                (f.voice == Voice.ACTIVE and
                 Tense.PERF <= f.tense <= Tense.FUTP)):
            ok = False
    return ok


def _is_qu_pronoun(f: Form) -> bool:
    return f.pos == Pos.PRON and f.decl.which == 1


def _order(p: Parse, score: dict[int, float] | None = None) -> tuple:
    """Dictionary parses come entry by entry, the most usual entry first
    when SCORE says how usual each is ({entry id: score}); within an
    entry, by form.  The qu- pronouns (qui, quis ...) are ordered by the
    kind of their entry (relative, interrogative ...)."""
    f = p.form
    if _is_qu_pronoun(f) and p.entry is not None:
        form_key = (Pos.PRON, (int(p.entry.part.kind or 0),))
    else:
        form_key = f.order()
    #  (los pronombres en qu- conservan su orden por clase)
    usual = -score.get(p.id, 0.0) if score and not _is_qu_pronoun(f) \
        else 0.0
    #  (entre dos igual de usuales, la de mejor código de frecuencia)
    freq = int(p.entry.codes.freq or Freq.D) \
        if score and p.entry is not None else 0
    return (-p.origin, usual, freq, p.id, form_key, p.meaning,
            len(p.infl.ending), f.order())


def _sort_and_trim(block: list[Parse], settings: Settings, all_caps: bool,
                   followed_by_period: bool,
                   score: dict[int, float] | None = None
                   ) -> (list[Parse], bool):
    block = sorted(block, key=lambda p: _order(p, score))
    if not settings.trim_output:
        return block, False
    entries = [p for p in block if from_dictionary(p.origin)]

    def not_only(test_infl, test_entry):
        return any(test_infl(p.infl) and test_entry(p.entry.codes)
                   for p in entries)
    not_only_archaic = not_only(
        lambda i: i.age == Age.X or i.age > Age.A,
        lambda c: c.age == Age.X or c.age > Age.A)
    not_only_medieval = not_only(
        lambda i: i.age == Age.X or i.age < Age.F,
        lambda c: c.age == Age.X or c.age < Age.F)
    not_only_uncommon = not_only(
        lambda i: i.freq == Freq.X or i.freq < Freq.C,
        lambda c: c.freq == Freq.X or c.freq < Freq.D)
    has_abbreviation = any(p.form.pos == Pos.N and p.form.decl == Decl(9, 8)
                           for p in entries)
    abbreviation = Form(Pos.N, Decl(9, 8), gender=Gender.M)

    def keep(p: Parse) -> bool:
        if not allowed(p, settings):
            return False
        if not_only_archaic and p.infl.age == Age.A:
            return False
        if not_only_medieval and settings.trim_medieval and \
                p.infl.age >= Age.F:
            return False
        if not_only_uncommon and p.infl.freq >= Freq.C:
            return False
        if has_abbreviation and all_caps and followed_by_period:
            # "M." is an abbreviation, not the Roman numeral
            return p.form.pos == Pos.N and (
                p.form == abbreviation or len(p.stem) != 1 or
                p.stem[0] not in 'ACDLM')
        return True
    kept = [p for p in block if keep(p)]
    return kept, len(kept) < len(block)


def sweep(findings: list[Found], settings: Settings, all_caps=False,
          followed_by_period=False,
          scores: Callable[[tuple[Parse, ...]], dict[int, float]] | None
          = None) -> tuple[list[Found], bool]:
    """Orders the forms of each finding (the most usual entries first, if
    SCORES gives how usual the entries of some forms are) and removes
    unlikely and repeated ones; a finding left with no forms goes, marks
    and all.  Returns the findings and whether any form was trimmed."""
    out: list[Found] = []
    trimmed = False
    for f in findings:
        kept, cut = _sort_and_trim(list(f.parses), settings, all_caps,
                                   followed_by_period,
                                   scores(f.parses) if scores else None)
        trimmed = trimmed or cut
        if f.parses and not kept:
            continue
        out.append(Found(tuple(_for_display(p) for p in _once(kept)),
                         tuple(_for_display(p) for p in f.marks)))
    return out, trimmed


def _once(parses: list[Parse]) -> list[Parse]:
    """PARSES without a form repeated just after itself (the same form of
    the same entry); tricks' forms are kept."""
    out: list[Parse] = []
    for p in parses:
        prev = out[-1] if out else None
        if prev is not None and p.origin not in TRICK_ORIGINS and (
                p == prev or (p.form == prev.form and p.id == prev.id)):
            continue
        out.append(p)
    return out


def _for_display(p: Parse) -> Parse:
    """The qu- pronouns are shown as PRON 1 0; verbs of conjugation 3 4
    (audio-like 3rd) as 4 1."""
    f = p.form
    if _is_qu_pronoun(f) and f.decl.var != 0:
        f = replace(f, decl=Decl(1, 0))
    elif f.pos == Pos.V and f.decl == Decl(3, 4):
        f = replace(f, decl=Decl(4, 1))
    else:
        return p
    return replace(p, infl=replace(p.infl, form=f))


# ---------------------------------------------------------------------------
#  Grouping

NOMINAL = (Pos.N, Pos.PRON, Pos.PACK, Pos.ADJ, Pos.NUM)
VERBAL = (Pos.V, Pos.VPAR, Pos.SUPINE)


def _entry_key(p: Parse) -> tuple | None:
    """What makes P's dictionary entry the same as another's in the
    results: what they show (its dictionary form, grammar, codes and
    meaning), not its id, since WORDS has some words twice, and a pronoun
    such as qui once for each gender and number, with stems and declensions
    that the results do not show; and an irregular form, once for each
    form it can be.  None for anything else."""
    if p.origin == Origin.UNIQUE and isinstance(p.source, Unique):
        u = p.source            # (eadem: una por cada caso que puede ser)
        return (p.origin, u.word, u.form.pos, str(u.codes), u.meaning)
    e = p.entry
    if e is None or not from_dictionary(p.origin):
        return None
    return (p.origin, principal_parts(e), describe_part(e.part),
            str(e.codes), e.meaning, p.form.pos in VERBAL)


def group(findings: list[Found]) -> list[Reading]:
    """Gathers the forms of the same entry and part of speech, as they are
    shown, into readings; each mark is a reading of its own.  A compound
    with esse joins the reading of its participle.  The forms of a
    dictionary entry found together (in the same finding, under the same
    marks) make one reading, even when other entries come between them
    (quae: qui and quis, in the feminine singular and in the plural)."""
    readings: list[Reading] = []
    current: Reading | None = None
    #  Las lecturas de entradas del diccionario en este hallazgo, por
    #  entrada
    by_entry: dict[tuple, Reading] = {}
    finding = -1
    for n, p in ((n, p) for n, f in enumerate(findings)
                 for p in f.marks + f.parses):
        if n != finding:
            finding, by_entry = n, {}
        pos = p.form.pos
        same = current is not None and current.pos == pos and \
            current.origin != Origin.UNIQUE and p.origin != Origin.UNIQUE
        if same and pos in NOMINAL and p.origin != Origin.ROMAN and \
                p.id == current.forms[0].id:
            current.forms.append(p)
            continue
        # (a verb's forms and its participles and supines: one entry)
        if current is not None and pos in VERBAL and \
                current.pos in VERBAL and \
                Origin.UNIQUE not in (current.origin, p.origin) and \
                p.id == current.forms[0].id:
            current.forms.append(p)
            continue
        if p.origin == Origin.COMPOUND and pos in VERBAL and \
                current is not None and current.pos in VERBAL:
            current.forms.append(p)
            continue
        key = _entry_key(p)
        if key in by_entry:
            current = by_entry[key]
            current.forms.append(p)
            continue
        current = Reading(p.origin, p.source, [p])
        readings.append(current)
        if key is not None:
            by_entry[key] = current
    return readings
