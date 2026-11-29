# V8-R2-004 second review

Verdict: **approve**. The fix was not changed.

Reviewed the book change at `0e4330ed98c17c45d4adb2240a0a6571543c5cdc`. This note is the only later commit on `fix/v8-r2-004`. The reviewed head is that later commit. Its parent is the SHA above, and the only change from that parent is this file.

## What was checked

Volume 7 leaves the chapter counter at the book-class start, so the first chapter in `\mainmatter` is Chapter 1. The order is sets, metric spaces, topological spaces, compactness, Baire, the Jordan curve theorem, measures, the Lebesgue integral, products, and then \(L^p\). Jordan is `volume7-spaces/chapters/jordan.tex`, and `ch09-lp.tex` is Chapter 10. Theorem, proposition, lemma, corollary, definition, and example share one counter. In that chapter the statements through the mollifier theorem are:

- Lemma 10.1, Young's inequality, `lem:young`
- Theorem 10.2, Hölder, `thm:holder`
- Theorem 10.3, Minkowski, `thm:minkowski`
- Theorem 10.4, Riesz–Fischer, `thm:rieszfischer`
- Theorem 10.5, Jensen, `thm:jensen`
- Proposition 10.6, `prop:simpledense`
- Theorem 10.7, `thm:ccdense`
- Proposition 10.8, continuity of translation, `prop:translation`
- Proposition 10.9, `prop:convolution`
- Theorem 10.10, approximate identities, `thm:approxid`
- Theorem 10.11, `thm:smoothdense`

The same numbering is what `python3 tools/cross_volume_citations.py` assigns. The index lists approximate identities as Theorem 10.10. Exercise 10.11 is `ex:v7c10c` on the exercise counter. The sentence cites a theorem.

Theorem 10.10 says that \(\|f*\varphi_t-f\|_p\to 0\) for \(1\le p<\infty\), and that a bounded measurable \(f\) satisfies \(f*\varphi_t(x)\to f(x)\) at continuity points, uniformly on every set of uniform continuity. Theorem 10.11 says that if \(f\in L^p(\R^d)\) for \(1\le p\le\infty\) and \(\varphi\) is a mollifier, then \(f*\varphi_t\) is \(C^\infty\) and \(\partial^\alpha(f*\varphi_t)=f*\partial^\alpha\varphi_t\). For \(p<\infty\) it also says that \(C_c^\infty(\R^d)\) is dense in \(L^p(\R^d)\). The proof begins with the support fact: the support of \(\varphi_t\) is the ball of radius \(t\). The paragraph before the theorem builds \(\varphi(x)=c\,\theta(1-|x|^2)\), nonnegative, of integral one, and supported in the closed unit ball.

The cutoff uses that smoothness. The indicator of a bounded neighbourhood, extended by zero, lies in every \(L^p\), so the convolution is \(C^\infty\). Where the ball of radius \(t\) lies inside the neighbourhood, the integrand is the mollifier and the integral equals \(1\). Where the ball misses the neighbourhood, the integrand is \(0\). A bounded neighbourhood of the compact set \(K\) that sits inside the open set \(\Omega\), followed by a smaller radius, gives the value \(1\) near \(K\) and the value \(0\) outside \(\Omega\), with compact support in \(\Omega\). The bounds \(0\le\chi\le 1\) stay, because the mollifier is a probability density and the indicator lies between \(0\) and \(1\).

The diff from `257b78fae7f5d35fdfb6ba1686806424cfdcc8b7` to `0e4330ed98c17c45d4adb2240a0a6571543c5cdc` is one sentence in `volume8-analysis/chapters/ch06-distributions.tex`. `git diff --check` on that range is clean. The diff has no `\label`, `\caption`, `\fig`, `\begin`, or figure command. No theorem number moves. The existence claim, the mollification of the indicator, and the \(C^N\) norm on the next line remain.

Lines 46 and 110 are unchanged. Line 46 cites Theorem 10.10 for \(L^1\) convergence, which is part (a) at \(p=1\). Line 110 cites Theorem 10.10(b) for uniform convergence of the derivatives of a test function. Those derivatives are bounded and uniformly continuous.

`python3 tools/cross_volume_citations.py` exited 0 on this book text: cross-volume citations match 5448 numbered statements. The checker does not test whether an existing number is the fact the sentence names. The comparison above is that test.

## What was not checked

`./build.sh` was not run. Volume 8 was not compiled, and Volume 7 was not compiled. Differentiation under the integral in the proof of Theorem 10.11, through Theorem `thm:parameter`, was not re-derived. GitHub Actions on the commit that adds this note had not been opened when the note was written. The coordinator recorded Build books run 46216813063 on `0e4330ed98c17c45d4adb2240a0a6571543c5cdc`: `list`, `debs`, `build (volume8-analysis)`, and `site` success; `publish` skipped. That log was not opened.

## Issue log

| Problem | Resolution |
| --- | --- |
| None. | The fix stands. This note is the only addition. |
