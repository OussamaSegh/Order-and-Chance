"""The Volume 4 preface must match the citations the proofs actually use.

Volumes 2 and 3 are published and may be named for context (the two-state switch,
PageRank, the cap-set bound), but no proof may depend on them.
"""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PREFACE = ROOT / "volume4-chance" / "chapters" / "preface.tex"
CHAPTERS = ROOT / "volume4-chance" / "chapters"
PROOF = re.compile(r"\\begin\{proof\}(.*?)\\end\{proof\}", re.S)


class TestVolume4PrefacePrerequisites(unittest.TestCase):
    def test_proof_prerequisites_are_volume_1(self):
        text = PREFACE.read_text(encoding="utf-8")
        self.assertIn(
            "every proof in this book uses only high-school mathematics, Volume~1, "
            "and what this book proves",
            text,
        )
        self.assertNotIn("Volumes~1--3.", text)

    def test_proofs_do_not_cite_volumes_2_or_3(self):
        for path in CHAPTERS.glob("*.tex"):
            text = path.read_text(encoding="utf-8")
            for proof in PROOF.findall(text):
                self.assertNotRegex(proof, r"Volumes?~[23]", path.name)


if __name__ == "__main__":
    unittest.main()
