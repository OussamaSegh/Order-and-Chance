"""Pagination regression: whole boxes, correct moved references, and overflow gates."""
from pathlib import Path
import hashlib
import json
import re
import shutil
import subprocess
import tempfile
import unittest

from pypdf import PdfReader
from pypdf.generic import ContentStream

from check_book_layout import check
from check_interior_style import check as check_style, part_shades


ROOT = Path(__file__).resolve().parent.parent


class DiagnosticsTest(unittest.TestCase):
    def test_display_faces_match_the_approved_covers_and_font_manifest(self):
        fonts = ROOT / 'common/fonts'
        for name in ('CormorantGaramond-SemiBold.ttf',):
            self.assertEqual((fonts / name).read_bytes(),
                             (ROOT / 'tools/assets/fonts' / name).read_bytes())
        manifest = json.loads((fonts / 'manifest.json').read_text())
        for name, expected in manifest.items():
            with self.subTest(font=name):
                self.assertEqual(hashlib.sha256((fonts / name).read_bytes()).hexdigest(), expected)

    def test_measurements_and_oversized_source_location(self):
        with tempfile.TemporaryDirectory() as directory:
            log, sizes = Path(directory) / 'book.log', Path(directory) / 'book.oclayout'
            log.write_text('All references resolved.\n')
            sizes.write_text('BOX|chapters/ch01.tex|42|200.0pt|610.68pt\n')
            self.assertEqual(check(log, sizes), (1, 200.0))
            sizes.write_text('BOX|chapters/ch01.tex|42|650.0pt|610.68pt\n')
            with self.assertRaisesRegex(ValueError, 'ch01.tex:42'):
                check(log, sizes)

    def test_overflow_and_reference_diagnostics_are_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            log, sizes = Path(directory) / 'book.log', Path(directory) / 'book.oclayout'
            sizes.write_text('BOX|chapter.tex|10|100pt|610pt\n')
            for diagnostic in [r'Overfull \vbox (1pt too high)',
                               r'Overfull \hbox (2pt too wide)',
                               'Float too large for page', 'There were undefined references',
                               'Label x multiply defined', 'Missing character: no glyph in font',
                               'LaTeX Font Warning: Font shape TU/Math/b/n undefined']:
                with self.subTest(diagnostic=diagnostic):
                    log.write_text(diagnostic)
                    with self.assertRaises(ValueError):
                        check(log, sizes)

    def test_missing_measurements_are_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            log, sizes = Path(directory) / 'book.log', Path(directory) / 'book.oclayout'
            log.write_text('Clean log')
            sizes.write_text('')
            with self.assertRaisesRegex(ValueError, 'no measured boxes'):
                check(log, sizes)


@unittest.skipUnless(shutil.which('xelatex') and shutil.which('pdftotext'),
                     'TeX and poppler are required for the pagination proof')
class TypesetPaginationTest(unittest.TestCase):
    def compile(self, directory, body, problem_book=False, passes=1):
        source = Path(directory) / 'sample.tex'
        problem_path = problem_book if problem_book not in (True, False) else None
        source.write_text(r'\documentclass[11pt]{book}' + '\n' +
                          r'\input{../common/preamble}' + '\n' +
                          (f'\\input{{../{problem_path}/pbook}}\n' if problem_path else '') +
                          r'\begin{document}' + '\n' + body + '\n' + r'\end{document}')
        for _ in range(passes):
            result = subprocess.run(['xelatex', '-interaction=nonstopmode', '-halt-on-error',
                                     '-output-directory=' + directory, str(source)],
                                    cwd=ROOT / 'volume1-first-principles',
                                    stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                    text=True, errors='replace')
            if result.returncode:
                break
        return result

    def test_teaching_boxes_paint_at_most_one_vertical_rule(self):
        # Inspect actual PDF painting, not source options: zero-width frames can
        # leave saturated underpainting that leaks through as zoom-dependent seams.
        body = r'''
\pagestyle{empty}
\begin{exercise}[$\star$]Calculate $\sum_{k=1}^n k$.\end{exercise}
\begin{reminder}A useful identity.\end{reminder}
\begin{beauty}A useful connection.\end{beauty}
\begin{think}Try a small example.\end{think}
\begin{challenge}Find another proof.\end{challenge}
'''
        with tempfile.TemporaryDirectory() as directory:
            result = self.compile(directory, body)
            self.assertEqual(result.returncode, 0, result.stdout[-3000:])
            reader = PdfReader(Path(directory) / 'sample.pdf')
            self.assertEqual(len(reader.pages), 1)
            state = {'fill': (0, 0, 0), 'stroke': (0, 0, 0), 'width': 1}
            stack, path, strokes = [], [], []
            for args, op in ContentStream(reader.pages[0].get_contents(), reader).operations:
                if op == b'q':
                    stack.append(state.copy())
                elif op == b'Q':
                    state = stack.pop()
                elif op in (b'rg', b'RG', b'g', b'G'):
                    state['fill' if op in (b'rg', b'g') else 'stroke'] = (
                        tuple(float(v) for v in args) if len(args) == 3 else (float(args[0]),) * 3)
                elif op == b'w':
                    state['width'] = float(args[0])
                elif op == b'm':
                    path = [tuple(float(v) for v in args)]
                elif op in (b'l', b'c', b're'):
                    path.append(tuple(float(v) for v in args))
                elif op in (b'f', b'f*', b'B', b'B*', b'b', b'b*'):
                    self.assertGreater(min(state['fill']), .9,
                                       'Saturated frame underpainting can expose horizontal seams')
                    path = []
                elif op == b'S':
                    self.assertEqual(len(path), 2, 'Only one straight rule is permitted per box')
                    self.assertAlmostEqual(path[0][0], path[1][0], places=3,
                                           msg='Unexpected horizontal or diagonal rule')
                    strokes.append((state['stroke'], state['width']))
                    path = []
                elif op == b'n':
                    path = []
            # Exercises have no rule. Pause and think has a 2pt bar in the part's accent; the
            # other teaching boxes have a 0.5pt grey hairline (docs/design/interior.md).
            expected = [(None, 0.5), (None, 0.5), ('FF8A78', 2), (None, 0.5)]
            self.assertEqual(len(strokes), len(expected))
            for (actual, width), (colour, points) in zip(strokes, expected):
                self.assertAlmostEqual(width, points * 72 / 72.27, places=3)
                if colour is None:
                    self.assertGreater(min(actual), .55)
                    self.assertLess(max(actual) - min(actual), .02)
                    continue
                for value, offset in zip(actual, (0, 2, 4)):
                    self.assertAlmostEqual(value, int(colour[offset:offset + 2], 16) / 255,
                                           delta=.003)
            check(Path(directory) / 'sample.log', Path(directory) / 'sample.oclayout')

    def test_contents_keep_exercises_and_index_lists_share_pages(self):
        with tempfile.TemporaryDirectory() as directory:
            result = self.compile(directory, r"""
\tableofcontents
\chapter{First}
\section{Rules}\section{Exercises}\section{Hints}\section{Solutions}
\section*{Sources and further reading}\addcontentsline{toc}{section}{Sources and further reading}
\chapter*{Index}
\begin{description}\item[alpha] one.\end{description}
\noindent People.
\begin{description}\item[Euler] two.\end{description}
\chapter*{After}
Text.
""", passes=2)
            self.assertEqual(result.returncode, 0, result.stdout[-3000:])
            pages = [page.extract_text() for page in PdfReader(Path(directory) / 'sample.pdf').pages]
            contents = next(text for text in pages if 'Contents' in text)
            self.assertIn('Exercises', contents)
            for row in ('Hints', 'Solutions', 'Sources'):
                self.assertNotIn(row, contents)
            index = next(text for text in pages if 'alpha' in text)
            self.assertIn('Euler', index)
            self.assertNotIn('Text.', index)

    def test_whole_formal_box_moves_and_reference_follows(self):
        # Formal boxes (theorem family) never split; teaching boxes may break.
        with tempfile.TemporaryDirectory() as directory:
            result = self.compile(directory, r'''
\setcounter{chapter}{1}\pagestyle{plain}
Some preceding text.\par
\vspace{0.7\textheight}
\begin{theorem}\label{thm:moved}
Opening sentence.\par
\rule{0pt}{0.25\textheight}Closing sentence.
\end{theorem}
\begin{theorem}\label{thm:next}The next statement.\end{theorem}
See Theorem~\ref{thm:moved}.
''', passes=2)
            self.assertEqual(result.returncode, 0, result.stdout[-3000:])
            aux = (Path(directory) / 'sample.aux').read_text()
            self.assertIn(r'\newlabel{thm:moved}{{1.1}{2}', aux)
            self.assertIn(r'\newlabel{thm:next}{{1.2}{2}', aux)
            pdf = str(Path(directory) / 'sample.pdf')
            second = subprocess.check_output(['pdftotext', '-f', '2', '-l', '2', pdf, '-'], text=True)
            self.assertIn('Opening sentence.', second)
            self.assertIn('Closing sentence.', second)
            self.assertIn('THEOREM 1.1', second)
            self.assertEqual(check(Path(directory) / 'sample.log',
                                   Path(directory) / 'sample.oclayout')[0], 2)

    def test_teaching_box_breaks_across_pages(self):
        with tempfile.TemporaryDirectory() as directory:
            result = self.compile(directory, r'''
\setcounter{chapter}{1}\pagestyle{plain}
Some preceding text.\par
\vspace{0.7\textheight}
\begin{exercise}[$\star$]\label{ex:broken}
''' + 'A long question that runs on for several lines of the measure. ' * 60 + r'''
\end{exercise}
''', passes=2)
            self.assertEqual(result.returncode, 0, result.stdout[-3000:])
            log = (Path(directory) / 'sample.log').read_text(errors='replace')
            self.assertNotIn('Overfull', log)
            pdf = str(Path(directory) / 'sample.pdf')
            self.assertGreaterEqual(len(PdfReader(pdf).pages), 2)

    def test_box_taller_than_the_page_stops_typesetting(self):
        with tempfile.TemporaryDirectory() as directory:
            result = self.compile(directory,
                                  r'\begin{theorem}\rule{0pt}{1.1\textheight}Too tall.\end{theorem}')
            self.assertNotEqual(result.returncode, 0)
            self.assertIn('Box exceeds the 7x10 text height', result.stdout)

    def test_solution_heading_stays_with_opening_explanation(self):
        with tempfile.TemporaryDirectory() as directory:
            result = self.compile(directory, r'''
\setcounter{chapter}{1}\pagestyle{plain}
\begin{exercise}\label{ex:solution}A question.\end{exercise}
\clearpage
Preceding text.\par
\vspace{\dimexpr\textheight-5\baselineskip\relax}
\begin{solution}{ex:solution}
\idea This opening explanation needs enough words to occupy several lines
of the final page. It describes the approach before the full argument and
must stay with the solution heading above it.
\writeup The calculation follows.
\end{solution}
''', passes=2)
            self.assertEqual(result.returncode, 0, result.stdout[-3000:])
            text = subprocess.check_output(['pdftotext', str(Path(directory) / 'sample.pdf'), '-'], text=True)
            pages = text.split('\f')
            opening = next(p for p in pages if 'SOLUTION OF EXERCISE 1.1' in p)
            self.assertIn('This opening explanation', opening)
            check(Path(directory) / 'sample.log', Path(directory) / 'sample.oclayout')

    def test_section_heading_stays_with_first_solution(self):
        with tempfile.TemporaryDirectory() as directory:
            result = self.compile(directory, r'''
\setcounter{chapter}{1}\pagestyle{plain}
\begin{exercise}\label{ex:first}A question.\end{exercise}
\clearpage
Preceding text.\par
\vspace{\dimexpr\textheight-7\baselineskip\relax}
\section*{Collected solutions}
\begin{solution}{ex:first}
\idea The first explanation must travel with its section heading. These words
fill enough of the final measure to occupy more than one line.
\writeup The calculation follows.
\end{solution}
''', passes=2)
            self.assertEqual(result.returncode, 0, result.stdout[-3000:])
            text = subprocess.check_output(['pdftotext', str(Path(directory) / 'sample.pdf'), '-'], text=True)
            page = next(p for p in text.split('\f') if 'Collected solutions' in p)
            self.assertIn('SOLUTION OF EXERCISE 1.1', page)
            self.assertIn('The first explanation', page)
            check(Path(directory) / 'sample.log', Path(directory) / 'sample.oclayout')

    def test_locally_reenabled_split_box_stops_typesetting(self):
        with tempfile.TemporaryDirectory() as directory:
            body = (r'\begin{tcolorbox}[enhanced,breakable]' + '\n' +
                    ('This paragraph must not be cut into a second frame.\\par\n' * 100) +
                    r'\end{tcolorbox}')
            result = self.compile(directory, body)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn('A framed box was split across pages', result.stdout)

    def test_colour_math_fonts_and_unicode_code_symbols(self):
        with tempfile.TemporaryDirectory() as directory:
            result = self.compile(directory, r'''
\section{Colour mathematics and $\sigma$-algebras over $\R$}
\begin{exercise}
Show that $\sum_{k=1}^n k=n(n+1)/2$; compare $\N,\Q,\R,\C$.
Also test $\int_\R f(x)\,\mathrm{d}x$, $A\otimes_\R\C$ and $x^\N$.
The vector $\boldsymbol\alpha=(\alpha_1,\ldots,\alpha_k)$ uses a bold alphabet.
The letter-pattern frieze $\textsf{VΛVΛ}$ keeps its upright Greek lambdas.
\end{exercise}
\begin{reminder}A useful identity.\end{reminder}
\begin{verbatim}
ℚ ∣ ∧ ∨ ≠ ≤ ⟨a, b⟩
\end{verbatim}
''')
            self.assertEqual(result.returncode, 0, result.stdout[-3000:])
            check(Path(directory) / 'sample.log', Path(directory) / 'sample.oclayout')
            check_style(Path(directory) / 'sample.pdf')

    def test_figure_lettering_matches_caption_and_spares_the_part_page(self):
        import fitz
        with tempfile.TemporaryDirectory() as directory:
            result = self.compile(directory, r'''
\part{The Language of Proof}
\chapter{Language}
\noindent Body $x^2$ stays in the text face.
\begin{figure}[ht]
\centering
\begin{tikzpicture}
  \node[font=\tiny] at (0,0) {ray};
  \node[font=\scriptsize] at (2.2,0) {$x^2$};
\end{tikzpicture}
\caption{The inequality $x^2>1$ holds on the ray. The second line of this caption is long enough to keep the same leading across the narrowed measure.}
\end{figure}
\begin{table}[ht]
\caption{A short list of values.}
\end{table}
After $y$.
''', passes=2)
            self.assertEqual(result.returncode, 0, result.stdout[-4000:])
            doc = fitz.open(str(Path(directory) / 'sample.pdf'))
            part = doc[0]
            # The part lockup is Cormorant, not the diagram sans.
            part_fonts = {(s['font'], round(s['size'], 1))
                          for b in part.get_text('dict')['blocks'] if b.get('type') == 0
                          for l in b['lines'] for s in l['spans']}
            self.assertIn(('CormorantGaramond-Light', 149.4), part_fonts)
            self.assertTrue(any(name.startswith('CormorantGaramond') and size > 30
                                for name, size in part_fonts))
            chapter = doc[1]
            rows = []
            for b in chapter.get_text('dict')['blocks']:
                if b.get('type') != 0:
                    continue
                for l in b['lines']:
                    for s in l['spans']:
                        rows.append((s['text'].strip(), s['font'], round(s['size'], 2)))
            def size_of(fragment, family):
                hits = [size for text, font, size in rows
                        if fragment in text and family in font]
                self.assertTrue(hits, f'{fragment} / {family} missing in {rows}')
                return hits[0]
            self.assertAlmostEqual(size_of('Body', 'EBGaramond'), 11.45, delta=0.15)
            self.assertAlmostEqual(size_of('Figure', 'FiraSans-SemiBold'), 8.75, delta=0.08)
            self.assertAlmostEqual(size_of('inequality', 'FiraSans-Book'), 8.75, delta=0.08)
            self.assertFalse(any(text == 'FIGURE' for text, _, _ in rows), rows)
            caption_spans = []
            body_x = None
            for b in chapter.get_text('dict')['blocks']:
                if b.get('type') != 0:
                    continue
                for line in b['lines']:
                    text = ''.join(s['text'] for s in line['spans'])
                    if text.startswith('Body'):
                        body_x = line['spans'][0]['bbox'][0]
                    if any('FiraSans' in s['font'] and abs(s['size'] - 8.72) < 0.2 for s in line['spans']):
                        caption_spans.append(line)
            self.assertIsNotNone(body_x)
            self.assertGreaterEqual(len(caption_spans), 2, [''.join(s['text'] for s in l['spans']) for l in caption_spans])
            inset = caption_spans[0]['spans'][0]['bbox'][0] - body_x
            self.assertAlmostEqual(inset, 0.0375 * 381.6, delta=0.4)
            gap = caption_spans[1]['spans'][0]['origin'][1] - caption_spans[0]['spans'][0]['origin'][1]
            self.assertAlmostEqual(gap, 12.0, delta=0.05)
            colours = {(s['text'].strip(), s['color']) for line in caption_spans for s in line['spans']}
            self.assertIn(('Figure', 0x151516), colours)
            self.assertTrue(any(text == '1.1' and colour == 0xA34232 for text, colour in colours), colours)
            # Table captions stay on the shared full-width label, not the figure setting.
            self.assertAlmostEqual(size_of('TABLE', 'FiraSans-Medium'), 9.96, delta=0.2)
            self.assertNotIn('FiraSans-MediumItalic', ''.join(font for _, font, _ in rows))
            # Text inside the picture is the original size, not the caption size.
            ray = [size for text, font, size in rows if text.strip() == 'ray']
            self.assertTrue(ray and all(abs(size - 6.3) < 0.25 for size in ray), ray)
            self.assertTrue(all('Fira' not in font for text, font, size in rows if text.strip() == 'ray'))
            math_sizes = sorted({size for text, font, size in rows
                                 if 'Garamond-Math' in font and '𝑥' in text})
            self.assertTrue(any(abs(size - 11.45) < 0.2 for size in math_sizes), math_sizes)
            self.assertTrue(any(abs(size - 8.37) < 0.2 for size in math_sizes), math_sizes)
            self.assertFalse(any(abs(size - 9.5) < 0.05 or abs(size - 10.46) < 0.05 for size in math_sizes), math_sizes)
            after = [size for text, font, size in rows if text.strip() in {'𝑦', 'y'} and 'Garamond-Math' in font]
            self.assertTrue(after and all(abs(size - 11.45) < 0.2 for size in after), after)

    def test_grayscale_override_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            result = self.compile(directory, r'''
\colorlet{ocPart}{black}\colorlet{ocPartDeep}{black}\colorlet{ocLink}{black}
\section*{Grayscale regression}
\begin{exercise}Calculate $\int_0^1x^2\,\mathrm{d}x$.\end{exercise}
\begin{reminder}A useful identity.\end{reminder}
''')
            self.assertEqual(result.returncode, 0, result.stdout[-3000:])
            with self.assertRaisesRegex(ValueError, 'missing colour accents'):
                check_style(Path(directory) / 'sample.pdf')

    def test_interior_part_colours_follow_the_cover_accents(self):
        interior = (ROOT / 'common/part-colors.tex').read_text()
        cover = (ROOT / 'tools/cover-colors.tex').read_text()
        accents = re.findall(r'(?:#1(<\d+)|\\else) \\ocCoverSetAccent\{(\w{6})\}', cover)
        self.assertEqual(len(accents), 6)
        self.assertEqual(re.findall(r'(?:VOLUMENUM(<\d+)|\\else) \\ocPartColours\{(\w{6})\}', interior), accents)

        def contrast(shade):
            channels = [int(shade[i:i + 2], 16) / 255 for i in (0, 2, 4)]
            linear = [c / 12.92 if c <= .03928 else ((c + .055) / 1.055) ** 2.4 for c in channels]
            return 1.05 / (.2126 * linear[0] + .7152 * linear[1] + .0722 * linear[2] + .05)
        for number in range(1, 16):
            rule, deep = part_shades(number)
            self.assertGreaterEqual(contrast(rule), 2.2, number)
            self.assertGreaterEqual(contrast(deep), 5, number)


if __name__ == '__main__':
    unittest.main()
