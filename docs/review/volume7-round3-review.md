# Volume 7, round 3 review

Reviewed `a52c5f278babcfc8f543e83f7e49277293b9c6bf` (`origin/main` at review time, the squash merge of #356). Sources: `volume7-spaces/`. Intent: `docs/plan/book-07.md`. No book file was edited.

**Score: 10/10.**

The round-2 preface correction is in place, and the twenty passages changed in rounds 1 and 2 still say what those fixes were for. No numbered statement that was re-read is false. The three arguments earlier rounds left unread — the Jordan chain, the steps of the change-of-variables proof after the cube lemma, and Tychonoff's maximality argument — were re-derived and close.

Jordan is a real chapter, so the printed numbers sit one chapter later than the plan's "Theorem 8.6 / 8.8". The book and its index use the printed numbers. Do not renumber.

## Issues

None.

Counts: 0 critical, 0 major, 0 minor.

## Regression check

Round-1 fixes are the squash merges #333–#341 and #343–#352. The round-2 fix is the squash merge #356. Each changed passage was read in the current source. Regression count: **0**.

| Issue | Result |
| --- | --- |
| V7-R1-001 | Part (d) of Theorem `thm:mvt` (`ch04-compact.tex:178`) requires continuity on \(I\). The proof (`:190`) applies part (c) on \([x,y]\subset I\). |
| V7-R1-002 | \(\mathbb Z\) is injected into \(\mathbb N\) by \(2^m3^n\), and \(\mathbb Q\) is sent through \(\mathbb Z\times\mathbb Z\) into \(\mathbb N\times\mathbb N\) and then into \(\mathbb N\) (`ch01-sets.tex:354`). |
| V7-R1-003 | The solution cites Exercise `ex:notR2` for "not a homeomorphism" and Proposition `prop:compactbasic`(d) for "no continuous bijection" (`ch01-sets.tex:641`). That part is the compact-to-Hausdorff fact. |
| V7-R1-004 | A \(d\)-dimensional space over \(\mathbb Q\) is one copy of \(\mathbb Q^d\). Countability follows by iterating the pairing (`ch01-sets.tex:648`). |
| V7-R1-005 | The second Banach bound is restricted to \(n\ge 1\) (`ch02-metric.tex:169`), and the proof restarts the first bound at \(x_{n-1}\) (`:177`). |
| V7-R1-006 | The cosine Newton sentence names the simple root \(x^*\), where \(1+\sin x^*\ne 0\). Exercise `ex:newton` is left as the square-root case (`ch02-metric.tex:185`). |
| V7-R1-007 | The solution uses \(\lvert T(y)-x\rvert_5\le\frac15\lvert y-x\rvert_5\) and \(\lvert 2-x\rvert_5\le\frac15\), which give \(5^{-n-1}\) (`ch02-metric.tex:442`). The digits \(2,1,2\) and \(57^2+1=3250=26\cdot 125\) still hold. |
| V7-R1-008 | The false sentence about every interval of length \(2\pi\) is gone. The argument uses \([2\pi n+\pi/2,\,2\pi n+3\pi/2]\) (`ch03-topology.tex:304`). |
| V7-R1-009 | The circle sentence says "homeomorphic image" (`ch03-topology.tex:580`). A homeomorphism is bijective, so the image is not a point. |
| V7-R1-010 | The complement is a comeagre set of nowhere differentiable functions (`ch05-baire.tex:182`), which is what the argument gives. |
| V7-R1-011 | The mesh estimate is written (`ch07-integral.tex:171`): a Darboux gap below \(\varepsilon/2\), then at most \(m\) short intervals, each contributing less than \(\varepsilon/(2m)\). The strict mesh bound and the case \(m=0\) or \(M=0\) both close. |
| V7-R1-012 | Each \(x\) lies in at most two of the intervals \([n,n+1]\), so the pointwise limit is still \(0\) (`ch07-integral.tex:475`). The index starts at \(1\), so the supremum is \(\mathbf 1_{[1,\infty[}\). |
| V7-R1-013 | The discontinuity sentence is restricted to \([0,1]\), where the jump is at \(0\) (`ch07-integral.tex:487`). |
| V7-R1-014 | The identification is Theorem `thm:lebesguecriterion` (`ch07-integral.tex:638`). The value \(2\ln 2-1\) is unchanged. |
| V7-R1-015 | The null set \(N\) includes \(\{\lvert f_n\rvert>\lVert f_n\rVert_\infty\}\) (`ch09-lp.tex:112`). Off \(N\) the Cauchy bound and the bounded sequence of norms make the \(f_n\) share one finite bound. |
| V7-R1-016 | One \(\varepsilon\) gives \(\limsup\le\varepsilon\) almost surely. The null sets for \(\varepsilon=1/m\) are intersected (`ch10-radon.tex:472`). The fourth-moment count \(n+3n(n-1)\le 3n^2\) is unchanged. |
| V7-R1-017 | An empty \(W_i\) is assigned \(g_i=0\) (`ch11-metricmeasures.tex:75`). On \(C\) some other \(g_j\) equals \(1\), so the telescoping sum is still \(1\). |
| V7-R1-018 | For every \(\varepsilon>0\), tightness supplies an \(M\) (`ch11-metricmeasures.tex:772`). The resulting bounds are \(\varepsilon\) and \(1-\varepsilon\), and \(\varepsilon\) is arbitrary. |
| V7-R1-019 | The index entry is "Tychonoff, 1935" (`index.tex:76`), and Theorem `thm:tychonoff` is numbered 4.11. |
| V7-R2-001 | The Volume 5, Chapter 5 debt row (`preface.tex:19`) records the deferred quarter-plane proof of the Beta identity and the Lebesgue form of the slice formula, and points at Theorems `thm:tonelli`, `thm:cov` and `thm:ball`. Volume 5, Chapter 5, does defer the quarter-plane argument (`ch05-gamma.tex:270`) and does take the slice formula as a definition (`:340`). The quarter-plane write-up is the solution of Exercise `ex:betagamma`, which uses Tonelli and the change of variables; the Jacobian determinant of \((u,v)\mapsto(uv,\,u(1-v))\) is \(-u\). Theorem `thm:ball` is the Lebesgue volume \(\pi^{d/2}/\Gamma(d/2+1)\), and the paragraph after it identifies that number with the Volume 5 formula. |

## Re-derived

### Jordan

The polygonal half and Maehara's half were read line by line.

Parity. A direction \(d\) parallel to no edge and to no line through two vertices exists. Off the bad lines the ray meets each edge in at most one point. Near a non-vertex hit the count is stable. Near a vertex the two incident edges contribute \(0\) or \(2\) when they leave into the same half-plane, and \(1\) when they leave into opposite half-planes, so the parity agrees on the two sides of the bad line. Both parities occur: the two sides of an interior edge point differ by one hit. The extended parity is locally constant, hence constant on path-components, so there are at least two components.

Sides. The left rectangles and left sectors form one chain, and the right pieces form another. At a vertex, after placing the incoming edge on the negative axis, the left-hand test angles \(\varphi+\eta\) and \(\pi-\eta\) lie on the same open arc from \(\varphi\) to \(\pi\), for every legal outgoing argument \(\varphi\in(0,2\pi)\setminus\{\pi\}\). Each component of the complement meets one of the two chains, so there are at most two components. The unbounded component is the one that contains the outside of a large disc.

Winding, retraction, crossing. A continuous argument exists because a fine mesh keeps successive quotients in the right half-plane, where a continuous branch of the argument is a homeomorphism from a compact arc. The dog-on-a-leash lemma, homotopy invariance, and the value \(0\) on the unbounded component follow. The no-retraction theorem is the straight-line homotopy from a constant to the identity through a retraction. Brouwer on the disc is the radial retraction along \(z-f(z)\); the quadratic for the exit time is continuous because \(u\) never vanishes, and it is zero on the boundary. The square is carried to the disc by \(z\mapsto(\lVert z\rVert_\infty/\lvert z\rvert)z\). Maehara's crossing map lands on the boundary of \([-1,1]^2\), so a fixed point is a boundary point, and each of the four sides contradicts the endpoint conditions.

Arcs and the curve. An arc does not separate: Tietze extends the parametrisation, the pasted map on a large disc retracts onto the arc, and radial projection from an interior point of a bounded component is a retraction of the disc onto its boundary. For a Jordan curve, a diameter pair may be moved to \(\pm 1\), after which the curve lies in \([-1,1]\times[-2,2]\) and meets the boundary only at those two points. Each of the two arcs from \(-1\) to \(1\) meets the vertical segment. The point \(z_0\) between the lowest point of the upper arc and the highest point of the lower arc on the remaining segment lies in a bounded component. A path from that component to the outside of the rectangle builds a top-to-bottom path that misses one of the two arcs. The boundary of every component is the whole curve, because deleting a small open subarc would leave an arc that does not separate, and a path in the complement of that arc cannot leave the component. A second bounded component would give a left-to-right path in the rectangle missing Maehara's top-to-bottom path \(\Gamma\).

### Change of variables, after the cube lemma

Step 1. On a closed cube the inverse derivative is bounded, say by \(C\), and \(D\varphi\) is uniformly continuous. Subcubes of mesh \(\delta\) satisfy \(\lVert D\varphi(x_k)^{-1}D\varphi(z)\rVert\le 1+C\varepsilon\). The cube lemma and subadditivity give \(\lambda(\varphi(Q))\le(1+C\varepsilon)^d\sum\lvert J(x_k)\rvert\lambda(Q_k)\). The Riemann–Darboux comparison of that sum with \(\int_Q\lvert J\rvert\) has an error at most the oscillation times the volume. Let \(\delta\to 0\), then \(\varepsilon\to 0\).

Step 2. Maximal closed dyadic cubes of side at most \(1\) inside an open \(W\subset U\) cover \(W\) and meet only on null faces, so \(\lambda(\varphi(W))\le\int_W\lvert J\rvert\). On \(U_n=\{ \lVert x\rVert<n,\ \mathrm{dist}(x,\R^d\setminus U)>1/n\}\) the Jacobian is bounded and the set has finite measure. Outer regularity (Proposition `prop:regularity`), cut down to \(U_n\), and dominated convergence give the same bound for a Borel subset of \(U_n\). A general Borel set splits into the shells \(U_n\setminus U_{n-1}\).

Step 3. Indicators, then nonnegative simple functions, then monotone convergence, give the forward estimate \(\int_V f\le\int_U(f\circ\varphi)\lvert J_\varphi\rvert\).

Step 4. The same estimate for \(\varphi^{-1}\) and \(g=(f\circ\varphi)\lvert J_\varphi\rvert\) reverses the inequality, because \(J_\varphi(\varphi^{-1}(y))\,J_{\varphi^{-1}}(y)=1\). The integrable case is the identity for \(\lvert f\rvert\), then the positive and negative parts.

The linear factor in the cube lemma is Theorem `thm:lineardet`, which was read: swaps, coordinate scalings, and shears multiply to every invertible map, and a noninvertible image lies in a null hyperplane.

### Tychonoff

The closed-set form at the start of the chapter is the right characterisation. Zorn applies to the families containing \(\mathcal A\) that still have the finite intersection property: the union of a chain does, because a finite subcollection already sits in one family. A maximal family is closed under finite intersections, and it contains every set that meets all of its members. The projections of its members have the finite intersection property, so the closures do as well, and compactness of the factor supplies one point in every such closure. A basic neighbourhood of the resulting point is a finite intersection of pulled-back opens, each of which meets every member and therefore belongs to the maximal family, so the neighbourhood meets every member. The point lies in every closure.

## Citations checked, and not issues

Volume 1 sets the chapter counter to \(-1\) before the language chapter, so that chapter is Chapter 0. Theorem, proposition, lemma, corollary, definition, and example share one counter. Exercises use a separate counter. The same shared counter is the series preamble. Opened and matched against the sources, by counting environments in `main.tex` order:

- Volume 1, Proposition 6.9 is Gauss's lemma (`prop:gausspoly`). Theorem 9.4 is Cauchy–Schwarz, Theorem 9.5 is Young, and Theorem 9.6 is Hölder.
- Volume 2, Chapter 9 is continued fractions. Proposition 9.1 is the convergent recurrence, including \(p_nq_{n-1}-p_{n-1}q_n=(-1)^{n-1}\). Theorem 9.2 is the signed error \(\lvert x-p_n/q_n\rvert=1/(q_n(x_{n+1}q_n+q_{n-1}))\). Lemma 9.4 is best approximation for \(1\le q<q_{n+1}\). Theorem 9.5 is Legendre's \(\frac1{2q^2}\) test. Theorem 9.6 is "eventually periodic if and only if quadratic". Exercise 2.8 is Furstenberg's arithmetic-progression topology. Exercise 9.7 is the Liouville exercise. The two formulas quoted at the start of Volume 7, Chapter 13, match Theorem 9.2 and Lemma 9.4, and the coarser bounds \(1/((a_{n+1}+2)q_n^2)<\lvert x-p_n/q_n\rvert<1/(a_{n+1}q_n^2)\) follow from \(q_{n-1}\le q_n\) and \(a_{n+1}<x_{n+1}<a_{n+1}+1\).
- Volume 5, Theorem 6.13 is Weyl's criterion. Chapters 3 and 4 name Tonelli and point at Volume 7, Theorem 9.5. Chapter 6 cites Volume 7, Theorem 7.11, for Lebesgue measure of a convex set. Chapter 9 quotes the Jordan theorem as Volume 7, Chapter 6, and does not use it.
- Volume 6, Theorem 5.5 is the prime-number theorem. The count of primes in \(]Q,2Q]\) used in Problem `pb:jarnik` is the asymptotic form of that theorem for large \(Q\).
- Inside Volume 7, Tonelli is Theorem 9.5, Fubini is Theorem 9.6, change of variables is Theorem 9.8, the ball is Theorem 9.11, Lebesgue measure is Theorem 7.11, and Jordan is Theorem 6.10.

The index was recomputed from the shared counter, in `main.tex` order, with `jordan-polygon.tex` included from `jordan.tex`. All 80 index entries match. There are no duplicate labels, every `\ref` in `volume7-spaces/` resolves, all 169 exercises have a solution, and each solution has both `\idea` and `\writeup`. This was a source check, not a TeX run.

## Recomputed and left as correct

- \(\sin 1\le 1-\frac16+\frac1{120}=\frac{101}{120}<0.85\). The fixed point of cosine on \([0,1]\) is \(0.739085\ldots\). One new digit about every six steps is \(-\log_{10}(\sin x^*)\approx 0.17\).
- Unit-ball volumes \(2\), \(\pi\), \(\frac43\pi\), \(\frac{\pi^2}2\). The dimension-\(100\) volume \(\pi^{50}/50!\approx 2.37\cdot 10^{-40}\), the cube \(2^{100}\approx 1.27\cdot 10^{30}\), the fraction about \(1.9\cdot 10^{-70}\), the shell \(0.9^{100}\approx 2.66\cdot 10^{-5}\), and \(\sqrt{100/3}\approx 5.77\).
- The integer comparisons in the proof that \(c<4.4\), including \(2\cdot 200^2<283^2\), \(3\cdot 289^2>500^2\), \(5\cdot 56^2>15625\), \(6\cdot 41^2>10000\), \(7\cdot 189^2>250000\), \(2\cdot 357^2>250000\), the sum \(4398\), and \(e^5>(27/10)^5=14348907/100000>143>78>(2c)^2\). Lévy's constant \(\pi^2/(12\log 2)\) begins \(1.186569\ldots\).
- The nine solutions of \(\lvert e-p/q\rvert<1/(q^2\log q)\) for \(q\ge 2\). With the quoted continued fraction of \(e\), high-precision comparison of \(\log q\) against \(a_{n+1}+q_{n-1}/q_n\) accepts exactly the six convergents of denominator at least \(3\) that the list names, leaves \(\frac{1084483}{398959}\) inside the one-step gap and still strictly below the bound, and rejects every later convergent through index \(500\). For \(2\le q<8\), every integer \(p\) was tested; the hits are \(\frac52\), \(\frac62\), \(\frac83\), \(\frac{11}4\) and \(\frac{19}7\). For \(q\ge 8\), \(\log q>2\), so Legendre's theorem leaves only convergents. Eight of the nine pairs are in lowest terms; \(\frac62\) is not.
- The cylinder distortion bounds \(\frac12\lambda(B)\) and \(2\lambda(B)\). They are \(q_n/(q_n+q_{n-1})\) and \((q_n+q_{n-1})/q_n\), using \(q_{n-1}\le q_n\) and \(\lvert\psi'\rvert\) between \(1/(q_n+q_{n-1})^2\) and \(1/q_n^2\).
- \(\alpha=[0;\overline{2,1}]=(\sqrt 3-1)/2\) and \(\beta=\sqrt 3-1\), from \(2\alpha^2+2\alpha-1=0\), and the gap \(2/\sqrt 3-1\).

## Not checked

`./build.sh` was not run. No Actions log was opened. The CI results recorded on #331 were not re-opened. TikZ geometry was not measured. Historical publication data were not re-opened. Not every exercise solution in Chapters 1–12 was re-derived line by line. The solutions that were re-derived are the ones named above: the regression passages, the Beta change of variables, the Khinchin and \(e\)-approximation solutions, the Jarník–Besicovitch mass bound, and the Borel–Bernstein distortion. The flagship proofs that were read in full, besides the three re-derivations, are Hahn, Radon–Nikodym, Vitali, regularity, Tietze, and the mean value theorem.

## Exact next step

Next: coordinator merges review-only PRs and tracker.
