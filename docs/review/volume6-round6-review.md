# Volume 6, round 6 (review only)

Score: **10/10**.

Base: `48d34714f540f2337c6d68a65a2b3ed3ce1a730d` on `main` (the squash of #360, after the squash of #359). Sources: `volume6-crossroads/` (twelve chapters, preface, exercises with hints and solutions). No book source was edited. Volume 1 starts at Chapter 0, and theorem, proposition, lemma, corollary, definition, and example share one counter. That count was used for the citations that were opened. V6-R1-001 through V6-R1-004 were not reopened.

The numbered theorems that were checked hold. The seventeen passages changed in #316–#322, #324–#329, #342, #354, #359, and #360 are still correct, and none of them introduced a new error. Regression count: **0**. No issue remains.

## Regression check

Each row is the printed text on `main` at the base SHA above.

| PR | Merge | Passage | Result |
| --- | --- | --- | --- |
| #316 | `07ee61e6c6bb6054eb6abe9e9f595a1d83dd0df1` | `ch06-zeros.tex` solution of `ex:xi2`, lines 753–759 | Holds. \(\xi(2)=\pi/6\), and \(\xi(-1)=\xi(2)\). At the negative even integers the pole of \(\Gamma(s/2)\) cancels a zero of \(\zeta\). The factor \(\frac12 s(s-1)\) does not vanish there. |
| #317 | `6f48c1a6d2d821e8bf737552af9c21e682ba9767` | Jensen proof, line 183 | Holds. The Blaschke factor is holomorphic on a disc larger than \(\{|z|\le R\}\). |
| #318 | `e89e3e81a1504cf15738158c0502d4e8b16c1cc0` | Argument principle, line 401 | Holds. \(N(T)\) is real, so \(\int\xi'/\xi\) is purely imaginary and \(2\pi N(T)\) is its imaginary part. |
| #319 | `807bc0b5bceb26936c1841e0bdc8b6ea514296b6` | `ch05-pnt.tex` solution of `ex:li`, lines 586–588 | Holds. From \(\pi(x)=\operatorname{Li}(x)+o(x/\log^2 x)\) the quotient is \(1+1/\log x+o(1/\log x)\). |
| #320 | `d7a6b91136588cee99c00d177bd82a14154a4393` | caption of `fig:monobump` (line 196) and the node in `figures/ch05-new-bump.tex:14` | Holds. The Euclidean area is \(\frac12 c(\lambda-1)^2 x^2\). The node says the area grows like \(x^2\). |
| #321 | `8dd2da41f42f20dfdbe5d47c14911b7eb378effb` | Buchstab solution, `ch08-sieves.tex:655` | Holds. As \(u\to 1\), the prediction \(e^{-\gamma}\) is smaller than \(\omega(u)=1/u\) by a factor that tends to \(e^{\gamma}\). And \(2e^{-\gamma}=1.1229\). |
| #322 | `614400b0061f715658cee0266f0b5b07640a7c77` | mod-3 sentence, `ch10-random.tex:599` | Holds. The same class costs \(\frac23\). Distinct classes cost \(\frac13\). The ratio is \(2\). |
| #324 | `af3f9afbaee7b76237f8b9ad085420fda82d328f` | idea for `pb:twosquares`, line 2139 | Holds. \(F^2\) is \(\zeta(s)L(s,\chi_4)\) times a factor holomorphic and non-zero at \(s=1\). |
| #325 | `63b6dd40c1d1809edf3ae94e7641cff6e84c8703` | solution of `pb:cramersign`, line 2318 | Holds. The solution gives \((\psi(x)-x)/\log x\) the \(65\,162\) sign changes. The problem at line 876 still gives \(\Pi(x)-\operatorname{li}(x)\) the \(66\,112\) sign changes. The two counts were not recounted. |
| #326 | `53f3c726c40cea45e8ed5b50b5b85e175384374b` | Cramér’s constant, `ch02-averages.tex:283` | Holds. \(\zeta(3/2)^4/(6\pi^2\zeta(3))=0.65428\ldots\), so the prefix is \(0.6542\ldots\). |
| #327 | `3bdbdeae811c92f605de3c0fd4613c930c70e785` | ratio at \(1000\), `ch01-mertens.tex:681` | Holds. \(P(1000)=0.08096526\ldots\) and the ratio against \(e^{-\gamma}/\log 1000\) is \(0.996132\ldots\). |
| #328 | `d525fc4ad976d9ae5fc9601c60decba1f7053ca6` | upper block on the prime \(3\), `figures/ch01-tenfactorial.tex:19` | Holds. That rectangle is one unit high, \(\lfloor 10/9\rfloor=1\), filled with `MidnightBlue!28`. |
| #329 | `ddf23cd89103582fc5879cd3351dfb5b22053df0` | beauty note, `ch03-characters.tex:241` | Holds. The ideal count is restricted to a primitive character. |
| #342 | `04f6ac3f9d61bae4c69aae8346242a0dd4306fd0` | Li–pi remark, `ch05-pnt.tex:276` | Holds. With the book’s \(\operatorname{Li}\), no integer \(x\ge 8\) is claimed to be a known sign change. Direct check: the difference is negative at \(7\) and positive at \(6\) and at every integer from \(8\) through \(2\cdot 10^5\), with minimum \(0.210\) at \(8\). The scan stopped at \(2\cdot 10^5\). |
| #354 | `4d9d7fb67990d53d87c43654f9dfbea111a333d3` | `pb:shifted`, lines 971, 2509, and 2528 | Holds. All three citations are Theorem `thm:mertens2`. And \(0.261497+0.773157=1.034654\). |
| #359 | `84ea86c95d6f0a5d57d085b34383bfcb6d214019` | reciprocal-sum paragraph, `ch01-mertens.tex:275` | Holds. \(\log\log(10^{100})+M=5.7007\), so \(5.70\) is right. \(1/(100\log 10)=0.00434<0.005\), and the sentence calls that term the shape of the theorem’s majorant. Subtracting the formula for \(M\) from the identity in the proof of Theorem `thm:mertens2` leaves the remainder \(\frac{R(x)}{\log x}-\int_x^\infty\frac{R(t)}{t\log^2 t}\,\mathrm dt\). At \(10^7\) the difference from \(M\) is \(9.6\times 10^{-6}\), and \(1/\log(10^7)=0.062\). |
| #360 | `48d34714f540f2337c6d68a65a2b3ed3ce1a730d` | Romanoff tools line, `ch12-modular.tex:2565` | Holds. The estimate at line 2550 is \(\sum 1/q\), and the tools line cites Theorem `thm:mertens2`. With \(p_{J^2}=O(J^3)\), that theorem gives \(O((\log J)^5)\). |

## Mertens citations

Every `thm:mertens1`, `thm:mertens2`, and `thm:mertens3` reference in `volume6-crossroads/` was read against the statements.

- Theorem `thm:mertens1` (Theorem 1.3) is \(\sum_{n\le x}\Lambda(n)/n=\log x+O(1)\) and \(\sum_{p\le x}(\log p)/p=\log x+O(1)\).
- Theorem `thm:mertens2` (Theorem 1.5) is \(\sum_{p\le x}1/p=\log\log x+M+O(1/\log x)\), with \(M=0.2614972128\ldots\).
- Theorem `thm:mertens3` (Theorem 1.6) is \(\prod_{p\le x}(1-1/p)=e^{-\gamma}(\log x)^{-1}\bigl(1+O(1/\log x)\bigr)\).

There are 72 hits. Three are the labels. Four are the index lines (Theorems 1.3, 1.5, 1.5 again for the constant, and 1.6), and those numbers match the shared counter. Each of the other hits names the statement that the surrounding sentence uses: a sum of \((\log p)/p\) or of \(\Lambda(n)/n\) cites `thm:mertens1`, a sum of \(1/p\) or the constant \(M\) cites `thm:mertens2`, and the product cites `thm:mertens3`. The Romanoff tools line is `thm:mertens2`. The three citations of \(M\) in `pb:shifted` are `thm:mertens2`. The product lower bound in the primitive-set solution is `thm:mertens3`. The Rankin bound cites both `thm:mertens1` and `thm:mertens2`, for \(\sum(\log p)/p\) and \(\sum 1/p\).

## What was checked

Read for false statements, broken steps, wrong numbers, and wrong citations: the preface, the blurb, the sources, the index, and the twelve chapter files, including the solutions. The three Mertens proofs, the Chebyshev-ratio corollary, the non-vanishing argument’s use of a primitive character, the end of the explicit Li expansion, the Buchstab solution, Vinogradov’s non-residue bound, the Rankin trick, the Selberg-formula solution, and the Romanoff and shifted-prime solutions were read line by line, as were the seventeen repaired passages.

Recomputed, and in agreement with the text: \(R(10^3)=-1.29824\), \(R(10^5)=-1.32863\), \(R(10^7)=-1.33240\); \(P(30)\), \(P(100)\), \(P(1000)\), and \(P(50000)\), and the ratios \(0.956809\), \(0.986859\), \(0.996133\), and \(0.999624\); \(\log\log(10^{100})+M=5.7007\); \(1/(100\log 10)=0.00434\); \(1/\log(10^7)=0.06204\); \(\sum_{p\le 10^7}1/p-\log\log(10^7)=0.261507\); \(\psi(10)=7.832\) and \(B(10)=-0.608\); Cramér’s constant \(0.65428\ldots\); \(2e^{-\gamma}=1.12292\); the product \(2\cdot 3\cdot 5\cdot 7\cdot 13\cdot 17\cdot 241=11\,184\,810\); \(\sum 1/(q(q-1))=0.773157\) through the primes below \(10^7\), and with \(M\) it is \(1.034654\). For primes \(p\le x\) at \(x=10^4,10^5,10^6,10^7\), the means of \(\omega(p-1)\) are \(3.0269\), \(3.2984\), \(3.5180\), and \(3.6957\), and the deficits from \(1.034654\) round to \(0.228\), \(0.180\), \(0.142\), and \(0.119\). With the book’s \(\operatorname{Li}\), \(\operatorname{Li}(n)-\pi(n)\) is negative at \(n=7\) and positive for every integer from \(8\) through \(2\cdot 10^5\).

`python3 tools/cross_volume_citations.py` exited 0: cross-volume citations match \(5448\) numbered statements. Volume 6 has \(115\) numbered statements and \(188\) exercises, and each exercise has one hint and one solution. Internal `\ref` targets: none missing, no duplicate labels. The \(64\) index numbers that name a statement match that counter, and Section \(3.5\) is the non-vanishing section. Opened by the same counter: Volume 1 starts with `\setcounter{chapter}{-1}`, so Theorem 3.8 is the extreme-value theorem, Theorem 9.3 is AM–GM, Theorem 9.4 is Cauchy–Schwarz, and Proposition 7.4 is Vandermonde. Volume 2, Theorem 2.4 is the Chebyshev-type bound, and the subsection after its proof records \(\pi(x)<\sqrt x+2\ln 4\cdot x/\ln x\). Volume 13’s twelfth chapter in `main.tex` order is Tate’s thesis, which contains the functional equation of a Dirichlet \(L\)-function. Volume 15, Chapter 2, inputs the file that states Maier’s theorem. Volume 7’s index lists Tonelli as Theorem 9.5; Volume 6 names the theorem and the volume, without a number.

The ban-list phrases in `docs/WRITING-STYLE.md` (*delve*, *robust*, *comprehensive*, *seamless*, *leverage*) do not occur in `volume6-crossroads/`.

## What was not checked

`./build.sh` was not run. Volume 6 was not compiled, and no overfull box was measured. No Actions log was opened. TikZ pictures were not redrawn; the ten-factorial figure and the monotone-lemma node were read as coordinates and ink. The sign-change counts \(65\,162\) and \(66\,112\) were not recounted. \(\operatorname{Li}(n)-\pi(n)\) was not scanned past \(2\cdot 10^5\), so the figure’s claim up to \(10^8\) was not recomputed. Counts at large height (\(\pi(10^8)\), twin primes, \(\omega(n)\) up to \(10^8\), class numbers, zero ordinates) were not recomputed. The Rubinstein–Sarnak density, the Bays–Hudson place, Gourdon’s zero count, and historical page numbers were not checked against the papers. Proofs the text marks as quoted or admitted were not re-proved. Not every line of every solution was recalculated.

## Issues

None.

## Counts

0 critical, 0 major, 0 minor. Regressions in #316–#322, #324–#329, #342, #354, #359, and #360: 0.
