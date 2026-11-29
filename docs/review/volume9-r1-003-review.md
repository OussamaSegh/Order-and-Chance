# V9-R1-003 second review

Verdict: **approve**. The fix was not changed.

Reviewed the fix at `eaea8c7832730f36b0a82f1c34e7a7e41ab37d0f`. Its parent is `00c1695fe63887d81af681e2c11d33ab0520c63b`. This note does not change that book text. It is the only file added after that commit.

## What was checked

The diff of `eaea8c7832730f36b0a82f1c34e7a7e41ab37d0f` against `00c1695fe63887d81af681e2c11d33ab0520c63b` is one sentence in `volume9-shapes/chapters/ch03-forms.tex`, in the solution of `ex:shoelace`. `git diff-tree -r` lists that file and no other. `git diff --check` on that range is clean. No other volume is in the diff. `volume9-shapes/chapters/ch01-manifolds.tex` is not in the diff, so V9-001 and V9-R1-004 are untouched. The other round-1 sentences are not in the diff.

Exercise `ex:shoelace` still begins `\begin{exercise}[$\star$]\label{ex:shoelace}`. The statement is unchanged, including the formula \(\tfrac12\sum_i(x_iy_{i+1}-x_{i+1}y_i)\). No environment was added, so the exercise number is the same. The figure command `\fig{ch03-shoelace}`, the caption, and `\label{fig:shoelace}` are the parent text. The caption still says each anticlockwise edge contributes \(\frac12\det(p,q)\). `volume9-shapes/figures/ch03-shoelace.tex` has the same blob `fa51a3602d82353e604631587fc30d3a8825dcdd` at both commits. That picture is a scriptsize TikZ plate: grey axes, ochre and green triangles from the origin, blue edge arrows, and the label \(0\).

Part (a) is unchanged: \(\mathrm d((x\,\mathrm dy-y\,\mathrm dx)/2)=\mathrm dx\wedge\mathrm dy\). That differentiation is right. The solution writes \(\gamma(t)=p+t(q-p)\). For the segment, \(t\) runs from \(0\) to \(1\), and

\[
\gamma^*(x\,\mathrm dy-y\,\mathrm dx)=(p_1q_2-p_2q_1)\,\mathrm dt.
\]

The coefficient of \(t\) cancels. Here \(\det(p,q)\) is the column determinant \(p_1q_2-p_2q_1\), the same convention as \(\sigma_x(v_2,\ldots,v_n)=\det(x,v_2,\ldots,v_n)\) earlier in the chapter. The pullback of \((x\,\mathrm dy-y\,\mathrm dx)/2\) therefore integrates to \(\det(p,q)/2\). Summing over the edges of a polygon with vertices \((x_i,y_i)\) gives \(\tfrac12\sum_i(x_iy_{i+1}-x_{i+1}y_i)\), the formula stated in the exercise. On the unit square the four edge integrals are \(0,\tfrac12,\tfrac12,0\), and the sum is \(1\). The same edges of \(x\,\mathrm dy-y\,\mathrm dx\) sum to \(2\).

The smoothing sentences are the parent text, from the clause about disjoint disks of radius \(\delta\) through \(\delta\to 0\). The next paragraph is also the parent text: \(\det(p,q)/2\) is the signed area of triangle \(0pq\), and the smoothing argument is what identifies the sum with the polygon area when the origin is outside or the polygon is nonconvex. The hint is the parent text. It still says that the boundary integral on a segment equals \(\det(p,q)\), which is the integral of \(x\,\mathrm dy-y\,\mathrm dx\). V9-R1-003 named the solution sentence. That sentence now integrates the halved form, and the hint was not part of the required edit.

On this SHA, Build books run [46288668558](https://github.com/OussamaSegh/Order-and-Chance/actions/runs/46288668558) had not finished when the jobs API was read. The run status was `in_progress`. The jobs then listed were `list` (`completed`, `success`), `debs` (`completed`, `success`), and `build (volume9-shapes)` (`in_progress`, no conclusion). `debs` is not a Volume 9 compile. `site` and `publish` were not in that jobs list. The log text was not read.

## What was not checked

`./build.sh` was not run. The chapter was not compiled locally. The log text of run 46288668558 was not read. The \(O(\delta)\) length estimate was not re-derived; the sentences are the ones already there, and the halved form still has bounded coefficients on a compact neighbourhood. `python3 tools/cross_volume_citations.py` was not run. The other round-1 issues were not reviewed. The TikZ plate was not redrawn.

## Issue log

| Problem | Resolution |
| --- | --- |
| None. | The fix stands. This note is the only addition. |
