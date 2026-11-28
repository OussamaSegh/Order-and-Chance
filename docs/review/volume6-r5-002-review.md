# V6-R5-002 second review

Verdict: **approve**. The book line was left as committed.

Reviewed the fix at `9c726f799e13220a12afb5808155a0b9cad0ad4e`. Its parent is `8f149efcbe0e4f6ad85fc3a7ae4447116c938dfa`. The book diff is one token in `volume6-crossroads/chapters/ch12-modular.tex`: the tools line of the solution of `pb:romanoff` now cites `thm:mertens2`.

## What was checked

Both statements were read in `volume6-crossroads/chapters/ch01-mertens.tex`.

Theorem `thm:mertens1` (line 148) states, for \(x\ge 2\),
\[
\sum_{n\le x}\frac{\Lambda(n)}n=\log x+O(1),\qquad\sum_{p\le x}\frac{\log p}p=\log x+O(1).
\]
Theorem `thm:mertens2` (line 237) states that there is a constant \(M\) with
\[
\sum_{p\le x}\frac1p=\log\log x+M+O\Bigl(\frac1{\log x}\Bigr)
\]
for \(x\ge 2\). The preface says \(\log\) is the natural logarithm, so \(\exp(c\log u)=u^c\).

The Romanoff writeup at line 2550 bounds
\[
\prod_{q\le p_{J^2}}\Bigl(1+\frac5q\Bigr)\le\exp\Bigl(5\sum_{q\le p_{J^2}}\frac1q\Bigr)
\]
and says this is \(O((\log J)^5)\) by Mertens, as \(p_{J^2}=O(J^3)\). The sum in that display is a sum of reciprocal primes. That is `thm:mertens2`. Theorem `thm:mertens1` is the sum weighted by \(\log p\).

From `thm:mertens2`, with \(y=p_{J^2}\),
\[
\sum_{q\le y}\frac1q=\log\log y+M+O\Bigl(\frac1{\log y}\Bigr).
\]
The \(n\)th prime is at least \(n\), so \(y\ge J^2\). For large \(J\), \(\log\log(J^2)=\log\log J+\log 2\). The text’s upper bound \(y=O(J^3)\) gives \(\log\log y\le\log\log J+O(1)\). The term \(O(1/\log y)\) and the constant \(M\) sit in the \(O(1)\). So the sum is \(\log\log J+O(1)\), and
\[
\exp\bigl(5(\log\log J+O(1))\bigr)=O((\log J)^5).
\]
The tools line at line 2565 now names `thm:mertens2`.

The other `thm:mertens1` citations in this chapter were read at their sentences and left in place. Line 2088 uses both theorems on a sum that carries a factor \(\log p\). Line 2101 is the tools line for that argument. Line 2366 cites `thm:mertens1` for \(\sum_{p\le x}\log p\,\theta(x/p)\). Line 2374 is the tools line for that argument. Those sentences were not re-proved.

`git diff origin/main...HEAD` changes only `volume6-crossroads/chapters/ch12-modular.tex`. The changed token is `thm:mertens1` to `thm:mertens2` inside one `\ref`. No `\label` or theorem environment is in the diff. `git diff --check` on that range is clean.

## What was not checked

`./build.sh` was not run. Volume 6 was not compiled. No CI log was read. The proof of \(p_{J^2}=O(J^3)\) was not re-derived. Chapter 1 says Volume 2, Theorem 2.4 gives a matching lower bound for \(\pi(x)\); that theorem was not opened. Proposition `prop:chebyshev` in this volume was read: it gives \(\theta(x)\le x\log 4\) and \(\pi(x)=O(x/\log x)\). The sieve constants, the inequality \(g(q)\le 5/q\), the partial-summation identity, and the covering residues in parts (e) and (f) were not recomputed.

## Issue log

| Problem | Resolution |
| --- | --- |
| None. | The citation stands. The book line was not edited. |
