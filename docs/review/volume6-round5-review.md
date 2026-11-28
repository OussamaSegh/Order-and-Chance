# Volume 6, round 5 (review only)

Score: **9/10**.

Base: `4d9d7fb67990d53d87c43654f9dfbea111a333d3` on `main` (the squash of #354). Sources: `volume6-crossroads/` (twelve chapters, preface, exercises with hints and solutions). No book source was edited. Volume 1 starts at Chapter 0, and theorem, proposition, lemma, corollary, definition, and example share one counter. That count was used for the citations that were opened. V6-R1-001 through V6-R1-004 were not reopened.

The numbered theorems that were checked hold. The fifteen passages changed in #316–#322, #324–#329, #342, and #354 are still correct, and none of them introduced a new error. Regression count: **0**. Two minors remain. Neither is a numbered theorem.

## Regression check

Each row is the printed text on `main` at the base SHA above.

| PR | Merge | Passage | Result |
| --- | --- | --- | --- |
| #316 | `07ee61e6c6bb6054eb6abe9e9f595a1d83dd0df1` | `ch06-zeros.tex` solution of `ex:xi2`, lines 757–759 | Holds. \(\xi(2)=\pi/6\), and \(\xi(-1)=\xi(2)\). At the negative even integers the pole of \(\Gamma(s/2)\) cancels a zero of \(\zeta\). The factor \(\frac12 s(s-1)\) does not vanish there. \(\Gamma(-1/2)\) is finite. |
| #317 | `6f48c1a6d2d821e8bf737552af9c21e682ba9767` | Jensen proof, line 183 | Holds. After the zeros are removed, isolation gives a slightly larger open disc \(D'\) with \(\{|z|\le R\}\subset D'\subset D\). |
| #318 | `e89e3e81a1504cf15738158c0502d4e8b16c1cc0` | Argument principle, line 401 | Holds. \(N(T)\) is real, so \(\int\xi'/\xi\) is purely imaginary and its imaginary part is \(2\pi N(T)\). The symmetry still gives \(\pi N(T)=\operatorname{Im}\int_L\xi'/\xi\). |
| #319 | `807bc0b5bceb26936c1841e0bdc8b6ea514296b6` | `ch05-pnt.tex` solution of `ex:li`, lines 586–588 | Holds. From \(\pi(x)=\operatorname{Li}(x)+o(x/\log^2 x)\) the quotient is \(1+1/\log x+o(1/\log x)\). |
| #320 | `d7a6b91136588cee99c00d177bd82a14154a4393` | caption of `fig:monobump` (line 196) and the node in `figures/ch05-new-bump.tex:14` | Holds. The Euclidean area is \(\frac12 c(\lambda-1)^2 x^2\). The node says the area grows like \(x^2\). |
| #321 | `8dd2da41f42f20dfdbe5d47c14911b7eb378effb` | Buchstab solution, `ch08-sieves.tex:655` | Holds. As \(u\to 1\), the prediction \(e^{-\gamma}\) is smaller than \(\omega(u)=1/u\) by a factor that tends to \(e^{\gamma}\). And \(2e^{-\gamma}=1.1229\). |
| #322 | `614400b0061f715658cee0266f0b5b07640a7c77` | mod-3 sentence, `ch10-random.tex:599` | Holds. The same class costs \(\frac23\). Distinct classes cost \(\frac13\). The ratio is \(2\). |
| #324 | `af3f9afbaee7b76237f8b9ad085420fda82d328f` | idea for `pb:twosquares`, line 2139 | Holds. \(F^2\) is \(\zeta(s)L(s,\chi_4)\) times a factor holomorphic and non-zero at \(s=1\). |
| #325 | `63b6dd40c1d1809edf3ae94e7641cff6e84c8703` | solution of `pb:cramersign`, line 2318 | Holds. The solution gives \((\psi(x)-x)/\log x\) the \(65\,162\) sign changes. The problem at line 876 still gives \(\Pi(x)-\operatorname{li}(x)\) the \(66\,112\) sign changes. The two counts were not recounted. |
| #326 | `53f3c726c40cea45e8ed5b50b5b85e175384374b` | Cramér’s constant, `ch02-averages.tex:283` | Holds. \(\zeta(3/2)^4/(6\pi^2\zeta(3))=0.65428\ldots\), so the prefix is \(0.6542\ldots\). |
| #327 | `3bdbdeae811c92f605de3c0fd4613c930c70e785` | ratio at \(1000\), `ch01-mertens.tex:681` | Holds. \(P(1000)=0.08096526\ldots\) and the ratio against \(e^{-\gamma}/\log 1000\) is \(0.996132\ldots\). |
| #328 | `d525fc4ad976d9ae5fc9601c60decba1f7053ca6` | upper block on the prime \(3\), `figures/ch01-tenfactorial.tex:19` | Holds. That rectangle is one unit high, \(\lfloor 10/9\rfloor=1\), filled with `MidnightBlue!28`. |
| #329 | `ddf23cd89103582fc5879cd3351dfb5b22053df0` | beauty note, `ch03-characters.tex:240` | Holds. The ideal count is restricted to a primitive character, in the paragraph on real \(\chi\). |
| #342 | `04f6ac3f9d61bae4c69aae8346242a0dd4306fd0` | Li–pi remark, `ch05-pnt.tex:276` | Holds. With the book’s \(\operatorname{Li}\), no integer \(x\ge 8\) is claimed to satisfy \(\operatorname{Li}(x)<\pi(x)\). The integers were not rescanned. |
| #354 | `4d9d7fb67990d53d87c43654f9dfbea111a333d3` | `pb:shifted`, lines 971, 2509, and 2528 | Holds. All three citations are Theorem `thm:mertens2`. And \(0.261497+0.773157=1.034654\). |

## What was checked

Read for false statements, broken steps, wrong numbers, and wrong citations: the preface, the blurb, the sources, About the Cover, the index, and the twelve chapter files, including the solutions. The three Mertens proofs, the non-vanishing argument, the end of Newman’s argument, the Buchstab solution, and the Romanoff and shifted-prime solutions were read line by line, as were the fifteen repaired passages.

Recomputed, and in agreement with the text except for the error size in V6-R5-001: \(P(30)\), \(P(100)\), \(P(1000)\), and \(P(50000)\), and the ratios against \(e^{-\gamma}/\log x\); \(R(10^3)=-1.298\), \(R(10^5)=-1.329\), \(R(10^7)=-1.3324\); the remainder \(\sum_{p\le x}1/p-\log\log x-M\) at \(10^3,10^4,10^5,10^6,10^7,2\cdot10^7\), namely \(3.9\cdot10^{-3}\), \(1.2\cdot10^{-3}\), \(3.0\cdot10^{-4}\), \(3.9\cdot10^{-5}\), \(9.6\cdot10^{-6}\), \(1.4\cdot10^{-5}\); \(\log\log(10^{100})+M=5.7007\); \(\sum 1/(p(p-1))\) through the primes below \(2\cdot10^7\) is \(0.773157\), and with \(M\) it is \(1.034654\); Cramér’s constant \(0.65428\ldots\). The algebra \(5(q-1)^2-q(2q-1)=3q^2-9q+5\) was checked, and the Romanoff product \(2\cdot3\cdot5\cdot7\cdot13\cdot17\cdot241=11\,184\,810\).

`python3 tools/cross_volume_citations.py` exited 0: cross-volume citations match \(5448\) numbered statements. Volume 6 has \(115\) numbered statements besides its \(188\) exercises, and each exercise has one hint and one solution. Internal `\ref` targets: none missing, no duplicate labels. The \(64\) index numbers that name a statement match that counter. Section \(3.5\) is the non-vanishing section. Opened by the same counter: Volume 1, Theorem 3.8 is the extreme-value theorem, Theorem 9.3 is AM–GM, Theorem 9.4 is Cauchy–Schwarz, and Proposition 7.4 is Vandermonde; Volume 4, Theorem 6.10 is Lindeberg; Volume 5, Theorem 10.3 is the Euler product and Theorem 10.8 is the functional equation; Volume 7, Theorem 9.5 is Tonelli; Volume 13, Corollary 12.21, in Chapter 12, is the functional equation of a Dirichlet \(L\)-function; Volume 15, Theorem 2.19, in Chapter 2, is Maier’s theorem.

The ban-list phrases in `docs/WRITING-STYLE.md` (*delve*, *robust*, *comprehensive*, *seamless*, *leverage*, and the stock openers named there) do not occur in `volume6-crossroads/`.

## What was not checked

`./build.sh` was not run. Volume 6 was not compiled, and no overfull box was measured. No Actions log was opened. TikZ pictures were not redrawn; the ten-factorial figure and the monotone-lemma node were read as coordinates and ink. The sign-change counts \(65\,162\) and \(66\,112\) were not recounted. Counts at large height (\(\pi(10^8)\), twin primes, \(\omega(n)\) up to \(10^8\), class numbers, zero ordinates) were not recomputed. The Rubinstein–Sarnak density, the Bays–Hudson place, Gourdon’s zero count, and historical page numbers were not checked against the papers. Proofs the text marks as quoted or admitted were not re-proved. Not every line of every solution was recalculated.

## Issues

V6-R5-001 | minor | volume6-crossroads/chapters/ch01-mertens.tex:275 | The sentence says the sum of reciprocal primes up to \(10^{100}\) equals \(\log\log(10^{100})+M=5.70\), plus an error of size about \(1/\log(10^{100})=1/(100\log 10)\), smaller than \(0.005\). The main term is \(5.7007\), so \(5.70\) is right, and \(1/(100\log 10)=0.00434<0.005\). That quantity is not the error. From the identity in the proof of Theorem `thm:mertens2`, the difference is \(R(x)/\log x-\int_x^\infty R(t)/(t\log^2 t)\,\mathrm dt\). The book has already said that \(R\) tends to \(-1.33258\ldots\), and those two copies of the limit cancel. The computed difference is \(9.6\times10^{-6}\) at \(10^7\), against \(1/\log(10^7)=0.062\). The caption two lines above records the same \(10^{-5}\). | Say that \(\log\log(10^{100})+M\) is \(5.70\) to two decimals, and that the difference is already about \(10^{-5}\) at \(10^7\). If the theorem’s \(O(1/\log x)\) is mentioned, call \(0.004\) the size of that majorant, not the size of the difference.

V6-R5-002 | minor | volume6-crossroads/chapters/ch12-modular.tex:2565 | The tools line of `pb:romanoff` cites Theorem `thm:mertens1` for the estimate at line 2550, \(\prod_{q\le p_{J^2}}(1+5/q)\le\exp\bigl(5\sum 1/q\bigr)=O((\log J)^5)\). The sum of reciprocal primes is Theorem `thm:mertens2`. Theorem `thm:mertens1` is \(\sum(\log p)/p=\log x+O(1)\). Proposition `prop:chebyshev`, already in the tools line, gives \(p_{J^2}=O(J^3)\). The bound \(O((\log J)^5)\) is right once the correct theorem is used. | Cite Theorem `thm:mertens2`.

## Counts

0 critical, 0 major, 2 minor. Regressions in #316–#322, #324–#329, #342, and #354: 0.
