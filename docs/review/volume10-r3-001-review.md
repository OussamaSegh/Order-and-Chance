# V10-R3-001 second review

Verdict: **approve**. The fix was not changed.

Reviewed the fix at `81ca6e9034bbff3ea684e62db37f08b879acb15f`. Its parent is `685f62fe26044d49b3bd81bb48c7a915bab38343`. This note does not change that book text. It is the only file added after that commit.

## What was checked

The diff against `685f62fe26044d49b3bd81bb48c7a915bab38343` is line 77 of `volume10-abstraction/chapters/ch05-dedekind.tex`. Both versions have 646 lines. `git diff --check` on that range is clean. `git diff-tree -t -r` lists `volume10-abstraction`, `volume10-abstraction/chapters`, and `volume10-abstraction/chapters/ch05-dedekind.tex`. The fix commit adds no path under `docs/`.

`volume10-abstraction/chapters/ch04-localisation.tex` has blob `7c0c7703ef014d817736e3fc680c6c006eb787d9` on both commits. `volume10-abstraction/chapters/ch08-semisimple.tex` has blob `5a365b6f63b96a03b82ceef8d6cff963c3d1b921` on both commits, so this commit does not edit the other open Volume 10 fix. The tree `volume9-shapes` is `3c31bdee5a4843e3d2969a8592521556dd6fa870` on both commits. No other volume is in the diff.

Definition `def:dvr` (lines 73–75) is the parent text. Lines 78–84 are the parent text, including the two valuation identities, the sentence that factors out the smaller power of \(\pi\), and the description of \(R\) and its nonzero ideals. Theorem `thm:dvr` still begins at line 88. Its statement, label, and four enumerations (lines 88–97) are the parent text. The proof, lines 99–116, is the parent text. Lines 100–104 still write \(x=u\pi^n\) with the case \(n<0\), and line 112 still cites `Exercise~\ref{ex:localiff}`. No caption, diagram, or other theorem, proposition, lemma, corollary, definition, example, or exercise number or label is in the diff.

The opening of line 77, through “The element \(\pi\) is called a uniformiser.”, is unchanged. The line still ends with “Define \(v(u\pi^n)=n\) and set \(v(0)=+\infty\). Then”, so the valuation and the rest of the paragraph still follow.

Volume 3, `volume3-symmetry/chapters/ch06-rings.tex`, is Chapter 6, Rings and Ideals. The preface is unnumbered, and the five preceding chapters are Groups as Symmetries, Morphisms and Quotients, Group Actions and Counting, The Symmetric Group, and Sylow Theorems and Finite Groups. Theorems, propositions, lemmas, corollaries, definitions, and examples share one counter. The fourteenth numbered statement is Theorem `thm:edpidufd`, whose statement is Euclidean implies PID implies UFD. The UFD definition in that chapter says every non-zero non-unit is a product of irreducibles, uniquely up to order and associates. The proof shows that an irreducible generates a maximal ideal, invokes Proposition `prop:primemax` to conclude that the ideal is prime, and then shows that every nonzero nonunit factors into irreducibles, with uniqueness from Lemma `lem:primeufd`. That proof does not mention the fraction field. Volume 3 was not edited.

The new line cites Volume 3, Theorem 6.14 for that unique-factorisation property of a PID. It then records that an irreducible generates a maximal ideal, that this ideal is a nonzero prime and therefore equals \((\pi)\), and that every irreducible is a unit times \(\pi\). Thus \(\pi\) is the only irreducible up to units. Every nonzero element of \(R\) is \(u\pi^n\) with \(u\in R^\times\) and \(n\ge0\): a unit has exponent \(0\), and any other nonzero element is a product of associates of \(\pi\). An element of \(K^\times\) is a ratio of two such elements, and the line concludes that it has a unique form \(u\pi^n\) with \(u\in R^\times\) and \(n\in\Z\).

That conclusion holds. The chapter opens by fixing \(K\) as the fraction field of the domain \(R\). A unit is \(u\pi^0\). A product of associates of \(\pi\) is \((u_1\pi)\cdots(u_n\pi)=(u_1\cdots u_n)\pi^n\), and one associate is the case \(n=1\), so every nonzero element of \(R\) has the stated form with \(n\ge0\). A ratio of two such elements is \((u\pi^a)/(v\pi^b)=(uv^{-1})\pi^{a-b}\), a form whose exponent is an integer. If \(u\pi^n=v\pi^m\) in \(K\) and \(n>m\), then \(u\pi^{n-m}=v\in R^\times\), so \(\pi^{n-m}=u^{-1}v\) is a unit of \(R\). A positive power that is a unit forces \(\pi\) itself to be a unit, because \(\pi^k w=1\) gives \(\pi(\pi^{k-1}w)=1\). Then \((\pi)=R\), which contradicts that \((\pi)\) is a prime ideal and therefore proper. The case \(m>n\) is the same comparison with the two forms exchanged. If \(n=m\), cancelling \(\pi^n\) in \(K\) gives \(u=v\): \(\pi\ne0\), so \(\pi^n\ne0\) for every \(n\in\Z\). The pair \((u,n)\) is therefore unique. The clause “hence has a unique form” is the existence coming from the ratio, together with this comparison. Defining \(v(u\pi^n)=n\) after that comparison makes the valuation well-defined, and the unchanged identities still apply. The normality argument at lines 100–104 may use a negative exponent.

On this SHA, Build books run [46309334148](https://github.com/OussamaSegh/Order-and-Chance/actions/runs/46309334148) was read through the jobs API after the run reached a conclusion. The run status is completed and the run conclusion is success. The head SHA is `81ca6e9034bbff3ea684e62db37f08b879acb15f`. The jobs are:

| Job | Status | Conclusion |
| --- | --- | --- |
| `list` | completed | success |
| `debs` | completed | success |
| `build (volume9-shapes)` | completed | success |
| `build (volume10-abstraction)` | completed | success |
| `site` | completed | success |
| `publish` | completed | skipped |

The Volume 10 compile is `build (volume10-abstraction)`, and its conclusion is success. The log text was not read.

## What was not checked

`./build.sh` was not run locally. The log text of run 46309334148 was not read. `python3 tools/cross_volume_citations.py` was not run. The other open Volume 10 fix was not reviewed. Volume 9 sources were not reviewed.

## Issue log

| Problem | Resolution |
| --- | --- |
| None. | The fix stands. This note is the only addition. |
