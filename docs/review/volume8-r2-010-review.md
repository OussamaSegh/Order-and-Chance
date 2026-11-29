# V8-R2-010 second review

Verdict: **approve**. The fix was not changed.

Reviewed the fix at `b0b137c08048f365f147db7acd7635c1a3801172`. The reviewed head is the commit that adds this note on `fix/v8-r2-010`. Its parent is that SHA. The book text is the parent.

## What was checked

The diff against base `257b78fae7f5d35fdfb6ba1686806424cfdcc8b7` is one sentence in `volume8-analysis/chapters/linear-ch03-eigen.tex`. `git diff --check` on that range is clean. The diff contains no `\label`, `\caption`, `\fig`, `\begin`, or theorem environment. The remark stays a remark.

Volume 3, `main.tex`, opens `\mainmatter` with no chapter-counter offset. The seventh chapter file is `chapters/ch07-modules.tex`, Chapter 7, Modules over a Principal Ideal Domain. Theorem, proposition, lemma, corollary, definition, and example share one counter. Counting that counter through the chapter puts `thm:frobenius` at Theorem 7.10. The statement is rational canonical form: every square matrix over a field is similar to the companion blocks of its invariant factors, and two matrices are similar exactly when those factors agree. The same chapter then proves Jordan form when the characteristic polynomial splits (`thm:jordan`).

That file does not prove that a square matrix is similar to its transpose. The word transpose does not occur. The only `$A^t$` is a matrix power in the beauty note after the Jordan theorem.

The remark, after the deletion, says three things. When the characteristic polynomial does not split, modules over $\mathbb K[X]$ give rational canonical form instead. Volume 3, Chapter 7, develops that route. The kernel-quotient construction explains the Jordan chains: column heights are kernel increments and row lengths are chain lengths.

The first two sentences match Theorem 7.10. Corollary `linear:cor:jordan` in this appendix assumes that the characteristic polynomial splits. Chapter 7's rational form does not. The third sentence matches Lemma `linear:lem:decreasing` and Theorem `linear:thm:jordannil`: the column heights are $r_k=\dim\ker N^k-\dim\ker N^{k-1}$, and the row lengths are the block sizes. Figure `linear:fig:young` and its caption are outside the diff. The caption already says that each row is a Jordan chain.

At the base SHA, the deleted clause is the only sentence in the series that says Chapter 7 proves transpose similarity. No other sentence cites that clause. The label `linear:cor:transpose` occurs only on the corollary itself.

That corollary stands immediately before the remark and is unchanged. It states that a complex square matrix and its transpose lie in the same similarity class. Its proof does not use the remark.

- The characteristic polynomials agree. Equation `linear:eq:charfactor` sets $\chi_A(X)=\det(XI-A)$. Volume 1, Chapter 7, is `chapters/ch07-linear-algebra.tex` (the chapter counter is set to $-1$). Its determinant theorem, `thm:det`(b), states $\det A^{\mathsf T}=\det A$. Thus $\det(XI-A)=\det(XI-A^{\mathsf T})$.
- $(A^{\mathsf T}-\lambda I)^k=((A-\lambda I)^k)^{\mathsf T}$. Theorem `linear:thm:transpose`(c), in Appendix `linear:ch:duality`, gives those maps the same rank. `volume8-analysis/main.tex` inputs that appendix before this chapter.
- Corollary `linear:cor:jordan` says that two matrices with split characteristic polynomials are similar when their eigenvalues and power ranks agree. Volume 1, Chapter 6, is `chapters/ch03-polynomials.tex`. Theorem `thm:dalembert` states that every nonconstant polynomial in $\C[X]$ has a root and therefore splits. The eigen chapter cites that fact before the corollary.

The complex case therefore remains the corollary already proved above the remark. The remark's remaining sentences do not need the deleted clause. The perturbation paragraph after the remark does not use it. Exercise `linear:ex:symprod` and its solution construct, over $\C$, an invertible symmetric $S$ with $A^{\mathsf T}=S^{-1}AS$. That write-up does not cite the remark or Chapter 7.

The remark environment is a breakable teaching box (`oc teach` in `common/interior-boxes.tex`). The edited sentence is shorter than the old one. No numbered environment was added, so labels and theorem numbers stay put.

The remaining remark was read aloud. It keeps the original sentences apart from the deleted clause.

## What was not checked

`./build.sh` was not run. The chapter was not compiled. XeLaTeX was not run. `python3 tools/cross_volume_citations.py` was not run. The proof of Theorem `thm:dalembert` was not re-read past its statement. The full chain-selection argument in Theorem `linear:thm:jordannil` was not re-derived line by line. The perturbation radius was not recomputed. The coordinator recorded Build books run 46216822441 on `b0b137c0` as list, debs, build (volume8-analysis), and site success, with publish skipped. This review did not open that log. GitHub Actions on the commit that adds this note had not been read when the note was written.

## Issue log

| Problem | Resolution |
| --- | --- |
| None. | The fix stands. This note is the only addition. |
