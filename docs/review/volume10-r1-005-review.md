# V10-R1-005 second review

Verdict: **approve**. The fix was not changed.

Reviewed the fix at `631073f454abf2e01eed67b16790ace0f1bd8e83`. Its parent is `00c1695fe63887d81af681e2c11d33ab0520c63b`, which is `origin/main`. This note does not change that book text. It is the only file added after that commit.

## What was checked

The diff against `00c1695fe63887d81af681e2c11d33ab0520c63b` is the same-column sentence in the proof of `thm:transposition`, in `volume10-abstraction/chapters/ch09-symmetric.tex`. `git diff-tree` names that file only. `git diff --check` on that range is clean.

The theorem environment, the attribution to Frobenius, the label `thm:transposition`, and the displayed formula are the parent text. For \(n\ge 2\), a partition \(\lambda\) of \(n\), and a transposition \(\tau\), it still states
\[
\frac{\chi^\lambda(\tau)}{f^\lambda}
=\frac1{\binom n2}
\left(\sum_i\binom{\lambda_i}2-\sum_j\binom{\lambda'_j}2\right)
=\frac1{\binom n2}\sum_{(i,j)\in\lambda}(j-i).
\]
The same-row case, the mixed case, the displayed scalar for \(s\), the content paragraph, and the four-card shuffle paragraph are the parent text. No caption and no figure file is in the diff.

Line 408 sums the signs of pairs \((t,\pi)\) with \(t\) a transposition, \(\pi\in C_T\), and \(t\pi\in R_T\). Lines 31–32 record that \(R_T\cap C_T\) is trivial, because such a permutation keeps each entry in its own row and its own column, hence in its own cell.

The same-column sentence now says that \(t\in C_T\), that \(\pi\in C_T\) as well, so \(t\pi\in C_T\), and that the coefficient condition is \(t\pi\in R_T\), hence \(t\pi\in R_T\cap C_T=\{1\}\). It still concludes \(t\pi=1\), so \(\pi=t\), with sign \(-1\).

That closes the gap. The column group is closed, so \(t\) and \(\pi\) in \(C_T\) put \(t\pi\) in \(C_T\). Every pair in the sum also has \(t\pi\in R_T\), so \(t\pi\) lies in the intersection recorded at lines 31–32 and equals the identity. A transposition equals its inverse, so \(\pi=t\). The sign being summed is \(\operatorname{sgn}(\pi)=-1\). Each of the \(\sum_j\binom{\lambda'_j}2\) same-column transpositions contributes \(-1\), and each of the \(\sum_i\binom{\lambda_i}2\) same-row transpositions contributes \(+1\). Their total is the displayed scalar. Summing \(j-i=(j-1)-(i-1)\) over the diagram gives the same quantity: row \(i\) contributes \(\binom{\lambda_i}2\) and column \(j\) contributes \(\binom{\lambda'_j}2\).

The same-row case still forces \(\pi=1\) and a contribution of \(+1\). The mixed case still forces \(\pi\) to be \(1\) or \(t\), and both are impossible when the two entries lie in different rows and different columns.

The four-card ratios were recomputed from this formula. On the shapes \((4)\), \((3,1)\), \((2,2)\), \((2,1,1)\), and \((1^4)\), the scalar \(s\) is \(6,2,0,-2,-6\), the ratios are \(1,1/3,0,-1/3,-1\), and \(\tfrac14+\tfrac34\) times those ratios are \(1,\tfrac12,\tfrac14,0,-\tfrac12\), as the paragraph prints.

No other Volume 10 issue is in the diff. No other volume is in the diff.

On this SHA, Build books run [46290825513](https://github.com/OussamaSegh/Order-and-Chance/actions/runs/46290825513) was read through the jobs API and was still in progress. The jobs returned were `list` (completed, success), `debs` (completed, success), and `build (volume10-abstraction)` (in progress, no conclusion). The debs download step was skipped. The log text was not read.

## What was not checked

`./build.sh` was not run. The chapter was not compiled locally. The log text of run 46290825513 was not read. The run had not finished, so that reading has no finished Volume 10 compile on this SHA. The other round-1 issues were not reviewed. `python3 tools/cross_volume_citations.py` was not run. The plates were not redrawn.

## Issue log

| Problem | Resolution |
| --- | --- |
| None. | The fix stands. This note is the only addition. |
