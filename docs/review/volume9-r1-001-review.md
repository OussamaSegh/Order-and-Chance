# V9-R1-001 second review

Verdict: **approve**. The fix was not changed.

Reviewed the fix at `a43ca6d1d6a809ccb7cd0ddb8a72d2280be6981a`. Its parent is `00c1695fe63887d81af681e2c11d33ab0520c63b`. This note does not change that book text. It is the only file added after that commit.

## What was checked

Theorem `geometry:thm:girard` still states that a spherical triangle on the unit sphere with interior angles \(\alpha,\beta,\gamma\) has area \(\alpha+\beta+\gamma-\pi\). The name, the label, and that sentence are unchanged. The area display is unchanged.

The two great circles through the vertex of angle \(\alpha\) cut out a lune of angle \(\alpha\) containing \(T\) and an antipodal lune of the same angle containing \(-T\). The side opposite that vertex meets the two boundary semicircles of the first lune, and the third great circle crosses that lune only along that side, so the lune is \(T\) together with the triangle across that edge. The antipodal lune is \(-T\) together with the triangle across the opposite edge of \(-T\). The same cutting at the other two vertices names six neighbours. For a triangle in an open hemisphere their interiors are disjoint, and with \(T\) and \(-T\) they fill the sphere up to great-circle boundaries. Each neighbour is the second piece of exactly one chosen lune, so each of the other six triangular regions belongs to one chosen lune. The interiors of \(T\) and \(-T\) lie in the three lunes at their own vertices and in none of the antipodal three. The lune integral is still \(2\theta\), and the six lunes still have total area \(4(\alpha+\beta+\gamma)\). The indicators therefore sum to \(4\pi+2\operatorname{area}(T)+2\operatorname{area}(-T)\). The antipodal map is an isometry, so those two areas agree, and rearranging still gives the excess.

On the octant with vertices \(e_1,e_2,e_3\), the lune at \(e_1\) is \(y>0\), \(z>0\): the positive octant together with the octant \(x<0\), \(y>0\), \(z>0\), across the edge in the plane \(x=0\). The six other sign patterns are disjoint and fill the complement of the positive octant and its antipode. Each sits in one right-angled lune. Six lunes of area \(\pi\) total \(6\pi\), and \(4\pi+4\cdot(\pi/2)=6\pi\).

The diff against `00c1695fe63887d81af681e2c11d33ab0520c63b` is that one passage in `volume9-shapes/chapters/geometry-ch10-noneuclid.tex` (8 insertions, 2 deletions). `git diff-tree -r` shows no other path. `git diff --check` on that range is clean. The sentences naming the six lunes, the triple covering of \(T\) and \(-T\), the zero area of the boundaries, and the area display are still in the proof. The figure command `\fig{geometry-ch10-sphere}`, the caption of `geometry:fig:sphere`, and its label are outside the diff. No other volume is in the diff. `ch01-manifolds.tex` and `ch03-forms.tex` are unchanged, so V9-R1-002, V9-R1-003, and V9-R1-004 are outside this commit. Line 200 of `ch01-manifolds.tex` is still `\nabla f=(4x(x^2+y^2-1),\ 4y(x^2+y^2+1)).`

Build books run [46288802159](https://github.com/OussamaSegh/Order-and-Chance/actions/runs/46288802159) on this SHA was in progress when the jobs API was read. `build (volume9-shapes)` had not finished. That run is not a finished Volume 9 compile.

## What was not checked

`./build.sh` was not run. The chapter was not compiled locally. The log text of run 46288802159 was not read, and the run had not finished. The rest of Volume 9 was not re-proved. `python3 tools/cross_volume_citations.py` was not run. V9-R1-002, V9-R1-003, and V9-R1-004 were not reviewed. The spherical cosine law was not re-derived.

## Issue log

| Problem | Resolution |
| --- | --- |
| None. | The fix stands. This note is the only addition. |
