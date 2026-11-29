# V8-R5-001 second review

Verdict: **approve**.

This review did not write `c7bf081631fedbf59504e6f85bb4ae62bfcdbf36` and did not edit the book. The paragraph below is the paragraph on that commit. Approving it is a review of text this reviewer did not compose.

## Head read

- Head read: `c7bf081631fedbf59504e6f85bb4ae62bfcdbf36` on `fix/v8-r5-001`
- Only parent: `94d06361c859a43e834eba876d49e86a8b815bd3`, which is `origin/main`
- Pull request: https://github.com/OussamaSegh/Order-and-Chance/pull/389

The commit that adds this file has that head as its parent. It adds `docs/review/volume8-r5-001-review.md` and leaves the book byte-for-byte as it was. A commit cannot contain its own hash, so the branch tip after this note is not written here.

## The paragraph

`volume8-analysis/chapters/ch02-hilbert.tex` has 414 lines at the parent and at the head read. The proof of `thm:fourierl2` is line 136:

```
By Theorem~\ref{thm:onb}, density of trigonometric polynomials is enough. Fix $\varepsilon>0$. Since $\|f\|_2$ is finite, $|f|^2$ is integrable on $[-\pi,\pi]$. Volume~7, Lemma~8.15, applied to $|f|^2$, gives $\eta>0$ such that $\int_A|f|^2<2\pi(\varepsilon/2)^2$ whenever $A\subset[-\pi,\pi]$ is measurable and has Lebesgue measure less than $\eta$. Choose a positive $\delta<\pi$ with $2\delta<\eta$, and let $E=[-\pi,-\pi+\delta]\cup[\pi-\delta,\pi]$. This set has Lebesgue measure $2\delta$, so $\int_E|f|^2<2\pi(\varepsilon/2)^2$. Let $h$ equal $f$ on $[-\pi+\delta,\pi-\delta]$ and equal $0$ elsewhere on $\R$. Then $\int_\R|h|^2\le\int_{-\pi}^\pi|f|^2<\infty$, so $h\in L^2(\R)$, and $\|f-h\|_2^2=(2\pi)^{-1}\int_E|f|^2<(\varepsilon/2)^2$. Volume~7, Theorem~10.7, gives a continuous compactly supported $\varphi$ on $\R$ with $\int_\R|h-\varphi|^2<2\pi(\varepsilon/2)^2$. Let $\chi$ equal $1$ on $[-\pi+\delta,\pi-\delta]$ and equal $0$ outside $[-\pi+\delta/2,\pi-\delta/2]$, and let it increase linearly from $0$ to $1$ on $[-\pi+\delta/2,-\pi+\delta]$ and decrease linearly from $1$ to $0$ on $[\pi-\delta,\pi-\delta/2]$. Neighbouring values agree, so $\chi$ is continuous and $0\le\chi\le 1$. The product $g=\chi\varphi$ is continuous and compactly supported in $]-\pi,\pi[$. On $[-\pi+\delta,\pi-\delta]$ the cutoff equals $1$, and $h$ vanishes off that interval, so $|h-g|\le|h-\varphi|$. Therefore $\|h-g\|_2^2=(2\pi)^{-1}\int_{-\pi}^\pi|h-g|^2\le(2\pi)^{-1}\int_\R|h-\varphi|^2<(\varepsilon/2)^2$. The triangle inequality gives $\|f-g\|_2\le\|f-h\|_2+\|h-g\|_2<\varepsilon$. Since $g$ vanishes on $[-\pi,-\pi+\delta/2]$ and on $[\pi-\delta/2,\pi]$, $g(-\pi)=g(\pi)=0$. Let $G$ be the $2\pi$-periodic extension of $g$. On each open interval between consecutive odd multiples of $\pi$, $G$ is a translate of $g$, and both one-sided limits at each such multiple are $0$, so $G$ is continuous. Trigonometric Weierstrass (Volume~7, Corollary~4.20(b)) gives a trigonometric polynomial $P$ with $\|G-P\|_\infty<\varepsilon$. On $[-\pi,\pi]$ the extension equals $g$, so $\|g-P\|_\infty<\varepsilon$. The normalised $L^2$ norm is at most the supremum norm, so $\|g-P\|_2\le\|g-P\|_\infty<\varepsilon$, and $\|f-P\|_2\le\|f-g\|_2+\|g-P\|_2<2\varepsilon$.
```

The parent paragraph on the same line was: density of trigonometric polynomials is enough; approximate \(f\) within \(\varepsilon\) in \(L^2\) by a continuous \(g\) compactly supported in \(]-\pi,\pi[\), citing Volume 7, Theorem 10.7; extend \(g\) periodically; Corollary 4.20(b) gives \(P\) with \(\|g-P\|_\infty<\varepsilon\); the normalised \(L^2\) norm is at most the supremum norm, so \(\|f-P\|_2<2\varepsilon\).

## 1. The approximant inside the open period

Yes. The paragraph derives a continuous approximant supported in \(]-\pi,\pi[\) from the numbered statements. It does not treat Theorem 10.7 as if that theorem kept the support inside the interval.

\(|f|^2\) is integrable on \([-\pi,\pi]\) because \(\|f\|_2\) is finite. Lemma 8.15 cuts off the two end intervals. The middle piece, extended by zero, is \(h\in L^2(\R)\). Theorem 10.7 is applied to that function on \(\R\), and the function it returns is called \(\varphi\), a continuous compactly supported function on \(\R\), with no support restriction. The cutoff \(\chi\) is built in the paragraph: it equals \(1\) on \([-\pi+\delta,\pi-\delta]\), equals \(0\) outside \([-\pi+\delta/2,\pi-\delta/2]\), and is linear on the two ramps. For \(0<\delta<\pi\) the breakpoints sit in the order \(-\pi<-\pi+\delta/2<-\pi+\delta<\pi-\delta<\pi-\delta/2<\pi\), the neighbouring values match, and \(0\le\chi\le 1\). Then \(g=\chi\varphi\) is continuous, and its support lies in \([-\pi+\delta/2,\pi-\delta/2]\subset\,]-\pi,\pi[\).

## 2. The three citations

Yes. Each cited number is the statement the sentence uses, and Lemma 8.15 applies to \(|f|^2\) on the interval with Lebesgue measure.

Volume 7, `main.tex`, enters `\mainmatter` and inputs `ch01-sets`, `ch02-metric`, `ch03-topology`, `ch04-compact`, `ch05-baire`, then `chapters/jordan`. `jordan.tex` opens with `\chapter{The Jordan Curve Theorem}`. There is no `\setcounter{chapter}` under `volume7-spaces/`. The part macro in `common/interior-style.tex` steps the part counter and does not reset the chapter counter. The preface, the index, and About the Cover are `\chapter*`. So `ch04-compact.tex` is Chapter 4, `ch07-integral.tex` is Chapter 8, and `ch09-lp.tex` is Chapter 10.

Theorem, proposition, lemma, corollary, definition, and example share one counter, in `common/interior-boxes.tex`. None of those three chapter files inputs another file. Counted in source order:

- In `ch04-compact.tex` the twentieth numbered environment is `cor:weierstrass`, Corollary 4.20. Part (b) says every continuous \(2\pi\)-periodic function \(f:\R\to\C\) is a uniform limit of trigonometric polynomials \(\sum_{|k|\le N}c_ke^{ikt}\).
- In `ch07-integral.tex` the fifteenth numbered environment is `lem:abscont`, Lemma 8.15. It says that if \(f\) is integrable, then for every \(\varepsilon>0\) there is \(\delta>0\) such that \(\mu(A)<\delta\) implies \(\int_A|f|<\varepsilon\). The next environment is `thm:vitali7`, and `chapters/index.tex` lists Vitali's convergence theorem as Theorem 8.16.
- In `ch09-lp.tex` the seventh numbered environment is `thm:ccdense`, Theorem 10.7. For \(1\le p<\infty\), step functions and \(C_c(\R^d)\) are dense in \(L^p(\R^d)\). The sentence before it says \(C_c(\R^d)\) means the continuous functions of compact support. The statement does not keep that support inside a prescribed open interval.

The integral chapter fixes a measure space and defines integrable to mean \(\int|f|\,d\mu<\infty\), for a real or complex measurable function. On \([-\pi,\pi]\) with Lebesgue measure, \(\|f\|_2<\infty\) means \(\int_{-\pi}^\pi|f|^2<\infty\), so \(|f|^2\) is integrable. The lemma, applied to that nonnegative function, bounds \(\int_A|f|^2\). The paragraph takes the lemma's tolerance to be \(2\pi(\varepsilon/2)^2\) and the lemma's \(\delta\) to be \(\eta\). Subsets of the interval are the measurable sets of that finite measure space. The proof of the lemma splits \(\int_A|f|\le M\mu(A)+\int_{\{|f|>M\}}|f|\) and does not use any special property of an interval beyond integrability, which holds here.

## 3. The two measures

Yes. The inequalities use the normalised measure on the period and the unnormalised Lebesgue integral on \(\R\), and each comparison goes the way it is written.

Line 128, unchanged, sets \(\langle f,g\rangle=(2\pi)^{-1}\int_{-\pi}^\pi f\overline g\). Theorem 10.7 uses \(\|u\|_p=\bigl(\int|u|^p\bigr)^{1/p}\) on \(\R^d\).

The ends \(E=[-\pi,-\pi+\delta]\cup[\pi-\delta,\pi]\) are disjoint because \(\delta<\pi\), and the Lebesgue measure is \(2\delta\). The choice \(2\delta<\eta\) puts that measure strictly under the lemma's threshold, so \(\int_E|f|^2<2\pi(\varepsilon/2)^2\). On the period, \(f-h\) equals \(f\) on \(E\) and equals \(0\) on the middle, up to the two shared endpoints, which do not affect the integral. Thus \(\|f-h\|_2^2=(2\pi)^{-1}\int_E|f|^2<(\varepsilon/2)^2\).

On the middle, \(\chi=1\), so \(g=\varphi\) and \(|h-g|=|h-\varphi|\). Off the middle, \(h=0\), so \(|h-g|=|\chi\varphi|=\chi|\varphi|\le|\varphi|=|h-\varphi|\) because \(0\le\chi\le 1\). This is pointwise on \(\R\), for a complex \(\varphi\) as well as a real one. Both \(h\) and \(g\) vanish outside \([-\pi,\pi]\), so
\[
\int_{-\pi}^\pi|h-g|^2=\int_\R|h-g|^2\le\int_\R|h-\varphi|^2.
\]
Dividing by \(2\pi\) and using the bound from Theorem 10.7 gives \(\|h-g\|_2^2<(\varepsilon/2)^2\). The factor \(2\pi\) is the length of the period, which is what the normalised norm divides by. The same length makes the normalised \(L^2\) norm at most the supremum norm on the period: \((2\pi)^{-1}\int_{-\pi}^\pi|u|^2\le\|u\|_\infty^2\).

## 4. The periodic extension

Yes. \(G\) is continuous, and Corollary 4.20(b) applies to it.

The cutoff is \(0\) on \([-\pi,-\pi+\delta/2]\) and on \([\pi-\delta/2,\pi]\), so \(g\) vanishes on those segments and \(g(-\pi)=g(\pi)=0\). The \(2\pi\)-periodic extension is the function that agrees with \(g\) on \([-\pi,\pi]\). On the open interval between \((2k-1)\pi\) and \((2k+1)\pi\), that extension is \(x\mapsto g(x-2k\pi)\). At \((2k+1)\pi\) the left-hand value is the value of \(g\) at \(\pi\), and the right-hand value is the value of \(g\) at \(-\pi\). Both are \(0\), and \(g\) is continuous, so both one-sided limits are \(0\). The extension takes the value \(0\) there. It is continuous on each open period interval and at the junctions, hence continuous on \(\R\), and it is \(2\pi\)-periodic by construction. Corollary 4.20(b) is stated for every continuous \(2\pi\)-periodic function from \(\R\) to \(\C\). The \(L^p\) chapter includes complex functions, and \(C_c(\R)\) supplies a complex \(\varphi\) when \(h\) is complex, so \(G\) lands in that class. The trigonometric polynomials in the corollary are the finite spans of \(e^{ikt}\), which are the spans named in `thm:fourierl2`.

## 5. The factor \(2\varepsilon\), and the theorem statement

Yes. The triangle inequality closes at \(2\varepsilon\), and the Hilbert-basis statement is unchanged. Nothing was dropped, and the conclusion is not weaker.

The squares give \(\|f-h\|_2<\varepsilon/2\) and \(\|h-g\|_2<\varepsilon/2\), so \(\|f-g\|_2<\varepsilon\). Uniform approximation gives \(\|G-P\|_\infty<\varepsilon\). On \([-\pi,\pi]\) one has \(G=g\), and \(P\) is periodic, so \(\|g-P\|_\infty<\varepsilon\) and therefore \(\|g-P\|_2<\varepsilon\). Then \(\|f-P\|_2\le\|f-g\|_2+\|g-P\|_2<2\varepsilon\). The cutoff does not add a third positive tolerance: \(|h-g|\le|h-\varphi|\) spends the same integral already allowed for \(\varphi\). The two contributions that remain are the continuous approximant, under \(\varepsilon\), and the trigonometric approximant, under \(\varepsilon\).

Lines 130–134, the statement of `thm:fourierl2`, are byte-identical with the parent, including the \(L^2\) convergence, Parseval's identity, and the converse for sequences in \(\ell^2(\Z)\). The opening clause of the proof, through “density of trigonometric polynomials is enough”, is the parent's clause. Theorem `thm:onb` makes density of the linear span equivalent to the expansion and to Parseval, and it makes the coefficient map an isometric bijection onto \(\ell^2\). Reaching within \(2\varepsilon\) for every \(\varepsilon>0\) is density. The parent proof stopped at the same \(2\varepsilon\).

## 6. The length

This is the smallest correct repair in the house voice. It is one paragraph of short sentences, which is the shape of the proofs around it. The linear formula is the existence of \(\chi\), and the one-sided limits are the continuity of \(G\). Those steps are not in Lemma 8.15, Theorem 10.7, or Corollary 4.20(b). Cutting them would leave an unproved existence or an unproved continuity. No citation in the paragraph is invented.

## 7. The rest of the pull request

At the head read, nothing else changed. The comparison of the file with its parent differs only on line 136. Line 128, the normalised inner product, is byte-identical. Lines 130–135, the theorem statement and `\begin{proof}`, are byte-identical. The first sentence of line 136, through “density of trigonometric polynomials is enough”, matches the parent. Line 137 is `\end{proof}`. Line 139, the Parseval paragraph, is byte-identical. The changed line adds no `\label`, `\caption`, `\begin`, or figure. No numbered environment was added.

Pull request 389, at this reading, has one commit, `c7bf081631fedbf59504e6f85bb4ae62bfcdbf36`, one changed file, and one insertion and one deletion. The base is `94d06361c859a43e834eba876d49e86a8b815bd3`. This note is a later commit on the same branch. It does not change the book line. `git diff --check` from the parent to the head read is clean.

## What was checked

The handoff `docs/review/volume8-loop-handoff.md` was read on `review/v8-loop-tracker` at `56b6a094b3e7bc3d038a6c6934da8e69448ed957`. The issue V8-R5-001 was read in `docs/review/volume8-round5-review.md` on `review/v8-round5` at `c1d65f4eb51bbb29e5a75c85a657be0053d117ad`. Round 5 scored 9/10 with regression count 0. The repaired paragraph was checked against that issue and against the Volume 7 sources named above. The theorem statement, the inner-product sentence at line 128, and the paragraph after the proof were read on both SHAs. The statements of Lemma 8.15, Theorem 10.7, and Corollary 4.20(b) were read, including the norm definition that opens the \(L^p\) chapter and the sentence in `prop:simpledense` that a complex function is a pair of real functions.

`python3 tools/cross_volume_citations.py` exited 0: cross-volume citations match 5448 numbered statements. The checker confirms that a cited number exists and has the cited kind. It does not test whether the statement is the fact the sentence names. The identification of Lemma 8.15 with `lem:abscont`, of Theorem 10.7 with `thm:ccdense`, and of Corollary 4.20 with `cor:weierstrass`, was read in the source, as above.

## What was not checked

`./build.sh` was not run. The chapter was not compiled. `xelatex` is not on `PATH`, and `latex` is not on `PATH`, and `pdflatex` is not on `PATH`. No Actions log was opened. This note records no CI result. No other volume was edited. The Volume 7 loop branches were not touched. The proof of Theorem 10.7 was read through its reduction to indicators; the Urysohn formula inside that proof was not re-derived. The proof of Corollary 4.20(b) was read; Stone–Weierstrass was not re-derived past the appeal that proof makes.
