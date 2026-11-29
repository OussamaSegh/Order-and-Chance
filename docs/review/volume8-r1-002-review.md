# V8-R1-002 second review

Verdict: **approve**. The fix was not changed.

Reviewed the fix at `ccc19824de0727e463ff6f4a4bb29cdfd433547b`.

## What was checked

Theorem `thm:projection` states \(\operatorname{Re}\langle x-p,c-p\rangle\le 0\) for every \(c\in C\). When \(x-p\) and \(c-p\) are both nonzero, that inner-product bound is a right or obtuse angle. The new caption says so, and it leaves out the cases \(c=p\) and \(x=p\), where one vector is zero. The subspace sentence is unchanged: both signs of the inequality force a right angle.

The diff is one caption sentence in `volume8-analysis/chapters/ch02-hilbert.tex`. The figure command and `\label{fig:projection}` are unchanged. `figures/ch02-projection.tex` is not in the diff. That picture has the labels \(x\), \(p\), \(c\), and \(C\), and no angle word. No theorem environment was added.

## What was not checked

`./build.sh` was not run. The chapter was not compiled. GitHub Actions was not opened. The existence of the nearest point was not re-derived.

## Issue log

| Problem | Resolution |
| --- | --- |
| None. | The fix stands. This note is the only addition. |
