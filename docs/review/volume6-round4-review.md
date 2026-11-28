# Volume 6, round 4 (review only)

Score: **9/10**.

Base: `04f6ac3f9d61bae4c69aae8346242a0dd4306fd0` on `main`. Sources: `volume6-crossroads/` (twelve chapters, preface, exercises with hints and solutions). No book source was edited. Volume 1 starts at Chapter 0, and theorem, proposition, lemma, corollary, definition, and example share one counter. That count was used for every citation that was opened.

The numbered theorems that were checked hold. The fourteen passages changed in #316–#322, #324–#329, and #342 are still correct, and none of them introduced a new error. Regression count: **0**. One minor remains, a wrong internal reference. It is not a numbered theorem.

## Regression check

Each row is the printed text on `main` at the base SHA above.

| PR | Merge | Passage | Result |
| --- | --- | --- | --- |
| #316 | `07ee61e6c6bb6054eb6abe9e9f595a1d83dd0df1` | `ch06-zeros.tex` solution of `ex:xi2` | Holds. \(\xi(2)=\pi/6\), and \(\xi(-1)=\xi(2)\). At the negative even integers the pole of \(\Gamma(s/2)\) cancels a zero of \(\zeta\). The factor \(\frac12 s(s-1)\) does not vanish there. \(\Gamma(-1/2)\) is finite. |
| #317 | `6f48c1a6d2d821e8bf737552af9c21e682ba9767` | Jensen proof, same file | Holds. After the zeros are removed, isolation gives a slightly larger open disc \(D'\) with \(\{|z|\le R\}\subset D'\subset D\). |
| #318 | `e89e3e81a1504cf15738158c0502d4e8b16c1cc0` | Argument principle, same file | Holds. \(N(T)\) is real, so \(\int\xi'/\xi\) is purely imaginary and its imaginary part is \(2\pi N(T)\). The symmetry still gives \(\pi N(T)=\operatorname{Im}\int_L\xi'/\xi\). |
| #319 | `807bc0b5bceb26936c1841e0bdc8b6ea514296b6` | `ch05-pnt.tex` solution of `ex:li` | Holds. From \(\pi(x)=\operatorname{Li}(x)+o(x/\log^2 x)\) the quotient is \(1+1/\log x+o(1/\log x)\). |
| #320 | `d7a6b91136588cee99c00d177bd82a14154a4393` | caption of `fig:monobump`, and the node in `figures/ch05-new-bump.tex` | Holds. The Euclidean area is \(\frac12 c(\lambda-1)^2 x^2\). The integral of \((\lambda cx-ct)/t^2\) is \(c(\lambda-1-\log\lambda)\), independent of \(x\). The node says the area grows like \(x^2\). |
| #321 | `8dd2da41f42f20dfdbe5d47c14911b7eb378effb` | Buchstab solution, `ch08-sieves.tex` | Holds. As \(u\to 1^+\), \(\omega(u)/e^{-\gamma}\to e^{\gamma}\). And \(2e^{-\gamma}=1.1229189\ldots\). |
| #322 | `614400b0061f715658cee0266f0b5b07640a7c77` | mod-3 sentence, `ch10-random.tex` | Holds. The same class costs \(\frac23\). Distinct classes cost \(\frac13\). The ratio is \(2\). |
| #324 | `af3f9afbaee7b76237f8b9ad085420fda82d328f` | idea for `pb:twosquares` | Holds. \(F^2\) is \(\zeta(s)L(s,\chi_4)\) times a factor holomorphic and non-zero at \(s=1\). |
| #325 | `63b6dd40c1d1809edf3ae94e7641cff6e84c8703` | solution of `pb:cramersign` | Holds. \((\psi(x)-x)/\log x\) has \(65\,162\) sign changes for \(2\le x\le 10^8\): \(32\,581\) up-crossings and \(32\,581\) down-crossings. The problem’s \(66\,112\) remains the count for \(\Pi(x)-\operatorname{li}(x)\): \(33\,056\) of each. |
| #326 | `53f3c726c40cea45e8ed5b50b5b85e175384374b` | Cramér’s constant, `ch02-averages.tex` | Holds. \(\zeta(3/2)^4/(6\pi^2\zeta(3))=0.65428397\ldots\), so the prefix is \(0.6542\ldots\). |
| #327 | `3bdbdeae811c92f605de3c0fd4613c930c70e785` | ratio at \(1000\), `ch01-mertens.tex` | Holds. \(P(1000)=0.0809652635\ldots\) and the ratio against \(e^{-\gamma}/\log 1000\) is \(0.99613283\ldots\). |
| #328 | `d525fc4ad976d9ae5fc9601c60decba1f7053ca6` | upper block on the prime \(3\), `figures/ch01-tenfactorial.tex` | Holds. That rectangle is \(\lfloor 10/9\rfloor=1\), filled with `MidnightBlue!28`. |
| #329 | `ddf23cd89103582fc5879cd3351dfb5b22053df0` | beauty note, `ch03-characters.tex` | Holds. The ideal count is restricted to a primitive real character. |
| #342 | `04f6ac3f9d61bae4c69aae8346242a0dd4306fd0` | Li–pi remark, `ch05-pnt.tex` | Holds. With \(\operatorname{Li}(x)=\int_2^x\mathrm dt/\log t\), the difference is negative at \(2,3,4,5,7\) and positive at \(6\) and at every integer from \(8\) through \(1000\). The minimum on that range is \(+0.209\) at \(8\). On \([10^3,10^8]\) the normalised \(\pi-\operatorname{li}\) stays at most \(-0.526\), so \(\operatorname{li}-\pi\) stays above \(\operatorname{li}(2)\) and the book’s \(\operatorname{Li}\) stays above \(\pi\). The sentence is the cutoff that fits. |

Sign changes were counted for the right-continuous step functions. An up-crossing is a jump at a prime power \(q\) with the value before the jump below \(q\) and the value after above the comparison function (\(\psi\) against \(q\), or \(\Pi\) against \(\operatorname{li}(q)=\operatorname{Ei}(\log q)\)). A down-crossing is a zero on the flat interval before the next prime power. Below \(30\), \(\psi(x)-x\) has the one up-crossing at \(19\) and the one down-crossing in \((19,20)\). On \([2,5000)\) the same scan gives \(228\) of each.

## What was checked

Read against the source: the preface; Abel summation and the three Chebyshev bounds; Mertens’s three theorems, including the constant \(M\) and the identity \(M+H=\gamma\); the \(3\)-\(4\)-\(1\) arithmetic that produces \(1/(14A'\log|t|)\); the explicit-formula residues used in the checked solutions; Selberg’s weight \(\lambda_2=-21/22\); the Lipschitz coefficients \(-2k/B_k\) through \(E_{12}\); the congruence modulo \(691\), including \(65520\equiv-125\) and \(432000\equiv125\); and the statements of Cauchy’s theorem, the Gauss-sum modulus and sign, \(\Gamma'(1)=-\gamma\), the continuation of \(\zeta\), Weierstrass via Bernstein, the circle problem, and Dirichlet’s divisor sum, at the numbers Volume 6 cites.

Recomputed, and in agreement with the text: the products \(P(30)\), \(P(100)\), \(P(1000)\), and \(P(50000)\), and the ratios against \(e^{-\gamma}/\log x\); \(\sum_{p\le10^7}1/p-\log\log(10^7)=0.261507\); the partial value of \(M\) through \(10^7\); Cramér’s constant; \(B=-0.0230957\ldots\); Stirling’s three-term value \(23.604\) at \(5\); \(|\Gamma(1/4+50i)|\) and the relative error \(3\times10^{-6}\); \(L(1,\chi_{-3})\), \(L(1,\chi_{-4})\), \(L(1,\chi_5)\), and the five bars of \(L(\sigma,\chi_{-4})\); \(N(100)\)’s main term \(29.002\); \(\pi(10^8)=5\,761\,455\), \(\operatorname{Li}(10^8)-\pi(10^8)=753.33\), the ratios \(1.0613\) and \(0.99987\); \(\pi(\pi(10^8))=397\,557\); the \(10^6\)-th prime and \(p_{20\,000}\); \(R_{10\,000}=242\,057\); the Artin count \(248\,491/664\,578\); \(\pi_2(10^7)=58\,980\) and the Hardy–Littlewood integral \(58\,754\); the least-nonresidue means, proportions, the maximum \(n(48\,473\,881)=67\), and the truncated mean \(3.1422\); the race, with the first strict lead of the class \(1\bmod 4\) at \(26861\) and \(3406\) such integers up to \(10^7\); the eight bars of \(S(x,\chi_{-4})\); Selberg’s four normalised values \(-3.668,-3.667,-3.668,-3.666\); Schoenfeld’s ratios \(0.0365\) and \(0.803\); the normalised ranges \(-2.74,-0.53\) and \(-0.89,0.71\); the means, variances, and proportions of \(\omega(p-1)\); \(\omega(n)\) for \(n\le10^8\), mean \(3.150\) and variance \(1.214\); \(\sum\tau(p-1)/x\); Romanoff’s proportions; \(261\,081\) values of \(n^2+n+41\) and \(54\,110\) values of \(n^2+1\) below \(10^6\), against predictions \(261\,020\) and \(53\,972\); the coprime count \(359\) of \(576\); and \(\sum_{n\le24}\tau(n)=84\).

The series citation checker matched every parsed Volume citation against \(5448\) numbered statements. Volume 6 has \(115\) numbered statements and \(188\) exercises, each with one hint and one solution. Internal `\ref` targets: none missing, no duplicate labels. The index numbers match those statements. Section \(3.5\) is the non-vanishing section, which is where the index sends “Siegel zero”. Volume 4, Definition \(11.1\) is conditional expectation on a finite partition. Volume 13, Chapter \(11\) states the analytic class-number formula, and Chapter \(12\) is Tate’s thesis. Volume 15, Chapter \(2\) states Maier’s theorem. Tonelli’s theorem is Volume 7, Theorem \(9.5\).

## What was not checked

`./build.sh` was not run. Volume 6 was not compiled, and no overfull box was measured. The Actions log for this review was not opened. The round-3 run `46178754680` was opened: it is green on head `a802f8cb3bec11b445a82e92deca2c2f6033ac62`, with `build (volume6-crossroads)` successful and `publish` skipped. Earlier fix-run logs named in the handoff were not re-opened.

TikZ pictures were not redrawn. The ten-factorial figure and the monotone-lemma node were read as coordinates and ink. Historical page numbers, Büthe’s verification to \(10^{19}\), the Rubinstein–Sarnak densities, Gourdon’s zero count, the place \(1.398\times10^{316}\), and the quoted irrationality measures were not checked against the papers. The quoted exponents of Walfisz and of Montgomery–Vaughan were matched to the usual citations of those papers; later improvements of a “best on record” were not scored. Proofs the text marks as quoted or admitted were not re-proved. The large-sieve \(L^2\) bound, the Erdős–Kac moment comparison, and Siegel’s contour were not rebuilt from the first estimate. Not every line of every solution was recalculated.

## Issues

V6-R4-001 | minor | volume6-crossroads/chapters/ch12-modular.tex:971 | The problem `pb:shifted` says that \(M=0.26149\ldots\) is the constant in Mertens’s theorem and cites Theorem~\ref{thm:mertens3}. That constant is defined in Theorem~\ref{thm:mertens2}, the sum of reciprocal primes. Theorem~\ref{thm:mertens3} is the product, whose constant is \(e^{-\gamma}\). The solution repeats the citation at line 2509, and the tools line at 2528 names the same theorem. The identity is right: \(1/(q-1)=1/q+1/(q(q-1))\), so the sum is \(\log\log y+M+\sum 1/(q(q-1))+o(1)\), and \(0.261497+0.773157=1.034654\). | Cite Theorem~\ref{thm:mertens2}.

## Counts

0 critical, 0 major, 1 minor. Regressions in #316–#322, #324–#329, and #342: 0.
