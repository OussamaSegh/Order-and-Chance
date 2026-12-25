"""The slashed inline fractions of common/inline-fractions.tex must not change the mathematics."""
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CASES = [
    # A denominator starting with the letter d is a product or a sum, not a differential.
    (r'\frac{d-2}{d-1}', '(d-2)/(d-1)'),
    (r'\frac{d(x,A)}{d(x,A)+d(x,B)}', 'd(x,A)/(d(x,A)+d(x,B))'),
    (r'\frac{h}{d(d-1)}', 'h/(d(d-1))'),
    (r'\frac{h}{dk}', 'h/(dk)'),
    (r'\frac{dy}{dx}=h', 'dy/dx=h'),
    # A fraction after a function name is its argument.
    (r'\log\frac{T}{2k}', 'log(T/(2k))'),
    (r'\log_2\frac{a}{b}+h', 'log2(a/b)+h'),
    (r'\log(\frac{a}{b})', 'log(a/b)'),
    (r'\log\log\frac{a}{b}', 'loglog(a/b)'),
    # One symbol needs no brackets, and a sum does not join the denominator.
    (r'\frac{a}{\pi}=h', 'a/π=h'),
    (r'\frac{a}{\Gamma(z)}=h', 'a/Γ(z)=h'),
    (r'\frac{a}{b}\sum x', '(a/b)∑x'),
    (r'\frac{a}{b}x', '(a/b)x'),
    (r'\frac{a}{b}[x]', '(a/b)[x]'),
    (r'h[\frac{a}{b}]', 'h[a/b]'),
]


@unittest.skipUnless(shutil.which('xelatex') and shutil.which('pdftotext'), 'needs XeLaTeX')
class InlineFractionTests(unittest.TestCase):
    def test_brackets(self):
        body = '\\par\n'.join(rf'\noindent Q{i}Q ${source}$ Q' for i, (source, _) in enumerate(CASES))
        with tempfile.TemporaryDirectory() as folder:
            work = Path(folder)
            (work / 'common').symlink_to(ROOT / 'common')
            (work / 'book').mkdir()
            (work / 'book' / 'main.tex').write_text(
                '\\documentclass[11pt,openany]{book}\n\\input{../common/preamble}\n'
                '\\begin{document}\n' + body + '\n\\end{document}\n', encoding='utf-8')
            subprocess.run(['xelatex', '-interaction=nonstopmode', '-halt-on-error', 'main.tex'],
                           cwd=work / 'book', check=True, capture_output=True)
            text = subprocess.run(['pdftotext', '-raw', 'main.pdf', '-'], cwd=work / 'book',
                                  check=True, capture_output=True, text=True).stdout
        import unicodedata
        text = re.sub(r'\s+', '', unicodedata.normalize('NFKC', text))
        for i, (source, printed) in enumerate(CASES):
            with self.subTest(source=source):
                found = re.search(rf'Q{i}Q(.*?)Q', text)
                self.assertIsNotNone(found)
                self.assertEqual(found.group(1).replace('−', '-').replace('Α', 'A').replace('Β', 'B').replace('Τ', 'T'), printed)


if __name__ == '__main__':
    unittest.main()
