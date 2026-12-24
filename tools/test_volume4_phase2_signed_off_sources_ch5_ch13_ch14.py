"""Lock Chapter 5 (including geometric section), 13 and 14 mathematical signoffs.

Git object SHA-1 checks ensure a source change invalidates a previous
mathematical review rather than silently retaining a PASS. These tests
verify identity and completeness, not mathematical truth.
"""
import hashlib
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1] / "volume4-chance" / "chapters"
SOURCES = {
    "ch05-continuous.tex": (
        # Reread 2026-11-11 for the generalised-inverse identity and the
        # Box--Muller grid cover (V4-21, V4-03). Labels unchanged.
        # 2026-11-11: pb:passone and pb:stick appended. Earlier claim labels unchanged.
        # The new statements were checked in this preparation. Not an independent sign-off.
        # 2026-11-12: V1-07. The Volume 1 credit no longer says Riemann integral.
        # Labels unchanged. Not an independent sign-off of the chapter.
        # 2026-11-13: V4-03. Squares on the cutoff circles are bounded by
        # their own mesh strips. Labels unchanged. Not an independent sign-off.
        # 2026-11-20: series review V4-002, V4-014, V4-022. Labels unchanged. Not a new sign-off.
        # Second review the same day: the sector formula covers a general angle. Not a new sign-off.
        # 2026-11-27: Gaussian boundary, opening-run ties, simplex integral, and the stick. Labels unchanged. Not a new sign-off.
        # 2026-12-20: loop 35, not a new sign-off. Cross-volume pointers only (Volume 1 Chapters 3 and 8; Volume 7 Chapters 7-9). Labels unchanged.
        # 2026-12-20: loop 37, not a new sign-off. Voice: motivation opens the limit-under-the-integral section; hints for ex:tail, ex:radius, c05:ex:memory, c05:ex:disk give a first step. Labels unchanged.
        # 2026-12-20: loop 39, not a new sign-off. Reader test: common-refinement step in the Fubini proof, inner integral of the gap written out. Labels unchanged.
        # 2026-12-20: loop 47 edition-1 proof, not a new sign-off. Opening pointer corrected: Volume 1 proves a first fundamental theorem in Chapter 3 (not Chapter 8); Chapter 8 evaluates the Gaussian integral. Labels unchanged.
        "a74303558ded8a8695c122d50b3ab8cd7c75dc4a",
        "prop:densitymean prop:gausstail prop:fubini prop:polar prop:manyuniforms prop:orderpair prop:inverse thm:dct thm:boxmuller",
        "ex:counter ex:densityunique ex:tail ex:cauchy ex:gamma ex:order ex:cantor ex:usquare ex:radius pb:passone pb:stick c05:ex:memory c05:ex:disk c05:ex:bent",
    ),
    "ch05-geometric.tex": (
        # 2026-11-20: series review V4-015. Labels unchanged. Not a new sign-off.
        # Second review the same day: the axes of the four quarters have area zero. Not a new sign-off.
        # 2026-12-20: loop 33. Beauty box ends on the inscribed square, 4*sqrt(2)/pi ~ 1.80 (checked by script). Not a new sign-off.
        # 2026-12-20: loop 35, not a new sign-off. Barbier's 1860 constant-width corollary of the crossing count, and Crofton's formula in Volume 9 Chapter 11. Labels unchanged.
        # 2026-12-20: loop 39, not a new sign-off. Closing bridge: the bell curve is within about 6% for the hundred dice (was 'three decimal places'; checked by script). Labels unchanged.
        "9843615d753188fefaa635cd2b25ae30d9988fe2",
        "thm:bertrand thm:buffon",
        "",
    ),
    "ch12-method.tex": (
        # Reread 2026-11-11 for the common-face sentence in Euler's formula (V4R2-13). Labels unchanged.
        # 2026-11-11: pb:hashing appended. Earlier claim labels unchanged.
        # The new statement was checked in this preparation. Not an independent sign-off.
        # 2026-11-20: series review V4-001 and V4-020. Labels unchanged. Not a new sign-off.
        # Second review the same day: the plane-tree count is an induction on the given drawing,
        # and R(k,k)>m does not assume the least integer already exists. Not a new sign-off.
        # 2026-11-27: a face of degree 0 occurs only when there is no edge. Labels unchanged. Not a new sign-off.
        # 2026-12-20: loop 35, not a new sign-off. History (Erdos-Lovasz 1975, Spencer 1977, Ajtai-Chvatal-Newborn-Szemeredi 1982, Leighton) and a pointer to Volume 9 Ch 6; no maths change.
        # 2026-12-20: loop 37, not a new sign-off. Voice pass (three template sentences cut); hints for c13:ex:r55 and ex:crossing now give a first step. No maths change. Labels unchanged.
        # 2026-12-20: loop 39, not a new sign-off. Student reader pass: written steps (q_k ratio, E[X^2] of fixed points, t=1/p parabola), P(B)>0 in the local lemma, dependency-graph sentence split. No maths change. Labels unchanged.
        "bf121deedbf170d52a1ecbb8cdaa057d02447d51",
        "thm:erdos thm:alter thm:lll prop:second prop:euler prop:crossing",
        "ex:carowei ex:tournament ex:sumfree ex:crossing ex:propertyb ex:localcolour pb:hashing c13:ex:maxcut c13:ex:r55 c13:ex:fixed c13:ex:deletion",
    ),
    "ch14-graphs.tex": (
        # 2026-11-20: series review V4-021. Labels unchanged. Not a new sign-off.
        # Second review the same day: decoding an arbitrary word returns a tree. Not a new sign-off.
        # 2026-12-20: loop 35, not a new sign-off. History (Borchardt 1860, Cayley 1889, Pruefer 1918, Krivelevich-Sudakov 2013, Friedman 2008) and pointers to Volume 1 Ch 10, Volume 8 Ch 7, Volume 12 appendix; no maths change.
        # 2026-12-20: loop 37, not a new sign-off. Voice pass; one sentence of motivation before the exploration; hints for c14:ex:small, c14:ex:dfs, ex:trianglesecond give a first step. No maths change. Labels unchanged.
        # 2026-12-20: loop 39, not a new sign-off. Student reader pass: written steps (moment generating factor, e^a n^{1-aA}, k-th queue vertex seen by round k-1), union-bound sentence rewritten. No maths change. Labels unchanged.
        "ad134273b6d919c826b813ec40af580203759e4c",
        "thm:subcrit thm:triangles",
        "ex:connectivity ex:giant ex:trianglecount ex:susceptibility ex:criticalisolated ex:trianglesecond c14:ex:small c14:ex:monotone c14:ex:cycles c14:ex:dfs",
    ),
}
PROOFS = re.compile(r"\\begin\{(?:theorem|lemma|proposition)\}(?:\[[^\]]+\])?\s*\\label\{([^}]+)\}")
EXERCISES = re.compile(r"\\begin\{exercise\}(?:\[[^\]]+\])?\s*\\label\{([^}]+)\}")
HINTS = re.compile(r"\\begin\{hint\}\{([^}]+)\}")
SOLUTIONS = re.compile(r"\\begin\{solution\}\{([^}]+)\}")


class TestSoleValidatorCh5Ch13Ch14SignoffSourceIdentity(unittest.TestCase):
    def test_git_blob_shas_match_mathematically_checked_source(self):
        for file, (sha, _, _) in SOURCES.items():
            with self.subTest(file=file):
                data = (ROOT / file).read_bytes()
                obj = b"blob " + str(len(data)).encode() + b"\0" + data
                self.assertEqual(hashlib.sha1(obj).hexdigest(), sha)

    def test_proofs_and_all_exercise_triples_complete(self):
        for file, (_, proof_labels, exercise_labels) in SOURCES.items():
            with self.subTest(file=file):
                src = (ROOT / file).read_text(encoding="utf8")
                self.assertEqual(PROOFS.findall(src), proof_labels.split())
                for regex in (EXERCISES, HINTS, SOLUTIONS):
                    self.assertEqual(regex.findall(src), exercise_labels.split())

    def test_ch5_geometry_is_actually_part_of_the_printed_chapter(self):
        text = (ROOT / "ch05-continuous.tex").read_text(encoding="utf8")
        self.assertIn(r"\input{chapters/ch05-geometric}", text)


if __name__ == "__main__":
    unittest.main()
