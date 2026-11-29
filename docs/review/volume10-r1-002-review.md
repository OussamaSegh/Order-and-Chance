# V10-R1-002 second review

Verdict: **approve**. The fix was not changed.

Reviewed the fix at `ff702091a58f931c6b8774dc99614b6be27d775d`. Its parent is `00c1695fe63887d81af681e2c11d33ab0520c63b`. This note does not change that book text. It is the only file added after that commit.

## What was checked

The diff against the parent is one sentence in `volume10-abstraction/chapters/ch05-dedekind.tex`, line 217, the sentence after Example `\label{ex:sixtwice}`. `git diff --check` on that range is clean. No other path changes.

`volume10-abstraction/main.tex` inputs, in the main matter, `ch01-categories`, `linear-ch10-tensors`, `ch02-tensors`, `ch03-noetherian`, `ch04-localisation`, and `ch05-dedekind`. Each file opens with `\chapter`. So `ch04-localisation` is Chapter 5 and `ch05-dedekind` is Chapter 6. Theorem, proposition, lemma, corollary, definition, and example share one counter. In Chapter 5, `\label{cor:dimintegral}` is statement 17: an integral extension \(A\subseteq B\) has \(\dim B=\dim A\). `\label{thm:dimpoly}` is statement 20. In Chapter 6, `\label{ex:sixtwice}` is statement 8, so the environment is Example 6.8.

Example 6.8 still says that \(R=\mathbb Z[\sqrt{-5}]\) is Dedekind, and it still displays
\[
2R=\mathfrak p^2,\quad 3R=\mathfrak q\bar{\mathfrak q},\quad (1+\sqrt{-5})R=\mathfrak p\mathfrak q,\quad (1-\sqrt{-5})R=\mathfrak p\bar{\mathfrak q}.
\]
The norm obstruction and the normality argument modulo 4 are the parent text. Expanding the products still gives the four identities: \(\mathfrak p^2\) contains \(2\) and lies in \(2R\); \(\mathfrak q\bar{\mathfrak q}\) contains \(3\) and lies in \(3R\); \(\mathfrak p\mathfrak q\) contains \(1+\sqrt{-5}\) and lies in that principal ideal; conjugation fixes \(\mathfrak p\) and swaps the two prime factors of \(3\). A principal generator of \(\mathfrak p\) would have norm dividing both \(4\) and \(6\), hence \(1\) or \(2\), and \(a^2+5b^2=2\) has no integer solution. The same bound rules out norm \(3\) for \(\mathfrak q\) and \(\bar{\mathfrak q}\). For an integral element, squares modulo \(4\) are \(0\) or \(1\) and \(5\equiv 1\), so \(A^2+5B^2\equiv 0\pmod 4\) forces both \(A\) and \(B\) even.

The ring is free of rank \(2\) as a \(\mathbb Z\)-module on \(1\) and \(\sqrt{-5}\). Proposition `\ref{prop:integralcrit}` therefore makes every element integral over \(\mathbb Z\). Line 321 of `ch04-localisation.tex` states that a PID other than a field has dimension \(1\). Volume 3, Chapter 6, records that \(\mathbb Z\) is Euclidean, that a Euclidean domain is a PID, and that the prime ideals of \(\mathbb Z\) are \(\{0\}\) and \(p\mathbb Z\), with the nonzero ones maximal. Thus \(\dim\mathbb Z=1\). Corollary `\ref{cor:dimintegral}` gives \(\dim R=1\). The normality paragraph uses the fraction field \(\mathbb Q(\sqrt{-5})\), so \((0)\) is prime, and a chain \((0)\subsetneq\mathfrak p\subsetneq\mathfrak q\) would have length \(2\). Every nonzero prime is maximal. The sentence states \(\dim\mathbb Z=1\) and cites that corollary. A search of `ch05-dedekind.tex` for `thm:dimpoly` and for the words “dimension theorem” returns no match.

The other round-1 items stay in `ch04-localisation.tex`, `ch07-groupcoh.tex`, and `ch09-symmetric.tex`. Those files are absent from the diff. No caption, `\fig`, or figure file is in the diff.

On this SHA, Build books run [46290908700](https://github.com/OussamaSegh/Order-and-Chance/actions/runs/46290908700) had finished. Its head is `ff702091a58f931c6b8774dc99614b6be27d775d`, its status is completed, and its conclusion is success. The jobs API lists `list` completed with success, `debs` completed with success, `build (volume10-abstraction)` completed with success, `site` completed with success, and `publish` completed with skipped. The log text was not read.

## What was not checked

`./build.sh` was not run. The log text of run 46290908700 was not read. The other round-1 issues were not reviewed. Volumes 7, 8, and 9 were left untouched, including their review and fix branches.

## Issue log

| Problem | Resolution |
| --- | --- |
| None. | The fix stands. This note is the only addition. |
