# V8-R1-005 second review

Verdict: **approve**. The fix was not changed.

Reviewed the fix at `fedfb27683b5f1a57f4fe9d637ad28ba976f716d`.

## What was checked

The same Chapter 10 count as in the V8-R1-004 note gives:

- `thm:approxid` is Theorem 10.10. Part (b) says that if \(f\) is bounded and measurable, then \(f*\varphi_t(x)\to f(x)\) at continuity points, and the convergence is uniform on every set where \(f\) is uniformly continuous.
- `thm:smoothdense` is Theorem 10.11. For a mollifier, \(f*\varphi_t\) is \(C^\infty\). The proof records that the support lies in the \(t\)-neighbourhood of the support of a compactly supported input, and that this neighbourhood is compact.

A function \(h\in C_c(\R^d)\) is bounded and uniformly continuous, so Theorem 10.10(b) gives uniform convergence of the mollification. For every small scale the supports lie in one fixed compact set. Finite measures pass that limit to \(h\). The smooth compactly supported approximants come from Theorem 10.11, not from Theorem 10.10(b) alone.

The paragraph still ends with Volume 7, Theorem 7.5. That label is `thm:uniq6` in `volume7-spaces/chapters/ch06-measures.tex`, which is Chapter 7. The statement is uniqueness of two measures that agree on a \(\pi\)-system, once the space is an increasing union of finite-measure sets from the system. That citation was already in the paragraph.

The diff replaces one sentence in `volume8-analysis/chapters/ch05-fourier.tex`. No theorem environment, caption, or diagram command was added.

## What was not checked

`./build.sh` was not run. Neither volume was compiled. GitHub Actions was not opened. The Schwartz pairing and the claim that bounded open boxes generate the Borel \(\sigma\)-algebra were already in the proof and were not re-derived. Dynkin's theorem, used inside the proof of Theorem 7.5, was not re-proved.

## Issue log

| Problem | Resolution |
| --- | --- |
| None. | The fix stands. This note is the only addition. |
