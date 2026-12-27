"""Set the accent of a volume's EPUB and reader stylesheet from common/part-colors.tex.

The stylesheets are written in the coral of Volumes 1-4. Their three uses of colour are
the rule shade, the text shade and, on dark screens, the bright cover accent.
"""
import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def shades(number):
    """(night, rule, deep) of a volume, as six-digit hexadecimal strings."""
    source = (ROOT / 'common/part-colors.tex').read_text()
    rows = re.findall(r'(?:VOLUMENUM<(\d+)|\\else) \\ocPartColours\{(\w{6})\}\{(\w{6})\}\{(\w{6})\}', source)
    for limit, night, rule, deep in rows:
        if not limit or number < int(limit):
            return night, rule, deep
    raise ValueError(f'no part colours for volume {number}')


def recolour(css, number):
    night, rule, deep = (f'#{shade.lower()}' for shade in shades(number))
    lines, dark = [], False
    for line in css.split('\n'):
        # Dark rules are the media block of either sheet and the reader's data-theme rule.
        if 'prefers-color-scheme: dark' in line or 'data-theme="dark"' in line:
            dark = True
        lines.append(re.sub('#a34232', deep, re.sub('#ff8a78', night if dark else rule, line, flags=re.I), flags=re.I))
        if dark and line.startswith('}'):
            dark = False
    return '\n'.join(lines)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('--number', type=int, required=True)
    args = parser.parse_args()
    args.output.write_text(recolour(args.source.read_text(), args.number))
