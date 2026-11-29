# V9-R1-004 second review

Verdict: **approve**. The fix was not changed.

Reviewed the fix at `f5b052adcb7e993e3fb3372a0154c2458691f6e2`. This note does not change that book text. It is the only file added after that commit.

## What was checked

The parent of that commit is `00c1695fe63887d81af681e2c11d33ab0520c63b`, which is `origin/main`. `git diff-tree -r` between those two commits changes only `volume9-shapes/chapters/ch01-manifolds.tex`, and the only changed lines are the caption of `fig:cassini`. `git diff --check` on that range is clean. `\begin{example}[Cassini ovals]\label{ex:cassini}`, `\begin{figure}[ht]`, `\fig{ch01-cassini}`, and `\label{fig:cassini}` are unchanged. Theorem `thm:sard` and its proof stay after that caption and are outside the hunk. The gradient display on line 200, `\nabla f=(4x(x^2+y^2-1),\ 4y(x^2+y^2+1)).`, is outside the hunk. V9-R1-001, V9-R1-002, and V9-R1-003 are not in the diff, and no other volume is.

For \(f(x,y)=(x^2+y^2)^2-2(x^2-y^2)\), the identity \(f=|z-1|^2|z+1|^2-1\) gives \(f\ge -1\), with equality only at \((\pm1,0)\). The gradient \(4x(x^2+y^2-1)\), \(4y(x^2+y^2+1)\) vanishes only at \((0,0)\) and \((\pm1,0)\), where the values are \(0\), \(-1\), and \(-1\). The Hessian is positive definite at the foci and indefinite at the origin. In polar coordinates the level \(f=c\) is \(u=\cos 2\theta\pm\sqrt{\cos^2 2\theta+c}\) with \(u=r^2>0\), together with the origin when it satisfies the equation. For \(-1<c<0\) the positive roots fill two angular intervals, one about each horizontal axis, and the two radii meet at the ends of each interval, so the level is two ovals. On \(y=0\), \(c=-1/2\) meets the axis at \(\pm\sqrt{1\pm\sqrt{1/2}}\), about \(\pm0.541\) and \(\pm1.307\), one pair around each minimum. At \(c=-1\) the only points are \((\pm1,0)\). For \(c<-1\) the discriminant is negative, so the level is empty. For \(c>0\) every angle has one positive radius, so the level is one oval. At \(c=0\) the branches meet at the origin and form the lemniscate. The caption now says that two ovals occur for \(-1<c<0\). The words "each level is two ovals around the minima at \((\pm1,0)\)" are unchanged. The single-oval clause reads "above the critical value \(0\) (ochre) one oval", which is the range \(c>0\). The lemniscate sentence and the three critical values \(-1\), \(0\), and \(-1\) are unchanged. Example `ex:cassini` still states the point level at \(c=-1\) and the empty level below \(-1\).

`volume9-shapes/figures/ch01-cassini.tex` has the same blob `8443f5c846daed024d341dedfb56922cdb3b57f3` on both commits. The drawing still uses `\scriptsize`. Its labels are still \(-1<f<0\), \(f=0\), and \(f>0\), in MidnightBlue, BurntOrange, and ForestGreen, which the figure palette names charcoal, coral, and ochre. The plate is drawn at scale \(1.55\). The marked points \((\pm1.550,0)\) and \((0,0)\) are \((\pm1,0)\) and the origin. Dividing the MidnightBlue vertex \((-1.548,-0.299)\) by that scale gives \(f\approx -0.850\). The BurntOrange extremity \((2.192,-0.003)\) scales to about \((\sqrt2,0)\), where \(f\) is about \(0\). The ForestGreen point \((2.301,0.015)\) scales to a point with \(f\approx 0.450\).

On this SHA, Build books run [46288661676](https://github.com/OussamaSegh/Order-and-Chance/actions/runs/46288661676) was still in progress when the jobs API was read. The run status was `in_progress` and its conclusion was null. The jobs then present were `list` (completed, success), `debs` (completed, success), and `build (volume9-shapes)` (in progress, no conclusion). The package download inside `debs` was skipped. That job is not a Volume 9 compile, and the unfinished build job is not a finished Volume 9 compile. The log text was not read.

## What was not checked

`./build.sh` was not run. The chapter was not compiled locally. Run 46288661676 had not finished, so no completed conclusion for `build (volume9-shapes)` is reported, and any later job had not yet appeared. The log text of that run was not read. The implicit-function argument at the crossing, which is outside the diff, was not re-derived. The other round-1 issues were not reviewed.

## Issue log

| Problem | Resolution |
| --- | --- |
| None. | The fix stands. This note is the only addition. |
