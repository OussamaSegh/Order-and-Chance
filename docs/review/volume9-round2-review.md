# Volume 9, round 2 review

Reviewed `09721cfbdfa09c10b3b314596982c7f82b00da1c`. Sources: `volume9-shapes/`. Intent: `docs/plan/book-09.md`. No book file was edited. The `volume9-shapes/` tree at this SHA is `3c31bdee5a4843e3d2969a8592521556dd6fa870`.

**Score: 9/10.**

The six round-1 repairs are in the current text. Four of them close: Sard’s subcubes are strictly inside the Heine distance, the Cassini caption stops the two-oval range at \(-1<c<0\), the multiplicity lemma uses Euler’s identity, and the shoelace solution integrates the halved form. Girard’s lune count is now written, and the last equality of that proof still identifies the two triangle areas with no reason. The Hermite sentence no longer asks Volume 3, Theorem 7.6 for the rank \(n-1\), and the sentence that replaces that claim does not evaluate the rank. Three further local sentences are wrong: the shoelace hint, the name given to the Borel step in Haar uniqueness, and the dimension step for a totally isotropic plane. No numbered statement that was re-read on this pass is false.

Volume 1 sets the chapter counter to \(-1\), so its language chapter is Chapter 0. Theorem, proposition, lemma, corollary, definition, and example share one counter. Integral geometry is Chapter 11; the file is still `ch10-integral.tex`. The citations of that chapter that were opened say Chapter 11.

## Issues

V9-R2-001 | minor | `volume9-shapes/chapters/ch03-forms.tex:423` | The shoelace hint says that on a segment from \(p\) to \(q\) the boundary integral equals \(\det(p,q)\). The sentence before it names \((x\,\mathrm dy-y\,\mathrm dx)/2\). On \(\gamma(t)=p+t(q-p)\), \(t\in[0,1]\), the pullback of \(x\,\mathrm dy-y\,\mathrm dx\) is \(\det(p,q)\,\mathrm dt\), so the integral of the halved form is \(\det(p,q)/2\). Exercise `ex:shoelace` states the formula with that factor, and the solution at line 468 integrates the halved form. The hint states twice that value. | Say that the integral of \((x\,\mathrm dy-y\,\mathrm dx)/2\) equals \(\det(p,q)/2\). Leave the exercise, the solution, and the caption.

V9-R2-002 | minor | `volume9-shapes/chapters/ch08-haar.tex:175` | Uniqueness of Haar probability on a compact metrizable group passes from continuous functions to Borel sets by naming Borel regularity and citing Volume 8, Theorem 13.3. That theorem (`thm:haaruniq` in `volume8-analysis/chapters/ch08-haar.tex`) is uniqueness for an abelian group: dominated convergence gives the compact sets, and Volume 7, Theorem 7.5 then extends the equality because the compact sets are a \(\pi\)-system of finite measure generating the Borel \(\sigma\)-algebra. The proof does not use Borel regularity. Lebesgue inner and outer regularity is Volume 7, Proposition 7.12, and only for Lebesgue measure. The equality on Borel sets is the right conclusion. On a compact group the whole space is one compact set of finite measure, so Theorem 7.5 applies with that exhaustion. | Name Volume 7, Theorem 7.5 for the passage from compact sets to Borel sets, as the proof of Theorem 13.3 does. Keep the citation of Theorem 13.3 for the pattern of the argument.

V9-R2-003 | minor | `volume9-shapes/chapters/geometry-ch06-quadrics.tex:825` | The skew-lines solution excludes a totally isotropic plane in a nondegenerate three-space by writing \(U\subset U^\perp\), so \(\dim U\le 3-\dim U\). The codimension formula in this chapter, lines 74–78, is proved only when the restriction of the form to the subspace is nondegenerate: the map from that subspace to its dual is then an isomorphism, and \(\dim W^\perp=n-\dim W\). A totally isotropic \(U\) has zero restriction, so that hypothesis fails. The inequality \(\dim U^\perp\ge 3-\dim U\) is all that rank-nullity gives, and together with \(U\subset U^\perp\) it does not exclude dimension 2. The ambient form on the three-space is nondegenerate, so \(V\to U^*\) is surjective and the kernel \(U^\perp\) does have dimension \(3-\dim U\). | Add that surjectivity, then keep \(\dim U\le 3/2\). Leave the rest of the solution.

V9-R2-004 | minor | `volume9-shapes/chapters/geometry-ch09-lattices.tex:791` | The Hermite solution says Volume 3, Theorem 7.6 makes \(\Lambda/\mathbb Z b_1\) free, then says the free quotient has rank \(n-1\) because \(\Lambda\) is free of rank \(n\) and \(\mathbb Z b_1\) is saturated of rank 1. Theorem 7.6 (`thm:structure` in `volume3-symmetry/chapters/ch07-modules.tex`) says a finitely generated module over a PID is free of some rank plus torsion, and that the rank is unique. The gloss of “saturated of rank 1” is only that the quotient is torsion-free and the subgroup is infinite cyclic. Those facts do not add the ranks. The word “saturated” is not defined anywhere else in this volume or in Volume 3. The next sentence indexes a quotient basis as \(b_2,\ldots,b_n\) and says those lifts together with \(b_1\) form a group basis, which uses the missing count. The inductive bound from \(\tfrac34|b_1|^2\le|y|^2\) to \(|b_1|^{2n/(n-1)}\le(4/3)^{n/2}(\det\Lambda)^{2/(n-1)}\) is right, and raising to \((n-1)/n\) is the exercise. | Let the free rank be \(s\). Lift a quotient basis and adjoin \(b_1\). A relation among those vectors descends to a relation in the quotient, so they are a \(\mathbb Z\)-basis of \(\Lambda\). Uniqueness of rank in Theorem 7.6 forces \(s+1=n\). Then index the lifts \(b_2,\ldots,b_n\). Keep the exercise, the hint, the induction, and the bound.

V9-R2-005 | minor | `volume9-shapes/chapters/geometry-ch10-noneuclid.tex:86` | Girard’s formula is right, and the lune count now gives \(4(\alpha+\beta+\gamma)=4\pi+2\operatorname{area}(T)+2\operatorname{area}(-T)\). The next equality replaces that with \(4\pi+4\operatorname{area}(T)\). That step needs \(\operatorname{area}(T)=\operatorname{area}(-T)\). The proof never says why. The antipodal map \(u\mapsto -u\) is orthogonal, so it preserves spherical area. | Add that one sentence before the display. Leave the statement, the label, and the excess formula.

Counts: 0 critical, 0 major, 5 minor.

## Round-1 issues

Round 1 is `docs/review/volume9-round1-review.md` on `review/v9-round1` (draft PR #393, head `2c7de24aca41630f15ef2b8b41dbca0bff5d13e6`). That file is not on this SHA. Each repaired passage was read here, with the statement or exercise beside it. Regression count: **3**. The residuals are V9-R2-001, V9-R2-004, and V9-R2-005.

| Issue | Result |
| --- | --- |
| V9-R1-001 | Fixed in the lune count, with a residual. Theorem `geometry:thm:girard` still states area \(\alpha+\beta+\gamma-\pi\). The lune of angle \(\alpha\) containing \(T\) is \(T\) together with the triangle across the opposite edge, and the antipodal lune does the same for \(-T\). The six neighbours are disjoint and exhaust the complement, so each lies in one chosen lune. With \(T\) and \(-T\) in three lunes each, the integral is \(4\pi+2\operatorname{area}(T)+2\operatorname{area}(-T)\). The identification of those two areas is still unstated. That residual is V9-R2-005. |
| V9-R1-002 | Fixed. Theorem `thm:sard` and its label are unchanged. The subdivision has diameter \(d=\sqrt n\,\ell/k<\delta\), so \(|x-c|\le d<\delta\). Volume 7, Theorem 4.9 (`thm:heine`) says \(d(x,y)<\delta\) implies \(d(f(x),f(y))<\varepsilon\). The derivative of the difference then has norm less than \(\varepsilon\), hence at most \(\varepsilon\), and the mean-value inequality returns the same box of volume proportional to \(\varepsilon\). |
| V9-R1-003 | Fixed in the solution, with a residual in the hint. The solution integrates \((x\,\mathrm dy-y\,\mathrm dx)/2\) and gets \(\det(p,q)/2\), which sums to the formula in the exercise. The hint at line 423 still says the boundary integral equals \(\det(p,q)\). That residual is V9-R2-001. The figure command, caption, and label are unchanged. |
| V9-R1-004 | Fixed. The caption says two ovals for \(-1<c<0\). The figure command `\fig{ch01-cassini}`, the label `fig:cassini`, and the example `ex:cassini` are unchanged. The example already has the empty level below \(-1\), the two points at \(c=-1\), two ovals for \(-1<c<0\), the lemniscate at \(0\), and one oval for \(c>0\). Line 200 is `\nabla f=(4x(x^2+y^2-1),\ 4y(x^2+y^2+1)).` |
| V9-R1-005 | Fixed. Lemma `geometry:lem:singularmult` and its label are unchanged. In the case \(g_z=0\ne g_x\), Euler’s identity at line 70 gives \(G_y(P)+z_0 G_z(P)=0\), so \(G_y(P)=0\) and the tangent is the line \(x=0\), which is \(OP\). Admissibility excludes it. The shared-tangent paragraph uses the same identity to force \(g_z\ne 0\), and proportional chart gradients then force \(r'(0)=0\). The root order is still at least two. |
| V9-R1-006 | The citation no longer says Theorem 7.6 evaluates the rank as \(n-1\). The replacement sentence asserts that rank and does not derive it. That residual is V9-R2-004. The exercise, the hint, the induction, the bound, and the indexing \(b_2,\ldots,b_n\) are unchanged. |

## Earlier prior issues

The November sequential list is `docs/review/series-sequential-review/volume9.md`. The scored read of 13 November is `docs/review/volume9-independent-scored-read-2026-11-13.md`. Each item was re-read on this SHA. The scored read used an older text; the verdicts below are on the current text.

- V9-001, false positive. Line 200 of `ch01-manifolds.tex` begins with the bytes `\nabla f=`. A numbered listing prints the same line as `200|\nabla`. The quoted bar is the line-number gutter. The gradient components, the critical points \((0,0)\) and \((\pm1,0)\), and the values \(0,-1,-1\) are right.
- V9-002, fixed. In `ch03-forms.tex`, Stone–Weierstrass supplies \(|P-f|<m/4\). With \(\delta=m/4\), \(|P|<1+\delta\), so \(|g|<1\), and both summands in \(g-f\) are strictly smaller than \(\delta\). Their sum is strictly smaller than \(m/2\).
- V9-003, fixed. The solution of `ex:v9-defining-function` says that \(DG\) is the zero map at every point of \(G^{-1}(0)\). It does not say that every derivative vanishes.
- V9-004, fixed. The note after `thm:invariancedomain` derives the separation of \(\mathbb R^2\) and \(\mathbb R^3\) that Volume 7, Chapter 3 leaves open. It does not say that Volume 7 promised openness of continuous injections.
- V9-01, fixed. `blurb.tex` says that advanced results quoted without proof are identified. The same sentence is in `kdp.md` and in the preface.
- V9-02, fixed. Hyperbolic distance is Theorem `geometry:thm:hypdist` in `ch09-hyperbolic.tex`, and the angle defect is proved in that chapter before the modular domain uses it. The area of the fundamental domain is \(\pi-\pi/3-\pi/3=\pi/3\).
- V9-03, fixed. At \(\rho=e^{2\pi i/3}\) the text says the angle between each vertical side and the unit circle is \(\pi/3\). The radius lies at angle \(2\pi/3\), the clockwise tangent lies at angle \(\pi/6\), and the angle with the upward vertical is \(\pi/3\).
- V9-04, not open in this volume. The Sato–Tate pointer named there sits in Volume 15. This review does not edit that volume. In this volume the density \((2/\pi)\sin^2\alpha\) is Exercise `ex:su2weyl`, the third exercise of Chapter 8.
- V9-05, fixed. Cayley–Bacharach is Theorem `geometry:thm:cayleybacharach` in `geometry-ch07-curves.tex`. The same file says Appendix G uses it. Appendix G is the cubic appendix.
- V9-06, fixed. `chapters/index.tex` is the selective index, `main.tex` inputs it, and the preface names it.
- V9-07, fixed. `riemann-mapping.tex` has seven exercises, from `ex:riemannmaps` through `ex:v9-derivative-interpolation`.

## Citations checked, and not issues

`python3 tools/cross_volume_citations.py` exited 0: cross-volume citations match 5448 numbered statements. That checker does not test definitions, examples, or whether an existing number is the fact the sentence names. The mismatches above were opened in the source.

A source parse, not a TeX run: 676 labels under `volume9-shapes/chapters/` and `volume9-shapes/main.tex`, no duplicate, every `\ref`, `\eqref`, and `\pageref` in those files resolves to one of those labels, and all 288 exercises have one hint and one solution.

Opened and matched:

- Volume 7, Theorem 4.9 is Heine’s uniform continuity, in the strict form \(d(x,y)<\delta\). It is the ninth shared environment in `ch04-compact.tex`, which is Chapter 4.
- Volume 7, Theorem 7.5 is uniqueness of measures that agree on a \(\pi\)-system and are finite on an exhaustion from that system (`thm:uniq6`). It is the fifth shared environment in the measures chapter.
- Volume 8, Theorem 13.3 is abelian Haar uniqueness. Dominated convergence handles compact sets. The Borel step is Theorem 7.5, not regularity.
- Volume 3, Theorem 7.6 is the structure theorem. The rank is unique. The statement does not set the rank of \(\Lambda/\mathbb Z b_1\) equal to \(n-1\).
- Volume 6, Proposition 12.1 (`prop:generators` in `volume6-crossroads/chapters/ch12-modular.tex`) says \(S\) and \(T\) generate \(\mathrm{SL}_2(\mathbb Z)\). Theorem 12.2 (`thm:fundamental`) is the domain \(|\operatorname{Re}\tau|\le 1/2\), \(|\tau|\ge 1\), with every orbit meeting it and with interior points inequivalent. Those are the two facts Chapter 9 uses. They are the first and second shared environments in that chapter.

## Recomputed and left as correct

- The shoelace pullback: the coefficient of \(t\) in \(x\,\mathrm dy-y\,\mathrm dx\) cancels, and the integral of the halved form on the segment is \(\det(p,q)/2\).
- Brouwer: \(|P|<1+m/4\) gives \(|g|<1\), and both summands in \(g-f\) are strictly smaller than \(m/4\).
- Bézout’s resultant degree: \(\sum_{c=0}^{m+n-1}c-\sum_{r=0}^{n-1}r-\sum_{r=0}^{m-1}r=mn\).
- The singular-point count: \(2N+d-3=(d-1)^2=d(d-2)+1\), against Bézout’s total \(d(d-2)\).
- Hermite’s exponents, once the quotient rank is \(n-1\): \(\tfrac34|b_1|^2\le|y|^2\) and the inductive bound give \(|b_1|^{2n/(n-1)}\le(4/3)^{n/2}(\det\Lambda)^{2/(n-1)}\), and the power \((n-1)/n\) is the stated inequality.
- The circulation of \(A=(-y/2,x/2,0)\) around the circle of radius \(R\) is \(\pi R^2\).
- At \(\rho\), the interior angle is \(\pi/3\), and the modular area is \(\pi/3\).

## Considered and not issued

- The shared-tangent paragraph after `geometry:lem:singularmult`. Admissibility forces \(g_z\ne 0\). Proportional chart gradients \((f_x,f_z)=\lambda(g_x,g_z)\) turn \(0=uf_z+vg_z\) into \((\lambda u+v)g_z=0\), hence \(r'=0\). Euler’s identity keeps a smooth branch from having a zero chart gradient. The sentence is compressed and the algebra closes.
- The Gaussian direction in the \(SU(2)\) example, cited as Exercise `ex:spherevolume`. The solution of that exercise factors the radial Gaussian density against the sphere area form. That is the polar decomposition used for \(Z/|Z|\).

## Not checked

`./build.sh` was not run. No Actions log was opened. TikZ geometry was not redrawn. The sampled \(U(24)\) eigenvalues, the Coxeter projection of the \(240\) roots, and the contact sheets were not regenerated. Quoted external theorems were not reopened against the primary papers: Adams’s vector-field count, the general de Rham theorem, the classification of surfaces, Viazovska’s theorem, the Leech lattice, Mazur’s torsion list, Bruck–Ryser, and the Hadwiger valuation theorem. The historical fine print was not rechecked. Not every intermediate expansion in every solution was re-derived; the repaired proofs, the five issues, and the prior-issue passages were.

## Exact next step

From `09721cfbdfa09c10b3b314596982c7f82b00da1c`, open one pull request that fixes only V9-R2-001, by correcting the shoelace hint in `volume9-shapes/chapters/ch03-forms.tex` so that the segment integral of \((x\,\mathrm dy-y\,\mathrm dx)/2\) is \(\det(p,q)/2\). Leave the exercise, the solution, and the caption. A different reviewer then writes `docs/review/volume9-r2-001-review.md` on that fix branch. Do not merge until CI is green on the reviewed head. Do not edit other volumes, and do not change theorem numbers.
