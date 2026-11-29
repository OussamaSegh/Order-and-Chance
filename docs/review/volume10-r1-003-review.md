# V10-R1-003 second review

Verdict: **approve**. The fix was not changed.

Reviewed the fix at `31ebd9cc6633dbf10cd63689143bd13ba73fc9cd`. This note does not change that book text. It is the only file added after that commit.

## What was checked

The parent of that commit is `00c1695fe63887d81af681e2c11d33ab0520c63b`. The diff against that parent is the construction paragraph in the proof of Theorem `thm:h2ext`, in `volume10-abstraction/chapters/ch07-groupcoh.tex`, after the left-inverse formula. Every line before that formula, and every line after the sentence “The section \(g\mapsto(0,g)\) has defect exactly \(f\)”, is unchanged. `git diff --check` on that range is clean. No other path is in the diff. The theorem environment, its statement, and the label `thm:h2ext` are the same bytes as on the parent. No theorem environment was added.

The product in the proof is \((a,g)(b,h)=(a+g\cdot b+f(g,h),gh)\). The cocycle identity \(f(g,h)+f(gh,k)=g\cdot f(h,k)+f(g,hk)\) at \((g,g^{-1},g)\) is
\[
f(g,g^{-1})+f(1,g)=g\cdot f(g^{-1},g)+f(g,1).
\]
Lemma `lem:normalised` is the source of the representative with \(f(g,1)=f(1,g)=0\), and that normalisation gives \(f(g,g^{-1})=g\cdot f(g^{-1},g)\). The displayed left inverse at \(a=0\) is \((0,g)^{-1}=(-f(g^{-1},g),g^{-1})\), because the action fixes \(0\). With \(f(g,1)=0\),
\[
(0,g)(a,1)=(g\cdot a,g).
\]
Right multiplication by the inverse expands, by the product law, to
\[
\bigl(g\cdot a+g\cdot\bigl(-f(g^{-1},g)\bigr)+f(g,g^{-1}),\,gg^{-1}\bigr).
\]
The action is by automorphisms, so it preserves sums and \(g\cdot(-x)=-g\cdot x\). Together with \(gg^{-1}=1\), the first coordinate is \(g\cdot a-g\cdot f(g^{-1},g)+f(g,g^{-1})\). The relation above cancels the last two terms, and the product is \((g\cdot a,1)\). That is the conjugate of the kernel element \((a,1)\). The sentence that conjugation by \((0,g)\) acts on the kernel as \(g\) does on \(A\) follows from this product. The defect sentence and the correspondence paragraph are the parent’s sentences.

The solution of `ex:h1sign` still says that the lift doubles to the odd kernel generator. That sentence is the same text as on the parent. It now sits at line 492 because the insertion above it moved the line. V10-R1-004 is untouched.

On the same SHA, Build books run [46291256849](https://github.com/OussamaSegh/Order-and-Chance/actions/runs/46291256849) was read through the jobs API. The run’s conclusion is success. The jobs are `list` (completed, success), `debs` (completed, success), `build (volume10-abstraction)` (completed, success), `site` (completed, success), and `publish` (completed, skipped). The Volume 10 compile is the succeeded `build (volume10-abstraction)` job. The log text was not read.

## What was not checked

`./build.sh` was not run. The chapter was not compiled locally. The log text of run 46291256849 was not read. The associativity comparison and the correspondence bijection were left as the unchanged paragraphs. The other round-1 issues were not reviewed.

## Issue log

| Problem | Resolution |
| --- | --- |
| None. | The fix stands. This note is the only addition. |
