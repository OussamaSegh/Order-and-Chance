# Volume 4 complete rewrite

Volume 4, *Chance: The Logic of Uncertainty*, rewritten in the voice of Volume 1,
following the process of the Volume 3 rewrite. The writer brief is `BRIEF.md`;
`check_unit.py` checks a chapter against the pre-rewrite base (698b8b9).

## What stayed fixed

About 120 citations in Volumes 5-15 cite Volume 4 by number. Every numbered
theorem, proposition, lemma, corollary, definition and example keeps its place,
environment and label. Numbered sections keep their count and order. Existing
exercises keep their order, label and task; new ones are appended.
`tools/cross_volume_citations.py` confirms every cross-volume citation still
names the stated fact. The one renumbering is the appendix, now lettered A
(it was B); the single outside citation (Volume 14, Chapter 12) was updated.

## Before and after

| | Before | After |
|---|---|---|
| Figures in chapters | 41 | 133 |
| Portraits | 0 | 10 |
| Unnumbered worked examples | 14 | 112 |
| Pause and think boxes | 4 | 44 |
| Why this is beautiful boxes | 0 | 15 |
| Workshops | 0 | 14 |
| Closing bridges | 0 | 14 |
| Exercises | 120 | 179 |
| Field guide | no | yes |
| Afterword | no | yes |

## Structure

Four parts: The Language of Chance (Ch. 1-3), The Laws of Uncertainty (4-7),
Chance in Motion (8-12), Chance Reveals Structure (13-14), then Appendix A
(extremal problems and Ramsey theory), the Field Guide to Chance and the
afterword *From Chance to Calculation*. The Gilmer union-closed bound moved
from its own file into the Chapter 7 workshop.

## Sign-offs

The tests in `tools/test_volume4_*.py` pin source hashes and key phrases from
earlier mathematical reviews. `refresh_pins.py` moved the hash pins to the
rewritten files; phrase pins were moved to the new wording after checking that
each justification is still in the text. These refreshes record the rewrite;
they are not a new mathematical approval.

## Clarity pass, 7 December 2026

The December 6 series review scored Volume 4 at 74, the lowest in the series,
because the measure-free foundations sat in the main line. This pass moves that
machinery into a new Appendix B, *Foundations on the Unit Interval*, and leaves
each chapter with the statement, the idea and a short plan of the proof.

- Chapter 1: the proof of the lemma on dyadic outer content (the finite-subcover
  argument) moved to B.1; the chapter keeps a proof plan and a new roof-tiles
  figure (`figures/c01-tiles.tex`).
- Chapter 6: the open-set argument behind Proposition `prop:modes`(a) is in
  Section B.2; the continuity points and grid-sum limit behind `prop:cdf` are in
  Section B.3; the proof of `prop:indepproduct` is in B.4; the finite-bit
  clipping in Theorem `thm:slln4` is in B.5; two distribution-function steps of
  `thm:inversion` are in B.6.
- Chapter 12: the cube argument (old Stage 3), the quadrant argument (Stage 7)
  and the bookkeeping after time 1 moved to B.7.
- New three-star exercises: Chapter 1 (an uncountable null set), Chapter 7
  (Shearer's shadow inequality), Chapter 8 (the biased walk), Chapter 12
  (no monotone stretch, dense local maxima), Appendix A (Erdős–Szekeres and the
  longest increasing subsequence); Appendix B has two exercises of its own.

No numbered statement, section or existing exercise moved or changed number.
Appendix A keeps its letter. Hash and inventory pins were refreshed with
`refresh_pins.py`; that records the edit, not a new mathematical sign-off.
