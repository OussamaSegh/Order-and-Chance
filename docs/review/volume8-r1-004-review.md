# V8-R1-004 second review

Verdict: **approve**. The fix was not changed.

Reviewed the fix at `328d7dec9e16602ebfba47664e54fd4e62971382`.

## What was checked

Volume 7 inserts the Jordan chapter before the measure chapters, so `chapters/ch09-lp.tex` is Chapter 10. Theorem, proposition, lemma, corollary, definition, and example share one counter. Counting that counter in the chapter source, and skipping comments and unnumbered environments, gives:

- `prop:convolution` is Proposition 10.9. It states \(\|f*g\|_p\le\|f\|_1\|g\|_p\) and, for conjugate exponents, \(|f*g|\le\|f\|_p\|g\|_q\).
- `ex:youngconv` is Exercise 10.1, on its own exercise counter. It asks for \(\|f*g\|_r\le\|f\|_p\|g\|_q\) whenever \(1/p+1/q=1+1/r\).

Proposition 10.9 is the endpoint convolution bounds. Exercise 10.1 is the general inequality. The sentence now cites only Proposition 10.9, which is what Riesz--Thorin interpolates.

The diff is one sentence in `volume8-analysis/chapters/ch05-fourier.tex`. No theorem environment was added. The caption of Figure `fig:riesz` is unchanged.

## What was not checked

`./build.sh` was not run. Volume 7 and Volume 8 were not compiled. GitHub Actions was not opened. Riesz--Thorin and Beckner's constant were not re-proved.

## Issue log

| Problem | Resolution |
| --- | --- |
| None. | The fix stands. This note is the only addition. |
