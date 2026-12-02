# Volume 9, round 1 review

Reviewed `00c1695fe63887d81af681e2c11d33ab0520c63b` (`origin/main` at review time). Sources: `volume9-shapes/`. Intent: `docs/plan/book-09.md`. No book file was edited.

**Score: 9/10.**

The pillars stand. The inverse and implicit function theorems, equal-dimensional Sard’s conclusion, Picard–Lindelöf and the hairy-ball parity, Stokes with the outward half-space orientation, Brouwer’s approximation and the ray, Gauss–Bonnet for surfaces, van Kampen, Nielsen–Schreier, the sphere and projective-space homology used for invariance of domain and Borsuk–Ulam, the closed-subgroup chart, the spin double cover, Weyl’s formula with the constant \(1/(n!(2\pi)^n)\), Andréief’s factor \(1/n!\), Dyson’s limit, the hyperbolic distance and the angle defect, the Riemann mapping theorem under the square-root hypothesis, and Crofton’s formula were read against their proofs and hold. The four items from the November sequential review are not open on this text. Six local sentences are. None is a false numbered statement.

Volume 1 sets the chapter counter to \(-1\), so its language chapter is Chapter 0. Theorem, proposition, lemma, corollary, definition, and example share one counter. Integral geometry is Chapter 11; the file is still `ch10-integral.tex`. The citations of that chapter that were opened say Chapter 11.

## Issues

V9-R1-001 | minor | `volume9-shapes/chapters/geometry-ch10-noneuclid.tex:75` | Girard’s theorem is the right formula, and the lune areas \(2\theta\) are right. The integral count needs \(T\) and \(-T\) covered three times and each of the other six triangles once. The proof shows the first of those. It asserts the second. That multiplicity is what turns the total lune area \(4(\alpha+\beta+\gamma)\) into \(4\pi+4\operatorname{area}(T)\). On the coordinate octant the six non-octant regions do lie in exactly one of the six right-angled lunes, so the formula is not the defect. | In the existing proof, say that the lune of angle \(\alpha\) containing \(T\) is \(T\) together with the triangle across the edge opposite that vertex, and that the antipodal lune does the same for \(-T\). Those six neighbours are disjoint and exhaust the complement, so each lies in one chosen lune. Leave the statement and the number.

V9-R1-002 | minor | `volume9-shapes/chapters/ch01-manifolds.tex:464` | Equal-dimensional Sard cites Volume 7, Theorem 4.9 for a distance \(\delta\) on which derivative differences have norm at most \(\varepsilon\), then subdivides into cubes of diameter \(d\le\delta\). Theorem 4.9 (`thm:heine` in `volume7-spaces/chapters/ch04-compact.tex`) says that \(d(x,y)<\delta\) implies \(d(f(x),f(y))<\varepsilon\). A pair at distance exactly \(\delta\) is not covered, so the bound \(\|Df(x)-Df(c)\|\le\varepsilon\) on a subcube of diameter \(\delta\) is not justified, and neither is the mean-value estimate that follows. The null conclusion is the right one once the diameter is strictly smaller than \(\delta\). | Choose the subdivision so that every subcube has diameter strictly less than \(\delta\). Derivative differences are then strictly less than \(\varepsilon\), which is enough for the existing box of volume proportional to \(\varepsilon\).

V9-R1-003 | minor | `volume9-shapes/chapters/ch03-forms.tex:468` | On the segment from \(p\) to \(q\), the pullback of \(x\,\mathrm dy-y\,\mathrm dx\) integrates to \(\det(p,q)=p_1q_2-p_2q_1\). The shoelace formula in the exercise, line 359, is \(\tfrac12\sum_i(x_iy_{i+1}-x_{i+1}y_i)\). The sum of those edge integrals is twice that formula. Part (a) of the solution already has the factor \(\tfrac12\), and the next sentence correctly calls \(\det(p,q)/2\) the signed area of triangle \(0pq\). The unit square’s four edge integrals of \(x\,\mathrm dy-y\,\mathrm dx\) sum to \(2\), while its area is \(1\). | Say that the pullback of \((x\,\mathrm dy-y\,\mathrm dx)/2\) integrates to \(\det(p,q)/2\), so the sum of the edge integrals is the stated formula.

V9-R1-004 | minor | `volume9-shapes/chapters/ch01-manifolds.tex:224` | The caption says that below the critical value \(0\), each level is two ovals around the minima at \((\pm1,0)\). For this \(f\), two ovals occur only when \(-1<c<0\). The level \(c=-1\) is the two points \((\pm1,0)\), and \(c<-1\) is empty. The example in the same file, lines 202–204, has that range, and the plate labels the charcoal curves \(-1<f<0\). | In the caption, replace the range by \(-1<c<0\). Leave the two-oval description, the single oval for \(c>0\), the lemniscate at \(c=0\), and the figure’s typography.

V9-R1-005 | minor | `volume9-shapes/chapters/geometry-ch07-curves.tex:131` | In the multiplicity lemma, the case \(g_z=0\ne g_x\) is said to make \(G\) smooth with tangent \(x=0\), the line \(OP\). Smoothness follows from \(G_x\ne0\). The tangent equation is \(G_x x+G_y y+G_z z=0\). With \(G_z=0\), this is the line \(x=0\) only after \(G_y=0\). Euler’s identity, already proved at line 70, gives \(G_y+z_0 G_z=0\) at \(P=[0:1:z_0]\), so \(G_y=0\) and the tangent is \(OP\). Admissibility then excludes the case. The same omitted step is why line 133 says \(g_z\ne0\) by admissibility: \(G_z=0\) puts \(O\) on the tangent. The root order is still at least two. | Add that one use of Euler’s identity in the lemma and in the shared-tangent paragraph. Leave the statement and the number.

V9-R1-006 | minor | `volume9-shapes/chapters/geometry-ch09-lattices.tex:788` | The Hermite solution says Volume 3, Theorem 7.6 makes \(\Lambda/\mathbb Z b_1\) free of rank \(n-1\). Theorem 7.6 (`thm:structure` in `volume3-symmetry/chapters/ch07-modules.tex`) says a finitely generated module over a PID is free of some rank plus torsion, and that the rank is unique. Torsion-freeness, already proved in the solution, gives freeness. The theorem does not evaluate the rank as \(n-1\). The next sentence indexes a quotient basis as \(b_2,\ldots,b_n\), and the induction uses that count. | After the citation, add that \(\Lambda\) is free of rank \(n\) and \(\mathbb Z b_1\) is saturated of rank 1, so the free quotient has rank \(n-1\). Keep the induction and the bound.

Counts: 0 critical, 0 major, 6 minor.

## Citations checked, and not issues

`python3 tools/cross_volume_citations.py` exited 0: cross-volume citations match 5448 numbered statements. That checker does not test definitions, examples, or whether an existing number is the fact the sentence names. Those were opened when a sentence relied on them.

A source parse, not a TeX run: 676 labels under `volume9-shapes/`, no duplicate, every `\ref`, `\eqref`, and `\pageref` found by that parse resolves, and all 288 exercises have one hint and one solution.

Opened and matched:

- Volume 1, Proposition 7.4 is the Vandermonde determinant, Theorem 7.9 is the spectral theorem for a real symmetric matrix, and Theorem 7.10 is the Gram determinant. Linear algebra is Chapter 7.
- Volume 2, Theorem 9.8 is Lagrange’s theorem on \(x^2-dy^2=1\). Continued fractions are Chapter 9 of that volume.
- Volume 3, Theorem 7.4 is the Smith normal form. Lemma 7.5 is freeness of submodules of \(R^n\) over a PID. Theorem 7.6 is the structure theorem; it makes a torsion-free finitely generated abelian group free, and the rank \(n-1\) in V9-R1-006 is the extra line. Lemma 12.3 is Euler’s rotation lemma. Chapter 10 is Galois theory.
- Volume 4, Theorem 5.11 is Bertrand’s three chord models. Theorem 5.12 is Buffon’s needle. Both sit in the geometric section of the continuous chapter.
- Volume 5, Corollary 6.14 is equidistribution of \(n\alpha\) for irrational \(\alpha\). Theorem 6.17 is Hurwitz’s isoperimetric inequality. Corollary 9.12 is Cauchy’s estimates, with \(|f^{(n)}(a)|\le n!\,M_r/r^n\). Theorems 9.15, 9.18, 9.19, 9.20, and 9.38 are Weierstrass convergence, the identity theorem, the maximum principle, Riemann’s removable singularity theorem, and Rouché.
- Volume 6, Proposition 12.1 is generation of \(\mathrm{SL}_2(\mathbb Z)\) by \(S\) and \(T\). Theorem 12.2 is the fundamental domain \(|\operatorname{Re}\tau|\le 1/2\), \(|\tau|\ge 1\).
- Volume 7, Theorem 1.19 is Zorn’s lemma. Theorem 2.12 is Banach’s fixed-point theorem. Theorem 4.8 states the Lebesgue number inside the compact-metric theorem. Theorem 4.9 is Heine’s uniform continuity, in the strict form used in V9-R1-002. Theorem 4.15 is Arzelà–Ascoli. Theorem 4.19 is Stone–Weierstrass. Theorem 6.1 is Jordan’s theorem for polygons. Lemma 6.4 is the continuous argument. Definition 6.5 is the winding number. Proposition 6.6 is its homotopy comparison. Theorem 6.7 is the disc case of Brouwer. Theorem 6.10 is the Jordan curve theorem. Theorem 7.5 is uniqueness of measures that agree on a \(\pi\)-system and are finite on an exhaustion from that system. Proposition 7.12 is inner and outer regularity. Theorems 9.6, 9.7, and 9.8 are Fubini, linear images of Lebesgue measure, and change of variables. Chapter 3, after separating \(\mathbb R\) from \(\mathbb R^2\), says that deleting a point leaves both \(\mathbb R^2\) and \(\mathbb R^3\) path-connected and leaves the comparison to this volume.
- Volume 8, Theorem 3.2 is the spectral theorem for normal matrices. Theorem 4.3 is the polar decomposition. Proposition C.13 is the matrix exponential. Theorem 13.3 is uniqueness of Haar measure. Exercise 13.1 is the affine group, with densities \(a^{-2}\,\mathrm da\,\mathrm db\) and \(a^{-1}\,\mathrm da\,\mathrm db\), and modular factor \(a^{-1}\) under \(\mu(Eh)=\Delta(h)\mu(E)\). Corollary 14.3 gives holomorphic logarithms and \(n\)th roots on a connected homologically simply connected domain. Proposition 14.4 puts the interior of a Jordan curve in that class.

## Recomputed and left as correct

- Cassini gradient \(4x(x^2+y^2-1)\), \(4y(x^2+y^2+1)\), critical points \((0,0)\) and \((\pm 1,0)\), values \(0,-1,-1\). Two ovals only for \(-1<c<0\).
- Brouwer: a strict polynomial error \(\|P-f\|_\infty<m/4\) gives \(|g|<1\) and \(|g-f|<m/2\).
- For \(G=g^2\) with \(g=x^4+y^4-1\), \(\partial^2G/\partial x^2=32\) at \((1,0)\). The solution uses vanishing of \(DG\) on the fibre.
- Sphere and ball volumes through dimension 5, the comparison \(8\pi^2/15>\pi^3/6\) from \(\pi<16/5\), the Leibniz partial sum through order 18 (about \(0.7985\), under \(4/5\)), and the dimension-10 fraction about \(0.00249\).
- Translation lengths \(2\operatorname{arcosh}(3/2)=4\log\varphi\) and \(2\operatorname{arcosh}(3)=4\log(1+\sqrt 2)\).
- Reduced forms of discriminants \(-20\) and \(-23\): two classes and three classes.
- Klein triangle area \(\pi/42\) and the count \(336\).
- \(U(2)\) separation \((\varepsilon-\sin\varepsilon)/\pi\), and the ratio to \(\varepsilon/\pi\) at \(\varepsilon=0.1\) about \(600.3\).
- \(SU(2)\) spatial mean \(\pi/2+2/\pi\), about \(126.48^\circ\).
- Arc variance \(2p-2p^2-2(\sin(\pi p)/\pi)^2\), and \(\mathbb E|\operatorname{tr}U^k|^2=\min(k,n)\).
- \(E_8\) count \(112+128=240\) and density \(\pi^4/384\approx 0.2537\). The ball \(|x|^2<2p\) in \(\mathbb R^4\) has volume \(2\pi^2 p^2>16p^2\).
- Descartes curvatures \(1/2,1/3,1/10\) give \(29/15\) and \(-1/15\).
- Pell points \((2,3)\), \((12,17)\), \((70,99)\) on \(y^2-2x^2=1\).
- Routh ratio \(1/2\) encloses area \(1/7\) of a triangle of area one.
- Lazzarini: \(T=3408=16\cdot 213\) and \(C=1808=16\cdot 113\) give \(355/113\) for a needle of length \(5/6\).
- Support function \(1+\eta\cos 3\theta\), \(|\eta|<1/8\): width 2, perimeter \(2\pi\), area \(\pi-4\pi\eta^2\).
- Ellipse \(1.6\cos t,\sin t\): radii of curvature \(0.625\) and \(2.56\).
- Clothoid limit \((\sqrt\pi/2,\sqrt\pi/2)\).
- Distance from \(1+i\) to \(3+i\) is \(\log(3+2\sqrt 2)\approx 1.763\).
- \(|\mathrm{PGL}_3(\mathbb F_4)|=60480\), and the collineation group with the Frobenius involution has order \(120960\). The Fano frame count is \(168\).
- Bachet identity \(66234835^2=164323^3-2\cdot 171^6\).
- Finite subgroups of \(SO(3)\): the orbit equation forces orders \(n\), \(2n\), \(12\), \(24\), and \(60\).
- Girard on the octant: angles \(\pi/2,\pi/2,\pi/2\), area \(\pi/2\).

## Prior issues

The November sequential list is `docs/review/series-sequential-review/volume9.md`. The second reading of its fix is `docs/review/volume9-fix-second-review-2026-11-22.md`. The scored read of 13 November is older and used a different page count. Each item was re-read here.

- V9-001, false positive. Line 200 of `volume9-shapes/chapters/ch01-manifolds.tex` is `\nabla f=(4x(x^2+y^2-1),\ 4y(x^2+y^2+1)).` The bytes begin with `\nabla`. A numbered listing prints the same line as `200|\nabla`. The quoted bar is the line-number gutter. The gradient, the three real critical points, and the values \(0,-1,-1\) are right. Do not open a fix.
- V9-002, fixed. In `ch03-forms.tex`, Stone–Weierstrass supplies a polynomial with \(|P-f|<m/4\). With \(\delta=m/4\), \(|P|<1+\delta\), so \(|g|<1\), and both summands in \(g-f\) are strictly smaller than \(\delta\). The boundary root of the ray is zero.
- V9-003, fixed. The solution of `ex:v9-defining-function` says that \(DG\) is the zero map at every point of \(G^{-1}(0)\). It does not say that every derivative vanishes. The second pure derivative at \((1,0)\) is \(32\).
- V9-004, fixed. The note after `thm:invariancedomain` derives the separation of \(\mathbb R^2\) and \(\mathbb R^3\) that Volume 7, Chapter 3 leaves open: a homeomorphism of \(\mathbb R^3\) onto \(\mathbb R^2\), composed with the inclusion of the coordinate plane, would be a continuous injection of an open set whose image cannot be open in \(\mathbb R^3\).

The scored read’s other remarks are not open on this text. The blurb says that advanced results quoted without proof are identified. Hyperbolic distance and triangle area are proved in Chapter 9 before the modular domain uses them; the angle between each vertical side and the unit circle is \(\pi/3\). Cayley–Bacharach is proved in Appendix F and applied in Appendix G. The selective index is present. The Riemann mapping chapter has a graded set of exercises, not a single one.

Since the squash merge `c4ae7e17587709a0b8d3883cc3de6959791ded3f`, the only change under `volume9-shapes/` is the paragraph “One torus, three calculations” in `ch06-homology.tex`. It is right. The surface computation gives \(H_1(T^2;\mathbb Z)\cong\mathbb Z^2\). The coordinate loops hit the standard basis of \(H_1(S^1)\oplus H_1(S^1)\), so the combined map is a surjection of free abelian groups of rank two and therefore an isomorphism. Exercise `ex:toruscohomology` normalises the periods of \(\mathrm d\theta_1\) and \(\mathrm d\theta_2\) to \(1\) and \(0\). The height gradient on the sphere has two zeros of index \(+1\), so \(\chi(S^2)=2\) and the curvature integral is \(4\pi\). The torus field \(\partial_{\theta_1}\) gives \(\chi(T^2)=0\).

## Not checked

`./build.sh` was not run. No Actions log was opened. TikZ geometry was not redrawn. The sampled \(U(24)\) eigenvalues, the Coxeter projection of the \(240\) roots, and the contact sheets were not regenerated. Quoted external theorems were not reopened against the primary papers: Adams’s vector-field count, the general de Rham theorem, the classification of surfaces, Viazovska’s theorem, the Leech lattice, Mazur’s torsion list, Bruck–Ryser, and the Hadwiger valuation theorem. The historical fine print was not rechecked. Not every intermediate expansion in every solution was re-derived by hand; the solutions attached to the identities above, and the proofs of the numbered statements, were.

## Exact next step

From `00c1695fe63887d81af681e2c11d33ab0520c63b`, open one pull request that fixes only V9-R1-001, by supplying the missing lune count in the proof of Girard’s theorem in `volume9-shapes/chapters/geometry-ch10-noneuclid.tex`. Do not change the statement or its number. A different reviewer then writes `docs/review/volume9-r1-001-review.md` on that fix branch. Do not edit other volumes, and do not open a fix for V9-001.
