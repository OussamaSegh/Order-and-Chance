"""Volumes 1 to 3 print no ISBN: KDP assigns the paperback ISBN and adds its own barcode."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
VOLUMES = ("volume1-first-principles", "volume2-integers", "volume3-symmetry")


class NoIsbnTest(unittest.TestCase):
    def test_paperback_isbn_is_blank(self):
        for volume in VOLUMES:
            with self.subTest(volume=volume):
                source = (ROOT / volume / "main.tex").read_text(encoding="utf-8")
                found = re.findall(r"^\\renewcommand\{\\bookisbnprint\}\{([^{}]*)\}", source, re.MULTILINE)
                # Empty: no copyright-page line, and build.sh draws no barcode.
                self.assertEqual(found, [""])
                self.assertNotIn("bookisbnebook", source)

    def test_no_isbn_digits_left_in_book_sources(self):
        for volume in VOLUMES:
            for path in (ROOT / volume).glob("*.tex"):
                with self.subTest(path=path.name, volume=volume):
                    self.assertIsNone(re.search(r"97[89]\d{10}", path.read_text(encoding="utf-8")))

    def test_copyright_page_omits_an_empty_isbn(self):
        front = (ROOT / "common" / "frontmatter.tex").read_text(encoding="utf-8")
        self.assertIn(r"\ifx\bookisbnprint\oc@empty\else ISBN (paperback)", front)


if __name__ == "__main__":
    unittest.main()
