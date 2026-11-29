# Volume 9, round 3 review

Reviewed `a9e30d1f777aacb9f6a6e60a5c91ac9bb410e43d`. Sources: `volume9-shapes/`. Intent: `docs/plan/book-09.md`. No book file was edited.

The `volume9-shapes/` tree at this HEAD is the tree at that SHA. After `git fetch origin main`, `origin/main` is the same commit. The review did not move onto any later main.

**Score: 9/10.**

Regression count: **0**. The six round-1 repairs and the five round-2 repairs are still in the text, and each one still says the fact the cited source proves. No numbered theorem that was re-read on this pass was false. Two sentences in the spin and torus arguments name a nearby result that does not state the fact they use.

Volume 1 sets the chapter counter to `-1`, so its language chapter is Chapter 0. Theorem, proposition, lemma, corollary, definition, and example share one counter. Integral geometry is Chapter 11; the file is still `ch10-integral.tex`. The citations of that chapter that were opened say Chapter 11.

## Issues

V9-R3-001 | minor | `volume9-shapes/chapters/ch07-liegroups.tex:428` | The spin proof says a nullhomotopic loop would have a closed lift, by Proposition `prop:fibre`. That proposition states that the monodromy action on a fibre is transitive, that the stabilizer of the basepoint is \(p_*\pi_1\), and that the fibre matches the right cosets. It does not state the closed-lift fact. The fact is the preceding Corollary `cor:liftendpoints`: lifts from the same starting point of homotopic paths have the same endpoint. A nullhomotopic loop is homotopic to a constant path, whose lift is constant, so the lifted path closes. The proof of the lifting criterion in the same chapter already cites that corollary for a closed lift. The full turn still ends at \(-I\), and the two-turn contraction is unchanged. | Cite Corollary `cor:liftendpoints` for this sentence. Leave Proposition `prop:fibre` for the coset description already used in the covering argument.

V9-R3-002 | minor | `volume9-shapes/chapters/ch07-liegroups.tex:492` | The maximal-torus proof says Volume 8, Theorem 3.2 writes a unitary matrix as \(g=U\operatorname{diag}(e^{i\theta_j})U^*\). Theorem 3.2 (`linear:thm:spectral` in `volume8-analysis/chapters/linear-ch05-spectral.tex`) says a complex matrix is normal if and only if \(A=UDU^*\) with \(U\) unitary and \(D\) diagonal. It does not put the eigenvalues on the circle. That is the next result, Corollary 3.3 (`linear:cor:hermitian`): unitary eigenvalues have modulus \(1\), because \(A^*A=I\) gives \(\overline{D}D=I\). Without that, \(X=U\operatorname{diag}(i\theta_j)U^*\) is not yet known to lie in \(\mathfrak u(n)\). The rest of the torus argument is unchanged. | Keep Theorem 3.2 for the orthonormal diagonalization. Cite Corollary 3.3, or record the one-line consequence of \(g^*g=I\), before writing \(e^{i\theta_j}\).

Counts: 0 critical, 0 major, 2 minor.

## Regression check

Round-1 fixes are the squash merges #394–#400. Round-2 fixes are the squash merges #409–#413, ending at this SHA. Each changed passage was read here, with the statement, exercise, hint, solution, or caption beside it, and the cited source was opened. Regression count: **0**.

| Issue | Result |
| --- | --- |
| V9-R1-001 | Fixed, and the later area identification did not disturb the lune count. Theorem `geometry:thm:girard` still states area \(\alpha+\beta+\gamma-\pi\). The lune of angle \(\alpha\) containing \(T\) is \(T\) together with the triangle across the opposite edge, and the antipodal lune does the same for \(-T\). The six neighbours are disjoint and exhaust the complement, so each lies in one chosen lune. The display is still \(4(\alpha+\beta+\gamma)=4\pi+2\operatorname{area}(T)+2\operatorname{area}(-T)=4\pi+4\operatorname{area}(T)\). |
| V9-R1-002 | Fixed. Theorem `thm:sard` and its label are unchanged. The subdivision has diameter \(d=\sqrt n\,\ell/k<\delta\), so \(\lvert x-c\rvert\le d<\delta\). Volume 7, Theorem 4.9 (`thm:heine`) says \(d(x,y)<\delta\) implies \(d(f(x),f(y))<\varepsilon\). A derivative norm strictly less than \(\varepsilon\) is at most \(\varepsilon\), and the mean-value inequality returns the same box of volume proportional to \(\varepsilon\). |
| V9-R1-003 | Fixed in the solution. The solution integrates \((x\,\mathrm dy-y\,\mathrm dx)/2\) and gets \(\det(p,q)/2\), which sums to the formula in the exercise. The hint residual is V9-R2-001, now fixed. The figure command, caption, and label are unchanged. On the segment the coefficient of \(t\) cancels, and the four edges of the unit square of the halved form sum to \(1\). |
| V9-R1-004 | Fixed. The caption says two ovals for \(-1<c<0\). The figure command `\fig{ch01-cassini}`, the label `fig:cassini`, and the example `ex:cassini` are unchanged. The example already has the empty level below \(-1\), the two points at \(c=-1\), two ovals for \(-1<c<0\), the lemniscate at \(0\), and one oval for \(c>0\). Line 200 is `\nabla f=(4x(x^2+y^2-1),\ 4y(x^2+y^2+1)).` |
| V9-R1-005 | Fixed. Lemma `geometry:lem:singularmult` and its label are unchanged. In the case \(g_z=0\ne g_x\), Euler's identity gives \(G_y(P)+z_0 G_z(P)=0\), so \(G_y(P)=0\) and the tangent is the line \(x=0\), which is \(OP\). Admissibility excludes it. The identity still holds when the characteristic divides the degree, because the point lies on the curve. The root order is still at least two. |
| V9-R1-006 | Fixed by the round-2 derivation. The citation of Volume 3, Theorem 7.6 stops at freeness. The rank \(n-1\) is derived afterwards, as in V9-R2-004. The exercise, the hint, the induction, the bound, and the indexing \(b_2,\ldots,b_n\) still give \(\lambda_1^2\le(4/3)^{(n-1)/2}(\det\Lambda)^{2/n}\). |
| V9-R2-001 | Fixed. The hint of `ex:shoelace`, line 423, says that the integral of \((x\,\mathrm dy-y\,\mathrm dx)/2\) on a segment from \(p\) to \(q\) equals \(\det(p,q)/2\). The opening sentence and the rounding sentence are the parent sentences around that line. The exercise, the solution at line 468, the figure command, and the caption are unchanged. |
| V9-R2-002 | Fixed. Theorem `thm:haarcompact` and its label at line 153 are unchanged. Lines 175–176 keep dominated convergence on compact sets, name Volume 7, Theorem 7.5 for the passage to all Borel sets, and keep Volume 8, Theorem 13.3 as the pattern. Theorem 7.5 (`thm:uniq6`) is uniqueness for measures that agree on a \(\pi\)-system and are finite on an exhaustion from that system. On a compact metrizable group the compact sets are the closed sets, they form a \(\pi\)-system, and the group itself is one finite-measure exhaustion. Theorem 13.3 (`thm:haaruniq`) is uniqueness of Haar measure on an abelian group. Its proof uses dominated convergence on compacts and then Theorem 7.5. It does not name Borel regularity. The Fubini identity for \(f(yx)\) gives \(\int f\,\mathrm d\nu=\nu(G)\int f\,\mathrm d\mu\) for continuous \(f\). |
| V9-R2-003 | Fixed. In the skew-lines solution, a totally isotropic \(U\) in the nondegenerate three-space satisfies \(U\subset U^\perp\). The text says the map \(v\mapsto\beta(v,\cdot)|_U\) is surjective onto \(U^*\), so \(\dim U^\perp=3-\dim U\), and therefore \(\dim U\le 3/2\), excluding dimension two. Lines 72–79 still prove \(\dim W^\perp=n-\dim W\) only when the restriction to \(W\) is nondegenerate. The sentence “Thus all lines on the rank-three cone meet its vertex, also impossible.” is unchanged. The characteristic is not \(2\) in the polarization used for \(q=0\). |
| V9-R2-004 | Fixed. The word saturated does not appear in the Hermite solution. The free rank of \(\Lambda/\mathbb Z b_1\) is \(s\). A lifted quotient basis adjoined to \(b_1\) is shown to be a \(\mathbb Z\)-basis, and uniqueness of rank in Volume 3, Theorem 7.6 forces \(s+1=n\). The lifts are then indexed \(b_2,\ldots,b_n\). Theorem 7.6 (`thm:structure`) says a finitely generated module over a PID is \(R^s\) plus torsion, and that the rank \(s\) is determined by the module. It does not set this rank equal to \(n-1\). The lattice definition writes a full lattice as the integer span of a real basis, so \(\Lambda\) is free of rank \(n\). From \(\tfrac34\lvert b_1\rvert^2\le\lvert y\rvert^2\) the inductive step still produces \(\lvert b_1\rvert^{2n/(n-1)}\le(4/3)^{n/2}(\det\Lambda)^{2/(n-1)}\), and the power \((n-1)/n\) is the exercise. |
| V9-R2-005 | Fixed, on top of the lune count. Before “Since the sphere has area \(4\pi\)” and the display, the proof says that the antipodal map \(u\mapsto -u\) is orthogonal and therefore preserves spherical area, so \(\operatorname{area}(T)=\operatorname{area}(-T)\). The theorem statement, the label, the lune count, the display, and the excess formula are unchanged. The map \(-I\) preserves the induced metric on the unit sphere, so the positive area in the lune integral is unchanged. |

## Earlier prior issues

The November sequential list is `docs/review/series-sequential-review/volume9.md`. The scored read of 13 November is `docs/review/volume9-independent-scored-read-2026-11-13.md`. Each item was re-read on this SHA. Those documents are not authority for the score above.

- V9-001, false positive. Line 200 of `ch01-manifolds.tex` is `\nabla f=(4x(x^2+y^2-1),\ 4y(x^2+y^2+1)).` A numbered listing prints the same line with a gutter bar before `\nabla`. The gradient components, the critical points \((0,0)\) and \((\pm1,0)\), and the values \(0,-1,-1\) are right.
- V9-002, fixed. In the proof of `thm:brouwern`, Stone–Weierstrass supplies \(\lvert P-f\rvert<m/4\). With \(\delta=m/4\), \(\lvert P\rvert<1+\delta\), so \(\lvert g\rvert<1\), and both summands in \(g-f\) are strictly smaller than \(\delta\). Their sum is strictly smaller than \(m/2\).
- V9-003, fixed. The solution of `ex:v9-defining-function` says that \(DG\) is the zero map at every point of \(G^{-1}(0)\). It does not say that every derivative vanishes.
- V9-004, fixed. The note after `thm:invariancedomain` derives the separation of \(\mathbb R^2\) and \(\mathbb R^3\) that Volume 7, Chapter 3 leaves open. It does not say that Volume 7 promised openness of continuous injections.
- V9-01, fixed. `blurb.tex` says that advanced results quoted without proof are identified. The same sentence is in the preface.
- V9-02, fixed. Hyperbolic distance is Theorem `geometry:thm:hypdist` in `ch09-hyperbolic.tex`, proved there by reduction to the vertical segment of length \(\log t\). The angle deficit is Theorem `geometry:thm:hyparea` in the same chapter, before the modular domain uses it. The area of the fundamental domain is \(\pi-\pi/3-\pi/3=\pi/3\). Appendix I cites those two theorems and does not supply their proofs.
- V9-03, fixed. At \(\rho=e^{2\pi i/3}\) the text says the angle between each vertical side and the unit circle is \(\pi/3\). The radius lies at angle \(2\pi/3\), the clockwise tangent lies at angle \(\pi/6\), and the angle with the upward vertical is \(\pi/3\). The swapped horizontal/vertical parenthesis is gone.
- V9-04, not open in this volume. The Sato–Tate pointer named there sits in Volume 15. This review does not edit that volume. In this volume the density \((2/\pi)\sin^2\alpha\) is Exercise `ex:su2weyl`. The solution derives it from the semicircle law of \(\operatorname{Re}a\) by \(x=\cos\alpha\).
- V9-05, fixed. Cayley–Bacharach is Theorem `geometry:thm:cayleybacharach` in `geometry-ch07-curves.tex`, which is Appendix F. The same file says Appendix G uses it for distinct nine-point chords.
- V9-06, fixed. `chapters/index.tex` is the selective index, `main.tex` inputs it, and the preface names it.
- V9-07, fixed. `riemann-mapping.tex` has seven exercises, from `ex:riemannmaps` through `ex:v9-derivative-interpolation`.

## Citations checked, and not issues

`python3 tools/cross_volume_citations.py` exited 0: cross-volume citations match 5448 numbered statements. That checker does not test definitions, examples, or whether an existing number is the fact the sentence names. Those were opened when a sentence relied on them.

A source parse, not a TeX run: 676 labels under `volume9-shapes/`, no duplicate, every `\ref`, `\eqref`, and `\pageref` found by that parse resolves, and all 288 exercises have one hint and one solution. The parse followed inputs that stay inside `volume9-shapes/`. It did not compile.

Opened and matched:

- Volume 3, Theorem 7.6 is the structure theorem. The rank is unique. The statement does not set the rank of \(\Lambda/\mathbb Z b_1\) equal to \(n-1\). Lemma 7.5 says a submodule of \(R^n\) over a PID is free of rank at most \(n\). Lemma 12.3 is Euler’s rotation lemma: every element of \(\mathrm{SO}(3)\) is a rotation about an axis.
- Volume 4, Theorem 5.11 is Bertrand’s three chord models, probabilities \(1/3\), \(1/2\), and \(1/4\). Theorem 5.12 is Buffon’s needle, probability \(2\ell/(\pi d)\). Both sit in the geometric section input at the end of the continuous chapter, which is Chapter 5. The unnumbered `examplex` between them does not take a number.
- Volume 5, Theorem 6.17 is Hurwitz’s isoperimetric inequality \(4\pi A\le L^2\). Exercise 6.4 is Wirtinger’s inequality on the \(2\pi\)-periodic line. Corollary 9.12 is Cauchy’s estimates. Theorem 9.15 is Weierstrass’s theorem on locally uniform limits of holomorphic functions, including convergence of the derivatives. Theorems 9.18, 9.19, 9.20, and 9.38 are the identity theorem, the maximum principle, Riemann’s removable singularity theorem, and Rouché.
- Volume 6, Proposition 12.1 says \(S\) and \(T\) generate \(\mathrm{SL}_2(\mathbb Z)\). Theorem 12.2 is the domain \(\lvert\operatorname{Re}\tau\rvert\le 1/2\), \(\lvert\tau\rvert\ge 1\), with every orbit meeting it and with interior points inequivalent.
- Volume 7, Theorem 1.19 is Zorn’s lemma. Theorem 4.9 is Heine’s uniform continuity, in the strict form \(d(x,y)<\delta\). Theorem 4.19 is Stone–Weierstrass. Theorem 6.1 is Jordan’s theorem for polygons. Lemma 6.4 is the continuous argument. Definition 6.5 is the winding number. Proposition 6.6 is the leash and homotopy comparison. Theorem 6.7 is the disc case of Brouwer. Theorem 6.10 is the Jordan curve theorem. Theorem 7.5 is uniqueness of measures that agree on a \(\pi\)-system and are finite on an exhaustion from that system. Proposition 7.12 is inner and outer regularity of Lebesgue measure. Theorems 9.6, 9.7, and 9.8 are Fubini, linear images of Lebesgue measure, and change of variables. Rotation invariance is the case \(\lvert\det T\rvert=1\) of Theorem 9.7.
- Volume 8, Theorem 3.2 is the spectral theorem for normal matrices: \(A=UDU^*\) with \(U\) unitary and \(D\) diagonal. Corollary 3.3 adds that unitary eigenvalues have modulus \(1\). Theorem 13.3 is abelian Haar uniqueness. Dominated convergence handles compact sets. The Borel step is Theorem 7.5. Corollary 14.3 gives holomorphic logarithms and \(n\)th roots on a connected homologically simply connected domain. Proposition 14.4 puts the interior of a Jordan curve in that class. Proposition C.13 is the matrix exponential, including \(e^{A+B}=e^Ae^B\) for commuting matrices, \(\det e^A=e^{\operatorname{tr}A}\), and \(\frac{\mathrm d}{\mathrm dt}e^{tA}=Ae^{tA}\).

## Recomputed and left as correct

- The shoelace pullback: the coefficient of \(t\) in \(x\,\mathrm dy-y\,\mathrm dx\) cancels, and the integral of the halved form on the segment is \(\det(p,q)/2\).
- Brouwer: \(\lvert P\rvert<1+m/4\) gives \(\lvert g\rvert<1\), and both summands in \(g-f\) are strictly smaller than \(m/4\).
- Bézout’s resultant degree: \(\sum_{c=0}^{m+n-1}c-\sum_{r=0}^{n-1}r-\sum_{r=0}^{m-1}r=mn\).
- Hermite’s exponents: \(\tfrac34\lvert b_1\rvert^2\le\lvert y\rvert^2\) and the inductive bound give \(\lvert b_1\rvert^{2n/(n-1)}\le(4/3)^{n/2}(\det\Lambda)^{2/(n-1)}\), and the power \((n-1)/n\) is the stated inequality.
- At \(\rho\), the interior angle is \(\pi/3\), and the modular area is \(\pi/3\).
- The ellipse \(1.6\cos t,\sin t\) has curvature radii \(1/1.6=0.625\) and \(1.6^2=2.56\).
- Descartes curvatures \(1/2\), \(1/3\), \(1/10\) give \(14/15\pm 1\), hence \(29/15\) and \(-1/15\).
- Bachet: \(66234835^2=164323^3-2\cdot 171^6\), and the denominators \(171^2\) and \(171^3\) are \(29241\) and \(5000211\).
- The curve \(y^2=x^3-x+1\) over \(\mathbb F_{101}\) has \(99\) affine points. Over \(\mathbb F_5\), \(y^2=x^3+x+1\) has eight affine points, nine with the point at infinity.
- \(U(2)\) separation: \((\varepsilon-\sin\varepsilon)/\pi\) against \(\varepsilon/\pi\). At \(\varepsilon=0.1\) the ratio is about \(600.3\).
- \(SU(2)\): the semicircle law pushes forward to \((2/\pi)\sin^2\alpha\), and the mean rotation angle is \(\pi/2+2/\pi\).
- Crofton: \(\int_0^\pi\lvert\cos(\theta-\varphi)\rvert\,\mathrm d\theta=2\). Bertrand’s invariant probability on the unit disc is \(1/2\). Cauchy’s mean shadow is \(A/4\). The unit cube’s mean shadow is \(3/2\), and the diagonal shadow has area \(\sqrt 3\).
- Sphere Crofton: \(\int_0^{2\pi}\lvert\cos\phi\rvert\,\mathrm d\phi=4\), so the normalized integral is \(L/\pi\).
- Laplace’s grid probability is \((4ld-l^2)/(\pi d^2)\). Two random hitting lines meet inside \(K\) with probability \(2\pi A/L^2\).
- The lune integral \(\int_0^\theta\int_0^\pi\sin t\,\mathrm dt\,\mathrm d\phi=2\theta\). The ideal hyperbolic triangle integrates to \(\pi-\alpha-\beta\).
- The spin exponential \(e^{\theta X(u)}=\cos(\theta/2)I+2\sin(\theta/2)X(u)\) for \(\lvert u\rvert=1\), and Rodrigues’s trace \(1+2\cos\theta\).
- Weyl’s constant: \(n!\) diagonal terms of \(\lvert V\rvert^2\) each integrate to \((2\pi)^n\), so the normalized density carries \(1/(n!(2\pi)^n)\). For \(\lvert t_j\rvert=1\), \(\prod_{j\ne k}(1-t_k/t_j)\) equals \(\lvert V(t)\rvert^2\).
- Feuerbach’s trigonometric factor \(2(1+\cos p-\cos(p+q)-\cos q)=8\sin(q/2)\sin((p+q)/2)\cos(p/2)\) for the ranges used there.
- \(E_8\) has \(112+128=240\) shortest vectors. The ball \(\lvert x\rvert^2<2p\) in \(\mathbb R^4\) has volume \(2\pi^2 p^2\), and \(2\pi^2>16\).

## Considered and not issued

- The shared-tangent paragraph after `geometry:lem:singularmult`. Admissibility forces \(g_z\ne 0\). Proportional chart gradients \((f_x,f_z)=\lambda(g_x,g_z)\) turn \(0=uf_z+vg_z\) into \((\lambda u+v)g_z=0\), hence \(r'=0\). Euler’s identity keeps a smooth branch from having a zero chart gradient. The sentence is compressed and the algebra closes.
- The period-\(L\) Wirtinger inequality in `ch10-integral.tex`. Volume 5, Exercise 6.4 is the \(2\pi\)-periodic scalar form \(\int f^2\le\int(f')^2\) for mean zero. The substitution \(\varphi=2\pi s/L\), applied to each coordinate, produces the factor \((L/(2\pi))^2\) written in the text. The resulting \(4\pi A\le L^2\) agrees with Theorem 6.17. The convolution sentence is the passage from that \(C^1\) inequality to the piecewise smooth boundary.
- The conditional angle at a rectangular window. Width \(a\lvert\cos\theta\rvert+b\lvert\sin\theta\rvert\) integrates to the perimeter \(2(a+b)\) over \([0,\pi]\). A square is not constant width, so the conditional angle is not uniform.

## Not checked

`./build.sh` was not run. The chapters were not compiled. No TeX binary was invoked. No Actions log was opened for this review. TikZ geometry was not redrawn. Not every numbered proof was re-derived line by line, and not every intermediate expansion in every solution was recalculated. The proofs named in the regression table, the prior-issue passages, and the recomputations above were. Quoted external theorems were not reopened against the primary papers: Adams’s vector-field count, the general de Rham theorem, the classification of surfaces, Viazovska’s theorem, the Leech lattice, Mazur’s torsion list, Bruck–Ryser, and the Hadwiger valuation theorem. The sampled \(U(24)\) eigenvalues, the Coxeter projection of the \(240\) roots, and the contact sheets were not regenerated. The historical fine print was not rechecked.

## Exact next step

From `a9e30d1f777aacb9f6a6e60a5c91ac9bb410e43d`, open one pull request that fixes only V9-R3-001, by citing Corollary `cor:liftendpoints` for the closed lift in the proof of `thm:spin`. Leave Proposition `prop:fibre`, the lift formula, and the two-turn contraction. A different reviewer then writes `docs/review/volume9-r3-001-review.md` on that fix branch. Do not merge until CI is green on the reviewed head. Do not edit other volumes, and do not change theorem numbers.
