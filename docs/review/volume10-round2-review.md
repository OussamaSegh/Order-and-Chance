# Volume 10, round 2 review

Reviewed `09721cfbdfa09c10b3b314596982c7f82b00da1c`. Sources: `volume10-abstraction/`. Intent: `docs/plan/book-10.md`. No book file was edited.

The `volume10-abstraction/` tree at this SHA is `303e34760827cf457c399daf1694b2ec77203504`, the same tree as at `09721cfbdfa09c10b3b314596982c7f82b00da1c`.

**Score: 9/10.**

The pillars stand. Yoneda and the uniqueness of adjoints, Strassen’s seven products and the exponent bound, the snake lemma, Hilbert basis and both forms of the Nullstellensatz, localisation, Nakayama, going up, Noether normalisation and \(\dim K[x_1,\ldots,x_n]=n\), the Dedekind equivalence and \(\sum e_if_i=n\), Tor, Ext and the classification of extensions, Hilbert 90, the cyclic formula for \(H^2\), Schur–Zassenhaus for an abelian kernel of coprime order, Wedderburn, induction, Mackey, Burnside’s \(p^aq^b\) theorem, the Specht classification, the hook-length formula, the transposition character, Peter–Weyl for compact matrix groups, and the unitary trace moments were read against their proofs and hold. The five round-1 repairs were re-read with the surrounding arguments and hold. One step in the discrete-valuation criterion names a nilradical fact that Chapter 5 records only as an exercise. That is short of a false main theorem.

Volume 1 sets the chapter counter to \(-1\), so its language chapter is Chapter 0 and its calculus chapter is Chapter 8. In this volume the shared counter numbers theorems, propositions, lemmas, corollaries, definitions, and examples inside each chapter. From `main.tex` the chapters are 1 Categories, 2 Tensors and the cost of multiplying matrices, 3 Tensors and exactness, 4 Noetherian rings, 5 Localisation and dimension, 6 Dedekind domains, 7 Homological algebra, 8 Group cohomology, 9 Semisimple algebras, 10 The symmetric group, 11 Compact groups. In Chapter 5, Theorem 5.10 is `thm:speczx`, Corollary 5.17 is `cor:dimintegral`, and Theorem 5.20 is `thm:dimpoly`. In Chapter 6, Example 6.8 is `ex:sixtwice`.

## Issues

V10-R2-001 | minor | `volume10-abstraction/chapters/ch05-dedekind.tex:112` | The proof that a Noetherian local domain of dimension one is a discrete valuation ring says that \(R/(x)\) has unique prime \(\mathfrak m/(x)\), and that “Chapter 5’s nilradical calculation” therefore makes every element of that prime nilpotent. Chapter 4 defines the radical of an ideal and shows that it is an ideal. Chapter 5 proves that the radical of a primary ideal is prime. Neither chapter, in its main text, identifies the nilradical with the intersection of the prime ideals. That identification is the conclusion of Exercise 5.3 (`ex:localiff`), whose solution is printed before this chapter. Applied to \(R/(x)\), the unique prime is the intersection of the primes, hence the nilradical, and the generators of \(\mathfrak m/(x)\) are nilpotent. The next sentence, that a long enough product of those generators vanishes and therefore \(\mathfrak m^N\subseteq(x)\), is the right generation step. The rest of Theorem `thm:dvr`, and its use in Theorem `thm:dedekind`, was read and holds. | Name Exercise 5.3 and record that the unique prime of \(R/(x)\) is the nilradical. Leave the statement of Theorem `thm:dvr` unchanged.

Counts: 0 critical, 0 major, 1 minor.

## Citations checked, and not issues

`python3 tools/cross_volume_citations.py` exited 0: cross-volume citations match 5448 numbered statements. That checker does not test definitions, examples, or whether an existing number is the fact the sentence names. It also does not see an appendix number such as Theorem C.2: its sentence window treats the period in `C.2` as a sentence end, so Theorems A.8, C.2, and F.5 of Volume 8 are absent from its list. Those three were opened by hand.

Opened and matched:

- Volume 3, Theorem 2.7 is the first isomorphism theorem (`thm:iso1`). Theorem 2.9 is the subgroup correspondence (`thm:iso23`). Theorem 6.9 is the Chinese remainder theorem for coprime ideals. Theorem 6.14 is Euclidean implies PID implies UFD. Lemma 6.12 records that in a UFD every irreducible is prime. Theorem 6.18 is Gauss’s theorem that a polynomial ring over a UFD is a UFD. Theorem 7.6 is the structure theorem; a torsion-free finitely generated module is the free summand. Theorem 8.2 is the tower law. Theorem 8.20 is the primitive-element theorem for subfields of \(\mathbb C\); the Dedekind chapter gives its own separable argument. Proposition 10.9 says \(K(\zeta_n)/K\) is Galois for \(K\subseteq\mathbb C\). Theorem 10.6 is the fundamental theorem of Galois theory; clause (a) gives \([L^G:K]=1\). Lemma 10.16 is Dedekind’s lemma on linear independence of automorphisms. Theorem 11.3 is Maschke. Lemma 11.4 is Schur’s lemma. Theorem 11.8 is orthogonality of irreducible characters. Corollary 11.9 is the multiplicity formula, the norm-1 criterion, and the degree sum. Theorem 11.10 is the basis of class functions. Corollary 11.11 is column orthogonality. Example 11.12 is the character table of \(\mathfrak S_3\). Example 11.13 is the character table of \(\mathfrak S_4\). Proposition 5.10(b) and (c) are solvability of extensions and of \(p\)-groups. Corollary 3.10 is the nontrivial centre of a nontrivial \(p\)-group. Exercise 2.4 is the derived subgroup. Exercise 11.8 is the degree-divides-\(|G|\) exercise.
- Volume 1, Proposition 7.4 is \(\det(x_i^{j-1})=\prod_{i<j}(x_j-x_i)\). Proposition 7.11 is the adjugate identity. Theorem 6.12 is the fundamental theorem of symmetric polynomials, including preservation of integer coefficients. Chapter 8, in the proof of the Gaussian integral, records \(\ln(1+u)\le u\) for \(u\ge 0\) and \(\ln(1-u)\le -u\) for \(0\le u<1\).
- Volume 2, Theorem 8.1 is the primitive Pythagorean parametrisation \(x=m^2-n^2\), \(y=2mn\), \(z=m^2+n^2\).
- Volume 6, Lemma 9.6 says that convergence of all moments to the Gaussian moments \(m_{2j}=(2j)!/(2^j j!)\) implies convergence in distribution. The proof is Taylor’s formula with remainder and Gaussian smoothing. It does not use Volume 11.
- Volume 7, Theorem 1.19 is Zorn’s lemma. Theorem 4.19(b) is the complex Stone–Weierstrass theorem, including stability under conjugation.
- Volume 8, Theorem A.8 is the double dual of a finite-dimensional space. Theorem C.2 is Schur triangularisation. Theorem 4.1 is the singular value decomposition. Theorem 4.5 is Eckart–Young. Theorem F.5 is the Lyapunov equation.
- Volume 9, Proposition 5.17 is the free product. Lemma 6.2 is the zigzag lemma. Corollary 8.2 says Haar measure on a compact matrix group is right invariant. Theorem 8.3 is uniqueness of the Haar probability and records that it is two-sided. Theorem 7.9(a) says every matrix in \(U(n)\) is conjugate into the diagonal torus. Theorem 8.8 is Weyl’s integration formula, with the same factor \(1/n!\) and the same Vandermonde weight as the display in this Chapter 11. Exercise 8.3 gives the density \((2/\pi)\sin^2\alpha\) on \([0,\pi]\).
- Volume 13, Chapter 4 is the chapter on ideals and the splitting of primes, and it uses \(\sum e_if_i=n\). Volume 13, Chapter 15 is the elliptic-curves chapter, and it proves the chord-and-tangent group law.

A source parse, not a TeX run: 336 labels under `volume10-abstraction/`, no duplicate, every `\ref` and `\eqref` resolves, and every exercise has one hint and one solution. There are 116 exercises: ten in each of ten chapters, and sixteen in the matrix-multiplication chapter.

## Recomputed and left as correct

- The seven displayed Strassen products expand, without commuting factors, to the four entries of \(AB\). The closed form \(T(2^s)=7\cdot 7^s-6\cdot 4^s\) satisfies the recurrence. Schoolbook minus this count is \(-12729073\) at \(n=512\) and \(175399785\) at \(n=1024\).
- Hooks of \((5,4,2,1)\): \(8,6,4,3,1,6,4,2,1,3,1,1\), product \(82944\), and \(12!/82944=5775\). Insertion of \(31452\) gives \(P=125/34\) and \(Q=134/25\); reverse insertion ejects \(2\) and leaves \(145/3\).
- Plancherel expectation on \(\mathfrak S_4\): probabilities \((1,13,9,1)/24\), expectation \(29/12\).
- Content sums \(6,2,0,-2,-6\) on the five shapes of \(4\), ratios \(1,1/3,0,-1/3,-1\), and shuffle eigenvalues \(1,1/2,1/4,0,-1/2\).
- \(\dim V_{(2,1,0)}=8\) and \(\dim V_{(3,0,0)}=10\). For several strictly decreasing weights, \(a_\nu(q^{n-1},\ldots,1)=\prod_{j<k}(q^{\nu_j}-q^{\nu_k})\) at \(q=2\). The moment \(\mathbb E(\operatorname{Re}\operatorname{tr} U)^{2r}=2^{-2r}\binom{2r}{r}r!\) becomes the Gaussian moment \((2r)!/(2^r r!)\) after multiplication by \(2^r\).
- Schmidt coefficients \((1+\sqrt{17})/6\) and \((\sqrt{17}-1)/6\), with entropy about \(0.843\) bits.
- The Schreier product \((0,g)(a,1)(0,g)^{-1}\) is \((g\cdot a,1)\) once \(f(g,g^{-1})=g\cdot f(g^{-1},g)\).

## Considered and not issued

- `ch05-dedekind.tex:112`, the sentence after the nilradical appeal. A product of \(n_1+\cdots+n_k\) generators of a finitely generated ideal vanishes by the pigeonhole principle, and such products generate the ideal power. The passage \(\mathfrak m^N\subseteq(x)\) stands once the generators are known to be nilpotent. The missing name is V10-R2-001.
- `ch11-compact.tex:172`. Proposition 7.4 is the matrix \((x_i^{j-1})\). The alternant \(a_\delta\) is that matrix after transpose and reversal of the rows. The sign of the reversal is \((-1)^{\binom n2}\), and \(a_\delta=\prod_{j<k}(t_j-t_k)\) as written.
- `ch07-groupcoh.tex:568`. The solution of `ex:v10new-ch08-inversion` writes a kernel generator multiplicatively as \(u\). That sentence is the inversion action on \(\mathbb Z/4\), and it is not the repaired sentence in `ex:h1sign`.

## Round-1 issues

Each of V10-R1-001 through V10-R1-005 is fixed on this SHA. None was a false positive. The diff from `00c1695fe63887d81af681e2c11d33ab0520c63b` changes only the five passages named below. None of those repairs introduced a regression.

- V10-R1-001, fixed. `ch04-localisation.tex:321` now says that in the UFD \(\mathbb Z[x]\), \((f)\subseteq(g)\) with both generators irreducible means \(g\) divides \(f\), so \(f\) and \(g\) are associates. Theorem `thm:speczx` is still the tenth numbered statement of Chapter 5. Its statement, label, and proof are the parent text. The chain \((0)\subsetneq(x^2+1)\subsetneq(5,x-2)\) remains, and the rest of the upper bound still uses maximality of type (c).
- V10-R1-002, fixed. After Example `ex:sixtwice`, line 217 says the ring is integral over \(\mathbb Z\), that \(\dim\mathbb Z=1\), and that Corollary `cor:dimintegral` gives dimension \(1\). Example 6.8 still says \(R=\mathbb Z[\sqrt{-5}]\) is Dedekind and still displays the four ideal identities. A search of `ch05-dedekind.tex` for `thm:dimpoly` returns no match. The norm obstruction and the normality argument modulo \(4\) are the parent text and still hold.
- V10-R1-003, fixed. The proof of Theorem `thm:h2ext` now evaluates the cocycle identity at \((g,g^{-1},g)\), obtains \(f(g,g^{-1})=g\cdot f(g^{-1},g)\) from the normalisation in Lemma `lem:normalised`, and expands \((0,g)(a,1)(0,g)^{-1}=(g\cdot a,1)\). The theorem environment, its statement, and the label are the parent text.
- V10-R1-004, fixed. The solution of `ex:h1sign` at line 492 says the lift doubles to \(2\), the generator of the kernel. The groups \(H^0=\mathbb Z\), \(H^1=0\), and \(H^2=\mathbb Z/2\) remain, and the zero class remains \(\mathbb Z\times\mathbb Z/2\). The sign-action paragraph is unchanged.
- V10-R1-005, fixed. The same-column case of Theorem `thm:transposition` now says that \(\pi\in C_T\), so \(t\pi\in C_T\), and the coefficient condition \(t\pi\in R_T\) forces \(t\pi\in R_T\cap C_T=\{1\}\). The theorem statement and the displayed formula are the parent text. The same-row and mixed cases are unchanged. The four-card ratios recomputed from the formula are still \(1,1/2,1/4,0,-1/2\).

## Earlier prior issues

The six repairs in `docs/review/series-sequential-review/volume10.md` were reread on this SHA. The second-review log is `docs/review/volume10-fix-second-review-2026-11-22.md`. Each repair stands. None was a false positive.

- V10-001, fixed. `ch01-categories.tex:13` closes the quotation after *nonsense*.
- V10-002, fixed. Proposition `prop:abuniv` writes the representative check, and Volume 3, Theorem 2.7 is that check in the first isomorphism theorem.
- V10-003, fixed. The evaluation formula for \(\mathbb Z[X]\) and for \(\mathbb Z[X_s:s\in S]\) is proved at lines 278–289. The think box at line 361, the free-ring sentence, the hint, and the solution of `ex:matrixpoly` use it. Uniqueness uses the initial-object rule on the integers, then multiplicativity, then additivity.
- V10-004, fixed. The comparison is \(\ln t\le t-1\), from the two inequalities in Volume 1, Chapter 8, and dividing by \(\ln 2\) gives \(E(\psi)\le\log_2 r\).
- V10-005, fixed. The caption at `linear-ch10-tensors.tex:344` keeps \(2.3729\) and records that the 2012 conference abstract stated \(2.3727\). The figure file `figures/linear-ch10-omega.tex` was not retyped by this review. The 2014 PDF and Le Gall’s source were not reopened; the current sentence is the distinction the issue required.
- V10-006, fixed. Proposition `prop:noethmodules` writes the preimage of a submodule of the quotient. Volume 3, Chapter 7 supplies the quotient module, and Volume 3, Theorem 2.9 is the subgroup form of that preimage.

## Not checked

`./build.sh` was not run. No Actions log was opened for this review. TikZ geometry was not redrawn. The historical fine print beyond the quotations already distinguished in the text was not reopened: Winograd’s optimality of seven multiplications, the \(3\times 3\) bounds \(19\) and \(23\), the AlphaTensor length \(47\), the 2012 conference PDF, the 1 July 2014 full version, Le Gall’s source, the limit curve \(\Omega(u)\), Baik–Deift–Johansson, and the joint Gaussian limit for several power traces. Claborn’s theorem, Krull–Akizuki, the nonabelian Schur–Zassenhaus theorem, Feit–Thompson, Thompson’s nilpotence theorem, Frobenius’s list of real division algebras, the general Whitehead problem, Young’s rule, the isomorphism \(S^{\lambda'}\cong S^\lambda\otimes\operatorname{sgn}\), the hook-content formula, full Schur–Weyl duality, and Peter–Weyl for a compact group that is not given as a matrix group are marked as quotations and were not re-proved. Not every arithmetic line of every solution was recalculated. The solutions attached to the round-1 repairs were, and the counts in the recomputed list were.

## Exact next step

From `09721cfbdfa09c10b3b314596982c7f82b00da1c`, open one pull request that fixes only V10-R2-001, by naming Exercise 5.3 in the proof of Theorem `thm:dvr` and recording that the unique prime of \(R/(x)\) is the nilradical. A different reviewer then writes the note on that fix branch. Do not merge until CI is green on the reviewed head. Do not edit other volumes, and do not change theorem numbers.
