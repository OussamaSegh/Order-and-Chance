# V8-R1-003 second review

Verdict: **approve**. The fix was not changed.

Reviewed the fix at `d66a85e1f553213c3c7391402caa99190375abf3`.

## What was checked

The chapter takes a finite simple \(d\)-regular graph on \(n\ge 2\) vertices and sets \(\lambda=\max(|\lambda_2|,|\lambda_n|)\). Exercise `spectral:ex:diameter` assumes a connected \((n,d,\lambda)\)-graph with \(\lambda<d\).

A connected graph on at least two vertices has an edge, so \(d\ge 1\). The adjacency trace is zero. If every eigenvalue other than \(d\) were zero, the trace would equal \(d>0\). Those eigenvalues therefore do not all vanish, and \(\lambda>0\). The ratio \(d/\lambda\) is greater than \(1\), so \(\ln(d/\lambda)\) is defined. The exercise, not the trace, supplies \(\lambda<d\).

The diff is one sentence in `volume8-analysis/chapters/spectral-expansion.tex`. The lower bound \((A^t)_{uv}\ge d^t/n-\lambda^t\) is the previous sentence and was not rewritten. No theorem environment was added.

## What was not checked

`./build.sh` was not run. The chapter was not compiled. GitHub Actions was not opened. The Cauchy--Schwarz bound on the eigenvector rows was not re-proved.

## Issue log

| Problem | Resolution |
| --- | --- |
| None. | The fix stands. This note is the only addition. |
