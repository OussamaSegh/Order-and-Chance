"""Reject a print interior that loses the approved fonts or colour accents."""
import argparse
from pathlib import Path
import re
import subprocess

from pypdf import PdfReader

ROOT = Path(__file__).resolve().parent.parent


def part_shades(number):
    """The rule and text shades of a volume's part (common/part-colors.tex)."""
    source = (ROOT / 'common/part-colors.tex').read_text()
    rows = re.findall(r'(?:VOLUMENUM<(\d+)|\\else) \\ocPartColours\{(\w{6})\}\{(\w{6})\}\{(\w{6})\}', source)
    for limit, _, rule, deep in rows:
        if not limit or number < int(limit):
            return rule, deep
    raise ValueError(f'no part colours for volume {number}')


def check(path, number=1):
    fonts = subprocess.check_output(['pdffonts', str(path)], text=True)
    for family in ('EBGaramond-', 'Garamond-Math', 'CormorantGaramond-', 'FiraSans-'):
        if family not in fonts:
            raise ValueError(f'{path}: missing interior font family {family}')
    palette = dict(re.findall(r'\\definecolor\{([^}]+)\}\{HTML\}\{([0-9A-Fa-f]{6})\}',
                              (ROOT / 'common/design-colors.tex').read_text()))
    rule, deep = part_shades(number)
    shades = {'ocPart': rule, 'ocPartDeep': deep, 'ocBlack': palette['ocBlack']}
    wanted = {name: tuple(int(shade[i:i + 2], 16) / 255 for i in (0, 2, 4))
              for name, shade in shades.items()}
    pattern = rb'([0-9.]+)\s+([0-9.]+)\s+([0-9.]+)\s+(?:rg|RG)\b'
    found = set()
    for page in PdfReader(path).pages:
        contents = page.get_contents()
        if contents is None:
            continue
        for values in re.findall(pattern, contents.get_data()):
            rgb = tuple(float(value) for value in values)
            found.update(name for name, expected in wanted.items()
                         if all(abs(a - b) < .003 for a, b in zip(rgb, expected)))
        if found == set(wanted):
            return
    raise ValueError(f'{path}: missing colour accents: {", ".join(sorted(set(wanted) - found))}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('pdf', type=Path)
    parser.add_argument('--number', type=int, default=1)
    args = parser.parse_args()
    check(args.pdf, args.number)
    print('Interior style checked: EB Garamond text, Garamond-Math, Cormorant headings, Fira Sans labels; charcoal and part accents')
