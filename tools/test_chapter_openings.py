"""The opening italic of a chapter is rebuilt by common/chapter-opener.tex, which takes a plain line break only.

With \\\\[0.4em] the length itself was printed on the page ("[0.4em]").
"""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OPENING = re.compile(r'\\chapter\{[^\n]*\n\s*\\begin\{center\}\\itshape(.*?)\\end\{center\}', re.S)


class ChapterOpeningTests(unittest.TestCase):
    def test_line_breaks_carry_no_length(self):
        openings = 0
        for path in sorted(ROOT.glob('volume*/chapters/*.tex')):
            for opening in OPENING.finditer(path.read_text(encoding='utf-8')):
                openings += 1
                with self.subTest(chapter=str(path.relative_to(ROOT))):
                    self.assertNotRegex(opening.group(1), r'\\\\\*?\s*\[')
        self.assertGreater(openings, 100)


if __name__ == '__main__':
    unittest.main()
