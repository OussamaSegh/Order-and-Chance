# V8-R4-001 second review

Verdict: **approve**.

This review did not write `7011c61ec5004c3e87deb1e463b458675e75df50` and did not edit the book. The sentence below is the sentence on that commit. Approving it is a review of text this reviewer did not compose.

## Head read

- Head read: `7011c61ec5004c3e87deb1e463b458675e75df50` on `fix/v8-r4-001`
- Only parent: `214b00c232eece4b62fac74cb3167cb95ba15cf5`, which is `origin/main`
- Pull request: https://github.com/OussamaSegh/Order-and-Chance/pull/387

The commit that adds this file has that head as its parent. It adds `docs/review/volume8-r4-001-review.md` and leaves the book byte-for-byte as it was. A commit cannot contain its own hash, so the branch tip after this note is not written here.

## The sentence

`volume8-analysis/chapters/ch03-operators.tex` has 508 lines at the parent and at the head read. Line 203, inside example `ex:volterraex`, is:

```
If $Vf=\lambda f$ with $\lambda\ne0$, the equation first supplies a continuous representative of $f$, then a continuously differentiable one. It satisfies $\lambda f'=f$ and $f(0)=0$, whose only solution is zero, as multiplication by $e^{-x/\lambda}$ shows. If $Vf=0$, its continuous primitive vanishes everywhere, and the Lebesgue fundamental theorem of calculus (Volume~7, Theorem~11.14), applied to the real and imaginary parts of that primitive, gives $f=0$ almost everywhere. Thus even zero is not an eigenvalue. It is spectral because $V$ is not onto: its continuous image representatives vanish at zero, excluding the constant function one. Equality almost everywhere between two continuous representatives would force equality everywhere, so this also excludes one from the $L^2$ range.
```

The repaired clause is: If \(Vf=0\), its continuous primitive vanishes everywhere, and the Lebesgue fundamental theorem of calculus (Volume 7, Theorem 11.14), applied to the real and imaginary parts of that primitive, gives \(f=0\) almost everywhere.

## 1. The citation recovers the integrand

Yes. The sentence cites the numbered statement that recovers \(f\) from a vanishing continuous primitive. Applying Theorem 11.14 to the real and imaginary parts of that primitive is the correct use of the theorem over \(\C\). The sentence still proves \(f=0\) almost everywhere, so zero is not an eigenvalue.

Volume 7, `main.tex`, enters `\mainmatter` and inputs `ch01-sets`, `ch02-metric`, `ch03-topology`, `ch04-compact`, `ch05-baire`, then `chapters/jordan`. `jordan.tex` opens with `\chapter{The Jordan Curve Theorem}`. There is no `\setcounter{chapter}` under `volume7-spaces/`. The later inputs are `ch06-measures`, `ch07-integral`, `ch08-products`, `ch09-lp`, and `ch10-radon.tex`, so that file is Chapter 11.

Theorem, proposition, lemma, corollary, definition, and example share one counter, in `common/interior-boxes.tex`. In `ch10-radon.tex` the environments through `thm:ftc` are Lemma `lem:positivepart`, Theorem `thm:hahn`, Corollary `cor:jordan`, Theorem `thm:rn`, Theorem `thm:lebdecomp`, Corollary `cor:threeparts`, Lemma `lem:vitalicover`, Theorem `thm:maximal`, Theorem `thm:lebdiff`, Lemma `lem:outerreg`, Theorem `thm:diffmeasures`, Theorem `thm:monotone`, the unlabelled definition of absolute continuity, and Theorem `thm:ftc`. That count makes `thm:lebdiff` Theorem 11.9 and `thm:ftc` Theorem 11.14. `chapters/index.tex` lists Lebesgue's differentiation theorem as Theorem 11.9 and the fundamental theorem of calculus as Theorem 11.14. The same count puts Hahn decomposition at 11.2, Jordan decomposition at 11.3, Lebesgue decomposition at 11.5, the maximal inequality at 11.8, differentiation of measures at 11.11, and the monotone theorem at 11.12, which is what the index says.

Theorem 11.9 states that for \(f\in L^1_{\mathrm{loc}}(\R^d)\), almost every \(x\) is a Lebesgue point: the ball averages of \(|f-f(x)|\) tend to \(0\), and the averages of \(f\) tend to \(f(x)\). The paragraph after `\end{proof}` records a one-dimensional consequence: if \(F(x)=\int_a^x f\), then \(F\) is differentiable at the Lebesgue points of \(f\) and \(F'(x)=f(x)\). That paragraph is the fact the proof of Theorem 11.14 invokes for its derivative clause. It is outside the numbered statement of Theorem 11.9.

Theorem 11.14 is stated for a real function \(F\) on a compact interval. Absolute continuity is equivalent to the existence of an integrable \(f\) with \(F(x)=F(a)+\int_a^x f\) for every \(x\). The numbered statement then says that \(F\) is differentiable almost everywhere, that \(F'=f\) almost everywhere, and that \(F(b)-F(a)=\int_a^b F'\). The clause \(F'=f\) almost everywhere is the recovery of the integrand.

The Volterra primitive is \(F(x)=\int_0^x f\) on \([0,1]\). Volume 7 defines the integral of a complex integrand by \(\int f=\int\operatorname{Re}f+i\int\operatorname{Im}f\) (`ch07-integral.tex`, the definition after Fatou's lemma), so the real and imaginary parts of \(F\) are the indefinite integrals of \(\operatorname{Re}f\) and \(\operatorname{Im}f\). Both \(L^2([0,1])\) and \(C([0,1])\) supply an integrable integrand: Cauchy--Schwarz gives \(\int_0^1|f|\le\|f\|_2\), and a continuous function on a compact interval is bounded. Lemma `lem:abscont` then makes the indefinite integral uniformly continuous, because \(|F(x)-F(y)|\le\int_{(y,x)}|f|\). If \(Vf=0\), this continuous primitive represents the zero class, so it vanishes at every point of \([0,1]\).

Each of \(\operatorname{Re}F\) and \(\operatorname{Im}F\) is the zero function. The zero function is absolutely continuous, and it equals the integral of the corresponding part of \(f\). Theorem 11.14 applies to each real-valued part and returns that part of \(f\) as the derivative almost everywhere. The derivative of the zero function is \(0\) at every point, so both parts of \(f\) vanish almost everywhere, and \(f=0\) almost everywhere. In \(L^2\) that class is the zero vector. On \(C([0,1])\) the same line already records that two continuous representatives which agree almost everywhere agree everywhere, so a continuous eigenfunction that vanishes almost everywhere is the zero function. Zero is not an eigenvalue. The scalar field of the volume is \(\R\) or \(\C\) (`ch01-banach.tex`, line 15). On \(\R\) the imaginary part is zero, and the same sentence still applies.

## 2. Theorem 11.9 and the name

Theorem 11.9 is no longer called the fundamental theorem of calculus. The repaired sentence attaches that name to Theorem 11.14. No chapter sentence in `volume8-analysis/` cites Volume 7, Theorem 11.9.

## 3. The adjective Lebesgue

The adjective should stay. Keeping it is not a defect of this fix.

Volume 7 names the numbered statement "fundamental theorem of calculus". The index entry is those words, at Theorem 11.14. The chapter says that the fundamental theorem holds exactly for the absolutely continuous functions, and the opening attributes that theorem to Lebesgue. The sources line calls it the fundamental theorem for the Lebesgue integral. "Lebesgue fundamental theorem of calculus" is that theorem, in the short form of the attribution the chapter already gives. The phrase is accurate. Theorem 11.9 keeps its own name, Lebesgue's differentiation theorem. The number 11.14 is what a reader looks up.

## 4. Scope of the repair

The eigenvalue conclusions, the rest of the example, the theorem numbers, the labels, the captions, and the diagrams were left in place. This is the smallest correct repair. The conclusion \(f=0\) almost everywhere is still there, and the argument that uses it is the same argument with the citation that contains \(F'=f\) almost everywhere.

Against `214b00c232eece4b62fac74cb3167cb95ba15cf5`, the only changed file is `volume8-analysis/chapters/ch03-operators.tex`, and the only changed line is line 203. On that line, the bytes through `Theorem~11.` are identical, and the bytes from ` gives $f=0$ almost everywhere` through the exclusion of the constant function one from the \(L^2\) range are identical. The replacement is `9)` by `14), applied to the real and imaginary parts of that primitive,`. The nonzero-eigenvalue sentence, the conclusion that even zero is not an eigenvalue, the failure of \(V\) to be onto, and the exclusion of the constant function one are the original words. Example `ex:volterraex`, the pseudospectra figure, its caption, and the think prompt after it are unchanged. No `\label`, `\caption`, or `\begin` was added. No numbered environment was added. `git diff --check` from the parent to the head read is clean.

## 5. The rest of the pull request

At the head read, nothing else in the pull request changed. Pull request 387 has one commit, `7011c61ec5004c3e87deb1e463b458675e75df50`, one changed file, and one insertion and one deletion. The parent is `214b00c232eece4b62fac74cb3167cb95ba15cf5`. This note is a later commit on the same branch. It does not change the book line.

## What was checked

The handoff `docs/review/volume8-loop-handoff.md` was read on `review/v8-loop-tracker` at `56b6a094b3e7bc3d038a6c6934da8e69448ed957`. The issue V8-R4-001 was read in `docs/review/volume8-round4-review.md` on `review/v8-round4` at `a54be28848365b6e6ac98f746e20c3a58f3a1228`. Round 4 scored 9/10 with regression count 0. The repaired sentence was checked against that issue and against the Volume 7 sources named above. The Volterra example was read at lines 196–216 of `ch03-operators.tex`, including the figure and the think prompt. The statements of Theorems 11.9 and 11.14 were read, including the paragraph after the proof of Theorem 11.9 and the proof note in Theorem 11.14 that points back to that paragraph.

`python3 tools/cross_volume_citations.py` exited 0: cross-volume citations match 5448 numbered statements. The checker confirms that a cited number exists and has the cited kind. It does not test whether the statement is the fact the sentence names. The identification of Theorem 11.14 with `thm:ftc`, and of Theorem 11.9 with `thm:lebdiff`, was read in the source, as above.

## What was not checked

`./build.sh` was not run. The chapter was not compiled. `xelatex` is not on `PATH`, and `latex` is not on `PATH`. No Actions log was opened. This note records no CI result. The nonzero-eigenvalue ODE was left as the unchanged sentence. The spectral-radius bound for \(V^n\) was left as the unchanged display. The proof of Theorem 11.9 was read through its statement and through the paragraph Theorem 11.14 cites; the maximal-function estimate inside that proof was not re-derived. No other volume was edited. The Volume 7 loop branches were not touched.
