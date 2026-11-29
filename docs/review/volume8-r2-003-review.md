# V8-R2-003 second review

Verdict: **approve**. The fix was not changed.

Reviewed the fix at `ff991e0a847780d28e8f0222009b3285f275cd07`. The reviewed head is the commit that adds this file on `fix/v8-r2-003`. Its parent is that fix, and the book text is unchanged.

## What was checked

The sentence is the continuous-extension step of Theorem `thm:funcalc` in `volume8-analysis/chapters/ch04-spectral.tex`. Polynomial restrictions are dense in \(C(\sigma(T))\), by the compact-subset Weierstrass theorem applied to the real and imaginary parts.

Volume 7 prints Chapter 4 from `volume7-spaces/chapters/ch04-compact.tex`. Theorem, proposition, lemma, corollary, definition, and example share one counter. The numbering in `tools/cross_volume_citations.py` assigns Theorem 4.19 to `thm:sw` and Corollary 4.20 to `cor:weierstrass`. There is no Theorem 4.20 and no Corollary 4.19.

Theorem 4.19 is Stone--Weierstrass. Part (a) says that a real subalgebra of \(C(K,\R)\) which contains the constants and separates points is dense. Part (b) is the complex form, and it requires stability under conjugation.

Corollary 4.20(a) is the polynomial statement. If \(K\subseteq\R^n\) is compact, every continuous \(f:K\to\R\) is a uniform limit of polynomials in the coordinates. Part (a) of the proof records that those polynomials form a subalgebra, contain the constants, and separate points.

The spectrum of a bounded operator is compact by Theorem `thm:spectrum` in `volume8-analysis/chapters/ch03-operators.tex`, which is read before this chapter. For bounded self-adjoint \(T\), Proposition `prop:saspec` places \(\sigma(T)\) in a closed real interval. The real and imaginary parts are then real continuous functions on a compact subset of \(\R\), so Corollary 4.20(a) supplies the polynomials. Sums of those real polynomials with coefficients \(1\) and \(i\) are the complex polynomials already used in the norm identity.

The book diff against `257b78fae7f5d35fdfb6ba1686806424cfdcc8b7` is that one citation, from Theorem 4.19 to Corollary 4.20(a), in commit `ff991e0a847780d28e8f0222009b3285f275cd07`. `git diff --check` on that range is clean. The book diff has no `\label`, `\caption`, `\fig`, or new environment. `python3 tools/cross_volume_citations.py` exits 0: cross-volume citations match 5448 numbered statements. That script checks that the number exists and has the right kind. The match of the statement to this sentence is the reading above.

Volume 8 already separates the two results in `ch02-hilbert.tex`: Corollary 4.20(a) for polynomial density of the Legendre basis, and Theorem 4.19(b) for Stone--Weierstrass on the torus. This sentence follows the polynomial citation.

## What was not checked

`./build.sh` was not run. Volume 7 and Volume 8 were not compiled. The pre-review Actions run 46216810363 was not opened. The coordinator recorded that run on `ff991e0a` as `list`, `debs`, `build (volume8-analysis)`, and `site` success, with `publish` skipped. The proofs of Stone--Weierstrass, of Gelfand's theorem past the compactness sentence, and of the polynomial norm identity were not re-derived. The sentence at `ch10-tauberian.tex:124` still cites Theorem 4.19. That line is V8-R2-007, a separate pull request, and this review did not judge it.

## Issue log

| Problem | Resolution |
| --- | --- |
| None. | The fix stands. This note is the only addition. |
