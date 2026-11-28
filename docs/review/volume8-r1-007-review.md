# V8-R1-007 second review

Verdict: **approve**. The fix was not changed.

Reviewed the fix at `4991dbe450e013b5fdfad3f68cb5f8d0fdfea075`.

## What was checked

Volume 6, `lem:borel` in `volume6-crossroads/chapters/ch06-zeros.tex` is Lemma 6.5, by the shared counter in that chapter. The lemma bounds \(|h^{(k)}|\). Its proof shows \(|a_n|R^n\le 2A\) when \(h(0)=0\) and \(\operatorname{Re}h\le A\) on the circle \(|z|=R\).

On the circle of radius \(2R\) that bound is \(|a_n|(2R)^n\le 2A_R\). For \(|z|\le r<2R\),
\[
|h(z)|\le\sum_{n\ge 1}2A_R\Bigl(\frac{r}{2R}\Bigr)^n=\frac{2A_R r}{2R-r}.
\]
At \(r=3R/2\) the right side equals \(6A_R\). The Cauchy estimate on discs of radius \(R/2\) is the same displayed line as before. For \(|z|\le R\) those discs stay inside \(|w|\le 3R/2\).

The logarithm is placed on a disc \(|z|<2R+\delta\). Zeros of \(g_R\) are isolated, so some such disc avoids them. A disc is star-shaped. Proposition `prop:hsccriterion` says a star-shaped open set is homologically simply connected, and Corollary `cor:hsc` supplies a logarithm of a nowhere-zero holomorphic function on a connected set of that kind. Both statements were read in `volume8-analysis/chapters/ch09-complex.tex`. On \(|z|=4R\) each removed factor has modulus at least one, so \(|g_R|\le M(4R)\), and the maximum principle keeps that bound inside. Hence \(\operatorname{Re}h\le A_R\) on \(|z|=2R\).

The diff is that paragraph in `volume8-analysis/chapters/ch09-complex.tex`. No new theorem environment was added, so the local numbers do not move.

## What was not checked

`./build.sh` was not run. Volume 6 and Volume 8 were not compiled. GitHub Actions was not opened. The order bound \(A_R=O(R^{\rho+\eta})\) was not re-proved.

## Issue log

| Problem | Resolution |
| --- | --- |
| None. | The fix stands. This note is the only addition. |
