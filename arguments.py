"""Los argumentos de las ventanas (words_gui.py y words_gui_tk.py): las
palabras que se buscan al abrir, -e para buscarlas desde el idioma de los
significados, y las opciones de cada una.

No usan argparse porque una búsqueda puede empezar con un guion (-que, el
enclítico): solo las opciones largas desconocidas (--algo) son un error.
"""

from __future__ import annotations

import sys

from interface import tr


def window(argv: list[str], prog: str,
           flags: dict[str, str] | None = None
           ) -> tuple[str, bool, set[str]]:
    """The search of ARGV, whether it is to Latin (-e, --english), and the
    FLAGS given (FLAGS: each option of the program, and its help).  -h or
    --help prints the usage and ends the program (status 0); an unknown
    --option ends it with an error (status 2)."""
    flags = flags or {}
    given: set[str] = set()
    words: list[str] = []
    for arg in argv:
        if arg in ('-h', '--help'):
            print(usage(prog, flags))
            sys.exit(0)
        if arg in flags:
            given.add(arg)
        elif arg.startswith('--') and arg != '--english':
            print(f'{prog}: ' + tr('unknown option: {option}',
                                   option=arg), file=sys.stderr)
            print(usage(prog, flags), file=sys.stderr)
            sys.exit(2)
        else:
            words.append(arg)
    #  (-e solo al principio, como siempre)
    to_latin = words[:1] in (['-e'], ['--english'])
    if to_latin:
        words = words[1:]
    return ' '.join(words), to_latin, given


def usage(prog: str, flags: dict[str, str]) -> str:
    """How PROG is started: its words, -e and FLAGS."""
    lines = [tr('usage: {prog} [-e] [OPTION ...] [WORD ...]', prog=prog), '',
             '  WORD ...        ' + tr('the words to look up at the start'),
             '  -e, --english   ' + tr('look them up from the language of '
                                       'the meanings to Latin'),
             '  -h, --help      ' + tr('this help')]
    for flag, text in flags.items():
        lines.append(f'  {flag:<15} {text}')
    return '\n'.join(lines)
