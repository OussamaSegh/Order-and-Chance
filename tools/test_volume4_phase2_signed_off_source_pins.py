"""Pin sole-validator mathematical signoffs to *exact* source git-blob SHAs.

A later edit to a signed-off chapter must cause these tests to fail until the
claim-level mathematical review is deliberately repeated on the new blob.
These are integrity guards, NOT theorem provers. Other chapters are not passed.
"""
from hashlib import sha1
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1] / "volume4-chance" / "chapters"
PINS = {
    "ch02-discrete.tex": {
        # Reread 2026-11-11 for the finite-additivity derivation (V4R2-02). Labels unchanged.
        # 2026-11-11: pb:goodman and pb:samecycle appended. Earlier claim labels unchanged.
        # The new statements were checked in this preparation. Not an independent sign-off.
        # 2026-11-11: Goodman part (b) denominator corrected from 6 to 8. Not an independent sign-off.
        # 2026-11-20: series review V4-012 and V4-013. Labels unchanged. Not a new sign-off.
        # 2026-11-27: the geometric second moment is divided by 1-r. Labels unchanged. Not a new sign-off.
        # 2026-12-19: loop 20. Workshop proves both halves of 'one swap per inversion'; exact birthday wait 24.6 added. Labels unchanged. Not a new sign-off.
        # 2026-12-20: loop 35, not a new sign-off. Cross-volume pointers (Volume 1 Chapters 8-10, Volume 3 Chapter 4, Volume 11 Chapter 12) and Goncharov's 1942/1944 papers. Labels unchanged.
        # 2026-12-20: loop 37, not a new sign-off. Voice: motivation for countable laws, template phrases cut, hints for ex:records, ex:factorial, c02:ex:poissonmode give a first step, key line added to two solutions. Labels unchanged.
        # 2026-12-20: loop 39, not a new sign-off. Reader test: purpose of the base-r digits, the h=-x step, the integrand bound, the gap step, an H_n reminder and the ratio bound written out. Labels unchanged.
        "sha": "d34deaf73d8330d4b8776a6e0ee69c447cd5e7a4",
        "claims": "thm:poissonlimit prop:fixedpoisson prop:cycles thm:coupon lem:geovar prop:couponvar prop:empty".split(),
        "exercises": "ex:records ex:fixedvar ex:quicksort ex:factorial ex:reservoir ex:prisoners ex:birthdaywait ex:twopoisson pb:goodman pb:samecycle c02:ex:sixfaces c02:ex:poissonmode c02:ex:runs c02:ex:half".split(),
    },
    "ch07-entropy.tex": {
        # Writer repair 2026-11-11: the deepest sibling is named a leaf (V4R2-17). Labels unchanged. Not an independent sign-off.
        # 2026-11-11: ex:mcmillan appended. Earlier claim labels unchanged.
        # 2026-11-20: series review V4-019. Labels unchanged. Not a new sign-off.
        # 2026-12-20: loop 35, not a new sign-off. Kraft's 1949 thesis and McMillan 1956 told in two sentences; relative entropy linked to Chapter 4's Chernoff exponent and Volume 11 Chapter 7 (Sanov); Chebyshev from Volume 1 Chapter 10. Labels unchanged.
        # 2026-12-20: loop 37, not a new sign-off. Voice pass ('In words' cut) and fuller hints for ex:entropymax, c07:ex:kldiv; no maths change. Labels unchanged.
        # 2026-12-20: loop 39, not a new sign-off. Reader test: strong-law remark spelled out, Huffman optimum existence and induction step split, dF/dt shown in the product lemma. No statement changed. Labels unchanged.
        "sha": "29b421975740d0f824e3fd46bedc0c896f70bf58",
        "claims": "prop:gibbs thm:aep thm:kraft thm:shannon prop:chain thm:kl thm:mutual thm:huffman".split(),
        "exercises": "ex:entropymax ex:prefixoptimal ex:entropychain ex:entropyproduct ex:ambiguouscode ex:typicalcount ex:mcmillan c07:ex:typicalheads c07:ex:huffman5 c07:ex:kldiv c07:ex:binombound c07:ex:shearer".split(),
    },
    "extremal.tex": {
        # Reread 2026-11-11: the appendix states that it is lettered B (V4-17).
        # Reread 2026-11-11 for the van der Waerden wording and the k=1 family (V4R2-11, V4R2-12). Labels unchanged.
        # 2026-11-11: ex:wlower appended. Earlier claim labels unchanged.
        # The new statement was checked in this preparation. Not an independent sign-off.
        # 2026-11-20: series review V4-011. Labels unchanged. Not a new sign-off.
        # 2026-11-27: W(k,2) is an integer, so it jumps past floor(x). Labels unchanged. Not a new sign-off.
        # 2026-12-19: loop 20. Move 1 of Turan's proof now concludes d_C >= d_D (was <=); sunflower
        # example gives the exact threshold 7 for s=2, k=3 (checked by script). Labels unchanged. Not a new sign-off.
        # 2026-12-20: loop 33. Colour-focusing example (5,6 red, 1,4 blue, focus 7), plan before van der Waerden,
        # triangle chance "at least one time in seven" (ch14 floor 1/7). Labels unchanged. Not a new sign-off.
        # 2026-12-20: loop 34. Opening of the van der Waerden proof reworded (no maths change). Labels unchanged. Not a new sign-off.
        # 2026-12-20: loop 35, not a new sign-off. History (Turan 1940-41, Ramsey 1930, Erdos-Turan 1936) and pointers to Volume 3 Ch 13, Volume 11 Ch 10, Volume 14 Ch 12-13; no maths change.
        # 2026-12-20: loop 37, not a new sign-off. Hints for ex:r33, ex:turanedges and cA:ex:erdosszekeres(b) give a first step; one template sentence cut. No maths change. Labels unchanged.
        # 2026-12-20: loop 39, not a new sign-off. Student reader pass: twin-class degree reminder, D=eN named, focus bound written as last term plus difference. No maths change. Labels unchanged.
        "sha": "9218b7df6903efcd0c029ea6ec3e5b21fea9d021",
        "claims": "thm:turan thm:ramsey thm:schur thm:sunflower thm:ekr thm:vdw3 thm:vdw".split(),
        "exercises": "ex:r33 ex:turanedges ex:ekrsharp ex:schurtwo ex:ekrcomplement ex:wlower cA:ex:r34 cA:ex:binom cA:ex:erdosszekeres".split(),
    },
}
PROOFS = re.compile(r"\\begin\{(?:theorem|lemma|proposition)\}(?:\[[^\]]+\])?\s*\\label\{([^}]+)\}")
EXERCISES = re.compile(r"\\begin\{exercise\}(?:\[[^\]]+\])?\s*\\label\{([^}]+)\}")
HINTS = re.compile(r"\\begin\{hint\}\{([^}]+)\}")
SOLUTIONS = re.compile(r"\\begin\{solution\}\{([^}]+)\}")


class TestExactSoleValidatorSignoffPins(unittest.TestCase):
    def test_three_source_blobs_still_equal_checked_git_shas(self):
        for filename, record in PINS.items():
            with self.subTest(filename=filename):
                data = (ROOT / filename).read_bytes()
                payload = b"blob " + str(len(data)).encode("ascii") + b"\0" + data
                self.assertEqual(sha1(payload).hexdigest(), record["sha"])

    def test_all_checked_proof_label_inventories_remain_exact(self):
        for filename, record in PINS.items():
            with self.subTest(filename=filename):
                text = (ROOT / filename).read_text(encoding="utf-8")
                self.assertEqual(PROOFS.findall(text), record["claims"])

    def test_each_signed_off_exercise_still_has_exact_hint_and_solution(self):
        for filename, record in PINS.items():
            with self.subTest(filename=filename):
                text = (ROOT / filename).read_text(encoding="utf-8")
                expected = record["exercises"]
                self.assertEqual(EXERCISES.findall(text), expected)
                self.assertEqual(HINTS.findall(text), expected)
                self.assertEqual(SOLUTIONS.findall(text), expected)


if __name__ == "__main__":
    unittest.main()
