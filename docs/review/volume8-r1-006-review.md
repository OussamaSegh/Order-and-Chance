# V8-R1-006 second review

Verdict: **approve**. The fix was not changed.

Reviewed the fix at `5d8ce8a06cb687a267c65878b015fecd7b8b5752`.

## What was checked

Exercise `ex:qrsums` asks to deduce that every nonzero residue is a sum of two nonzero squares exactly for primes \(p\ge 7\). The displayed formula for \(N(a)\) is proved for odd primes. For \(p>5\) the solution already has \(N(a)\ge(p-5)/4>0\), which covers every prime \(p\ge 7\).

The primes below \(7\) are \(2\), \(3\), and \(5\). Modulo \(2\) the only nonzero square is \(1\), and \(1+1\equiv 0\), so \(1\) is not a sum of two nonzero squares. The checks at \(p=3\) and \(p=5\) were already present. At \(p=5\), \((\frac{-1}{5})=1\) and \((\frac{1}{5})=1\), so the formula gives \(N(1)=(5-2-1)/4-1/2=0\). Both directions of the criterion are now checked.

The diff adds that \(p=2\) sentence in `volume8-analysis/chapters/ch07-finite.tex`. No theorem environment was added.

## What was not checked

`./build.sh` was not run. The chapter was not compiled. GitHub Actions was not opened. The Gauss-sum derivation of the formula for \(N(a)\) was not re-derived.

## Issue log

| Problem | Resolution |
| --- | --- |
| None. | The fix stands. This note is the only addition. |
