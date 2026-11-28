# Volume 7, round 2 review

Reviewed `b8f3437d9bb38a4d1ada58ab04ba6890962fd9db` (`origin/main` at review time). Sources: `volume7-spaces/`. Intent: `docs/plan/book-07.md`. No book file was edited.

**Score: 9/10.**

The nineteen round-1 corrections are present, and the replacement sentences close. The shared counter matches the index. The cross-volume numbers that were opened match the sources, except one cell in the preface debt table. No numbered theorem that was re-read was false.

Jordan is a real chapter, so the printed numbers sit one chapter later than the plan's "Theorem 8.6 / 8.8 / 10.4 / 11.3". The book and its index use the printed numbers. Do not renumber.

## Issues

V7-R2-001 | minor | `volume7-spaces/chapters/preface.tex:19` | The debt table says Volume 5, Chapter 5 named Fubini's theorem and the change of variables for multiple integrals, and left them unproved. In `volume5-calculation/chapters/ch05-gamma.tex` those names do not occur. That chapter proves \(B(x,y)=\Gamma(x)\Gamma(y)/\Gamma(x+y)\) from Bohr–Mollerup, and the remark after that theorem (line 269) defers a quarter-plane proof with the sentence "That argument is in Volume 7." The ball-volume section (line 340) takes the slice formula as the definition and says Volume 7 proves the same formula for Lebesgue measure. Tonelli is named in Volume 5, Chapters 3 and 4. Rectangle Fubini is named in Volume 4, Chapter 5, and proved for continuous integrands in Volume 5, Chapter 4. | State the Chapter 5 debt as the deferred quarter-plane proof of the beta identity and the Lebesgue form of the slice formula. Point the proof column at Theorems `thm:tonelli`, `thm:cov` and `thm:ball`.

Counts: 0 critical, 0 major, 1 minor.

## Regression check

Round-1 fixes are the squash merges #333–#341 and #343–#352, now on this SHA. Each changed passage was read in the current source. Regression count: **0**.

| Issue | Result |
| --- | --- |
| V7-R1-001 | Part (d) of Theorem `thm:mvt` now requires continuity on \(I\). The proof applies part (c) on \([x,y]\subset I\). |
| V7-R1-002 | \(\mathbb Z\) is injected into \(\mathbb N\) by the pairing \(2^m3^n\), and \(\mathbb Q\) is sent through \(\mathbb Z\times\mathbb Z\) into \(\mathbb N\times\mathbb N\) and then into \(\mathbb N\). |
| V7-R1-003 | The solution cites Exercise `ex:notR2` for "not a homeomorphism" and Proposition `prop:compactbasic`(d) for "no continuous bijection". That part is the compact-to-Hausdorff fact. |
| V7-R1-004 | A \(d\)-dimensional space over \(\mathbb Q\) is one copy of \(\mathbb Q^d\). Countability follows by iterating the pairing. |
| V7-R1-005 | The second Banach bound is restricted to \(n\ge 1\), and the proof restarts the first bound at \(x_{n-1}\). |
| V7-R1-006 | The cosine Newton sentence names the simple root \(x^*\), where \(1+\sin x^*\ne 0\). Exercise `ex:newton` is left as the square-root case. |
| V7-R1-007 | The solution uses \(|T(y)-x|_5\le\frac15|y-x|_5\) and \(|2-x|_5\le\frac15\), which give \(5^{-n-1}\). The digits \(2,1,2\) and \(57^2+1=3250=26\cdot 125\) still hold. |
| V7-R1-008 | The false sentence about every interval of length \(2\pi\) is gone. The argument uses \([2\pi n+\pi/2,\,2\pi n+3\pi/2]\). |
| V7-R1-009 | The circle sentence now says "homeomorphic image". A homeomorphism is bijective, so the image is not a point. |
| V7-R1-010 | The complement is described as a comeagre set of nowhere differentiable functions, which is what the argument gives. |
| V7-R1-011 | The mesh estimate is written: a Darboux gap below \(\varepsilon/2\), then at most \(m\) short intervals, each contributing less than \(\varepsilon/(2m)\). |
| V7-R1-012 | Each \(x\) lies in at most two of the intervals \([n,n+1]\), so the pointwise limit is still \(0\). |
| V7-R1-013 | The discontinuity sentence is restricted to \([0,1]\), where the jump is at \(0\). |
| V7-R1-014 | The identification is Theorem `thm:lebesguecriterion`, which states \(\int_a^bf=\int_{[a,b]}f\,d\lambda\). The value \(2\ln 2-1\) is unchanged. |
| V7-R1-015 | The null set \(N\) now includes \(\{|f_n|>\|f_n\|_\infty\}\). Off \(N\) the Cauchy bound makes the \(f_n\) share one finite bound. |
| V7-R1-016 | One \(\varepsilon\) gives \(\limsup\le\varepsilon\) almost surely. The null sets for \(\varepsilon=1/m\) are intersected, as in the proof of Theorem `thm:borelnormal`. The fourth-moment count \(n+3n(n-1)\le 3n^2\) is unchanged. |
| V7-R1-017 | An empty \(W_i\) is assigned \(g_i=0\). On \(C\) some other \(g_j\) equals \(1\), so the telescoping sum is still \(1\). |
| V7-R1-018 | For every \(\varepsilon>0\), tightness supplies an \(M\). The resulting bounds are \(\varepsilon\) and \(1-\varepsilon\), and \(\varepsilon\) is arbitrary. |
| V7-R1-019 | The index entry is "Tychonoff, 1935", and Theorem `thm:tychonoff` is numbered 4.11. |

## Citations checked, and not issues

Volume 1 sets the chapter counter to \(-1\) before the language chapter, so that chapter is Chapter 0. Theorem, proposition, lemma, corollary, definition, and example share one counter. Exercises use a separate counter. Opened and matched:

- Volume 1, Proposition 6.9 is Gauss's lemma (`prop:gausspoly`). Part (b) is the factorisation form named in the hint for Exercise `ex:liouville`. Theorem 9.4 is Cauchy–Schwarz for finite sums, Theorem 9.5 is Young for two numbers, and Theorem 9.6 is Hölder for finite sums.
- Volume 2, Chapter 9 is continued fractions. Proposition 9.1 is the convergent recurrence, Theorem 9.2 is the signed error, Lemma 9.4 is best approximation, Theorem 9.5 is Legendre's \(\frac1{2q^2}\) test, and Theorem 9.6 is "eventually periodic if and only if quadratic". Exercise 2.8 is Furstenberg's arithmetic-progression topology. Exercise 9.7 is the Liouville exercise. The formulas quoted in Chapter 13 match those statements, including \(|q_nx-p_n|=1/(x_{n+1}q_n+q_{n-1})\) and \(p_nq_{n-1}-p_{n-1}q_n=(-1)^{n-1}\).
- Volume 3, Chapter 6 constructs the field of fractions, and records \(\operatorname{Frac}\mathbb Z=\mathbb Q\).
- Volume 4, Chapter 5 names the general Fubini theorem and proves the continuous rectangle case. Chapter 6 is the bell-curve chapter and treats characteristic functions of Gaussian vectors.
- Volume 5, Chapter 3 and Chapter 4 name Tonelli and point at Volume 7, Theorem 9.5. Chapter 6 uses the volume of a convex set and cites Volume 7, Theorem 7.11. Theorem 6.13 is Weyl's criterion. Chapter 9 quotes the Jordan theorem as Volume 7, Chapter 6, and does not use it.
- Volume 6, Theorem 5.5 is \(\psi(x)\sim x\), \(\theta(x)\sim x\) and \(\pi(x)\sim x/\log x\). The count of primes in \(]Q,2Q]\) used in Problem `pb:jarnik` follows from that asymptotic for large \(Q\).
- Volume 6, Chapter 12 names Tonelli and points at Volume 7.

Inside `volume7-spaces/`, the index numbers were recomputed from the shared counter, in `main.tex` order, with `jordan-polygon.tex` included from `jordan.tex`. All 80 index entries match. There are 399 labels, every `\ref` resolves, and no label is repeated. All 169 exercises have a solution, and each solution has both `\idea` and `\writeup`. This was a source check, not a TeX run.

## Recomputed and left as correct

- \(\sin 1\le 1-\frac16+\frac1{120}=\frac{101}{120}\). The Dottie ratio \(|\sin x^*|\approx 0.67\) gives about one new digit every six steps.
- Khinchin's convergent cover: for \(x\in[0,1]\) and \(q\psi(q)<1\), the integers \(p\) run from \(-1\) to \(q+1\), so \(q+3\) intervals of length \(2\psi(q)\). For \(q\ge 1\), \(2(q+3)\le 8q\).
- The integer comparisons in the proof that \(c<4.4\), and the comparison \(e^5>(27/10)^5>143>78>(2c)^2\). Lévy's constant \(\pi^2/(12\log 2)\) begins \(1.186569\ldots\).
- The nine solutions of \(|e-p/q|<1/(q^2\log q)\) for \(q\ge 2\). Continued-fraction comparison through index \(110\), together with a check of every \(p\) for \(2\le q<8\), produces exactly the nine listed fractions. For \(q\ge 8\), \(\log q>2\), so Legendre's theorem leaves only convergents. Eight are in lowest terms; \(\frac62\) is not.
- Unit-ball volumes \(2\), \(\pi\), \(\frac43\pi\), \(\frac{\pi^2}2\). Cantor dimension \(\log 2/\log 3\). Carpet dimension \(\log 8/\log 3\). Triangle dimension \(\log 3/\log 2\).
- The beta change of variables: the map \((u,v)\mapsto(uv,\,u(1-v))\) has Jacobian determinant \(-u\). Ritelli's integral equals \(\pi^2/2\), and the odd subsum \(\pi^2/8\) gives \(\zeta(2)=\pi^2/6\).
- The cylinder distortion bounds \(\frac12\lambda(B)\) and \(2\lambda(B)\) in the solution of Problem `pb:borelbernstein`.

## Not checked

`./build.sh` was not run. No Actions log was opened. The CI results recorded on #331 were not re-opened. TikZ geometry was not measured, except where a caption states a number listed above. The change-of-variables argument was read through the cube lemma and the statement of Theorem `thm:cov`; the later steps of that proof were not re-derived line by line. The Jordan chain and Tychonoff's maximality argument were not re-derived line by line. Historical publication data were not re-opened.

## Exact next step

From `b8f3437d9bb38a4d1ada58ab04ba6890962fd9db`, open one PR that fixes only V7-R2-001, by rewriting the Volume 5, Chapter 5 cell in `volume7-spaces/chapters/preface.tex` so that it records the deferred quarter-plane proof of the beta identity and the Lebesgue form of the slice formula. A different reviewer then writes `docs/review/volume7-r2-001-review.md` on that fix branch. Do not merge until CI is green on the reviewed head, and do not touch the Volume 6 branches.
