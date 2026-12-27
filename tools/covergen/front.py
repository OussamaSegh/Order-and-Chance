"""Series front of 27 December 2026: flush-left lockup, per-volume drawing fitted to its window."""
import json
import re
from pathlib import Path

import arts
import collatz_art

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
# The drawing's window on the 6 in canvas. It lies between the head rule and the title
# with room for the press export's padding (tools/kdp_cover.py), which must not reach type.
# It is as wide as the rules. A title too long for one line at 64 pt takes two, and its
# drawing then has the lower, higher-set window of the second pair.
WINDOW_W, WINDOW_H, WINDOW_Y, MAX_SCALE = 5.0, 4.05, 4.97, 1.25
WINDOW_H_TWO, WINDOW_Y_TWO = 3.40, 5.30
# First line of each long title; the rest of the title is the second line.
TWO_LINES = {'12': 'Random', '15': 'Order and'}
TITLE_LEADING = 0.80
# Every drawing is generated centred on (3 in, 4.925 in), the middle of the former rules.
ART_Y = 4.925


def catalog():
    return json.loads((ROOT / 'common/series-catalog.json').read_text())


def part_of(number):
    for part in catalog()['parts']:
        if str(number) in part['volumes']:
            return part
    raise KeyError(number)


def trk(text, ls):
    return r'{\addfontfeatures{LetterSpace=%s}%s}' % (ls, text)


def point(x, y):
    return '(%.4fin,%.4fin)' % (x, y)


def subtitle(number):
    text = (ROOT / 'common/volume-subtitles.tex').read_text()
    body = re.search(r'occoversubtitle@%s\\endcsname\{(.*)\}' % number, text)[1]
    return ' '.join(part.strip() for part in body.split(r'\\'))


def node(color, x, y, body, anchor='base west', name=None):
    extra = (',name=%s' % name) if name else ''
    return r'\node[text=%s%s,anchor=%s,inner sep=0pt] at %s {%s};' % (
        color, extra, anchor, point(x, y), body)


def title_lines(number):
    title = catalog()['volumes'][str(number)]['title']
    first = TWO_LINES.get(str(number))
    return [title] if first is None else [first, title[len(first):].strip()]


def window(number):
    """Height and centre of the drawing's window."""
    return (WINDOW_H, WINDOW_Y) if len(title_lines(number)) == 1 else (WINDOW_H_TWO, WINDOW_Y_TWO)


def fit(motif, height_limit=WINDOW_H):
    """Scale of the drawing in its window, from the extent of its coordinates."""
    points = [(float(x), float(y)) for x, y in re.findall(r'\((-?[\d.]+)in,(-?[\d.]+)in\)', motif)]
    width = max(x for x, _ in points) - min(x for x, _ in points)
    height = max(y for _, y in points) - min(y for _, y in points)
    return round(min(MAX_SCALE, WINDOW_W / width, height_limit / height), 3)


def lettering(number, motif):
    """Rules and type, flush left on a 0.5 in margin. The drawing's fit comes first."""
    number = str(number)
    limit, centre = window(number)
    part = part_of(number)
    regular = r'\fontspec{CormorantGaramond-Regular.ttf}[Path=tools/assets/fonts/,Numbers=Lining]'
    out = ['% head-rule y=7.3600in; foot-rule y=0.8600in; title baseline y=1.7600in; shared by every volume.',
           r'\def\ocMotifScale{%.3f}\def\ocMotifCentre{%.4fin}' % (fit(motif, limit), centre)]
    out.append(node('ocCoverTitle', 0.5, 7.86, r'\fL\fontsize{9.5}{11}\selectfont %s' % trk('ORDER AND CHANCE', 30)))
    out.append(node('ocCoverSub', 0.5, 7.60, r'\fR\fontsize{11.5}{14}\selectfont\itshape\seriessubtitle'))
    out.append(node('ocCoverAccent', 5.5, 7.56, regular + r'\fontsize{46}{46}\selectfont %s' % number,
                    anchor='base east', name='tNUM'))
    out.append(r'\draw[ocCoverAccent,line width=0.6pt] %s--%s;' % (point(0.5, 7.36), point(5.5, 7.36)))
    lines = title_lines(number)
    for row, line in enumerate(lines):
        out.append(node('ocCoverTitle', 0.47, 1.76 + TITLE_LEADING * (len(lines) - 1 - row),
                        r'\adjustbox{max width=5.0in}{\fS\fontsize{64}{64}\selectfont %s}' % line, name='tT%d' % row))
    out.append(node('ocCoverSub', 0.5, 1.47,
                    r'\fR\fontsize{17.5}{21}\selectfont\itshape\parbox[t]{5.0in}{\raggedright\hyphenpenalty=10000 %s}'
                    % subtitle(number), anchor='north west', name='tSUB'))
    out.append(r'\draw[ocCoverAccent,line width=0.6pt] %s--%s;' % (point(0.5, 0.86), point(5.5, 0.86)))
    out.append(node('ocCoverTitle', 0.5, 0.52, r'\fL\fontsize{12.5}{14}\selectfont %s' % trk('ELIAS SOREL', 24)))
    out.append(node('ocCoverAccent', 5.5, 0.52,
                    r'\fB\fontsize{8.5}{10}\selectfont %s' % trk(
                        r'PART %s\quad\textperiodcentered\quad %s' % (part['roman'], part['name'].upper()), 22),
                    anchor='base east'))
    return out


def artwork(number):
    number = int(number)
    if number == 1:
        return collatz_art.art()
    scene, mode = arts.ARTS[number]()
    # Volumes 2 and 3 carry the fit used by the approved sample plates.
    # Every other volume keeps the shared full-window fit.
    return scene.to_tikz(center=mode, fill_frac=getattr(scene, 'fill_frac', 1.0))


def wrap_lines(text, limit=8000):
    """TeX refuses a line longer than its input buffer.

    Break at a space, or just after a TikZ ``--'', never inside a coordinate.
    """
    out = []
    for line in text.split('\n'):
        while len(line) > limit:
            cut = line.rfind(' ', 0, limit)
            skip = 1
            if cut <= 0:
                cut = line.rfind('--', 0, limit)
                skip = 0
                if cut <= 0:
                    raise ValueError('Cover line has no safe break')
                cut += 2
            out.append(line[:cut])
            line = line[cut + skip:]
        out.append(line)
    return '\n'.join(out)


def plates(number):
    number = str(number)
    motif = '% Generated by tools/series_cover.py. Illustration only; the lockup is cover-lettering.tex.\n'
    motif += '\n'.join(artwork(number)) + '\n'
    motif = wrap_lines(motif)
    lockup = '% Generated by tools/series_cover.py: lockup and the fit of the drawing.\n'
    lockup += '\n'.join(lettering(number, motif)) + '\n'
    return motif, wrap_lines(lockup)


def back_copy():
    """common/cover-back-copy.tex: the hook of each back cover and the list of the series."""
    hooks = json.loads((ROOT / 'common/cover-hooks.json').read_text())
    books = catalog()['volumes']
    lines = ['% Generated from common/cover-hooks.json and common/series-catalog.json by tools/series_cover.py.']
    for number, pair in hooks.items():
        lines.append('\\expandafter\\def\\csname occoverhook@%s\\endcsname{%s}' % (number, r'\\'.join(pair)))
    lines.append('\\newcommand{\\covershook}[1]{\\csname occoverhook@#1\\endcsname}')
    lines.append('\\newcommand{\\coverseriesrow}[5]{\\ifnum#1=#2 \\def\\ocrowcolour{ocCoverAccent}\\else'
                 '\\def\\ocrowcolour{ocCoverDim}\\fi')
    lines.append(' \\node[text=\\ocrowcolour,anchor=base west,inner sep=0pt] at (#3in,#4in)'
                 ' {\\fB\\fontsize{8.2}{10}\\selectfont\\makebox[1.3em][l]{#2}#5};}')
    lines.append('\\newcommand{\\coverserieslist}[1]{%')
    for column, x in enumerate((0.5, 1.70, 2.82)):
        for row in range(5):
            n = 5 * column + row + 1
            lines.append(' \\coverseriesrow{#1}{%d}{%.2f}{%.3f}{%s}%%' % (n, x, 1.18 - 0.165 * row, books[str(n)]['title']))
    lines.append('}')
    return '\n'.join(lines) + '\n'


def write_volume(number, root=ROOT):
    number = str(number)
    stem = json.loads((root / 'common/series-catalog.json').read_text())['volumes'][number]['stem']
    book = root / stem
    motif, lockup = plates(number)
    (book / 'cover-motif.tex').write_text(motif)
    (book / 'cover-lettering.tex').write_text(lockup)
    return book
