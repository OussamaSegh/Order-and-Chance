# V8-R2-002 second review

Verdict: **approve**. The fix was not changed.

Reviewed the fix at `643bb57b3cbe762df5aca6af515b7dba61fdd68b`. Its parent is `257b78fae7f5d35fdfb6ba1686806424cfdcc8b7`. The book diff is one sentence in `volume8-analysis/chapters/ch09-expanders.tex`, line 202. The reviewed head is the commit that adds this note. That commit leaves the book byte-for-byte as at the fix SHA above.

## What was checked

`volume12-random-motion/main.tex` inputs `chapters/ch08-networks.tex` as the eighth chapter of the main matter and `chapters/ch09-semicircle.tex` as the ninth. `python3 tools/cross_volume_citations.py` numbers the networks file as Chapter 8. It assigns Lemma 8.12 to `lem:schur` (Schur's test) and Theorem 8.13 to `thm:kesten` (Kesten, 1959). The same run reports that cross-volume citations match 5448 numbered statements. The tool checks that Chapter 8 and Chapter 9 exist. The reading below is what checks the proof those chapters use.

Theorem 8.13 states that simple random walk on the free group \(F_k\), \(k\ge 1\), with generators \(a_1^{\pm 1},\ldots,a_k^{\pm 1}\), has
\[
\rho=\lim_{n\to\infty}p_{2n}^{1/(2n)}=\frac{\sqrt{2k-1}}{k}.
\]
The chapter defines \(\rho\) as that limit just before Schur's test, by Fekete's lemma applied to \(-\log p_{2n}\). The Cayley graph is the \(2k\)-regular tree, the graph \(T_{2k}\) named in the Volume 8 sentence.

The upper bound takes the weight \(f(g)=(2k-1)^{-|g|/2}\). For \(g\neq e\), one generator shortens the reduced word and \(2k-1\) lengthen it. The resulting sum is
\[
\sum_s P(g,gs)f(gs)=\frac1{2k}\Bigl(\sqrt{2k-1}+\frac{2k-1}{\sqrt{2k-1}}\Bigr)f(g)=\frac{\sqrt{2k-1}}{k}f(g).
\]
The two summands agree because \((2k-1)/\sqrt{2k-1}=\sqrt{2k-1}\). At the identity the same sum equals \((2k-1)^{-1/2}\). For every integer \(k\ge 1\) this is at most \(\sqrt{2k-1}/k\), since that comparison rearranges to \(k\le 2k-1\). Lemma 8.12 therefore gives \(\|P\|\le\sqrt{2k-1}/k\). The proof records \(p_{2n}=\langle\delta_e,P^{2n}\delta_e\rangle\le\|P\|^{2n}\), so \(p_{2n}^{1/(2n)}\le\|P\|\) and \(\rho\le\sqrt{2k-1}/k\).

The lower bound uses the length chain. Off the identity it steps up with probability \(p=(2k-1)/(2k)\) and down with probability \(q=1/(2k)\). The proof writes \(p_{2n}\ge C_{n-1}p^{n-1}q^n\), where \(C_{n-1}\) counts the paths from height 1 to height 1 in \(2n-2\) steps that stay at least 1. The chapter reminder defines \(C_m=\frac1{m+1}\binom{2m}{m}\). Because the central binomial coefficient is the largest of the \(2m+1\) coefficients that sum to \(4^m\),
\[
C_m\ge\frac{4^m}{(2m+1)(m+1)}.
\]
With \(m=n-1\), the \(2n\)th root of the polynomial factor tends to 1, and
\[
\bigl(4^{n-1}p^{n-1}q^n\bigr)^{1/(2n)}\to\sqrt{4pq}.
\]
Here \(4pq=(2k-1)/k^2\), so \(\sqrt{4pq}=\sqrt{2k-1}/k\). The proof's lower bound on \(\rho\) matches the Schur upper bound.

The proof of Theorem 8.13 was read from the statement through that last display. It proves the return radius by Schur's test and this Catalan lower bound. A search of `ch08-networks.tex` for `generat` returns "generation", "generators", and "generated". The proof does not call on a generating function.

In Volume 8, `volume8-analysis/main.tex` inputs `ch09-expanders.tex` as the seventh chapter. The citation tool assigns Theorem 7.5 to `thm:kestenmeasure` in that file. Theorem 7.5 gives the Kesten–McKay measure on \([-R,R]\) with \(R=2\sqrt{d-1}\). The paragraph at line 202, immediately after that proof, records that the return probabilities have root limit \(R/d\). For \(d=2k\),
\[
\frac{R}{d}=\frac{2\sqrt{2k-1}}{2k}=\frac{\sqrt{2k-1}}{k},
\]
the constant in Theorem 8.13. The new sentence names that radius and the two steps used in Volume 12. The clauses on \(T_2\), Chapter `ch:operators`, and the semicircle exercise are unchanged. Exercise `ex:kmsemicircle` asks for the pushforward of \(\nu_d\) by \(x\mapsto x/\sqrt{d-1}\) and for the Catalan limits of the normalised even moments. Volume 12, Chapter 9, is the semicircle chapter. That citation was already in the sentence and stays.

`git diff --stat 257b78fae7f5d35fdfb6ba1686806424cfdcc8b7 643bb57b3cbe762df5aca6af515b7dba61fdd68b` reports one file, one insertion and one deletion. `git diff --check` on that range is clean. The diff contains no `\label`, `\caption`, `\fig`, `\begin`, or figure command. No numbered environment was added.

## What was not checked

`./build.sh` was not run. Volume 8 and Volume 12 were not compiled. The Actions log for run 46216809204 was not opened. The coordinator recorded that run, on `643bb57b`, as `list`, `debs`, `build (volume8-analysis)`, and `site` success, with `publish` skipped.

The Kesten–McKay density argument inside Theorem 7.5 was not re-derived. The count of the paths bounded by \(C_{n-1}\) was read as written and was not repeated. Fekete's lemma was not re-proved. The two-line proof of Schur's test was read; the splitting step was not re-derived. Exercise `ex:kmsemicircle` was not solved. The other round-2 issues were not reviewed. Volume 7 branches were not touched.

## Issue log

| Problem | Resolution |
| --- | --- |
| None. | The fix stands. This note is the only addition. |
