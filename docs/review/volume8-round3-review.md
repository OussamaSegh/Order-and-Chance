# Volume 8, round 3 review

Reviewed `637bb8e7701a90fe2986a9a4dd7d86e4200d9947` (`origin/main` at review time, after the squash merges of the nine round-2 fix pull requests). Sources: `volume8-analysis/`. Intent: `docs/plan/book-08.md`. No book file was edited.

**Score: 9/10.**

Regression count: **0**. The ten round-1 repairs and the nine round-2 repairs are still in the text, and each one still says the fact the cited source proves. Neither change in `ch07-finite.tex` was lost. V8-R2-008 remains a false positive. One further sentence attributes a true consequence to a corollary that does not state it. No numbered theorem that was re-read on this pass was false.

Volume 1 sets the chapter counter to \(-1\), so its language chapter is Chapter 0. Theorem, proposition, lemma, corollary, definition, and example share one counter. The Gram citation fixed in round 1 was checked again against that rule: Volume 1, Theorem 7.10 is the Gram determinant, in Chapter 7.

## Issues

V8-R3-001 | minor | `volume8-analysis/chapters/ch01-banach.tex:39` | The sentence says that in finite dimension all norms are equivalent and every linear map is bounded, citing Volume 7, Corollary 4.6. That corollary (`cor:norms` in `volume7-spaces/chapters/ch04-compact.tex`) states that any two norms on \(\R^n\) or \(\C^n\) are Lipschitz equivalent, that every finite-dimensional normed space is therefore complete, and that its compact subsets are exactly its closed bounded subsets. It does not state that every linear map on a finite-dimensional space is bounded. Boundedness follows in one estimate from the equivalence, once the map is bounded for a single norm, and Volume 7 has no numbered statement of that operator fact. The later use of the same corollary, that a linear bijection \(\mathbb K^n\to E\) is a homeomorphism, matches the equivalence the corollary does prove. | Cite Corollary 4.6 for the equivalence of norms. Derive boundedness of a linear map from that equivalence in the same sentence. Leave the corollary's number alone.

Counts: 0 critical, 0 major, 1 minor.

## Regression check

Round-1 fixes are the squash merges #363–#372. Round-2 fixes are the squash merges #375, #376, #377, #378, #382, #379, #380, #381, and #383. Each changed passage was read on this SHA, and the cited source was opened. Regression count: **0**. No replacement introduced a new error in the surrounding argument.

| Issue | Result |
| --- | --- |
| V8-R1-001 | The rectangle argument is `ch03-operators.tex:76–99`. Finite unions of measurable rectangles reduce to finite disjoint unions. The approximable sets form a \(\lambda\)-system in the sense of Volume 7, the definition at line 119 of `ch06-measures.tex`: the square is included, proper differences stay in the family, and increasing unions do, using finiteness of \(\mu(Y)^2\) from Volume 7, Theorem 9.4. Dynkin's theorem is Theorem 7.4. Proposition 7.2(c) and (a) are continuity from below and subtraction of a finite measure. Proposition 10.6 is density of finite-measure simple functions in \(L^2\). `ch04-spectral.tex:309` still uses that density for the product basis. The symmetric-difference estimate in the increasing-union step covers both pieces of \(Q\,\triangle\,R\). |
| V8-R1-002 | Superseded by V8-R2-001. The caption no longer says obtuse. |
| V8-R1-003 | Exercise `spectral:ex:diameter` assumes \(\lambda<d\). Connectedness on at least two vertices and trace zero are used only for \(d>0\) and \(\lambda>0\). The lower bound \((A^t)_{uv}\ge d^t/n-\lambda^t\) is unchanged. |
| V8-R1-004 | Young's inequality cites only Volume 7, Proposition 10.9. That proposition is the pair \(\|f*g\|_p\le\|f\|_1\|g\|_p\) and \(\|f*g\|_\infty\le\|f\|_p\|g\|_q\). Exercise 10.1 remains the general Young bound and is not cited here. |
| V8-R1-005 | Mollification cites Theorem 10.11 for the smooth compactly supported approximants. The proof of that theorem records that \(g*\varphi_t\) is supported in the \(t\)-neighbourhood of the support of \(g\). Theorem 10.10(b) is uniform convergence of a bounded uniformly continuous function, which applies to \(h\in C_c\). |
| V8-R1-006 | The prime \(p=2\) is checked at `ch07-finite.tex:484`: the only nonzero square is \(1\), and \(1+1\equiv 0\). The formula for odd \(p\) and the checks at \(p=3\) and \(p=5\) are unchanged. |
| V8-R1-007 | The bound \(\lvert h\rvert\le 6A_R\) is derived from the coefficient estimate in the proof of Volume 6, Lemma 6.5. On the circle of radius \(2R\), that estimate is \(\lvert a_n\rvert(2R)^n\le 2A_R\). At radius \(3R/2\) the geometric series equals \(6A_R\). The logarithm is supplied by the book's own Corollary `cor:hsc` on a star-shaped disc, and the later Cauchy estimate uses this bound. |
| V8-R1-008 | \(\lvert\Gamma(iy)\rvert^2\) cites Volume 5, Theorem 9.36(c), then part (b) for \(\Gamma(1-iy)=(-iy)\Gamma(-iy)\), and conjugation of the integral in part (a) on \(\operatorname{Re}z>0\). The algebra gives \(\pi/(y\sinh\pi y)\) for \(y\ne 0\). The real reflection formula, Theorem 5.13, is not used. |
| V8-R1-009 | The strip identity \(\Gamma(s)\Gamma(1-s)=\pi/\sin(\pi s)\) cites Theorem 9.36(c), which is the identity on \(\C\setminus\Z\). |
| V8-R1-010 | The Gram citation is Volume 1, Chapter 7. Theorem 7.10 in that chapter is the Gram determinant. Chapter 8 is the integral chapter. |
| V8-R2-001 | The caption at `ch02-hilbert.tex:53` says the angle lies in \([\pi/2,\pi]\) whenever \(c\ne p\) and \(x\ne p\). Theorem `thm:projection` gives \(\operatorname{Re}\langle x-p,c-p\rangle\le 0\), which is that closed interval, including the straight angle. The subspace sentence still says the angle is right. |
| V8-R2-002 | `ch09-expanders.tex:202` names Schur's test and a Catalan lower bound in Volume 12, Chapter 8. Theorem 8.13 there bounds the free-group walk by Schur's test with weight \((2k-1)^{-\lvert g\rvert/2}\), and the matching lower bound is the Catalan count from the central binomial coefficient. |
| V8-R2-003 | Continuous functional calculus cites Volume 7, Corollary 4.20(a). That part is polynomial density on a compact subset of \(\R^n\). Theorem 4.19 remains Stone–Weierstrass, and the Hilbert-space chapter still cites it as 4.19(b) for the torus. |
| V8-R2-004 | The smooth cutoff cites Volume 7, Theorem 10.11 for smoothness. The support sentence is separate: the mollifier kernel is supported in the ball of radius \(t\), which forces the values \(0\) and \(1\). Lines that cite Theorem 10.10 still use it for \(L^1\) or uniform convergence of an approximate identity. |
| V8-R2-005 | At `ch07-finite.tex:188`, irreducibility of \(\Phi_p(x)=1+x+\cdots+x^{p-1}\) is taken from the proof of Volume 3, Proposition 10.9, which records that fact. Division is Volume 3, Proposition 8.5: \(P(\alpha)=0\) if and only if the minimal polynomial divides \(P\), and that polynomial is the only monic irreducible with root \(\alpha\). The coprimeness \(\Phi_p(1)=p\ne 0\) and the evaluation \(c=pR(1)\) are unchanged. |
| V8-R2-006 | At `ch07-finite.tex:210`, \(G(1;n)=\varepsilon_n\sqrt n\) for odd \(n\) is called Dirichlet's evaluation in Volume 5, Theorem 8.14. That theorem is \(G(n)=\frac{(1+i)(1+i^{-n})}{2}\sqrt n\), and its odd cases are \(\sqrt n\) and \(i\sqrt n\). The proof is the Fourier series of the periodized chirp, Theorem `thm:dirichletfourier`, together with the Fresnel integral in Lemma 8.13. Poisson summation is the separate Theorem 8.9 and is not cited for the sign. |
| V8-R2-007 | Karamata's approximation of a continuous function on \([0,1]\) cites Volume 7, Corollary 4.20(a). |
| V8-R2-008 | False positive, confirmed again. No repair was made, and none is needed. The label `linear:ex:vandermondelgv` sits on an `exercise` environment, and the cross-reference at `linear-ch02-volume.tex:319` says Problem. `ch11-harder.tex` renews `\ocExName` to Problem, with no group and no later restoration. `main.tex` inputs that chapter before the appendix, so the heading macro is already Problem when the appendix exercise is typeset. The exercise box prints `\ocExName`. For the EPUB, `\begin{exname}Problem\end{exname}` stands outside the PDF-only block that `tools/epub_prep.py` removes, and `tools/epub.lua` keeps the name in force from that marker. Changing the word to Exercise would disagree with the heading. |
| V8-R2-009 | The Pick sentence is gone. The shoelace sum for \((0,0),(4,0),(5,3),(2,5),(-1,2)\) is \(0+12+19+9+0=40\), and the area is \(20\). The half-integer claim is the absolute value of one determinant after translation. |
| V8-R2-010 | The remark points to Volume 3, Chapter 7, for rational canonical form and does not say that chapter proves transpose similarity. Theorem 7.10 there is similarity by equality of invariant factors. The complex transpose corollary in this appendix is proved from the Jordan criterion and the rank of a transpose, without that claim. |

## Citations checked, and not issues

`python3 tools/cross_volume_citations.py` exited 0: cross-volume citations match 5448 numbered statements. That checker does not test whether an existing number is the fact the sentence names. The mismatch above was opened in the source. Definitions, examples, sections, and appendix letters are outside its kind list; those that Volume 8 uses were opened separately.

A source parse, not a TeX run: 729 labels under `volume8-analysis/`, no duplicate, every `\ref` and `\eqref` resolves, and all 300 exercises have one hint and one solution.

Opened and matched, besides the regression table:

- Volume 7, Theorem 4.19(b) is the complex Stone–Weierstrass theorem. The character span of the torus is cited that way. Corollary 4.20(a) is real polynomial density.
- Volume 7, Theorem 10.10(b) is uniform convergence on sets of uniform continuity. Theorem 10.11 is smoothness of mollification, and its proof records the support neighbourhood.
- Volume 5, Theorem 8.14 is Gauss's sign. Theorem 8.9 is Poisson summation. Theorem 8.3 is the self-Fourier Gaussian, and the rescaling used for the standard Gaussian measure does give \(e^{-\lvert u\rvert^2/2}\).
- Volume 3, Proposition 8.5 is the minimal polynomial. Proposition 10.9 is the cyclotomic Galois injection, and its proof records that \(\Phi_p\) is irreducible. Theorem 7.10 is rational canonical form. Section 11.4 is abelian Fourier analysis, including \(\lvert\widehat G\rvert=\lvert G\rvert\). Example B.15 is the eight binary words of length 7 at distance 4. Appendix A is the positive-matrix appendix: Theorem A.1 is Perron, Theorem A.6 is Frobenius, and Exercise A.2 is the row-sum bound. Appendix D is the Paley appendix.
- Volume 1, Theorem 7.10 is the Gram determinant. Chapter 3 holds Cesàro's theorem. Chapter 6 is the fundamental theorem of algebra. Chapter 9 is the inequality chapter, where Cauchy–Schwarz is proved.
- Volume 12, Theorem 8.13 is Kesten's return radius. Chapter 8 is the networks chapter. Chapter 1 proves the uniform almost-sure convergence of the Karhunen–Loève series that Volume 8 defers.
- Volume 2, Theorem 6.5 is reciprocity by the lattice count, and Exercise 6.7 is the Gauss-sum proof. Theorem 7.3 is the two-square criterion.
- Volume 6, Theorem 3.6 makes a nonprincipal \(L(s,\chi)\) holomorphic on \(\operatorname{Re}s>0\) and every such \(L\)-function nonzero for \(\operatorname{Re}s>1\). Theorem 5.2 excludes zeros on \(\operatorname{Re}s=1\), including at \(1\) for a nonprincipal character. Example 3.11 is \(L(1,\chi_{-4})=\pi/4\). Lemma 6.5 is the derivative form of Borel–Carathéodory, and its proof gives \(\lvert a_n\rvert R^n\le 2A\). Theorem 7.10 is von Koch's equivalence for \(\psi(x)-x\).
- Volume 4, Chapter 6 defines \(\varphi_X(t)=\mathbb E e^{itX}\). Chapter 12 is Brownian motion, with covariance \(\min(s,t)\).
- Volume 7, Problem 13.16 is the Cantor-measure exercise whose numerical product is \(0.37143\ldots\). The printed name in that chapter is Problem.
- The complex \(L^p\) dual reconstructs the density from the real and imaginary parts on real-valued inputs, then tests \(f=\lvert g\rvert^{q-1}\overline{\operatorname{sgn} g}\) for \(p>1\) and a finite-measure slice of the level set for \(p=1\).
- The two-square Dirichlet series satisfies \(F(s)^2=\zeta(s)L(s,\chi_4)(1-2^{-s})^{-1}P(s)\), and \((\sigma-1)F(\sigma)^2\to(\pi/2)P(1)\). With \(K=2^{-1/2}P(1)^{1/2}\) this is the stated square-root asymptotic, and Karamata's factor \(\Gamma(3/2)=\sqrt\pi/2\) produces the \(2K\) in the weighted sum.
- Hausdorff–Young uses \(\theta=2-2/p\). Huang's interlacing index is \(\lambda_{2^{n-1}}(A_n)=\sqrt n\). The Loewner pair has \(\det(A-B)=9/200\) and \(\det(A^2-B^2)=-25219/40000\).

The Hadamard paragraph matches the abstract of arXiv:2610.27175: Alpöge, Voinov and Reynolds-Haertle announced the twelve orders below 2000, including 668, in August 2026, and Egan, Kotsireas, London and Ó Catháin verify that a Hadamard matrix is known at every positive multiple of four below 2000.

## Not checked

`./build.sh` was not run. `xelatex` is not installed on this machine, and no TeX binary was on `PATH`. No Actions log was opened. TikZ geometry was not redrawn. Not every numbered proof was re-derived line by line. The low-rank tails, the pseudospectra, the Kesten–McKay histogram, the rational certificate \(\lvert P\rvert<1.6\cdot 10^{-6}\), and the decimal \(0.7642236535\ldots\) of the Landau–Ramanujan constant were not recomputed; the closed form of that constant was. The submission and revision dates 19 October and 3 November 2026 on arXiv:2610.27175 were not read off the version list. Quoted external bounds other than that Hadamard announcement were not reopened: Pellegrino's cap in \(\mathbb F_3^4\), the FunSearch capacity, the Kelley–Meka comparison, and the de Bruijn–Wilf gap.

## Exact next step

From `637bb8e7701a90fe2986a9a4dd7d86e4200d9947`, open one pull request that fixes only V8-R3-001, by rewriting the finite-dimensional sentence in `volume8-analysis/chapters/ch01-banach.tex` so that Volume 7, Corollary 4.6 is cited for equivalence of norms, and boundedness of a linear map is derived from that equivalence. A different reviewer then writes `docs/review/volume8-r3-001-review.md` on that fix branch. Do not merge until CI is green on the reviewed head. Do not edit other volumes, and do not change theorem numbers.
