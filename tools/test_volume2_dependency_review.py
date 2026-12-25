"""A changed forward use cannot silently inherit an editorial exception."""

import copy
import importlib.util
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('volume2_dependencies', ROOT/'review/volume2-independent/check_dependencies.py')
checks = importlib.util.module_from_spec(spec)
spec.loader.exec_module(checks)


class DependencyReviewChecks(unittest.TestCase):
    def setUp(self):
        self.data = checks.inventory()
        self.review = json.loads(checks.REVIEW.read_text())

    def test_actual_complete_reference_set_has_current_manual_explanations(self):
        result = checks.check(self.data, self.review)
        # 322 = 319 plus three backward citations in the Fermat-factor solution:
        # the order proposition twice, and the congruences chapter once.
        # The scored-read corrections add four citations: the valuation paragraph
        # points forward to Exercise 1.3, the Lucas solution cites Exercise ex:n2n,
        # and the continued-fraction examples cite Proposition 9.1 twice.
        # Forward uses: 86 = 85 plus that Exercise 1.3 pointer.
        # The Volume 2 sequential-review fixes add the backward citations named in
        # the proofs and one forward outlook, from the Diophantine beauty paragraph
        # to Theorem thm:six. The second review derives the continued-fraction
        # two-step identity from Proposition 9.1 instead of citing the lemma the
        # exercise is proving, which removes one reference. The counts are 342
        # references and 87 forward uses.
        # The new arithmetic handoff adds one backward citation to congruences.
        # Round 2 cites lem:cfexistence, prop:t1-charbound and thm:circle,
        # and drops the repeated citations in the old continued-fraction
        # solution. The net change is six references. Forward uses stay 87.
        # Round 3 cites thm:six four times from ex:zsqrt5, its hint and its
        # solution. Those point backward at the theorem already proved.
        # Forward uses stay 87.
        # The 2026-12-03 editorial pass trims the chapter openings. The preface
        # names Chapter ch:divisibility (one new forward navigation pointer).
        # The congruences and characters openings cite ch:divisibility and
        # ch:functions, and the primitive-roots opening drops one citation.
        # The counts are 355 references and 88 forward uses.
        # The 2026-12-04 figures pass adds 46 figures with pointer sentences
        # (each written just before its figure, so a forward use) and two
        # pointers to chapter exercises: 406 references, 136 forward uses.
        # The 2026-12-06 Volume 1-style rewrite adds workshops, bridges, 80
        # figures and 41 exercises. Every new forward use was reread in context
        # (review/volume2-v1-style/forward-reference-review-2026-12-06.json):
        # 588 references, 237 forward uses. The portrait captions add one
        # backward pointer (Eisenstein to ch:reciprocity): 589 references.
        # Loop 2 (same day) adds figure pointers for five unreferenced figures
        # and other backward citations: 597 references, 242 forward uses.
        # The 2026-12-06 series-review fixes rewrite the field guide's worked
        # investigation, which cites ch:primes, prop:order, thm:wilson and
        # ch:gaussian (all backward from the back matter): 601 references.
        # Moving the Euclid squares figure after the slowest-pair example (layout fix)
        # makes its in-text mention one more reviewed forward use: 243.
        # Round 2 points seven exercise notes at their sections (Bertrand twice,
        # lifting, chord, factoring, Vieta, the boundary series), all backward: 608.
        # The 2026-12-23 review names four mixed exercises in the last chapter's
        # closing note, all forward, and adds one backward pointer: 613 and 247.
        # Round 2 (2026-12-24) adds signposts at the head of the exercises: 657 and 270; round 3 more: 665 and 276; round 5: 669 and 279.
        self.assertEqual(result['references'], 669)
        self.assertEqual(result['reviewed_forward_uses'], 279)
        self.assertIn('no automatic', result['scope'])

    def test_new_removed_or_changed_forward_reference_requires_review(self):
        edge = copy.deepcopy(self.data['reference_edges'][0])
        edge['target'] = 'an-unreviewed-forward-application'
        self.data['reference_edges'].append(edge)
        with self.assertRaisesRegex(ValueError, 'stale'):
            checks.check(self.data, self.review)
        self.data['reference_edges'].pop()
        for mutation in ('context_sha256', 'target'):
            review = copy.deepcopy(self.review)
            review['edge_reviews'][0][mutation] = 'changed'
            with self.assertRaisesRegex(ValueError, 'stale'):
                checks.check(self.data, review)
        self.review['edge_reviews'].pop()
        with self.assertRaisesRegex(ValueError, 'stale'):
            checks.check(self.data, self.review)

    def test_no_unexplained_exception_or_forward_premise_can_pass(self):
        for key, value in [('reason', ''), ('role', 'premise')]:
            review = copy.deepcopy(self.review)
            review['edge_reviews'][0][key] = value
            with self.assertRaises(ValueError):
                checks.check(self.data, review)


if __name__ == '__main__':
    unittest.main()
