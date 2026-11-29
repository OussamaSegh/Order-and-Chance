# V10-R1-001 second review

Verdict: **approve**. The fix was not changed.

Reviewed the fix at `a8def9bea399fcee90f24eba6ff5d60fdf79a10e`. This note does not change that book text. It is the only file added after that commit. It checks the one sentence named in V10-R1-001.

## What was checked

The parent of that commit is `00c1695fe63887d81af681e2c11d33ab0520c63b`, which is `origin/main`. The diff against that parent inserts one sentence in `volume10-abstraction/chapters/ch04-localisation.tex`, in the dimension paragraph after `def:krulldim` (line 321). `git diff-tree -r` lists that file alone. `git diff --check` on that range is clean.

Theorem `thm:speczx` is the tenth numbered statement in Chapter 5, so it remains Theorem 5.10. Its statement, label, and proof are the same text as in the parent. Type (b) is \((f)\) with \(f\) irreducible in \(\mathbb Z[x]\): a rational prime, or a primitive polynomial irreducible in \(\mathbb Q[x]\). The proof begins with the sentence that Gauss's theorem, Volume 3, Theorem 6.18, makes \(\mathbb Z[x]\) a UFD. That sentence is earlier in the chapter. In Volume 3, `thm:gaussufd` is the eighteenth numbered statement of Chapter 6: if \(R\) is a UFD then so is \(R[X]\), and in particular \(\mathbb Z[X]\) is a UFD. Its proof shows that every irreducible of \(R[X]\) is prime.

In that UFD, \((f)\subseteq(g)\) with both generators irreducible means \(f=gh\) for some \(h\in\mathbb Z[x]\), so \(g\) divides \(f\). An irreducible is not a unit, so this factorisation of the irreducible \(f\) forces \(h\) to be a unit. Thus \(f\) and \(g\) are associates and \((f)=(g)\). Distinct primes of type (b) are incomparable. The added sentence is that reason.

The chain \((0)\subsetneq(x^2+1)\subsetneq(5,x-2)\) is still in the paragraph. The zero ideal is prime because \(\mathbb Z[x]\) is a domain. The polynomial \(x^2+1\) is primitive of degree 2, and neither \(\pm 1\) is a root, so it is irreducible in \(\mathbb Q[x]\) and \((x^2+1)\) is type (b). The identity \(x^2+1=(x-2)(x+2)+5\) puts \(x^2+1\) in \((5,x-2)\). The reduction of \(x-2\) in \(\mathbb F_5[x]\) has degree 1, so \((5,x-2)\) is type (c) and maximal. The first step is strict because \(x^2+1\neq 0\). The second is strict because every nonzero multiple of \(x^2+1\) has degree at least 2, so the constant 5 lies outside \((x^2+1)\). The chain has length 2.

The rest of the upper-bound paragraph is still there. A prime strictly above a type-(b) prime is type (c) by the classification, and type (c) is maximal, so a nonzero nonmaximal prime is followed by at most one further strict step. No longer chain occurs. With the chain of length 2, the dimension is 2.

`def:krulldim`, `cor:dimintegral`, and `thm:dimpoly` have the same text as in the parent. Inside this chapter they are the sixteenth, seventeenth, and twentieth numbered statements: Definition 5.16, Corollary 5.17, and Theorem 5.20. The file's twenty-eight numbered environments match the parent, and its three captions match. No figure file is in the diff.

On this SHA, Build books run [46290923034](https://github.com/OussamaSegh/Order-and-Chance/actions/runs/46290923034) was still running when the jobs API was read. The run had not finished. `list` was completed, conclusion success. `debs` was completed, conclusion success. `build (volume10-abstraction)` was in progress, with no conclusion; the Volume 10 compile step had not finished. `site` and `publish` were absent from the jobs list. The log text was not read.

## What was not checked

`./build.sh` was not run. The chapter was not compiled locally. The log text of run 46290923034 was not read. The proofs of Corollary 5.17 and Theorem 5.20 were not re-derived. Lemma `lem:primeufd` in Volume 3, cited at the end of the Gauss proof, was not re-opened. The other round-1 issues were not reviewed. This note is not a review of the rest of the book.

## Issue log

| Problem | Resolution |
| --- | --- |
| None. | The fix stands. This note is the only addition. |
