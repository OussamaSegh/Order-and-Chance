# Volume 3 complete rewrite: summary

Volume 3, *Symmetry: Groups, Rings and Fields*, rewritten to the standard of Volume 1.

## Numbers

| | Before | After |
|---|---|---|
| PDF pages | 533 | 653 |
| Chapter words | 158,656 | 197,694 |
| Figures | 22 | about 82 |
| Workshops / chapter bridges | 0 / 0 | 13 / 13 |
| Portraits | 0 | 12 (11 people) |

Every chapter 1–13 gained at least 4 figures, 3 unnumbered worked examples (`examplex`),
2 *Pause and think* boxes, a workshop section, a closing *The next question* paragraph and
3 new exercises with hints and full solutions.

## Structure

- Part I Groups (Ch. 1–5), Part II Rings and Modules (6–7), Part III Fields and Galois Theory (8–10),
  Part IV Groups as Matrices (11–13).
- Old Appendix B (*Symmetry Diagonalises*) is now Chapter 13.
- Old Appendix C is now Appendix B; Appendix A is unchanged in place.
- Old Appendix D (`paley.tex`, Hadamard matrices) is the last section of Chapter 9.
- New preface, new *Field Guide to Symmetry* in the back matter, new jacket copy, index switched to `\ref`.
- Retitled: Ch. 2 *Homomorphisms and Quotients*, Ch. 5 *Sylow's Theorems*, Ch. 12 *Quaternions and Rotations*.

## What did not change

Numbered statements, numbered sections, existing exercises and every label in Chapters 1–12
are unchanged in order and number, because other volumes cite them
(`check_unit.py` checks this against base `4ac8464`). Only the moved units renumber;
the four citations to them in Volumes 8 and 14 and the citation test were updated.

## Review apparatus

- `review/volume3-rewrite/check_volume3.py` and its two ledgers now know the new structure
  (Paley material in Chapter 9, 202 exercises).
- Per-chapter checks in `review/volume3-internal/` keep every mathematical probe; only pinned
  phrases that the rewrite reworded were updated (Ch. 7, 11, 12, App. B/C/D checks).
- The internal review registers were reconciled with `registers.py --reconcile`: evidence for
  unchanged items is kept, changed items are reopened as `pending`, and the 424 accepted
  records whose text no longer exists moved to `retired-evidence-volume3-rewrite.json`.
  The 120 whole-volume concept records are reopened (`coverage_status:
  reopened-after-volume3-rewrite`). Nothing was newly approved; the new text needs a fresh
  internal review pass.

## Mathematical errors fixed in the original

- Ch. 1: surjectivity gap in the cube-diagonals proof.
- Ch. 2: mislabelled conjugate $rsr^{-1}$.
- Ch. 3: inverse step in the Pólya proof.
- Ch. 4: a step in `prop:a4`.
- Ch. 13: cross term in the Hoffman bound; reason for vanishing in the Paley construction.
- App. A: wrong Volume 4 chapter pointer.

## Open items for the author

- Portraits for Galois, Noether, Sylow, Kronecker and Moore are missing (no source reachable); the text reads without them.
- The Paley footnote cites arXiv:2610.27175 (Egan et al., Oct 2026): verify.
- `ex:cubefaces` now asks for colourings using all 3 colours (answer 30); the 57 count moved to the workshop.
- Ch. 5 mentions without proof that $GL_2(\mathbb F_p)$ is not solvable for $p\ge5$.
- Historical dates to spot-check: Lagrange 1770–71, Cayley 1854, Cauchy 1844, Hamilton 16 Oct 1843,
  Sylow 1872, Frobenius 1878 and 1896, Moore 1893, Burnside 1897, Euler's 1748 letter.
- KDP: no upload was made; decide whether this is a second edition.

## Follow-up (same day): more figures and examples

At the author's request Volume 3 was filled out further, after comparing it with
Volume 1 (119 figures, 63 worked examples). Writers followed `BRIEF-FIGURES.md`.

- 41 new figures (3 in each of Chapters 1–13, 2 in Appendix A): 82 → 123.
- 16 new unnamed worked examples (`examplex`): 68 → 84 worked examples in all.
- PDF: 659 → 693 pages.
- Numbered statements, sections, exercises and labels are unchanged (`check_unit.py`).
- Review registers reconciled again; nothing newly approved.
