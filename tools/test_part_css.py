"""Part colours in figures, stylesheets and the words that name them."""
import re
import unittest
from pathlib import Path

from part_css import recolour, shades

ROOT = Path(__file__).resolve().parent.parent
BOOKS = sorted((path for path in ROOT.glob('volume*') if (path / 'main.tex').is_file()),
               key=lambda path: int(re.match(r'volume(\d+)', path.name)[1]))


class PartColourTests(unittest.TestCase):
    def test_volumes_one_to_four_keep_the_written_stylesheets(self):
        for sheet in ('epub.css', 'reader.css'):
            css = (ROOT / 'tools' / sheet).read_text()
            self.assertEqual(recolour(css, 2).lower(), css.lower())

    def test_later_volumes_lose_every_coral(self):
        for sheet in ('epub.css', 'reader.css'):
            css = (ROOT / 'tools' / sheet).read_text()
            for number in (5, 7, 11, 13, 15):
                night, rule, deep = (shade.lower() for shade in shades(number))
                out = recolour(css, number).lower()
                self.assertNotIn('#ff8a78', out)
                self.assertNotIn('#a34232', out)
                for shade in (night, rule, deep):
                    self.assertIn('#' + shade, out, (sheet, number))

    def test_text_names_the_colours_that_are_printed(self):
        for book in BOOKS:
            number = int(re.match(r'volume(\d+)', book.name)[1])
            wrong = r'(?<![\\\w{:/-])(?:coral|rust)(?![\w}])' if number > 4 else r'\bdark (?:teal|violet|green)\b'
            for path in sorted(book.rglob('*.tex')):
                if path.name in ('cover-motif.tex', 'cover-lettering.tex'):
                    continue
                self.assertIsNone(re.search(wrong, path.read_text(), re.I), path)


if __name__ == '__main__':
    unittest.main()
