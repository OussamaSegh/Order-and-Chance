# Volume 8, round 1 review

Reviewed `8f149efcbe0e4f6ad85fc3a7ae4447116c938dfa` (`origin/main` at review time). Sources: `volume8-analysis/`. Intent: `docs/plan/book-08.md`. No book file was edited.

**Score: 8/10.**

The pillars stand. Hahn–Banach, the three Baire consequences, orthogonal projection, the matrix spectral theorem, singular values, the graph bounds that were recalculated (friendship through Huang, Cheeger, Nilli, Bass, Kesten–McKay), Fredholm, the compact spectral theorem, Mercer, Plancherel, finite Fourier analysis, Haar measure on \(\mathbb Q_p\), Dixon, Hadamard factorisation, and Wiener–Ikehara were read against their proofs and hold. One numbered example does not finish the approximation it uses, and nine further sentences are locally false or name the wrong result. That is short of a false main theorem, and it is more than a handful of slips.

Volume 1 sets the chapter counter to \(-1\), so its language chapter is Chapter 0. Theorem, proposition, lemma, corollary, definition, and example share one counter. The Gram citation below was checked against that rule. It is not an off-by-one from Chapter 0.

## Issues

V8-R1-001 | major | `volume8-analysis/chapters/ch03-operators.tex:72` | The Hilbert–Schmidt example says finite-measure product sets are approximated by finite unions of measurable rectangles, citing Volume 7, Theorem 9.4. That theorem (`volume7-spaces/chapters/ch08-products.tex`, `thm:product`) is existence and uniqueness of \(\mu\otimes\nu\), with the slice formula. Its proof uses Dynkin’s theorem. It does not approximate sets by rectangles, and Volume 7 has no other lemma that does. Rectangle kernels are then treated as dense, so compactness of a general kernel is not established. `ch04-spectral.tex:309` uses this sentence as the product-basis completeness step. The operator bound \(\|T\|\le\|k\|_2\) on the same page is in order. | Prove the approximation, for finite measure, by finite disjoint unions of finite-measure rectangles, and cite that lemma. Leave Theorem 9.4 as the product measure.

V8-R1-002 | minor | `volume8-analysis/chapters/ch02-hilbert.tex:53` | The caption says the angle between \(x-p\) and \(c-p\) is obtuse for every \(c\in C\). Theorem `thm:projection` gives \(\operatorname{Re}\langle x-p,c-p\rangle\le 0\), which includes right angles. On the half-space \(\{y:\langle a,y\rangle\le 0\}\) with \(\|a\|=1\), the projection of \(a\) is \(0\), and every boundary vector orthogonal to \(a\) makes a right angle. The point \(c=p\) determines no angle. The next sentence of the caption already calls the subspace case a right angle. | Say the angle is right or obtuse for every \(c\ne p\). Leave the picture’s typography alone.

V8-R1-003 | minor | `volume8-analysis/chapters/spectral-expansion.tex:272` | The diameter solution says \(0<\lambda<d\) because connectedness on at least two vertices gives \(d>0\) and trace zero stops the remaining eigenvalues from all vanishing. Those facts give \(d>0\) and \(\lambda>0\). They do not give \(\lambda<d\). A connected \(d\)-regular bipartite graph has \(\lambda=d\). The exercise already assumes \(\lambda<d\), and the walk-mixing solution in the same file records the bipartite case. The lower bound \((A^t)_{uv}\ge d^t/n-\lambda^t\) is right. | Keep \(\lambda<d\) as the hypothesis of the exercise. Use connectedness and trace zero only for \(d>0\) and \(\lambda>0\).

V8-R1-004 | minor | `volume8-analysis/chapters/ch05-fourier.tex:204` | Young’s inequality is said to come from interpolating the endpoint convolution estimates in Volume 7, Proposition 10.9 and Exercise 10.1. Proposition 10.9 (`prop:convolution` in `volume7-spaces/chapters/ch09-lp.tex`) is the endpoints \(\|f*g\|_p\le\|f\|_1\|g\|_p\) and \(\|f*g\|_\infty\le\|f\|_p\|g\|_q\). Exercise 10.1 is `ex:youngconv`, the general bound \(\|f*g\|_r\le\|f\|_p\|g\|_q\). | Cite only Proposition 10.9 for the endpoints.

V8-R1-005 | minor | `volume8-analysis/chapters/ch05-fourier.tex:217` | Mollification of an \(h\in C_c\) is said to give uniformly convergent \(C_c^\infty\) approximants, supported in one compact, by Volume 7, Theorem 10.10(b). Theorem 10.10(b) (`thm:approxid`) says \(f*\varphi_t\to f\) at continuity points, uniformly on sets of uniform continuity. Smoothness and compact support of \(g*\varphi_t\) are Theorem 10.11 (`thm:smoothdense`). | Cite 10.10(b) for uniform convergence and 10.11 for the smooth compactly supported approximants.

V8-R1-006 | minor | `volume8-analysis/chapters/ch07-finite.tex:484` | The solution says the checks for \(p>5\), \(p=3\), and \(p=5\) prove both directions of “every nonzero residue is a sum of two nonzero squares exactly for primes \(p\ge 7\)” (the exercise at line 377). The formula gives \(N(a)\ge(p-5)/4>0\) for odd \(p>5\), and \(N(1)=0\) for \(p=3\) and \(p=5\). It does not treat the prime \(2\). Modulo \(2\), the only nonzero square is \(1\), and \(1+1\equiv 0\), so \(1\) is not such a sum. The criterion is true; the converse is not proved. | Add that one-line check for \(p=2\).

V8-R1-007 | minor | `volume8-analysis/chapters/ch09-complex.tex:204` | Borel–Carathéodory (Volume 6, Lemma 6.5) is said to bound \(|h|\) on \(|z|\le 3R/2\) by \(6A_R\). Lemma 6.5 (`lem:borel` in `volume6-crossroads/chapters/ch06-zeros.tex`) bounds derivatives only: for \(k\ge 1\) and \(|z|\le r<R\), \(|h^{(k)}(z)|\le 2Ak!\,R/(R-r)^{k+1}\). The constant \(6\) is the right bound for \(|h|\). The proof of that lemma gives \(|a_n|R^n\le 2A\), so on the disc of radius \(2R\) one has \(|h(z)|\le 2Ar/(R-r)=6A_R\) at \(r=3R/2\). The later Cauchy estimate is consistent with that bound. | Derive \(|h|\le 6A_R\) from the coefficient bound in the proof of Lemma 6.5.

V8-R1-008 | minor | `volume8-analysis/chapters/ch09-complex.tex:305` | Reflection (Volume 5, Theorem 5.13) is said to give \(|\Gamma(iy)|^2=\pi/(y\sinh\pi y)\). Theorem 5.13 (`thm:reflection`) is Euler’s formula for real non-integral \(x\). It does not apply at \(iy\). The complex identity is Volume 5, Theorem 9.36(c) (`thm:gammac`). From that, \(\Gamma(1-iy)=(-iy)\Gamma(-iy)\) and \(\sin(i\pi y)=i\sinh(\pi y)\) give the modulus formula. The rational certificate \(|P|<1.6\cdot 10^{-6}\) was recomputed and holds. | Cite Theorem 9.36(c).

V8-R1-009 | minor | `volume8-analysis/chapters/ch09-complex.tex:471` | The same real theorem is cited for \(\Gamma(s)\Gamma(1-s)=\pi/\sin(\pi s)\) on the complex line \(0<\operatorname{Re}s<1\). Theorem 5.13 does not apply there. Theorem 9.36(c) does. | Cite Theorem 9.36(c).

V8-R1-010 | minor | `volume8-analysis/chapters/ch11-harder.tex:405` | The Gram construction used for the Welch eigenvalues is placed in Volume 1, Chapter 8. With the chapter counter at \(-1\), Chapter 7 is linear algebra and Chapter 8 is calculus. The Gram matrix and the Gram determinant are Theorem 7.10 in `volume1-first-principles/chapters/ch07-linear-algebra.tex`. Chapter 8 does not construct Gram matrices. The nearby citation of the fundamental theorem of algebra as Volume 1, Chapter 6 is right. | Change Chapter 8 to Chapter 7.

Counts: 0 critical, 1 major, 9 minor.

## Citations checked, and not issues

`python3 tools/cross_volume_citations.py` exited 0: cross-volume citations match 5448 numbered statements. That checker does not test definitions, examples, or whether an existing number is the fact the sentence names. Those were opened when a sentence relied on them.

Opened and matched:

- Volume 7, Definition 6.5 is the winding number, Proposition 6.6 is its properties, and Theorem 6.10 is the Jordan curve theorem. The polygon file is part of Chapter 6, so the count is not the seven environments in `jordan.tex` alone.
- Volume 7, Theorem 9.4 is the product measure. Theorem 10.10 is approximate identities. Theorem 10.11 is mollification. Proposition 10.9 is the convolution endpoints. Exercise 10.1 is general Young. Exercise 10.3 is the one-function interpolation used in the three-lines argument.
- Volume 5, Theorem 5.13 is the real reflection formula. Theorem 9.36(c) is the complex formula. Exercise 5.7 is \(\Gamma'(1)=-\gamma\).
- Volume 6, Lemma 6.5 is Borel–Carathéodory, the derivative bound.
- Volume 3, Section 11.4 is abelian Fourier analysis, including \(|\widehat G|=|G|\). Theorem 11.14 is that Fourier theorem, including \(\sum_\chi\chi(x)=0\) for \(x\ne 0\). Example B.15 is the eight binary words of length 7 at distance 4, which is the dual enumerator \(X^7+7X^3Y^4\).
- Volume 1, Chapter 7 holds the Gram matrix. Chapter 8 is the integral chapter.

A source parse, not a TeX run: 729 labels under `volume8-analysis/`, no duplicate, every `\ref` and `\eqref` resolves, and every exercise has one hint and one solution.

## Recomputed and left as correct

- Cauchy–Schwarz after substituting \(t=\langle x,y\rangle/\|y\|^2\): the complex expansion really is \(\|x\|^2-|\langle x,y\rangle|^2/\|y\|^2\).
- Cycle comparison: \(h(C_n)/\sqrt{2d\mu_2}\to 1/\pi\). Petersen mixing gives an independent set of size at most 4.
- Hausdorff–Young parameter \(\theta=2-2/p\).
- MacWilliams reduction of the length-7 Hamming enumerator to \(X^7+7X^3Y^4\).
- \(|\Gamma(iy)|^2=\pi/(y\sinh\pi y)\) from the complex reflection formula, and the certificate \(|P|<1.6\cdot 10^{-6}\). With \(\pi>314159/100000\) and \(\ln 2<173287/250000\), one has \(\pi^2/\ln 2>7117/500\). The partial sum of 70 terms of \(\exp(7117/500)\) exceeds \(50000000/33\), and the resulting rational upper bound is about \(1.591\cdot 10^{-6}\).

## Considered and not issued

- `spectral-expansion.tex:300`. An edge between opposite depth-\(r\) vertices closes a cycle of length \(2r+2\). Girth at least \(2r+2\) allows it, and the edge does not change the vertex count. The sentence stands.
- `spectral-expansion.tex:296`. “Each nonempty proper segment has one boundary edge” follows the definition of the sweep sets as the initial and terminal segments. Those sets have one boundary edge.
- `linear-ch08-graphs.tex:251`. The remark states \(bs(f)\le 2s(f)^4\) and says the reduction is not proved in the chapter. The constant was not rederived, and no counterexample was found.

## Not checked

`./build.sh` was not run. No Actions log was opened. TikZ geometry was not redrawn. The low-rank tails \(0.28\), \(0.12\), and \(0.05\), the pseudospectra, the Kesten–McKay histogram, and the Fiedler drawing were not recomputed in this review. Quoted external bounds were not reopened: Pellegrino’s cap in \(\mathbb F_3^4\), the FunSearch capacity, the Kelley–Meka comparison, the de Bruijn–Wilf gap, and the August 2026 Hadamard-order announcement. Historical publication data were not rechecked. Not every line of every solution was recalculated; the solutions attached to the issues above were.

## Exact next step

From `8f149efcbe0e4f6ad85fc3a7ae4447116c938dfa`, open one PR that fixes only V8-R1-001, by supplying the rectangle approximation in `volume8-analysis/chapters/ch03-operators.tex` and not citing Volume 7, Theorem 9.4 for it. A different reviewer then writes `docs/review/volume8-r1-001-review.md` on that fix branch. Do not merge until CI is green on the reviewed head. Do not edit other volumes, and do not change theorem numbers.
