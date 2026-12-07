"""Every volume's KDP description and keywords must pass KDP's limits, and kdp.html must offer each field."""
from pathlib import Path
import importlib.util
import re
import tempfile
import unittest

import listing
from public_names import filename

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("book_site_kdp", Path(__file__).with_name("site.py"))
site = importlib.util.module_from_spec(spec)
spec.loader.exec_module(site)


class KdpListingTest(unittest.TestCase):
    def test_every_volume_has_a_kdp_ready_listing(self):
        volumes = sorted(p.parent for p in ROOT.glob("volume*/main.tex"))
        self.assertEqual(len(volumes), 15)
        for volume in volumes:
            with self.subTest(volume=volume.name):
                f = listing.fields(volume)
                self.assertEqual(f["source"], "kdp.md")
                self.assertEqual(len(f["keywords"]), 7)
                self.assertEqual(len(set(k.lower() for k in f["keywords"])), 7)
                self.assertTrue(f["description"].startswith("<p>"))
                self.assertNotIn("<", f["description_text"])
                self.assertIn("Order and Chance", f["description_text"])
                self.assertNotRegex(f["description_text"], r"\w\.[A-Z]")

    def test_problems_are_reported(self):
        problems = listing.check_description("<p>**Bold** in \\(p\\)<div>x</div> a bestseller</p>")
        self.assertTrue(any("<div>" in p for p in problems))
        self.assertTrue(any("Markdown or LaTeX" in p for p in problems))
        self.assertTrue(any("prohibited" in p for p in problems))
        self.assertTrue(listing.check_description("<p><b>open</p>"))
        self.assertFalse(listing.check_description("<p>subgroups of free groups are free</p>"))
        self.assertTrue(listing.check_keywords(["x" * 51]))
        self.assertTrue(listing.check_keywords(["free download of a book"]))

    def test_plain_text_keeps_paragraphs_and_bullets(self):
        text = listing.description_text("<p><b>Bold.</b> Then <i>this</i>.</p><ul><li>One</li>\n<li>Two</li></ul>")
        self.assertEqual(text, "Bold. Then this.\n\n• One\n• Two")

    def test_kdp_page_has_a_copy_button_for_every_field(self):
        with tempfile.TemporaryDirectory() as directory:
            dist, out = Path(directory) / "dist", Path(directory) / "site"
            dist.mkdir()
            for volume in ("volume1-first-principles", "volume3-symmetry"):
                (dist / filename(volume, "pdf", ROOT)).write_bytes(b"fixture")
            site.main(str(dist), str(out))
            page = (out / "kdp.html").read_text(encoding="utf-8")
            index = (out / "index.html").read_text(encoding="utf-8")
        self.assertIn('href="kdp.html#volume-3"', index)
        self.assertEqual(page.count('class="book"'), 2)
        for field in ("title", "subtitle", "series", "number", "author", "description", "description-text",
                      *[f"keyword{i}" for i in range(1, 8)]):
            self.assertIn(f'data-source="v3-{field}"', page)
            self.assertEqual(len(re.findall(f'id="v3-{field}"', page)), 1)
        self.assertIn("Elias Sorel", page)


if __name__ == "__main__":
    unittest.main()
