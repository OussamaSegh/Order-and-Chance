# V9-R1-005 second review

Verdict: **approve**. The fix was not changed.

Reviewed the fix at `eb40f80e34c71e71f0d805bdcd9dd6830ca948ff`. This note does not change that book text. It is the only file added after that commit.

## What was checked

The parent of that commit is `00c1695fe63887d81af681e2c11d33ab0520c63b`, which is `origin/main`. `git diff-tree -r` between those commits changes only `volume9-shapes/chapters/geometry-ch07-curves.tex`, and only lines 130 and 133. `git diff --check` on that range is clean. Lines 122–124, the statement and label `geometry:lem:singularmult`, match the parent byte for byte. No other volume is in the diff. `ch01-manifolds.tex` is untouched, so V9-001 is not edited.

Line 70 states Euler's identity \(xF_x+yF_y+zF_z=dF\), obtained term by term, and records that the chart argument stays valid when the characteristic divides \(d\). That line is unchanged. For \(G\) the same term-by-term identity is \(xG_x+yG_y+zG_z=(\deg G)\,G\).

The proof keeps \(O\) fixed at \([0:0:1]\) and places the common point at \(P=[0:1:z_0]\), with \(g(x,z)=G(x,1,z)\). At the representative \((0,1,z_0)\),
\[
G_y(P)+z_0 G_z(P)=(\deg G)\,G(P).
\]
\(P\) lies on \(G\), so the right side is \(0\). That remains true when the characteristic divides \(\deg G\), because the right side is already zero from \(G(P)=0\). In the chart \(y=1\), the remaining case \(g_z=0\ne g_x\) is \(G_z(P)=0\ne G_x(P)\), so \(G\) is smooth at \(P\). Then \(G_y(P)=0\), and the tangent equation \(G_x(P)x+G_y(P)y+G_z(P)z=0\) reduces to \(G_x(P)x=0\). Since \(G_x(P)\ne0\), the tangent is the line \(x=0\). That line is \(OP\): it is the span of \([0:0:1]\) and \([0:1:z_0]\), so it contains \(O\). Admissibility, which keeps \(O\) off the tangent of \(G\) at a smooth common point, excludes the case. The cases \(g_z\ne0\) and \(g_x=g_z=0\) are still there and still give \(r'(0)=0\). The proof still ends with \(r(0)=r'(0)=0\), so the root order is at least two, in every characteristic.

The shared-tangent paragraph keeps \(0=uf_z+vg_z\), \(r'=uf_x+vg_x\), and the claim that a common tangent makes those gradients proportional. If \(g_z=G_z(P)=0\) at this same normalized point, the same evaluation gives \(G_y(P)=0\). Smoothness of \(G\) forces \(G_x(P)\ne0\), so the tangent is again the line \(x=0\), which contains \(O\). Admissibility therefore forces \(g_z\ne0\). Both branches are smooth, so each chart gradient is nonzero. If \((f_x,f_z)\) vanished, Euler's identity at \((0,1,z_0)\) would give \(F_y=-z_0 F_z=0\), and all three partials of \(F\) would vanish; the same holds for \(G\). Proportionality supplies a scalar \(\lambda\) with \((f_x,f_z)=\lambda(g_x,g_z)\). Then \(0=uf_z+vg_z=(\lambda u+v)g_z\). Since \(g_z\ne0\), \(\lambda u+v=0\), and \(r'=uf_x+vg_x=0\). The paragraph still says that such a tangency has root order at least two.

The figure after the lemma is unchanged: `\fig{geometry-ch07-bezout}`, the caption on the circle \(x^2+y^2=3.24\) and the cubic \(y=x^3-3x\), and `\label{geometry:fig:bezout}`. The figure source `volume9-shapes/figures/geometry-ch07-bezout.tex` has the same blob `cec36f5351ba7ae0cc18aca997cc2b337a3322aa` at both commits.

Build books run [46290394541](https://github.com/OussamaSegh/Order-and-Chance/actions/runs/46290394541) on this SHA was still in progress when the jobs API was read. The jobs returned were `list` (completed, success), `debs` (completed, success), and `build (volume9-shapes)` (in progress, no conclusion). The `debs` job does not compile Volume 9. The log text was not read.

## What was not checked

`./build.sh` was not run. The chapter was not compiled locally. Run 46290394541 had not finished, so no job log was read. The rest of Bézout's proof, the resultant degree count, and the singular-point bound were not re-derived. `python3 tools/cross_volume_citations.py` was not run. The other round-1 issues were not reviewed.

## Issue log

| Problem | Resolution |
| --- | --- |
| None. | The fix stands. This note is the only addition. |
