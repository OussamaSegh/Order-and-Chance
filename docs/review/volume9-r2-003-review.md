# V9-R2-003 second review

Verdict: **approve**. The fix was not changed.

Reviewed the fix at `031bbbec492f1046f1ec36c1a509d2ef897046e6`. This note does not change that book text. It is the only file added after that commit.

## What was checked

The parent of that commit is `09721cfbdfa09c10b3b314596982c7f82b00da1c`. At this reading, `origin/main` is that SHA. The `volume9-shapes/` tree at `origin/main` and at the parent is `3c31bdee5a4843e3d2969a8592521556dd6fa870`. `git diff-tree -r` between the parent and `031bbbec492f1046f1ec36c1a509d2ef897046e6` changes only `volume9-shapes/chapters/geometry-ch06-quadrics.tex` (7 insertions, 3 deletions). `git diff --check` on that range is clean. The changed lines are the rank-three passage in the solution of `geometry:ex:skewlines`. The diff contains no `\caption`, `\fig`, `\label`, exercise, hint, or solution environment. The file still has 16 exercises, 16 hints, 16 solutions, and 5 figures. The exercise statement, its star mark, and the label `geometry:ex:skewlines` match the parent byte for byte. The hint matches the parent byte for byte. Lines 72–79, the codimension paragraph, match the parent byte for byte. `ch03-forms.tex`, `ch08-haar.tex`, `geometry-ch09-lattices.tex`, and `geometry-ch10-noneuclid.tex` are outside the diff, so V9-R2-001, V9-R2-002, V9-R2-004, and V9-R2-005 stay as filed. No other volume is in the diff.

Lines 74–78 still prove \(\dim W^\perp=n-\dim W\) when the restriction of the form to \(W\) is nondegenerate. The map is \(v\mapsto\beta(v,\cdot)|_W\). Its restriction to \(W\) is an isomorphism onto \(W^*\), so the map from \(V\) is onto and the kernel \(W^\perp\) has dimension \(n-\dim W\).

The rank-three setup is unchanged. The radical is a line \(Kr\) in the four-dimensional space, and a line on the quadric that misses \([r]\) would inject its two-dimensional totally isotropic vector space into the quotient \(V/Kr\). That sentence still calls the quotient a nondegenerate three-dimensional space. The image of the injection is a two-dimensional totally isotropic subspace of the quotient.

A totally isotropic subspace \(U\) satisfies \(U\subset U^\perp\). The chapter recovers \(\beta\) from \(q\) by the polarization identity, under the standing hypothesis that the characteristic is not \(2\), so vanishing of \(q\) on a subspace puts that subspace inside its orthogonal. The restriction of the form to such a \(U\) is zero. The hypothesis of lines 74–78, that the restriction to the subspace is nondegenerate, therefore fails for \(U\).

On the three-space \(Q=V/Kr\), nondegeneracy means that \(v\mapsto\beta(v,\cdot)\) has kernel zero. The domain and the dual have the same finite dimension, so that map is an isomorphism \(Q\to Q^*\). Every linear functional on \(U\) extends to \(Q\), so restriction \(Q^*\to U^*\) is surjective. The composite is \(v\mapsto\beta(v,\cdot)|_U\), and it is surjective onto \(U^*\). Its kernel is \(U^\perp\), by the definition at line 73. Rank-nullity gives \(\dim U^\perp=3-\dim U\).

The same count without surjectivity gives \(\dim U^\perp=3-\operatorname{rank}(\varphi)\ge 3-\dim U\). Together with \(U\subset U^\perp\), that lower bound still allows dimension two. Surjectivity is what replaces the lower bound by the equality.

The new text states that argument in this order. In that three-space, \(U\subset U^\perp\). The ambient form is nondegenerate, so \(v\mapsto\beta(v,\cdot)|_U\) from the three-space to \(U^*\) is surjective, and the kernel \(U^\perp\) has dimension \(3-\dim U\). Together with the inclusion, \(\dim U\le 3-\dim U\), hence \(\dim U\le 3/2\), excluding dimension two. Since \(2>3/2\), the two-dimensional image is excluded, and every line on the quadric contains \([r]\). The next sentence is the parent's: all lines on the rank-three cone meet its vertex, also impossible.

The repaired passage keeps the inclusion, the inequality \(\dim U\le 3-\dim U\), and the exclusion of dimension two, and it places the equality for \(\dim U^\perp\) before that inequality. Every other line of this solution matches the parent, including rank one, rank two, rank zero, the hyperbolic splitting, the appeal to the Segre theorem, and the closing monomial comparison.

On the same SHA, Build books run [46300761781](https://github.com/OussamaSegh/Order-and-Chance/actions/runs/46300761781) was read through the jobs API. The run completed with conclusion success. The jobs are `list` (completed, success), `debs` (completed, success), `build (volume10-abstraction)` (completed, success), `build (volume9-shapes)` (completed, success), `site` (completed, success), and `publish` (completed, skipped). The Volume 9 compile is `build (volume9-shapes)`. Its build step completed with success. The log text was not read.

## What was not checked

`./build.sh` was not run. The log text of run 46300761781 was not read. `python3 tools/cross_volume_citations.py` was not run. The hyperbolic splitting, the Segre theorem, and the monomial comparison were not re-derived. V9-R2-001, V9-R2-002, V9-R2-004, and V9-R2-005 were not reviewed. The other chapters of Volume 9 were not re-read.

## Issue log

| Problem | Resolution |
| --- | --- |
| None. | The fix stands. This note is the only addition. |
