# V9-R1-006 second review

Verdict: **approve**. The fix was not changed.

Reviewed the fix at `75a0931054844eb2d8c222a1218e312116e87b4f`. This note does not change that book text. It is the only file added after that commit.

## What was checked

The parent of that commit is `00c1695fe63887d81af681e2c11d33ab0520c63b`, and that commit is `origin/main`. The diff against the parent is four added lines and one replaced line in the solution of `geometry:ex:hermite` in `volume9-shapes/chapters/geometry-ch09-lattices.tex`. `git diff --check` on that range is clean. No other path is in the diff. Volume 3 is untouched. `volume9-shapes/chapters/ch01-manifolds.tex` is untouched, so V9-001 stays as recorded. The exercise line, the label `geometry:ex:hermite`, the hint, the induction displays, the bound, and the indexing \(b_2,\ldots,b_n\) match the parent. No caption, figure command, or TikZ file is in the diff.

Read the solution in that file and Volume 3, Theorem 7.6 (`thm:structure` in `volume3-symmetry/chapters/ch07-modules.tex`). The theorem says a finitely generated module over a PID is a free module of some rank plus torsion, and that the rank is unique. The solution already shows that \(\Lambda/\mathbb Z b_1\) is torsion-free. The citation now stops at freeness.

The lattice definition in this chapter writes a full lattice in \(\mathbb R^n\) as the integer span of a real basis, equal to \(B\mathbb Z^n\). A real basis is a \(\mathbb Z\)-basis of \(n\) elements, so \(\Lambda\) is free of rank \(n\). For \(n\ge 1\) the same chapter produces a shortest nonzero vector of positive length, so the chosen \(b_1\) is nonzero and \(\mathbb Z b_1\) is infinite cyclic. The new sentence calls that subgroup saturated of rank 1 and glosses the words by the torsion-free quotient and the infinite cyclic subgroup. Both of those facts are already in the argument.

The free quotient therefore has rank \(n-1\). A basis of the free quotient has some length \(s\). Lifting it and adjoining \(b_1\) gives a \(\mathbb Z\)-basis of \(\Lambda\): every lattice vector differs from an integer combination of the lifts by an element of \(\mathbb Z b_1\), and a relation among those vectors descends to a relation in the quotient. That basis has \(s+1\) elements. Volume 3 records that the number of elements in a finite basis is unique, and \(\Lambda\) has rank \(n\), so \(s=n-1\). The next sentence lifts a quotient basis to \(b_2,\ldots,b_n\) and keeps the group basis, the orthogonal projection, the inductive bound, and the final power \((n-1)/n\).

On the same SHA, Build books run [46290505379](https://github.com/OussamaSegh/Order-and-Chance/actions/runs/46290505379) was read through the jobs API. The run completed with conclusion success. The jobs are `list` (completed, success), `debs` (completed, success), `build (volume9-shapes)` (completed, success), `site` (completed, success), and `publish` (completed, skipped). The Volume 9 compile is `build (volume9-shapes)`. Its build step completed with success. The log text was not read.

## What was not checked

`./build.sh` was not run locally. The log text of run 46290505379 was not read. `python3 tools/cross_volume_citations.py` was not run. The other round-1 issues were not reviewed.

## Issue log

| Problem | Resolution |
| --- | --- |
| None. | The fix stands. This note is the only addition. |
