# V8-R1-001 second review

Verdict: **approve**. The fix was not changed.

Reviewed the fix at `e147dda5de598a6b5e623ec39b2b2b7f6cb7ba1a`. Its parent is `48d34714f540f2337c6d68a65a2b3ed3ce1a730d`. The book diff is the Hilbert–Schmidt example in `volume8-analysis/chapters/ch03-operators.tex` (`ex:hilbertschmidt`, lines 64–100).

## What was checked

The old sentence asked Volume 7, Theorem 9.4, for approximation of finite-measure product sets by rectangles. That theorem is existence and uniqueness of the product measure. The new text uses it for the product measure and for the rectangle formula, and it proves the approximation itself.

`python3 tools/cross_volume_citations.py` reports that cross-volume citations match 5448 numbered statements. The same counter was printed for Volume 7. Jordan is Chapter 6, so measures are Chapter 7, products are Chapter 9, and \(L^p\) is Chapter 10. Theorem, proposition, lemma, corollary, definition, and example share one counter. The four citations in the new argument are the statements below.

- Proposition 7.2 is `prop:measureprops`. Part (a) is monotonicity, and \(\mu(B\setminus A)=\mu(B)-\mu(A)\) when \(A\subseteq B\) and \(\mu(A)<\infty\). Part (c) is continuity from below. Part (b) is countable subadditivity. The statements and proofs were read.
- Definition 7.3 is the \(\pi\)-\(\lambda\) definition. A \(\pi\)-system is closed under pairwise intersection. A \(\lambda\)-system contains the whole space, contains \(B\setminus A\) whenever \(A\subseteq B\) are both in it, and contains the union of every increasing sequence from it.
- Theorem 7.4 is Dynkin's theorem, `thm:dynkin6`: a \(\lambda\)-system that contains a \(\pi\)-system contains the generated \(\sigma\)-algebra. The statement and proof were read.
- Theorem 9.4 is the product measure, `thm:product`. For \(\sigma\)-finite measures there is a unique measure on the product \(\sigma\)-algebra with \((\mu\otimes\nu)(A\times B)=\mu(A)\nu(B)\), and the slice formula. The statement and proof were read. Approximation by rectangles is not in it.
- Proposition 10.6 is `prop:simpledense`, on a general measure space. For \(1\le p\le\infty\), simple functions that lie in \(L^p\) are dense in \(L^p\). For \(p<\infty\) they are exactly the finite sums \(\sum_i a_i\mathbf 1_{A_i}\) with \(\mu(A_i)<\infty\). A complex function is treated as a pair of real functions. The statement and proof were read.

The example still assumes \((X,\mu)\) is \(\sigma\)-finite, which is the hypothesis of Theorem 9.4 for \(\mu\otimes\mu\). Definition 7.1 says \(\sigma\)-finite means a countable union of finite-measure sets. The product chapter records that the sets may be taken increasing, and the proof of Theorem 9.4 uses that form. Partial unions stay finite by Proposition 7.2(b).

On a product-measurable \(E\) with \((\mu\otimes\mu)(E)<\infty\), the sets \(E_n=E\cap(X_n\times X_n)\) increase to \(E\). Proposition 7.2(c) and (a) give \((\mu\otimes\mu)(E\setminus E_n)\to0\), because \(\mu(E_n)\le\mu(E)<\infty\). The \(L^2\) distance of the indicators is the square root of that measure. It is enough to approximate indicators inside one square \(Y\times Y\) with \(\mu(Y)<\infty\).

The rectangle identity
\[
(A\times B)\setminus(C\times D)
=\bigl((A\setminus C)\times B\bigr)
\sqcup\bigl((A\cap C)\times(B\setminus D)\bigr)
\]
was checked: the two pieces are disjoint, sit in \(A\times B\), and cover the difference. Removing finitely many rectangles, one at a time, keeps a finite disjoint union. Adding rectangles one at a time writes an arbitrary finite union as a finite disjoint union. The complement of \(A\times B\) in \(Y\times Y\) is the displayed disjoint union of two rectangles. Pairwise intersections of rectangles are rectangles, so the intersection of two finite disjoint unions is again one, and so is a finite intersection of them. Complements and differences of finite disjoint unions therefore stay in that family. Every factor is a measurable subset of \(Y\), so both factors have finite measure.

The family \(\mathcal L\) matches Definition 7.3 on \(Y\times Y\). A measurable rectangle approximates itself, so the rectangles, including \(Y\times Y\), lie in \(\mathcal L\). They form a \(\pi\)-system; Volume 7 records the intersection formula before Theorem 9.4. For \(A\subseteq B\) in \(\mathcal L\), the symmetric difference of \(B\setminus A\) and \(R\setminus S\) is contained in \((A\,\triangle\,S)\cup(B\,\triangle\,R)\): off that union, membership in \(A\) and in \(B\) agrees with membership in \(S\) and in \(R\). Subadditivity gives measure less than \(\varepsilon\), and \(R\setminus S\) is a finite disjoint union of rectangles. For \(Q_k\uparrow Q\), Theorem 9.4 gives \((\mu\otimes\mu)(Y\times Y)=\mu(Y)^2<\infty\). Proposition 7.2(c) and (a), already cited for \(E\setminus E_n\), make the tail \((\mu\otimes\mu)(Q\setminus Q_N)\) arbitrarily small. The inclusion
\[
Q\,\triangle\,R\subseteq(Q\setminus Q_N)\cup(Q_N\,\triangle\,R)
\]
was checked in the two cases written in the text (the point lies in \(Q_N\), or it does not). An approximant of \(Q_N\) is then an approximant of \(Q\). Dynkin's theorem puts every set of \(\sigma(\text{rectangles in }Y)\) into \(\mathcal L\).

The trace paragraph was checked. The sets \(Q\) in the product \(\sigma\)-algebra of \(X\) for which \(Q\cap(Y\times Y)\) lies in that generated \(\sigma\)-algebra form a \(\sigma\)-algebra: \(X\times X\) meets \(Y\times Y\) in the rectangle \(Y\times Y\), complements meet it in relative complements, and countable unions pass inside the intersection. Every measurable rectangle of \(X\) meets \(Y\times Y\) in a measurable rectangle of \(Y\). So every product-measurable subset of \(Y\times Y\) lies in the generated \(\sigma\)-algebra, hence in \(\mathcal L\).

The indicator of such a disjoint union is a finite sum of kernels \(c_i\mathbf 1_{A_i}(x)\mathbf 1_{B_i}(y)\) with both factors of finite measure. Its \(L^2\) distance to \(\mathbf 1_Q\) is the square root of the measure of the symmetric difference. Proposition 10.6 puts finite-measure simple functions dense in \(L^2(\mu\otimes\mu)\). Approximating each indicator and taking the linear combination, the triangle inequality keeps a kernel of the same form. The passage from measure approximation to \(L^2\) density does not drop \(\sigma\)-finiteness or finite measure, and the conclusion is the same density the compactness step uses.

Each such kernel has range in the span of the corresponding \(\mathbf 1_{A_i}\). Those indicators lie in \(L^2(\mu)\) because the factors have finite measure, and \(\int_{B_i}|f|\,d\mu\le\|f\|_2\mu(B_i)^{1/2}\). The displayed bound is \(\|T\|\le\|k\|_2\), so \(L^2\) convergence of kernels is operator-norm convergence. Finite-rank operators are compact by the sentence before Proposition `prop:compactops`, and part (a) of that proposition closes compactness under norm limits. Part (b) gives the same conclusion on a Hilbert space. Theorem 4.8, cited in the proof of part (a), is `thm:compactmetric`: a metric space is compact if and only if it is complete and totally bounded. That statement was read. Its proof was not re-read.

`ch04-spectral.tex` line 309 is unchanged. It asks for density of finite linear combinations of finite-measure rectangle indicators. The example now proves that density for kernels with both factors of finite measure, which is the class whose indicators lie in \(L^2\). A null rectangle with one infinite factor is zero in \(L^2\). On separable \(L^2(\mu)\), each finite-measure factor expands in the Hilbert basis. If \((e_n)\) is a Hilbert basis then so is \((\overline{e_n})\), and
\[
\|f(x)g(y)\|_2=\|f\|_2\|g\|_2
\]
for \(f,g\in L^2(\mu)\), by Tonelli on \(|f(x)|^2|g(y)|^2\). Products of those partial sums lie in the span of \(e_m(x)\overline{e_n(y)}\). That span is therefore dense. The rest of the proposition, orthonormality and the coefficient identity, was read and does not use the deleted sentence.

`git show --stat e147dda5` changes only `volume8-analysis/chapters/ch03-operators.tex`, 28 insertions and 1 deletion. `git diff --check 48d34714 e147dda5` is clean. The diff contains no `\label`, `\caption`, `\fig`, `\begin`, or figure command. The example label `ex:hilbertschmidt` is outside the new lines. No numbered environment was added, so theorem and equation numbers in the chapter stay put. `ch04-spectral.tex` is absent from the diff.

## What was not checked

`./build.sh` was not run. Volume 8 was not compiled. No CI log was read. The proofs of Tonelli, Fubini, and the measurable-integral sentence at line 72 were not re-derived; that sentence is the unchanged wording from the parent, and Tonelli is Theorem 9.5. The other nine round-1 issues were not reviewed. Captions and diagram sources were not opened; they are absent from the diff.

## Issue log

| Problem | Resolution |
| --- | --- |
| None. | The argument stands. The book text was not edited. |

## Addendum for `2216b307`

Verdict: **approve**. This pass did not edit the book.

The head approved above is `2a07841e9dc4933ce13f6ab737e532580a235322`. The tracker records that Actions run 46200390629 failed `build (volume8-analysis)` with `Package orderchance Error: Box exceeds the 7x10 text height` at `chapters/ch03-operators.tex:100`, the old `\end{example}`. This pass did not re-open that log.

Commit `2216b3076125a17b34550d88a1e0c767774fa3d1` changes only `volume8-analysis/chapters/ch03-operators.tex`. `git diff --check 2a07841e 2216b307` is clean. The diff closes the example at the end of the claim and leaves the approximation argument as the following paragraphs. In `common/interior-boxes.tex`, `example` is one of the formal environments, and `oc formal` is an unbreakable `tcolorbox`. Those paragraphs are outside that environment. The error macro in `common/preamble.tex` measures an unbroken box, so ordinary paragraphs are not subject to it. This pass did not run XeLaTeX and did not measure the shortened box.

The sentences from "Exhaust \(X\)" through Proposition 10.6 are the same text as on `2a07841e`. The finite-rank sentence, the appeal to the displayed bound, and the appeal to Proposition `prop:compactops` moved into the example without a change of wording. The example now says that the argument below proves the density. The first paragraph after the box says that the density in Example `ex:hilbertschmidt` follows from Volume 7, Theorem 9.4, and from Dynkin's theorem. The argument still ends by proving that density, and the Fredholm section begins on the next line.

The example still states the claim that was checked above: for \(\sigma\)-finite \(\mu\) and \(k\in L^2(\mu\otimes\mu)\), the integral operator is compact and \(\|T\|\le\|k\|_2\); finite sums of kernels \(c_i\mathbf1_{A_i}(x)\mathbf1_{B_i}(y)\) with both factors of finite measure are dense; each such sum has finite rank; norm convergence of kernels gives compactness. "The displayed bound" is the inequality inside the example.

No `\begin` was added. The labels in the file are the same names in the same order. Lines after the example sit one line earlier because the example closes sooner. The shared counter therefore does not move. The diff contains no `\label`, `\caption`, `\fig`, font command, or macro definition. `ch04-spectral.tex` is absent from the diff. At line 309 it still says that finite linear combinations of finite-measure rectangle indicators are dense by this chapter's kernel approximation. Those paragraphs prove that density.

## What was not checked in this addendum

`./build.sh` was not run, and Volume 8 was not compiled, so the new box height was not measured. The Actions log for `2a07841e` was not re-opened. The other nine fixes were not re-reviewed.

## Issue log for this addendum

| Problem | Resolution |
| --- | --- |
| None. | The move stands. The book text was not edited. |
