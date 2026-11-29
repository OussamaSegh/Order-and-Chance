# V8-R2-007 second review

Verdict: **approve**. The fix was not changed.

Reviewed the fix at `f1b93c5454a5386db89cef2d3881759a2b370a0f`. Its parent is `257b78fae7f5d35fdfb6ba1686806424cfdcc8b7`. The book diff is one citation in `volume8-analysis/chapters/ch10-tauberian.tex`, line 124.

The reviewed head is the commit that adds this note on `fix/v8-r2-007`. Its parent is the SHA above. That commit does not change the book. The book diff of the reviewed head against `257b78fae7f5d35fdfb6ba1686806424cfdcc8b7` is the citation change recorded below.

## What was checked

The parent sentence cited Volume 7, Theorem 4.19 for polynomial approximation of a continuous function on \([0,1]\). The new sentence cites Volume 7, Corollary 4.20(a). The estimate
\[
|I_t(g)-I(g)|\le 2\varepsilon+|I_t(P)-I(P)|
\]
is the same, and so is the sentence that convergence on polynomials passes to every continuous \(g\).

`volume7-spaces/main.tex` has no `\setcounter{chapter}`. After `\mainmatter` it inputs `ch01-sets.tex`, `ch02-metric.tex`, `ch03-topology.tex`, then `ch04-compact.tex`. In the book class a numbered `\chapter` steps the counter only in main matter, so `ch04-compact.tex` is Chapter 4. A search of `volume7-spaces` finds no `\setcounter{chapter}`. Volume 1’s setting of that counter to \(-1\) is in `volume1-first-principles/main.tex` and does not move Volume 7’s numbers.

Theorem, proposition, lemma, corollary, definition, and example share one counter (`common/interior-boxes.tex`). Unnumbered `theoremx` and `definitionx` environments do not step it. Exercises use a separate counter. Counting the shared counter in `volume7-spaces/chapters/ch04-compact.tex` gives twenty statements before the exercises. The nineteenth is Theorem 4.19, `thm:sw`, Stone–Weierstrass. The twentieth is Corollary 4.20, `cor:weierstrass`. The same count is what `number_volume(7)` in `tools/cross_volume_citations.py` prints.

Corollary 4.20 has three parts. Part (a), labelled Weierstrass, 1885, states that if \(K\subseteq\R^n\) is compact, every continuous \(f:K\to\R\) is a uniform limit of polynomials in the coordinates. Part (b) is the trigonometric form. Part (c) is separability of \(C([a,b])\) by polynomials with rational coefficients. The proof of (a) is the one sentence that those polynomials form a subalgebra, contain the constants, and separate points, so Theorem 4.19(a) applies. The section states that \(C(K,\R)\) carries the supremum norm.

In Karamata’s proof the test functions are bounded Borel functions on \([0,1]\). The argument first obtains \(I_t(y^k)\to I(y^k)\) for integers \(k\ge 0\), then passes to polynomials by linearity. A continuous \(g\) on that interval is a continuous real function on a compact subset of \(\R\). Corollary 4.20(a) supplies a polynomial \(P\) with \(\|g-P\|_\infty<\varepsilon\). That is the polynomial the displayed \(2\varepsilon\) estimate uses. The later continuous ramps are real as well. Part (b) and part (c) are not the fact this sentence names.

`python3 tools/cross_volume_citations.py` exited 0: cross-volume citations match 5448 numbered statements. The checker sees this sentence as Volume 7, Corollary 4.20. It checks that the number exists and has that kind. It does not check the part letter or whether the statement is the fact the sentence names. Those two points were read in the source, above.

`git diff 257b78fae7f5d35fdfb6ba1686806424cfdcc8b7 f1b93c5454a5386db89cef2d3881759a2b370a0f` changes only `volume8-analysis/chapters/ch10-tauberian.tex`: `Theorem~4.19` becomes `Corollary~4.20(a)`. `git diff --check` on that range is clean. No `\label`, caption, figure command, or theorem environment is in the diff.

## What was not checked

`./build.sh` was not run. Volume 8 and Volume 7 were not compiled. The four steps of the Stone–Weierstrass proof and the bound in Lemma 4.18 were not re-derived. The monomial limit, the value \(I(g_0)=1/\Gamma(\rho+1)\), and the squeeze across the jump of \(g_0\) were not re-derived. V8-R2-003, the same citation class in `ch04-spectral.tex`, was not reviewed. No other volume was edited.

The coordinator recorded Build books run 46216815527 on `f1b93c54`: `list`, `debs`, `build (volume8-analysis)`, and `site` success, with `publish` skipped. This note does not re-open that log. GitHub Actions on the commit that adds this note had not been read when the note was written.

## Issue log

| Problem | Resolution |
| --- | --- |
| None. | The citation stands. This note is the only addition. |
