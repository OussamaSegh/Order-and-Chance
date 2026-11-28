# V6-R4-001 second review

Verdict: **approve**. The book lines were left as committed.

Reviewed the fix at `1a4db2f9d467bc0cfcc8c530d2d4101ffe2d1bda`. Its parent is `b8f3437d9bb38a4d1ada58ab04ba6890962fd9db`. The book diff is three citation targets in `volume6-crossroads/chapters/ch12-modular.tex`.

## What was checked

In `volume6-crossroads/chapters/ch01-mertens.tex`, `\label{thm:mertens2}` (line 237) states that there is a constant \(M\) with
\[
\sum_{p\le x}\frac1p=\log\log x+M+O\Bigl(\frac1{\log x}\Bigr),
\]
namely \(M=0.2614972128\ldots\), the Meissel--Mertens constant. `\label{thm:mertens3}` (line 285) states
\[
\prod_{p\le x}\Bigl(1-\frac1p\Bigr)=\frac{e^{-\gamma}}{\log x}\Bigl(1+O\Bigl(\frac1{\log x}\Bigr)\Bigr),
\]
with \(e^{-\gamma}=0.5614\ldots\). The constant \(M\) is carried by `thm:mertens2`. The constant \(e^{-\gamma}\) is carried by `thm:mertens3`.

The three edited lines now name `thm:mertens2`.

- Line 971, problem `pb:shifted` (b), calls \(M=0.26149\ldots\) the constant in that theorem. Those digits are the opening of \(0.2614972128\ldots\).
- Line 2509, the solution of (b), uses \(\frac1{q-1}=\frac1q+\frac1{q(q-1)}\) and writes \(\sum_{q\le y}\frac1{q-1}=\log\log y+M+\sum_q\frac1{q(q-1)}+o(1)\). The sum of reciprocal primes is `thm:mertens2`. The difference \(\frac1{q(q-1)}\) is the general term of a convergent series, so its tail is \(o(1)\) and the full sum belongs in the formula.
- Line 2528, the tools line of that solution, names `thm:mertens2`. Parts (c) and (d) call the sum from (b). The write-up does not use the product.

The addition printed on line 2510 was checked: \(0.261497+0.773157=1.034654\).

A search of `volume6-crossroads` for the strings `thm:mertens2` and `thm:mertens3` found 35 and 21 occurrences. All of them are in `chapters/*.tex`. One of each is the label in `ch01-mertens.tex`. The other 34 and 20 were read with the sentence that contains them. Each `thm:mertens2` occurrence is a sum of reciprocal primes, the constant \(M\), or an index anchor for that theorem (the Meissel--Mertens constant, and Mertens 1874 at Theorem 1.5). Each `thm:mertens3` occurrence is the product, the constant \(e^{-\gamma}\), the function \(h\) from that proof, or the index anchor for Mertens 1874 at Theorem 1.6. The two `thm:mertens3` citations that remain in `ch12-modular.tex`, at lines 1560 and 1567, bound \(\prod_{p<y}(1-1/p)\).

`git show` of `1a4db2f9d467bc0cfcc8c530d2d4101ffe2d1bda` changes only `volume6-crossroads/chapters/ch12-modular.tex`. The three changed tokens are `thm:mertens3` to `thm:mertens2`. No `\label`, counter, or theorem environment is in the diff. `git diff --check` on that range is clean. The labels `thm:mertens1`, `thm:mertens2`, and `thm:mertens3` each occur once, on lines 148, 237, and 285 of `ch01-mertens.tex`.

## What was not checked

`./build.sh` was not run. Volume 6 was not compiled, so the printed theorem numbers 1.5 and 1.6 were not regenerated. No CI log was read. The series printed as \(0.773157\) was not recomputed. Lindeberg's theorem was not re-checked. The counts in part (e) of `pb:shifted` were not recomputed. Citations of `thm:mertens1` were left outside this pass.

## Issue log

| Problem | Resolution |
| --- | --- |
| None. | The three citations stand. The book line was not edited. |
