# Volume 5 complete rewrite: summary

Volume 5, *Calculation*, rewritten in the voice of Volume 1 and to its standard,
following the editorial review of 3 December 2026.

## Numbers

| | Before | After | Volume 1 |
|---|---|---|---|
| Words in chapters | ~108,900 | ~142,800 | ~142,000 |
| Figures (excluding portraits) | 65 | 133 | 119 |
| Worked examples | 20 | 98 (20 numbered + 78 `examplex`) | 63 |
| Pause-and-think boxes | 27 | 62 | 39 |
| Workshops | 0 | 13 | 12 |
| *The next question* bridges | 0 (numbered summary sections) | 13 | in a closing section |
| Portraits | 12 | 17 | 31 |
| Exercises and problems | 215 | 254 | 160 |
| End matter | index, sources | appendix of problems, field guide, index, sources | field guide, credits, index |

The PDF builds at 557 pages (`./build.sh --pdf-only volume5-calculation`), with no unresolved
references and no overflowing boxes.

## Structure

- Chapter order and numbers are unchanged. Part III is renamed *Zeta, Size and Speed*.
- The 36 whole-book closing problems moved out of Chapter 13 into Appendix A,
  *Problems Across the Volume* (`closing-problems.tex`), with a new opening. Their labels are unchanged.
  The three AGM warm-ups that sat after them are back with Chapter 13's own exercises.
- Every chapter now has: a formula-hook opening, new figures, worked examples, Pause-and-think
  boxes, a `Workshop:` section, and the Volume 1 ending `What this chapter prepares` with a closing
  *The next question* paragraph (replacing the numbered `What we proved, and what comes next`).
- New preface (Volume 1 style: two questions, exact value against size), new *Field Guide to Calculation*
  in the back matter, new jacket and store copy ("every theorem but one is proved").
- `bbp-borwein.tex` gets a lead-in so it reads as Chapter 4's showcase.

## What did not change

Volumes 6–15 cite Volume 5 by number more than 300 times. Numbered statements (theorem,
proposition, lemma, corollary, definition, example), numbered content sections, existing exercises
and every label keep their order and number (`check_unit.py` checks this against base `698b8b9`).
All new examples are unnumbered `examplex`.

## Fixes found on the way

- Ch 9: Volume 3 citation for |GL_n(F_q)| pointed to Chapter 9; it is Chapter 3.
- Ch 9: "the number e is the value of e^{iz} at i" was wrong (that value is e^{-1}); rewritten.
- Ch 8: `lem:fresnel` used the second mean value lemma for a complex integrand, which gives 2√2 A^{-1/2},
  not the stated 2A^{-1/2}; replaced by an integration by parts that gives the stated bound.
- Ch 8: a loose tail bound in `ex:rw08b` made exact.
- Ch 6: the overshoot at a general jump now proves the uniform convergence it used; Weyl's proof covers
  the case b−a+2ε ≥ 1.
- Ch 10: the continuation of η in `ex:rw10c` stated correctly.
- `\tools` called without braces in several solutions; fixed.
- Audit-residue sentences removed ("is a preview", "nothing later depends on it", "the unnumbered
  proposition on the first positive zeros of cosine").

## Open items for the author

- Portraits for Laplace, Hardy and Goursat were added on 4 December 2026. Still missing: Stirling
  (no portrait of him is known) and MacMahon (Commons file not reachable; marked `% PORTRAIT:`). New portraits are copies of public-domain files already in the series
  (de Moivre, Dirichlet, Gauss by Biermann, Weierstrass, Hadamard); see `photos/CREDITS.md`.
- Ch 3 keeps the original's mention of a 2026 Zenodo preprint on the irrationality of ζ(5) and an
  Archive of Formal Proofs entry; the writers could not verify either. Confirm or cut.
- Historical dates to spot-check: Liouville's theorem (Cauchy 1844, Liouville's lectures 1847),
  Laurent 1843 / Weierstrass 1841, Chudnovsky 1976 (Γ(1/4) and π algebraically independent),
  de Moivre's *Miscellanea Analytica* 1730 and the Fibonacci formula.
- The new text needs a fresh internal review pass; no review register was approved here.
- KDP: no upload was made. Volume 5 cites unpublished Volume 4 often; publish Volume 4 first.
