# V9-R2-005 second review

Verdict: **approve**. The fix was not changed.

Reviewed the fix at `18d92e79e2d673c97330150d0ba7c15ea182b168`. Its parent is `09721cfbdfa09c10b3b314596982c7f82b00da1c`. This note does not change that book text. It is the only file added after that commit.

## What was checked

`origin/main` was `09721cfbdfa09c10b3b314596982c7f82b00da1c`. The `volume9-shapes` tree at `origin/main` and at the parent is `3c31bdee5a4843e3d2969a8592521556dd6fa870`. `origin/fix/v9-r2-005` was the reviewed commit.

`git diff-tree -r` from the parent to the reviewed commit lists one path, `volume9-shapes/chapters/geometry-ch10-noneuclid.tex`, with mode `100644` both before and after. A line diff of the whole file shows three inserted lines and no other change. `git diff --check` on that range is clean. The hunk contains no `\begin`, `\label`, or `\caption`.

The theorem environment is the parent text. It is named Girard, 1629, labelled `geometry:thm:girard`, and it states that on the unit sphere a spherical triangle with interior angles \(\alpha,\beta,\gamma\) has area \(\alpha+\beta+\gamma-\pi\). The diff adds no numbered environment, so the counter input of that theorem is unchanged.

The lune count is the parent text. A lune of angle \(\theta\) is given area \(2\theta\) by
\[
\int_0^\theta\int_0^\pi\sin t\,\mathrm{d}t\,\mathrm{d}\phi.
\]
The inner integral equals \(2\), so the displayed value is the value of that integral. Six lunes, one for each angle and one for its antipodal partner, have total area \(4(\alpha+\beta+\gamma)\). The three great circles cut the sphere into \(T\), \(-T\), and six further triangles. The interiors of \(T\) and \(-T\) belong to three of the chosen lunes each. The lune of angle \(\alpha\) containing \(T\) is \(T\) together with the triangle across the opposite edge, and the antipodal lune is \(-T\) together with the triangle across the corresponding edge of \(-T\). The same holds at the other two vertices. Those six neighbours are disjoint and exhaust the complement of \(T\) and \(-T\), so each other triangular region belongs to one chosen lune. Boundaries have area zero.

That count is the first equality of the display. Three copies of each of \(T\) and \(-T\), and one copy of the complement, add up to the sphere plus two extra copies of each triangle, which is \(4\pi+2\operatorname{area}(T)+2\operatorname{area}(-T)\).

The new sentence is the only insertion, and it stands immediately before that display. It says that the antipodal map \(u\mapsto -u\) is orthogonal and therefore preserves spherical area, so \(\operatorname{area}(T)=\operatorname{area}(-T)\). The sentence was read aloud. It names the map, the reason the areas agree, and the equality the next line uses.

The formula \(u\mapsto -u\) is the linear map \(-I\) of \(\mathbb{R}^3\). Then \((-I)^\top(-I)=I\), so the map is orthogonal, and \(\det(-I)=-1\). It preserves Euclidean lengths and sends the unit sphere to itself. A tangent vector at \(u\) is sent to a tangent vector at \(-u\) of the same length, so the induced metric is preserved. The absolute value of the surface Jacobian is \(1\), and the induced area measure is unchanged. In the proof, \(-T\) is the antipodal image of \(T\), so the two areas are equal.

The area in this proof is that positive measure. The lune integral uses \(\sin t\,\mathrm{d}t\,\mathrm{d}\phi\), and the sphere is given area \(4\pi\). Chapter 3, Exercise `ex:mobius`(a), asks for \(A^*\sigma=-\sigma\), and the solution records that the antipodal pullback negates the three factors of the oriented sphere form. The display below adds the positive areas. The new sentence equates those positive areas, which is the quantity the second equality uses.

The display is the parent text:
\[
4(\alpha+\beta+\gamma)
=4\pi+2\operatorname{area}(T)+2\operatorname{area}(-T)
=4\pi+4\operatorname{area}(T).
\]
The second equality replaces \(2\operatorname{area}(-T)\) by \(2\operatorname{area}(T)\). The following sentence is still “Rearranging proves the formula.” Dividing the last member by \(4\) gives the stated area \(\alpha+\beta+\gamma-\pi\).

The figure command `\fig{geometry-ch10-sphere}` and its caption are outside the hunk. The caption still says that the spherical triangle with vertices \(e_1,e_2,e_3\) has three right angles and area \(\frac{3\pi}{2}-\pi=\frac{\pi}{2}\), one eighth of the sphere. The figure file `volume9-shapes/figures/geometry-ch10-sphere.tex` has blob `893bcbd547c91b114c7323013e83f2cc66d38aff` at both commits. It still labels \(e_1\), \(e_2\), and \(e_3\), and it sets no new typeface.

No other path is in the diff.

On the same SHA, Build books run [46300488766](https://github.com/OussamaSegh/Order-and-Chance/actions/runs/46300488766) was read through the jobs API. All six jobs are on `18d92e79e2d673c97330150d0ba7c15ea182b168`:

| Job | Status | Conclusion |
| --- | --- | --- |
| `list` | completed | success |
| `debs` | completed | success |
| `build (volume9-shapes)` | completed | success |
| `build (volume10-abstraction)` | completed | success |
| `site` | completed | success |
| `publish` | completed | skipped |

The Volume 9 compile is `build (volume9-shapes)`. Its build step completed with conclusion success. `debs` completed with conclusion success. `publish` is skipped. The log text was not read.

## What was not checked

`./build.sh` was not run for this review. The log text of run 46300488766 was not read. The other round-2 issues were not reviewed. Chapter 4, Exercise `ex:girard`, was read and is outside the diff.

## Issue log

| Problem | Resolution |
| --- | --- |
| None. | The fix stands. This note is the only addition. |
