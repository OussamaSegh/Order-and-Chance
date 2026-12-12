"""No volume may cite an unnumbered statement by number.

A label inside theoremx, propositionx, lemmax, corollaryx, definitionx or
examplex takes whatever counter was stepped last (a section, a figure), so
"Example~\\ref{...}" prints a wrong number. Cite such statements with
"the example on page~\\pageref{...}" instead.
"""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
# Volumes 2 and 3 are fixed in a separate change, because their review
# registers must be refreshed by hand first.
PENDING = {"volume2-integers", "volume3-symmetry"}
UNNUMBERED = r"(?:theoremx|propositionx|lemmax|corollaryx|definitionx|examplex)"
LABEL = re.compile(r"\\begin\{" + UNNUMBERED + r"\}(?:\[[^\]]*\])?\s*\\label\{([^}]+)\}")
REF = re.compile(r"(?<!page)\\(?:ref|eqref|autoref|cref)\{([^}]+)\}")


class UnnumberedReferenceTest(unittest.TestCase):
    def test_no_numbered_reference_to_unnumbered_statement(self):
        problems = []
        for volume in sorted(ROOT.glob("volume*")):
            if volume.name in PENDING:
                continue
            files = sorted(volume.glob("**/*.tex"))
            labels = set()
            for path in files:
                labels.update(LABEL.findall(path.read_text(errors="ignore")))
            for path in files:
                for number, line in enumerate(path.read_text(errors="ignore").splitlines(), 1):
                    for label in REF.findall(line):
                        if label in labels:
                            problems.append(f"{path.relative_to(ROOT)}:{number}: \\ref{{{label}}}")
        self.assertEqual(problems, [])


if __name__ == "__main__":
    unittest.main()
