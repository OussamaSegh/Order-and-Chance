# Volume 8, round 2 review

Reviewed `257b78fae7f5d35fdfb6ba1686806424cfdcc8b7` (`origin/main` at review time). Sources: `volume8-analysis/`. Intent: `docs/plan/book-08.md`. No book file was edited.

**Score: 8/10.**

The ten round-1 repairs are in the text. Nine of the replacement sentences close, including the rectangle approximation. The projection caption now allows a right angle, and it still calls a straight angle obtuse. Nine further sentences name the wrong result. No numbered theorem that was re-read on this pass was false.

Volume 1 sets the chapter counter to \(-1\), so its language chapter is Chapter 0. Theorem, proposition, lemma, corollary, definition, and example share one counter. The Gram citation fixed in round 1 was checked again against that rule: Volume 1, Theorem 7.10 is the Gram determinant, in the linear-algebra chapter.

## Issues

V8-R2-001 | minor | `volume8-analysis/chapters/ch02-hilbert.tex:53` | The caption says that whenever \(c\ne p\) and \(x\ne p\), the angle between \(x-p\) and \(c-p\) is right or obtuse. Theorem `thm:projection` gives \(\operatorname{Re}\langle x-p,c-p\rangle\le 0\), so the angle lies in \([\pi/2,\pi]\). The value \(\pi\) occurs. On \(C=[-1,1]\), the point \(x=2\) projects to \(p=1\), and \(c=-1\) gives \(\langle x-p,c-p\rangle=\langle 1,-2\rangle=-\|x-p\|\|c-p\|\). A straight angle is neither right nor obtuse. The subspace sentence is already correct. | Say the angle lies in \([\pi/2,\pi]\). Leave the picture's typography alone.

V8-R2-002 | minor | `volume8-analysis/chapters/ch09-expanders.tex:202` | The return radius of the free group on \(k\) generators is said to receive a generating-function proof in Volume 12, Chapter 8. That chapter is `volume12-random-motion/chapters/ch08-networks.tex`. Theorem 8.13 (`thm:kesten`) bounds the walk by Schur's test with weight \((2k-1)^{-|g|/2}\), and the matching lower bound is a Catalan count from the central binomial coefficient. The proof does not use a generating function. The chapter number is right. | Name Schur's test and the Catalan lower bound.

V8-R2-003 | minor | `volume8-analysis/chapters/ch04-spectral.tex:417` | Polynomial density on a compact real spectrum is cited as the compact-subset Weierstrass theorem, Volume 7, Theorem 4.19. Theorem 4.19 is Stone–Weierstrass (`thm:sw`). The polynomial statement is Corollary 4.20(a) (`cor:weierstrass`): on a compact subset of \(\R^n\), real polynomials in the coordinates are dense. The sentence applies that statement to real and imaginary parts. The same volume already cites the split correctly in `ch02-hilbert.tex` at lines 150 and 166. | Cite Corollary 4.20(a).

V8-R2-004 | minor | `volume8-analysis/chapters/ch06-distributions.tex:16` | A smooth cutoff is obtained by mollifying an indicator, cited as Volume 7, Theorem 10.10. Theorem 10.10 (`thm:approxid`) is convergence of approximate identities. Smoothness of convolution against a mollifier is Theorem 10.11 (`thm:smoothdense`). The proof of that theorem records that the kernel \(\varphi_t\) is supported in the ball of radius \(t\), which is what forces the convolution to equal \(1\) near \(K\) and to vanish outside \(\Omega\) for small \(t\). Lines 46 and 110 cite Theorem 10.10 for \(L^1\) convergence and for uniform convergence of derivatives, and those uses match the statement. | Cite Theorem 10.11 for the smooth cutoff, and keep the support reason for the values \(0\) and \(1\).

V8-R2-005 | minor | `volume8-analysis/chapters/ch07-finite.tex:188` | Chebotarev's proof says the minimal polynomial \(\Phi_p(x)=1+x+\cdots+x^{p-1}\) divides \(D\) over \(\Q\), citing Volume 3, Proposition 10.9. Proposition 10.9 (`prop:cyclo`) states that \(K(\zeta_n)/K\) is Galois and that \(\operatorname{Gal}(\Q(\zeta_p)/\Q)\) is cyclic of order \(p-1\). Its proof records that \(\Phi_p\) is irreducible. The division property is Proposition 8.5 (`prop:minpoly`): \(P(\alpha)=0\) if and only if the minimal polynomial divides \(P\), and that polynomial is the only monic irreducible with root \(\alpha\). | Cite Proposition 8.5 for the division, and take the irreducibility of \(\Phi_p\) from the proof of Proposition 10.9.

V8-R2-006 | minor | `volume8-analysis/chapters/ch07-finite.tex:210` | The odd-order evaluation \(G(1;n)=\varepsilon_n\sqrt n\) is said to have been proved analytically by Poisson summation. Volume 5, Theorem 8.14 (`thm:gausssign`) states the evaluation. Its proof is Dirichlet's Fourier series of the periodized chirp, using the Fresnel integral in Lemma 8.13. Poisson summation is the separate Theorem 8.9. The formula and the theorem number are right. | Replace "by Poisson summation" with Dirichlet's evaluation in Theorem 8.14.

V8-R2-007 | minor | `volume8-analysis/chapters/ch10-tauberian.tex:124` | The same Weierstrass number is wrong in Karamata's argument. Continuous functions on \([0,1]\) are approximated by polynomials, cited as Volume 7, Theorem 4.19. That theorem is Stone–Weierstrass. The polynomial density used here is Corollary 4.20(a). | Cite Corollary 4.20(a).

V8-R2-008 | minor | `volume8-analysis/chapters/linear-ch02-volume.tex:319` | The binomial-Vandermonde exercise calls `linear:ex:vandermondelgv` a Problem. That label sits on an Exercise in Appendix B. Only `ch11-harder.tex` switches the exercise name to Problem, by renewing `\ocExName`. The printed heading of the target is Exercise, and the reference number itself is the appendix number. | Change "Problem" to "Exercise".

V8-R2-009 | minor | `volume8-analysis/chapters/linear-ch02-volume.tex:381` | The lattice-triangle solution cites Pick's theorem as Volume 9, Chapter 9. In `volume9-shapes/main.tex` that chapter is the hyperbolic plane. Pick's theorem is not stated there, and a search of the series finds no statement of it. The half-integer area is the determinant already written in the solution, and the solution says the citation is unnecessary. | Delete the Pick sentence.

V8-R2-010 | minor | `volume8-analysis/chapters/linear-ch03-eigen.tex:155` | The remark says Volume 3, Chapter 7, proves that every square matrix is similar to its transpose. Chapter 7 proves rational canonical form: Theorem 7.10 (`thm:frobenius`) is similarity by equality of invariant factors. `volume3-symmetry/chapters/ch07-modules.tex` does not mention the transpose. The complex case is proved in this appendix by Corollary `linear:cor:transpose`. | Keep the pointer to rational canonical form. Delete the claim that Chapter 7 proves transpose similarity.

Counts: 0 critical, 0 major, 10 minor.

## Regression check

Round-1 fixes are the squash merges #363–#372, now on this SHA. Each changed passage was read in the current source. Regression count: **1**. The residual is V8-R2-001.

| Issue | Result |
| --- | --- |
| V8-R1-001 | The rectangle argument is `ch03-operators.tex:76–99`. Finite unions of measurable rectangles reduce to finite disjoint unions, the approximable sets form a \(\lambda\)-system in the sense of Volume 7, line 119 of `ch06-measures.tex`, and Dynkin's theorem (Theorem 7.4) puts the trace of the product \(\sigma\)-algebra into that family. Proposition 10.6 then gives \(L^2\) density of the finite-measure rectangle kernels. `ch04-spectral.tex:309` uses that density. |
| V8-R1-002 | Right angles are included, and the cases \(c=p\) and \(x=p\) are excluded. The straight angle \(\pi\) is still called obtuse. That residual is V8-R2-001. |
| V8-R1-003 | Exercise `spectral:ex:diameter` assumes \(\lambda<d\). Connectedness on at least two vertices and trace zero are used only for \(d>0\) and \(\lambda>0\). The lower bound \((A^t)_{uv}\ge d^t/n-\lambda^t\) is unchanged. |
| V8-R1-004 | Young's inequality cites only Volume 7, Proposition 10.9. That proposition is the pair \(\|f*g\|_p\le\|f\|_1\|g\|_p\) and \(\|f*g\|_\infty\le\|f\|_p\|g\|_q\). |
| V8-R1-005 | Mollification cites Theorem 10.11 for the smooth compactly supported approximants and Theorem 10.10(b) for uniform convergence of a bounded uniformly continuous \(h\). |
| V8-R1-006 | The prime \(p=2\) is checked: the only nonzero square is \(1\), and \(1+1\equiv 0\). |
| V8-R1-007 | The bound \(\lvert h\rvert\le 6A_R\) is derived from the coefficient estimate \(\lvert a_n\rvert(2R)^n\le 2A_R\). At radius \(3R/2\) the geometric series equals \(6A_R\). |
| V8-R1-008 | \(\|\Gamma(iy)\|^2\) cites Volume 5, Theorem 9.36(c), then the functional equation and conjugation of the integral on \(\operatorname{Re}z>0\). The identity \(\pi/(y\sinh\pi y)\) and the displayed formula at \(y=2\pi k/\ln 2\) were recomputed. |
| V8-R1-009 | The strip identity \(\Gamma(s)\Gamma(1-s)=\pi/\sin(\pi s)\) cites Theorem 9.36(c). |
| V8-R1-010 | The Gram citation is Volume 1, Chapter 7. Theorem 7.10 in that chapter is the Gram determinant. |

## Citations checked, and not issues

`python3 tools/cross_volume_citations.py` exited 0: cross-volume citations match 5448 numbered statements. That checker does not test whether an existing number is the fact the sentence names. The mismatches above were opened in the source.

A source parse, not a TeX run: 729 labels under `volume8-analysis/`, no duplicate, every `\ref` and `\eqref` resolves, and all 300 exercises have one hint and one solution.

Opened and matched, besides the regression table:

- Volume 7, Theorem 4.19(b) is the complex Stone–Weierstrass theorem, and Corollary 4.20(a) is polynomial density. The Hilbert-space chapter cites them that way.
- Volume 7, Theorem 10.10(b) is uniform convergence on sets of uniform continuity. Theorem 10.11 is smoothness of mollification.
- Volume 5, Theorem 8.14 is Gauss's sign. Theorem 8.9 is Poisson summation.
- Volume 3, Proposition 8.5 is the minimal polynomial. Proposition 10.9 is the cyclotomic Galois injection. Theorem 7.10 is rational canonical form.
- Volume 1, Theorem 7.10 is the Gram determinant. Chapter 0 is the language chapter.
- Volume 12, Theorem 8.13 is Kesten's return radius. Chapter 8 is the networks chapter.
- The complex \(L^p\) dual in `ch01-banach.tex` reconstructs the density from the real and imaginary parts on real-valued inputs, then tests \(f=\lvert g\rvert^{q-1}\overline{\operatorname{sgn} g}\) for the norm. Exercise `ex:bochner` and its solution still say that the full converse of Bochner's theorem is not proved.

## Not checked

`./build.sh` was not run. No Actions log was opened. TikZ geometry was not redrawn. Not every numbered proof was re-derived line by line. The low-rank tails, the pseudospectra, the Kesten–McKay histogram, and the rational certificate \(\|P\|<1.6\cdot 10^{-6}\) were not recomputed. Quoted external bounds and the August 2026 Hadamard-order announcement were not reopened.

## Exact next step

From `257b78fae7f5d35fdfb6ba1686806424cfdcc8b7`, open one PR that fixes only V8-R2-001, by rewriting the angle sentence in `volume8-analysis/chapters/ch02-hilbert.tex` so that the angle lies in \([\pi/2,\pi]\). A different reviewer then writes `docs/review/volume8-r2-001-review.md` on that fix branch. Do not merge until CI is green on the reviewed head. Do not edit other volumes, and do not change theorem numbers.
