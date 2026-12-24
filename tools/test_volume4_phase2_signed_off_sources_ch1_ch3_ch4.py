"""Pin Volume 4 Chapters 1, 3 and 4 sole-validator mathematical audit blobs.

This is source identity/version control, not automated mathematical proof.
Changed source invalidates the prior human-style sole-validator reasoning until
the new exact blob is reread and the pin deliberately updated.
"""
import hashlib
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1] / "volume4-chance" / "chapters"
SCOPE = {
    "ch01-counting.tex": {
        # Reread 2026-11-11 for the countable-cover wording and the tail-of-ones
        # argument (V4-14), and for the named host sentence (V4-15).
        # 2026-11-11: unnumbered dyadic outer-content lemma from main, then ex:twotests and ex:secretary appended.
        # Numbered claim labels unchanged. Not an independent sign-off.
        # 2026-11-27 round 4: both tails of an either-or product are estimated, and the secretary maximum is read off the sign of g'.
# Not a new sign-off.
        # 2026-12-20: loop 35, not a new sign-off. Cross-volume pointers only (Volume 1 Chapters 1, 2, 10; Volume 2 Chapters 3-4; Volume 7 Chapter 7). Labels unchanged.
        # 2026-12-20: loop 35 (second commit), not a new sign-off. One-line plan opens the ballot proof. Labels unchanged.
        # 2026-12-20: loop 37, not a new sign-off. Voice: section motivations, ballot-proof plan reworded, three hints made into first steps. Labels unchanged.
        "sha": "5f0d898e5a665d687c64ae00097c3dd22a10c1ee",
        "claims": "prop:bits prop:subadd prop:infdigits thm:ballot".split(),
        "exercises": "ex:mybirthday ex:twochildren ex:penney ex:montyn ex:pairwise ex:aces ex:catalan ex:smallballot ex:twotests ex:secretary c01:ex:points c01:ex:eventhead c01:ex:nohh c01:ex:mirror c01:ex:nohhforever".split(),
    },
    "ch03-generating.tex": {
        # Reread 2026-11-11 for the undefined S_N and the O(log n) bridge (V4-09, V4-10).
        # 2026-11-11: pb:sicherman, pb:loaded and pb:subsetsum appended. Earlier claim labels unchanged.
        # The new statements were checked in this preparation. Not an independent sign-off.
        # 2026-12-20: loop 35, not a new sign-off. Cross-volume pointers (Volume 1 Chapters 2, 10; Volume 5 Chapter 2) and the Sicherman/Gardner/Gallian-Rusin note in a solution. Labels unchanged.
        # 2026-12-20: loop 37, not a new sign-off. Voice: colon reveal and 'Check:' cut; hints for ex:golden, ex:lotka, c03:ex:geomsons give a first step. Labels unchanged.
        "sha": "71327016f47f0feeab396da2f61966f86bfaaf91",
        "claims": "prop:pgfcoeff prop:pgfmean prop:pgfvar prop:pgfsum prop:randomsum prop:genmean thm:extinction".split(),
        "exercises": "ex:thinning ex:golden ex:lotka ex:randomsumvar ex:progeny ex:firstpassage ex:binseries ex:poissongw pb:sicherman pb:loaded pb:subsetsum c03:ex:threedice c03:ex:familysize c03:ex:geomsons c03:ex:hhh".split(),
    },
    "ch04-inequalities.tex": {
        # Reread 2026-11-11 for the countable moment-generating product (V4-12)
        # and the integer atom in the longest-run solution (V4-11).
        # Reread 2026-11-11 for removal of the unused Shannon source line (V4R2-05). Labels unchanged.
        # 2026-11-11: ex:ballsbins appended. Earlier claim labels unchanged.
        # The new statement was checked in this preparation. Not an independent sign-off.
        # 2026-12-20: loop 35, not a new sign-off. Cross-volume pointers (Volume 1 Chapter 10, Volume 3 Appendix B, Volume 7 Chapter 7, Volume 11 Chapters 2 and 7: Etemadi 1981, Cramer). Labels unchanged.
        # 2026-12-20: loop 37, not a new sign-off. Voice: two 'In words' openers cut; hints for ex:gapfill, c04:ex:bernsteinV, c04:ex:blocks give a first step. Labels unchanged.
        # 2026-12-20: loop 38, not a new sign-off. A vague 'a later volume' clause cut (the next paragraph already names Volume 11 Chapter 2). Labels unchanged.
        "sha": "0191ad1c0151fe5f8a900c70bbb814f59a15c48d",
        "claims": "lem:hoeffding thm:hoeffding thm:kolmogorov thm:bc thm:sllnbound thm:weierstrass".split(),
        "exercises": "ex:markovsharp ex:chernoffbin ex:bcfinite ex:bernstein2 ex:gapfill ex:runs ex:ballsbins c04:ex:bernsteinV c04:ex:cosh c04:ex:blocks c04:ex:capset".split(),
    },
}
PROOFS = re.compile(r"\\begin\{(?:theorem|lemma|proposition)\}(?:\[[^\]]+\])?\s*\\label\{([^}]+)\}")
EXERCISES = re.compile(r"\\begin\{exercise\}(?:\[[^\]]+\])?\s*\\label\{([^}]+)\}")
HINTS = re.compile(r"\\begin\{hint\}\{([^}]+)\}")
SOLUTIONS = re.compile(r"\\begin\{solution\}\{([^}]+)\}")


class TestSignedOffProofAndExerciseSourceIdentity(unittest.TestCase):
    def test_exact_source_git_blob_sha1(self):
        for file, contract in SCOPE.items():
            with self.subTest(file=file):
                data = (ROOT / file).read_bytes()
                payload = b"blob " + str(len(data)).encode() + b"\x00" + data
                self.assertEqual(hashlib.sha1(payload).hexdigest(), contract["sha"])

    def test_every_mathematically_audited_claim_label(self):
        for file, contract in SCOPE.items():
            with self.subTest(file=file):
                data = (ROOT / file).read_text(encoding="utf8")
                self.assertEqual(PROOFS.findall(data), contract["claims"])

    def test_all_audited_exercises_have_matching_hints_and_solutions(self):
        for file, contract in SCOPE.items():
            with self.subTest(file=file):
                data = (ROOT / file).read_text(encoding="utf8")
                for rx in (EXERCISES, HINTS, SOLUTIONS):
                    self.assertEqual(rx.findall(data), contract["exercises"])


if __name__ == "__main__":
    unittest.main()
