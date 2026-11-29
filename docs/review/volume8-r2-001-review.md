# V8-R2-001 second review

Verdict: **approve**. The fix was not changed.

Reviewed the fix at `3911594e18d293d0a5e056ddffa669fdb7f1c0aa`. This note does not change that book text. It is the only file added after that commit.

## What was checked

Theorem `thm:projection` states \(\operatorname{Re}\langle x-p,c-p\rangle\le 0\) for every \(c\in C\). When \(x-p\) and \(c-p\) are both nonzero, the angle in \([0,\pi]\) given by that real part lies in \([\pi/2,\pi]\). Both endpoints occur. The inner product vanishes for a right angle, including the closed-subspace case in the next sentence. It equals \(-\|x-p\|\|c-p\|\) for a straight angle: on \(C=[-1,1]\), the point \(x=2\) projects to \(p=1\), and \(c=-1\) gives \(\langle 1,-2\rangle=-2\). The new caption states the closed interval and still leaves out \(c=p\) and \(x=p\), where one vector is zero. The subspace sentence is unchanged: the angle is right, and \(p\) is the foot of the perpendicular.

The diff against `257b78fae7f5d35fdfb6ba1686806424cfdcc8b7` is one caption sentence in `volume8-analysis/chapters/ch02-hilbert.tex`. The figure command and `\label{fig:projection}` are unchanged. `figures/ch02-projection.tex` is not in the diff. That picture has the labels \(x\), \(p\), \(c\), and \(C\), and no angle word. The drawn vectors, from \((1.696,0.636)\) to \((3.2,2.2)\) and to \((-0.6,-0.5)\), have cosine about \(-0.941\), so the drawn angle is about \(160^\circ\), inside the interval. No theorem environment was added. `git diff --check` on that range is clean.

On the same SHA, Build books run [46216805959](https://github.com/OussamaSegh/Order-and-Chance/actions/runs/46216805959) was read through the jobs API. The jobs `list`, `debs`, `build (volume8-analysis)`, and `site` succeeded. `publish` was skipped. The log text was not read.

## What was not checked

`./build.sh` was not run. The chapter was not compiled locally. The log text of run 46216805959 was not read. The existence of the nearest point was not re-derived. `python3 tools/cross_volume_citations.py` was not run. The other round-2 issues were not reviewed.

## Issue log

| Problem | Resolution |
| --- | --- |
| None. | The fix stands. This note is the only addition. |
