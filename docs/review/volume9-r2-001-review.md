# V9-R2-001 second review

Verdict: **approve**. The fix was not changed.

Reviewed the fix at `db8f99992caabe66d7e1e2100e1f8a7fe0246fc4`. Its only parent is `09721cfbdfa09c10b3b314596982c7f82b00da1c`. This note does not change that book text. It is the only file added after that commit. The hint sentence below is the sentence on that commit.

## What was checked

The issue V9-R2-001 was read in `docs/review/volume9-round2-review.md` on `review/v9-round2` at `024e0228aa7d29faacbedd172f2acef65ed46fbd`. It asks the hint of `ex:shoelace` to say that the integral of \((x\,\mathrm dy-y\,\mathrm dx)/2\) on a segment from \(p\) to \(q\) equals \(\det(p,q)/2\), and to leave the exercise, the solution, and the caption.

`volume9-shapes/chapters/ch03-forms.tex` has 594 lines at the parent and at the head. The only differing line is 423. It sits in the hint environment whose argument is `ex:shoelace`:

```
The derivative of $(x\dd y-y\dd x)/2$ is the area form. The integral of $(x\dd y-y\dd x)/2$ on a segment from $p$ to $q$ equals $\det(p,q)/2$. Round corners in small disjoint disks and estimate the changed area and arc integrals.
```

The opening sentence and the rounding sentence are the parent's sentences, byte for byte. The middle sentence is the replacement.

On \(\gamma(t)=p+t(q-p)\) for \(t\in[0,1]\), with \(p=(p_1,p_2)\) and \(q=(q_1,q_2)\),
\[
x\,dy-y\,dx=\bigl(x(q_2-p_2)-y(q_1-p_1)\bigr)\,dt.
\]
The coefficient expands to \(p_1(q_2-p_2)-p_2(q_1-p_1)\) plus a multiple of \(t\). The two summands in that multiple are equal, so they cancel, and the coefficient is \(p_1q_2-p_2q_1\). Line 468 of the solution, byte-identical with the parent, equates that value with \(\det(p,q)\). The pullback of \(x\,dy-y\,dx\) is therefore \(\det(p,q)\,dt\). The integral of the halved form from \(0\) to \(1\) is \(\det(p,q)/2\).

The exterior derivative of \((x\,dy-y\,dx)/2\) is \(dx\wedge dy\). The identity \(d(x\,dy)=dx\wedge dy\) and the identity \(d(y\,dx)=dy\wedge dx=-dx\wedge dy\) give \(d(x\,dy-y\,dx)=2\,dx\wedge dy\). The opening sentence calls \(dx\wedge dy\) the area form. The unchanged write-up of part (a) records \(\dd((x\dd y-y\dd x)/2)=\dd x\wedge\dd y\).

`\newcounter{exo}[chapter]` in `common/interior-boxes.tex` resets the exercise counter with the chapter, and `\theexo` is `\thechapter.\arabic{exo}`. `volume9-shapes/main.tex` enters `\mainmatter` and inputs `ch01-manifolds`, `ch02-flows`, then `ch03-forms`. The preface, About the Cover, and the index use `\chapter*`. The part macro steps the part counter and leaves the chapter counter alone. `ch03-forms.tex` is Chapter 3. `ex:shoelace` is the second exercise environment in that file, so the printed number is 3.2. Lines 357–360 are byte-identical with the parent, including the one star and `\label{ex:shoelace}`. Part (a) states \(\operatorname{area}(M)=\tfrac12\int_{\partial M}(x\dd y-y\dd x)\). Part (b) states \(\tfrac12\sum_i(x_iy_{i+1}-x_{i+1}y_i)\). For the edge from \((x_i,y_i)\) to \((x_{i+1},y_{i+1})\), that summand is \(\det/2\), the value named in the hint.

The solution environment of `ex:shoelace` is byte-identical with the parent. It integrates the halved pullback to \((p_1q_2-p_2q_1)/2=\det(p,q)/2\), sums the edges, and keeps the corner estimate: inside disjoint disks of radius \(\delta\), the area changes by \(O(\delta^2)\) and the boundary integral changes by \(O(\delta)\). The rounding sentence in the hint still asks for that estimate. The signed-triangle paragraph is still there: \(\det(p,q)/2\) is the signed area of triangle \(0pq\).

The figure block of `fig:shoelace`, from `\begin{figure}` through `\label{fig:shoelace}`, is byte-identical with the parent. The caption says each edge \(pq\), traversed anticlockwise, contributes the signed area \(\frac12\det(p,q)\) of the triangle \(0pq\). `volume9-shapes/figures/ch03-shoelace.tex` is byte-identical with the parent. The command is still `\fig{ch03-shoelace}`.

`git diff-tree -r` from the parent to the head shows one path, `volume9-shapes/chapters/ch03-forms.tex`. `git diff --check` on that range is clean. The other round-2 files are outside the diff: `ch08-haar.tex`, `geometry-ch06-quadrics.tex`, `geometry-ch09-lattices.tex`, and `geometry-ch10-noneuclid.tex`. No other volume is in the diff.

At this reading, `origin/main` is `09721cfbdfa09c10b3b314596982c7f82b00da1c`. Its `volume9-shapes/` tree is `3c31bdee5a4843e3d2969a8592521556dd6fa870`, the same tree as at the parent.

On the same SHA, Build books run [46300368708](https://github.com/OussamaSegh/Order-and-Chance/actions/runs/46300368708) was read through the jobs API. `list` completed with success. `debs` completed with success. `build (volume9-shapes)` completed with success. `build (volume10-abstraction)` completed with success. `site` completed with success. `publish` completed with conclusion skipped. The Volume 9 compile is `build (volume9-shapes)`. The log text was not read.

## What was not checked

`./build.sh` was not run locally. The chapter was not compiled on this machine. The log text of run 46300368708 was not read. V9-R2-002, V9-R2-003, V9-R2-004, and V9-R2-005 were not reviewed. The rest of Volume 9 was not re-proved. `python3 tools/cross_volume_citations.py` was not run.

## Issue log

| Problem | Resolution |
| --- | --- |
| None. | The fix stands. This note is the only addition. |
