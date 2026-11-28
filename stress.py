"""El acento de intensidad de una forma latina: la sílaba que lleva el
acento, marcada con un acento agudo (amī́c-us, am-ā́bat, dóminus).

Es la regla de la penúltima: una palabra de dos sílabas lleva el acento
en la primera; una más larga, en la penúltima si esta es pesada (una vocal
larga, un diptongo o una vocal ante dos consonantes, salvo muda más
líquida) y si no en la antepenúltima.  Como en Collatinus (Ch::accentue),
el acento se marca sobre la vocal.  La cantidad sale de las marcas de
quantities.xml y de inflections.xml: donde la de la penúltima no se
conoce (una raíz sin marcas, o una de las desinencias cuya cantidad
depende de la palabra), no se marca nada, antes que adivinar.
"""

from __future__ import annotations

import unicodedata

ACUTE = '́'
SHORT = 'aeiouy'
LONG = 'āēīōūȳ'
VOWELS = SHORT + LONG
DIPHTHONGS = ('ae', 'au', 'oe')
#  Una muda ante una líquida no cierra la sílaba (té-ne-brae)
STOPS = 'bcdgptf'
LIQUIDS = 'lr'
#  Las desinencias cuya cantidad depende de la palabra (véase el README,
#  "The long vowels"): su penúltima no se conoce
UNSURE_ENDINGS = ('imur', 'ei')


def _nuclei(w: str) -> list[tuple[int, int]]:
    """The vowels of the syllables of W (lower case): (start, length) of
    each, a diphthong being one of length 2.  u after q, and after g
    before a vowel, is a consonant, and so is i at the start before a
    vowel, or between two vowels."""
    out = []
    i = 0
    n = len(w)
    while i < n:
        c = w[i]
        if c not in VOWELS:
            i += 1
            continue
        #  (un espacio fuera de la palabra: '' estaría «en» toda cadena)
        prev = w[i - 1] if i else ' '
        nxt = w[i + 1] if i + 1 < n else ' '
        if c in 'uū' and (prev == 'q' or (prev == 'g' and nxt in VOWELS
                                          and i > 1)):
            i += 1
            continue
        if c == 'i' and nxt in VOWELS and (i == 0 or prev in VOWELS):
            i += 1
            continue
        if w[i:i + 2] in DIPHTHONGS and not (i + 2 < n and w[i + 2] in
                                             VOWELS):
            out.append((i, 2))
            i += 2
            continue
        out.append((i, 1))
        i += 1
    return out


def _consonants(between: str) -> int:
    """How many consonants close a syllable, of those BETWEEN two vowels:
    x and z count as two, h nothing, qu, ch, ph and th as one, and a stop
    before a liquid as one."""
    s = between.replace('h', '').replace('qu', 'q')
    count = 0
    for c in s:
        count += 2 if c in 'xz' else 1
    if len(s) >= 2 and s[-2] in STOPS and s[-1] in LIQUIDS:
        count -= 1
    if s.startswith('i') and count:     # (i entre vocales: maior, maiior)
        count += 1
    return count


def stressed_vowel(stem: str, ending: str, stem_known: bool,
                   ending_unsure: bool = False) -> int | None:
    """Where the stressed vowel is in STEM + ENDING (both with their long
    vowels marked), or None if the word has one syllable or the length of
    its penult is not known (STEM_KNOWN: whether the stem's long vowels
    are known; ENDING_UNSURE: whether the ending's are not)."""
    w = unicodedata.normalize('NFC', (stem + ending).lower())
    nuclei = _nuclei(w)
    if len(nuclei) < 2:
        return None
    if len(nuclei) == 2:
        return nuclei[0][0]
    start, length = nuclei[-2]
    after = nuclei[-1][0]
    heavy = length == 2 or w[start] in LONG or \
        _consonants(w[start + length:after]) >= 2
    if not heavy:
        in_stem = start < len(stem)
        if (in_stem and not stem_known) or (not in_stem and ending_unsure):
            return None
    return start if heavy else nuclei[-3][0]


def mark(stem: str, ending: str, at: int) -> tuple[str, str]:
    """STEM and ENDING with an acute on the vowel at AT (counted in
    STEM + ENDING)."""
    if at < len(stem):
        return stem[:at + 1] + ACUTE + stem[at + 1:], ending
    at -= len(stem)
    return stem, ending[:at + 1] + ACUTE + ending[at + 1:]
