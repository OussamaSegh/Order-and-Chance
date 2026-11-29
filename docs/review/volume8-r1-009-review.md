# V8-R1-009 second review

Verdict: **approve**. The fix was not changed.

Reviewed the fix at `51ccfe08cbd56d6f1bf18682d2e76e8558b349db`.

## What was checked

Theorem 9.36 is `thm:gammac`, by the same count as in the V8-R1-008 note. Part (c) states \(\Gamma(z)\Gamma(1-z)=\pi/\sin(\pi z)\) for every \(z\in\C\setminus\Z\). On the line \(0<\operatorname{Re}s<1\), the point \(s\) is not an integer, so \(\Gamma(s)\Gamma(1-s)=\pi/\sin(\pi s)\).

Theorem 5.13 is `thm:reflection`. Its statement is the same identity for real non-integral \(x\). The next sentence of the solution integrates on the complex line \(s=c+i\tau\).

The diff changes that one citation in the solution of `ex:v8c14d`, in `volume8-analysis/chapters/ch09-complex.tex`. No theorem environment was added.

## What was not checked

`./build.sh` was not run. Volume 5 and Volume 8 were not compiled. GitHub Actions was not opened. The identity \(|\sin\pi(c+i\tau)|^2=\sin^2(\pi c)+\sinh^2(\pi\tau)\) was not re-derived. The absolute convergence of the double integral was not re-checked.

## Issue log

| Problem | Resolution |
| --- | --- |
| None. | The fix stands. This note is the only addition. |
