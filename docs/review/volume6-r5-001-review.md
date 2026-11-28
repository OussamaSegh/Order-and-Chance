# V6-R5-001 second review

Verdict: **approve**. The book line was left as committed.

Reviewed the fix at `f7adcaf86185b9ac3144f7db6bbdc5558642cb82`. Its parent is `8f149efcbe0e4f6ad85fc3a7ae4447116c938dfa`. The book diff is one paragraph in `volume6-crossroads/chapters/ch01-mertens.tex`, the paragraph after Figure `fig:mertens`.

## What was checked

`\log` is the natural logarithm (preface; Chapter 1, the sentence before Chebyshev’s bounds). The derivative in the proof of Theorem `thm:mertens2`, \(f(t)=1/\log t\) and \(f'(t)=-1/(t\log^2 t)\), is the derivative for that logarithm.

Theorem `thm:mertens2` (line 237) states, for \(x\ge 2\),
\[
\sum_{p\le x}\frac1p=\log\log x+M+O\Bigl(\frac1{\log x}\Bigr),
\]
with \(M=1-\log\log 2+\int_2^\infty R(t)/(t\log^2 t)\,\mathrm dt=0.2614972128\ldots\). The proof (lines 244–266) was read and is outside the diff. It displays
\[
\sum_{p\le x}\frac1p=1+\frac{R(x)}{\log x}+\log\log x-\log\log 2+\int_2^x\frac{R(t)}{t\log^2 t}\,\mathrm dt.
\]
Subtracting \(\log\log x+M\) leaves the remainder
\[
\frac{R(x)}{\log x}-\int_x^\infty\frac{R(t)}{t\log^2 t}\,\mathrm dt.
\]
The new paragraph states that decomposition. The \(O(1/\log x)\) bound is the last sentence of the proof: \(|R|\le C\) gives a tail at most \(C/\log x\), and \(R(x)/\log x\) is of the same order. That paragraph calls a constant multiple of \(1/\log(10^{100})\) an upper bound. The proof still ends at that \(O\).

The constant-integrand claim was checked by the substitution \(u=\log t\): \(\int_x^\infty\mathrm dt/(t\log^2 t)=1/\log x\). A Simpson rule on \([\ln 10,\,\ln 10+50]\) with \(10^5\) steps, plus the exact tail \(1/(\ln 10+50)\), agrees with \(1/\ln 10\) to \(5\times 10^{-15}\). If \(R(t)=R(x)\) for every \(t\ge x\), the two terms cancel and the remainder is \(0\). If \(R(t)\to L\), write \(\delta(x)=\sup_{t\ge x}|R(t)-L|\). The same splitting gives a remainder of size at most \(2\delta(x)/\log x\). The chapter has already said that \(R\) settles. The paragraph uses that fact and leaves the theorem’s bound in place.

Numbers in the new paragraph, recomputed with Python `Decimal` at 50 places. \(\ln 10\) is `Decimal(10).ln()`.

- \(1/(100\ln 10)=0.004342944819\ldots<0.005\).
- With the printed truncation \(M\in[0.2614972128,\,0.2614972129)\), \(\ln\ln(10^{100})+M\) lies in \((5.70069984403,\,5.70069984414)\). That is \(5.70\) to two decimals.
- \(1/\ln(10^7)=1/(7\ln 10)=0.06204206884\ldots\), which is \(0.062\) to three decimals.
- The identity \(1/\log(10^{100})=1/(100\log 10)\) is \(\log(10^{100})=100\log 10\).

The comparison at \(10^7\) was recomputed from a sieve of the primes up to \(10^7\). The sieve counts are \(4\), \(25\), \(168\), \(1229\), \(78498\), and \(664579\) primes up to \(10\), \(10^2\), \(10^3\), \(10^4\), \(10^6\), and \(10^7\). The sum of reciprocals through \(10\) matches \(1/2+1/3+1/5+1/7\) exactly. The sum through \(10^7\) is \(3.04144938127971\ldots\), so
\[
\sum_{p\le 10^7}\frac1p-\ln\ln(10^7)=0.26150678697644\ldots,
\]
which rounds to the \(0.261507\) in the unchanged caption.

An independent enclosure of \(M\) uses \(\gamma=H_n-\ln n-1/(2n)+1/(12n^2)-1/(120n^4)\) at \(n=20000\), plus \(\sum_{p\le 10^7}(\ln(1-1/p)+1/p)\), plus the tail. The tail lies in \((-1/(2\cdot 10^7),\,0)\) because \(\ln(1-1/p)+1/p\) is negative and its absolute value is at most \(1/(2p(p-1))\). This puts \(M\) in \((0.26149716577,\,0.26149721578)\), which contains the printed start \(0.2614972128\). Against that enclosure the difference at \(10^7\) lies in \((9.571\times 10^{-6},\,9.622\times 10^{-6})\). Against the printed truncation it is \(9.574\times 10^{-6}\) to three significant figures. Both are within \(10^{-5}\). The same prime list gives \(R(10^7)=-1.332395\ldots\), which rounds to the \(-1.3324\) printed before the theorem. That value is outside the changed paragraph.

`git diff origin/main...HEAD` changes only `volume6-crossroads/chapters/ch01-mertens.tex`, one line. The caption and `\label{fig:mertens}` are unchanged context in that hunk. The changed line has `\ref{thm:mertens2}` and `\ref{fig:mertens}` and no `\label`, `\caption`, or `\fig`. `volume6-crossroads/figures/ch01-mertens.tex` is absent from the diff. `git diff --check` on that range is clean.

## What was not checked

`./build.sh` was not run. Volume 6 was not compiled, and the figure was not rendered. No CI log was read. The implied constant in the \(O(1/\log x)\) was not evaluated. The limit \(-1.33258\ldots\) of \(R\) was not recomputed from its series. The prime tail was not summed past \(10^7\), so this pass does not certify the tenth digit of \(M\) by itself.

## Issue log

| Problem | Resolution |
| --- | --- |
| None. | The paragraph stands. The book line was not edited. |
