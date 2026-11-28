# V7-R2-001 second review

Verdict: **approve**. The fix was not changed.

Reviewed the book change at `f8fc7b489aa840ace0b555341ff202f766c6b324`. This note is the only later commit on `fix/v7-r2-001`.

## What was checked

The old cell was wrong. `volume5-calculation/main.tex` inputs `ch05-gamma.tex` fifth, with no `\setcounter{chapter}`, so that file is Chapter 5. A case-insensitive search of that file finds no Fubini, no Tonelli, and no “change of variables”.

Theorem `thm:betagamma` proves \(B(x,y)=\Gamma(x)\Gamma(y)/\Gamma(x+y)\) from Bohr–Mollerup. The remark after it says a second proof writes \(\Gamma(x)\Gamma(y)\) as an integral over the quarter plane, and that the argument is in Volume 7. The new cell’s “quarter-plane proof of the Beta identity, deferred there” matches that remark.

The ball section displays \(V_n=\int_{-1}^1 V_{n-1}(1-t^2)^{(n-1)/2}\,dt\), calls that formula the definition of \(V_n\), and says Volume 7 proves the same formula for Lebesgue measure. The new cell’s “slice formula … taken there as a definition, in its Lebesgue form” matches those sentences.

Each cited label occurs once in the repository, on a theorem in `volume7-spaces/chapters/ch08-products.tex`.

- `thm:tonelli` is Tonelli’s theorem: for a non-negative measurable function the product integral equals both iterated integrals. The write-up of Exercise `ex:betagamma` uses it to write \(\Gamma(a)\Gamma(b)\) as one integral over \(]0,\infty[^2\).
- `thm:cov` is the change of variables for a \(C^1\) diffeomorphism, with the absolute Jacobian. The same write-up cites it for \(\psi(u,v)=(uv,\,u(1-v))\). The displayed Jacobian matrix has determinant \(-uv-u(1-v)=-u\), so the absolute value is \(u\), and the integral splits into \(\Gamma(a+b)B(a,b)\).
- `thm:ball` states \(\lambda_d(B^d)=\pi^{d/2}/\Gamma(d/2+1)\). The next paragraph says this is the formula of Volume 5, Chapter 5, that the slicing recursion was the definition there, and that the recursion is now Cavalieri’s principle applied to Lebesgue measure. That is the Lebesgue form of the slice formula.

The proof column is `Theorems~\ref{thm:tonelli}, \ref{thm:cov} and~\ref{thm:ball}` inside `{\raggedright ... \par}`. Every other proof cell uses that wrapper. Two-theorem cells use `Theorems~\ref{...} and~\ref{...}`. The singular cells use `Theorem~\ref{...}`. The three-item punctuation, including the space after the comma and `and~` before the last `\ref`, is the punctuation of the cell this line replaced.

`git show f8fc7b489aa840ace0b555341ff202f766c6b324` changes one line of `volume7-spaces/chapters/preface.tex` and no other file. Pull request 356 reports the same: one file, one insertion, one deletion, base `b8f3437d9bb38a4d1ada58ab04ba6890962fd9db`. The first cell, `Volume~5, Chapter~5`, is unchanged. No font command, tabular preamble, `\label`, or counter is in the diff.

## What was not checked

`./build.sh` was not run. Volume 7 was not compiled. GitHub Actions was not opened. The shared counter was not recomputed, so the printed numbers of these three theorems were not reconfirmed. The proof that \(\psi\) is a \(C^1\) diffeomorphism onto the quarter plane was not re-derived; the determinant arithmetic above is only the displayed matrix. The proofs of Tonelli, of the change of variables past its statement, and of the polar-coordinate argument for `thm:ball` were not re-derived. The other preface rows were checked for `\ref` style only. No other volume was edited, and this pull request was not merged.

## Issue log

| Problem | Resolution |
| --- | --- |
| None. | The fix stands. This note is the only addition. |
