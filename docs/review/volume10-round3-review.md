# Volume 10, round 3 review

Reviewed `685f62fe26044d49b3bd81bb48c7a915bab38343`. Sources: `volume10-abstraction/`. Intent: `docs/plan/book-10.md`. No book file was edited.

The `volume10-abstraction/` tree at this SHA is `24fd30d1c73c8c50c958e23224366393f23602ac`, the same tree as at `685f62fe26044d49b3bd81bb48c7a915bab38343`.

**Score: 9/10.**

The pillars stand. Yoneda and the uniqueness of adjoints, Strassen’s seven products and the exponent bound, the snake lemma, Hilbert basis and both forms of the Nullstellensatz, localisation, Nakayama, going up, Noether normalisation and \(\dim K[x_1,\ldots,x_n]=n\), the Dedekind equivalence and \(\sum e_if_i=n\), Tor, Ext and the classification of extensions, Hilbert 90, the cyclic formula for \(H^2\), Schur–Zassenhaus for an abelian kernel of coprime order, Wedderburn, induction, Mackey, Burnside’s \(p^aq^b\) theorem, the Specht classification, the hook-length formula, the transposition character, Peter–Weyl for compact matrix groups, and the unitary trace moments were read against their proofs and hold. The five round-1 repairs and the round-2 repair were re-read with the surrounding arguments and hold. Two local slips remain. One attributes a fraction-field normal form to a theorem that states only that a PID is a UFD. The other, in a solution, says a dihedral rotation equals its inverse. That is short of a false main theorem.

Volume 1 sets the chapter counter to \(-1\), so its language chapter is Chapter 0 and its calculus chapter is Chapter 8. In this volume the shared counter numbers theorems, propositions, lemmas, corollaries, definitions, and examples inside each chapter. From `main.tex` the chapters are 1 Categories, 2 Tensors and the cost of multiplying matrices, 3 Tensors and exactness, 4 Noetherian rings, 5 Localisation and dimension, 6 Dedekind domains, 7 Homological algebra, 8 Group cohomology, 9 Semisimple algebras, 10 The symmetric group, 11 Compact groups. In Chapter 5, Theorem 5.10 is `thm:speczx`, Corollary 5.17 is `cor:dimintegral`, and Theorem 5.20 is `thm:dimpoly`. In Chapter 6, Example 6.8 is `ex:sixtwice`. These numbers were counted from the source environments.

## Issues

V10-R3-001 | minor | `volume10-abstraction/chapters/ch05-dedekind.tex:77` | After defining a DVR as a PID with exactly one nonzero prime \((\pi)\), the text says that unique factorisation in a PID, from Volume 3, Theorem 6.14, gives every element of \(K^\times\) the unique form \(u\pi^n\) with \(u\in R^\times\) and \(n\in\Z\). Theorem 6.14 (`thm:edpidufd` in `volume3-symmetry/chapters/ch06-rings.tex`) states that a Euclidean domain is a PID and a PID is a UFD. Its proof shows that an irreducible generates a maximal ideal, and that nonzero nonunits of the ring factor uniquely. It does not mention the fraction field. The form on \(K^\times\), including negative \(n\), is the input to the proof that a DVR is normal, at lines 100–104. The missing lines are that \(\pi\) is the only irreducible up to units, that every nonzero element of \(R\) is \(u\pi^n\) with \(n\ge0\), and that an element of \(K^\times\) is a ratio of two such elements. | Record those three lines from Theorem 6.14. Leave the definition of a DVR and the statement of Theorem `thm:dvr` unchanged.

V10-R3-002 | minor | `volume10-abstraction/chapters/ch08-semisimple.tex:573` | The solution of `ex:dihedralmackey` says that for a linear character, \(r\) must equal its inverse because \(srs^{-1}=r^{-1}\), and hence the value on \(r\) is \(1\), or also \(-1\) when \(n\) is even. In \(D_n=\langle r,s:r^n=s^2=1,\ srs^{-1}=r^{-1}\rangle\), the relation does not force \(r=r^{-1}\). For \(n=3\), \(r\) is not equal to \(r^{-1}\), and \(D_3\) still has two linear characters, both sending \(r\) to \(1\). What the relation gives is \(\chi(r)=\chi(r^{-1})=\chi(r)^{-1}\), so \(\chi(r)^2=1\), and \(\chi(r)^n=1\) allows the value \(-1\) only for even \(n\). The counts are right: two linear characters for odd \(n\), four for even \(n\), and both square sums equal \(2n\). The Mackey test \(2j\not\equiv0\pmod n\) and the range \(1\le j<n/2\) are right. | Replace the clause about \(r\) with the computation of \(\chi(r)\). Leave the counts and the square sums.

Counts: 0 critical, 0 major, 2 minor.

## Citations checked, and not issues

`python3 tools/cross_volume_citations.py` exited 0: cross-volume citations match 5448 numbered statements. That checker does not test definitions, examples, or whether an existing number is the fact the sentence names.

Opened and matched:

- Volume 3, Theorem 6.14 is Euclidean implies PID implies UFD. The proof shows that \((p)\) is maximal for an irreducible \(p\). Theorem 6.18 is Gauss’s theorem. Lemma 6.12 says that in a UFD every irreducible is prime. Theorem 6.9 is the Chinese remainder theorem for coprime ideals. Theorem 7.6 is the invariant-factor structure theorem; a torsion-free finitely generated module is the free summand \(R^s\). Proposition 10.9 says \(K(\zeta_n)/K\) is Galois for \(K\subseteq\mathbb C\). Theorem 10.6(a) gives \([L^H:K]=[G:H]\). Lemma 10.16 is Dedekind’s lemma on linear independence of distinct automorphisms. Theorem 11.3 is Maschke. Lemma 11.4 is Schur’s lemma. Theorem 11.8 is row orthogonality. Corollary 11.9 is the multiplicity formula and the degree sum. Theorem 11.10 is the basis of class functions. Corollary 11.11 is column orthogonality. Example 11.12 gives the \(\mathfrak S_3\) table, with standard value \(0\) on a transposition. Example 11.13 gives \(\chi_3=(3,1,-1,0,-1)\) and \(\chi_3'=(3,-1,-1,0,1)\) on the classes \(e\), \((12)\), \((12)(34)\), \((123)\), \((1234)\), together with the degree-\(2\) character \((2,0,2,-1,0)\). Exercise 11.8 asks for the proof that an irreducible degree divides \(|G|\), and records that a rational algebraic integer is an integer.
- Volume 1, Proposition 7.4 is \(\det(x_i^{j-1})=\prod_{i<j}(x_j-x_i)\). Theorem 6.12 is the fundamental theorem of symmetric polynomials. Chapter 8, in the proof of the Gaussian integral, records \(\ln(1+u)\le u\) for \(u\ge0\) and \(\ln(1-u)\le -u\) for \(0\le u<1\).
- Volume 2, Theorem 8.1 is the primitive Pythagorean parametrisation \(x=m^2-n^2\), \(y=2mn\), \(z=m^2+n^2\).
- Volume 6, Lemma 9.6 says that convergence of all moments to the Gaussian moments \(m_{2j}=(2j)!/(2^j j!)\) implies convergence in distribution. The proof uses Taylor’s formula with remainder.
- Volume 7, Theorem 1.19 is Zorn’s lemma.

A source parse, not a TeX run: 336 labels under `volume10-abstraction/`, no duplicate, every `\ref` and `\eqref` resolves, and every exercise has one hint and one solution. There are 116 exercises: ten in each of ten chapters, and sixteen in the matrix-multiplication chapter.

## Recomputed and left as correct

- The seven displayed Strassen products were expanded in the solution of the block-addition exercise. The closed form \(T(2^s)=7\cdot7^s-6\cdot4^s\) satisfies the recurrence. Schoolbook minus this count is \(D_s=2\cdot8^s+5\cdot4^s-7\cdot7^s\), with \(D_1=-13\), \(D_2=-135\), \(D_9=-12729073\), and \(D_{10}=175399785\). At \(n=512\) the counts are \(280902385\) and \(268173312\); at \(n=1024\), \(1971035287\) and \(2146435072\).
- Hooks of \((5,4,2,1)\): \(8,6,4,3,1,6,4,2,1,3,1,1\), product \(82944\), and \(12!/82944=5775\).
- Content sums \(6,2,0,-2,-6\) on the five shapes of \(4\), ratios \(1,1/3,0,-1/3,-1\), and shuffle eigenvalues \(1,1/2,1/4,0,-1/2\). These transposition values match Example 11.13 in the order trivial, \(\chi_3\), the degree-\(2\) character, \(\chi_3'\), sign.
- Plancherel expectation on \(\mathfrak S_4\): probabilities \((1,13,9,1)/24\) for longest increasing subsequence of length \(1,2,3,4\), expectation \(58/24=29/12\).
- \(\dim V_{(2,1,0)}=8\) and \(\dim V_{(3,0,0)}=10\). The alternant sign \((-1)^{\binom n2}\) from reversing the rows of Proposition 7.4 cancels the same sign in \(\prod_{j<k}(t_j-t_k)\), so \(a_\delta=\prod_{j<k}(t_j-t_k)\).
- Schmidt coefficients of the state with matrix \(\bigl(\begin{smallmatrix}1&2\\2&0\end{smallmatrix}\bigr)/3\) are \((1+\sqrt{17})/6\) and \((\sqrt{17}-1)/6\).
- The Schreier product \((0,g)(a,1)(0,g)^{-1}\) is \((g\cdot a,1)\) once \(f(g,g^{-1})=g\cdot f(g^{-1},g)\).

## Considered and not issued

- `ch05-dedekind.tex:77`, the clause “the ring is local, since every maximal ideal is a nonzero prime.” The definition has already fixed a single nonzero prime \((\pi)\). Chapter 5 records that a proper ideal sits in a maximal ideal, and that maximal ideal is a nonzero prime, so it equals \((\pi)\).
- `ch05-dedekind.tex:112`, the pigeonhole after the nilradical sentence. In the commutative ring \(R/(x)\), a product of \(n_1+\cdots+n_k\) generators repeats some generator past its nilpotency index, and those products generate \(\mathfrak m^N\).
- `ch04-localisation.tex:275`. Clearing denominators in a monic equation for \(a/d\) in lowest terms gives \(d\mid a^n\). A prime dividing \(d\) would divide \(a\), so \(d\) is a unit. This is the denominator argument cited for normality of a PID.
- `ch04-localisation.tex:321`. “PIDs other than fields have dimension \(1\)” is the chain \((0)\subsetneq(p)\) together with the maximality of \((p)\) in the proof of Volume 3, Theorem 6.14.
- `ch08-semisimple.tex:356`. The conclusion \(\beta\in\Z\) is the normality of the UFD \(\Z\), proved for every UFD in Chapter 5. Volume 3, Exercise 11.8(a) records the same fact.
- `ch07-groupcoh.tex:568`. The solution of `ex:v10new-ch08-inversion` writes a kernel generator multiplicatively as \(u\). That sentence is the inversion action on \(\Z/4\), and it is not the repaired sentence in `ex:h1sign`.

## Round-1 issues

Each of V10-R1-001 through V10-R1-005 is fixed on this SHA. None was a false positive. None of those repairs introduced a regression.

- V10-R1-001, fixed. `ch04-localisation.tex:321` says that in the UFD \(\Z[x]\), \((f)\subseteq(g)\) with both generators irreducible means \(g\) divides \(f\), so \(f\) and \(g\) are associates. Theorem `thm:speczx` is still the tenth numbered statement of Chapter 5. Its statement still classifies the primes as \((0)\), \((f)\) with \(f\) irreducible in \(\Z[x]\), and maximal \((p,f)\). The chain \((0)\subsetneq(x^2+1)\subsetneq(5,x-2)\) remains. The polynomial \(x^2+1\) is irreducible in \(\Q[x]\) because it has no rational root, and \(x^2+1=(x-2)(x+2)+5\) puts it in \((5,x-2)\). The constant \(5\) lies outside \((x^2+1)\) because every nonzero multiple has degree at least \(2\). Type (c) is maximal, so a nonzero nonmaximal prime is followed by at most one further strict step.
- V10-R1-002, fixed. After Example `ex:sixtwice`, line 217 says the ring is integral over \(\Z\), that \(\dim\Z=1\), and that Corollary `cor:dimintegral` gives dimension \(1\). Example 6.8 still says \(R=\Z[\sqrt{-5}]\) is Dedekind and still displays the four ideal identities. A search of `ch05-dedekind.tex` for `thm:dimpoly` returns no match. The products were expanded again: \(\mathfrak p^2\) contains \(2\), \(\mathfrak q\bar{\mathfrak q}\) contains \(3\), and \(\mathfrak p\mathfrak q\) contains \(1+\sqrt{-5}\). The norm \(a^2+5b^2\) still rules out \(2\) and \(3\). Squares modulo \(4\) are \(0\) or \(1\), and \(5\equiv1\), so \(A^2+5B^2\equiv0\pmod4\) forces both \(A\) and \(B\) even.
- V10-R1-003, fixed. The proof of Theorem `thm:h2ext` evaluates the cocycle identity at \((g,g^{-1},g)\), obtains \(f(g,g^{-1})=g\cdot f(g^{-1},g)\) from the normalisation in Lemma `lem:normalised`, and expands \((0,g)(a,1)(0,g)^{-1}=(g\cdot a,1)\). The product law, the left-inverse formula, and the theorem statement are unchanged. The label `thm:h2ext` is still the seventh numbered statement of Chapter 8.
- V10-R1-004, fixed. The solution of `ex:h1sign` at line 492 says the lift doubles to \(2\), the generator of the kernel. The groups \(H^0=\Z\), \(H^1=0\), and \(H^2=\Z/2\) remain, and the zero class remains \(\Z\times\Z/2\). The sign-action paragraph is unchanged. The later multiplicative generator \(u\) in the inversion solution is a different exercise.
- V10-R1-005, fixed. The same-column case of Theorem `thm:transposition` says that \(\pi\in C_T\), so \(t\pi\in C_T\), and the coefficient condition \(t\pi\in R_T\) forces \(t\pi\in R_T\cap C_T=\{1\}\). The theorem statement and the displayed formula are unchanged. The same-row case still forces \(\pi=1\). The mixed case still forces \(\pi\in\{1,t\}\), both impossible. Lines 31–32 still record that the intersection is trivial. The four-card ratios recomputed from the formula are still \(1,1/2,1/4,0,-1/2\).

## Round-2 issue

V10-R2-001 is fixed on this SHA. It was not a false positive. The repair did not introduce a regression.

The commit `685f62fe26044d49b3bd81bb48c7a915bab38343` changes one sentence of `ch05-dedekind.tex` and adds the second-review note. Line 112 cites `Exercise~\ref{ex:localiff}` and records that the unique prime of \(R/(x)\) is the nilradical of \(R/(x)\), so every element of that ideal is nilpotent. It does not hard-code \(5.3\). `ch04-localisation.tex` is not in that diff. Exercises use the separate `exo` counter. In Chapter 5, `ex:subringsq` is Exercise 5.1, `ex:golden` is Exercise 5.2, and `ex:localiff` is Exercise 5.3. The last sentence of that exercise says that the intersection of all prime ideals of \(R\) consists precisely of its nilpotent elements. The printed solution proves both directions, including the zero ring. Applied to \(R/(x)\), the unique prime equals that intersection. The statement of Theorem `thm:dvr`, its label, and the rest of the proof are unchanged, including the finitely generated ideal, the product of \(n_1+\cdots+n_k\) generators, and \(\mathfrak m^N\subseteq(x)\).

## Earlier prior issues

The six repairs in `docs/review/series-sequential-review/volume10.md` were reread on this SHA. The second-review log is `docs/review/volume10-fix-second-review-2026-11-22.md`. Each repair stands. None was a false positive.

- V10-001, fixed. `ch01-categories.tex:13` closes the quotation after *nonsense*.
- V10-002, fixed. Proposition `prop:abuniv` writes the representative check: if \(gG'=hG'\), then \(h^{-1}g\in G'\subseteq\ker f\), so \(f(g)=f(h)\). Volume 3, Theorem 2.7 is that check in the first isomorphism theorem.
- V10-003, fixed. The evaluation formula for \(\Z[X]\) and for \(\Z[X_s:s\in S]\) is proved at lines 278–289. The think box at line 361, the free-ring sentence, the hint, and the solution of `ex:matrixpoly` use it. Uniqueness uses the initial-object rule on the integers, then multiplicativity, then additivity.
- V10-004, fixed. The comparison is \(\ln t\le t-1\), from the two inequalities in Volume 1, Chapter 8, and dividing by \(\ln 2\) gives \(E(\psi)\le\log_2 r\).
- V10-005, fixed. The caption at `linear-ch10-tensors.tex:346` keeps \(2.3729\) and records that the 2012 conference abstract stated \(2.3727\). The figure file was not retyped by this review. The 2014 PDF and Le Gall’s source were not reopened; the current sentence is the distinction the issue required.
- V10-006, fixed. Proposition `prop:noethmodules` writes the preimage of a submodule of the quotient. Volume 3, Chapter 7 supplies the quotient module, and Volume 3, Theorem 2.9 is the subgroup form of that preimage.

The two passages already present in the round-1 base were reread. Volume 3, Lemma 10.16 is the linear-independence lemma used for Hilbert 90, and the additive proof still avoids division by \(|G|\). The four-card shuffle spectrum is still \(1,\tfrac12,\tfrac14,0,-\tfrac12\).

## Not checked

`./build.sh` was not run. No Actions log was opened for this review. TikZ geometry was not redrawn. The historical fine print beyond the quotations already distinguished in the text was not reopened: Winograd’s optimality of seven multiplications, the \(3\times 3\) bounds \(19\) and \(23\), the AlphaTensor length \(47\), the 2012 conference PDF, the 1 July 2014 full version, Le Gall’s source, the limit curve \(\Omega(u)\), Baik–Deift–Johansson, and the joint Gaussian limit for several power traces. Claborn’s theorem, Krull–Akizuki, the nonabelian Schur–Zassenhaus theorem, Feit–Thompson, Thompson’s nilpotence theorem, Frobenius’s list of real division algebras, the general Whitehead problem, Young’s rule, the isomorphism \(S^{\lambda'}\cong S^\lambda\otimes\operatorname{sgn}\), the hook-content formula, full Schur–Weyl duality, and Peter–Weyl for a compact group that is not given as a matrix group are marked as quotations and were not re-proved. Not every arithmetic line of every solution was recalculated. The solutions attached to the round-1 and round-2 repairs were, and the counts in the recomputed list were.

## Exact next step

From `685f62fe26044d49b3bd81bb48c7a915bab38343`, open one pull request that fixes only V10-R3-001, by deriving the form \(u\pi^n\) on \(K^\times\) from Volume 3, Theorem 6.14 in `volume10-abstraction/chapters/ch05-dedekind.tex`, and by leaving the definition of a DVR and the statement of Theorem `thm:dvr` unchanged. A different reviewer then writes the note on that fix branch. Do not merge until CI is green on the reviewed head. Do not edit other volumes, and do not change theorem numbers.
