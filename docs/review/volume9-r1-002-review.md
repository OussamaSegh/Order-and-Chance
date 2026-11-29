# V9-R1-002 second review

Verdict: **approve**. The fix was not changed.

Reviewed the fix at `1e51ac55166306b25844a41f1aa182ba06dcf094`. Its parent is `00c1695fe63887d81af681e2c11d33ab0520c63b`, which is `origin/main`. This note does not change that book text. It is the only file added after that commit.

## What was checked

`git diff-tree -r` from the parent to that commit lists one path, `volume9-shapes/chapters/ch01-manifolds.tex`. The hunk replaces two sentences in the proof of `thm:sard`. `git diff --check` on that range is clean. The lines

```
\begin{theorem}[Sard, equal dimensions]\label{thm:sard}
For a $C^1$ map $f:U\to\R^n$ on open $U\subset\R^n$, let $C=\{x:\det Df(x)=0\}$. Then $f(C)$ has Lebesgue measure zero.
\end{theorem}
```

are byte-identical to the parent. The diff adds no numbered environment. The displayed estimate \(|f(x)-f(c)-Df(c)(x-c)|\le\varepsilon|x-c|\le\varepsilon d\), the box \(\lambda^*(f(Q'))\le 2^n(M+\varepsilon)^{n-1}\varepsilon d^n\), the identity \(k^nd^n=n^{n/2}\ell^n\), and the limit \(\varepsilon\downarrow 0\) are the same bytes as the parent.

Volume 7, `main.tex`, enters `\mainmatter` and then inputs `ch01-sets`, `ch02-metric`, `ch03-topology`, and `ch04-compact`. Each of those files has one `\chapter`, and there is no chapter-counter offset. Theorem, proposition, lemma, corollary, definition, and example share one counter, in `common/interior-boxes.tex`. In `volume7-spaces/chapters/ch04-compact.tex` the environments before `thm:heine` are a definition, Proposition `prop:compactbasic`, Proposition `prop:finiteproduct`, Theorem `thm:heineborel`, Corollary `cor:extreme`, Corollary `cor:norms`, a definition, and Theorem `thm:compactmetric`. That count makes `thm:heine` Theorem 4.9. The chapter was not compiled, so this is the counter setup, not a TeX log.

Theorem 4.9, as printed there, says that a continuous map from a compact metric space into a metric space is uniformly continuous: for every \(\varepsilon>0\) there is a \(\delta>0\) such that \(d(x,y)<\delta\) implies \(d(f(x),f(y))<\varepsilon\). Theorem `thm:heineborel` in the same chapter says a subset of \(\R^n\) is compact if and only if it is closed and bounded. A closed cube is closed and bounded, hence compact. Volume 9 takes the Euclidean norm \(|x|\) and the operator norm \(\|A\|=\sup_{|v|\le 1}|Av|\) on positive-dimensional Euclidean space. Volume 7, Chapter 2, records that a norm defines a metric by \(d(x,y)=\|x-y\|\), so the operator norm makes the space of linear maps a metric space. Since \(f\) is \(C^1\), \(Df\) is continuous on \(Q\). Theorem 4.9 therefore supplies a \(\delta>0\) such that \(|x-y|<\delta\) implies \(\|Df(x)-Df(y)\|<\varepsilon\). The new sentence says that.

The same sentence takes a positive integer \(k\) large enough that the subdivision of \(Q\) into \(k^n\) cubes gives every subcube the diameter \(d=\sqrt n\,\ell/k<\delta\). A cube of side \(\ell/k\) has Euclidean diameter equal to that space diagonal, and \(\sqrt n\,\ell/k\) tends to \(0\), so such a \(k\) exists. For a critical point \(c\) in a subcube \(Q'\) and any \(x\in Q'\), the definition of diameter gives \(|x-c|\le d\). Combined with \(d<\delta\), this is \(|x-c|<\delta\), including the case of opposite corners where \(|x-c|=d\). Theorem 4.9 gives \(\|Df(x)-Df(c)\|<\varepsilon\).

The map \(x\mapsto f(x)-Df(c)(x-c)\) has derivative \(Df(x)-Df(c)\). A cube is convex, so the segment from \(c\) to \(x\) lies in \(Q'\subset U\). Lemma `lem:mvi` says that a \(C^1\) map whose derivative has norm at most \(L\) on a segment changes by at most \(L\) times the length of that segment. A norm strictly less than \(\varepsilon\) is at most \(\varepsilon\), so the lemma applies with \(L=\varepsilon\) and returns the displayed estimate. The comparison \(|x-c|\le d\) keeps the bound \(\varepsilon d\). The singular image still lies in a hyperplane and has norm at most \(Md\), so \(f(Q')\) still lies in the \(\varepsilon d\)-neighbourhood of a radius-\(Md\) disc. The same box has volume proportional to \(\varepsilon\). Sending \(\varepsilon\) down to \(0\) still gives outer measure zero on each cube \(Q\), then on \(U\).

The Cassini block, from `\begin{figure}` through `\label{fig:cassini}`, is byte-identical to the parent, including `\fig{ch01-cassini}` and the caption. `volume9-shapes/figures/ch01-cassini.tex` is absent from the diff. Line 200 is still `\nabla f=(4x(x^2+y^2-1),\ 4y(x^2+y^2+1)).` on both commits. `geometry-ch10-noneuclid.tex` and `ch03-forms.tex` are absent from the diff. No other volume is in the diff.

Build books run [46288985996](https://github.com/OussamaSegh/Order-and-Chance/actions/runs/46288985996) on this SHA was in progress when the jobs API was read. It returned `list` (completed, success), `debs` (completed, success), and `build (volume9-shapes)` (in progress, no conclusion). The log text was not read. The run had not finished.

## What was not checked

`./build.sh` was not run. The chapter was not compiled. The log text of run 46288985996 was not read, and that run had not finished, so this note records no completed Volume 9 compile. `python3 tools/cross_volume_citations.py` was not run. The proofs of Lemma `lem:mvi`, of Heine--Borel, and of the rotation invariance cited as Volume 7, Theorem 9.7, were not re-derived. V9-R1-001, V9-R1-003, and V9-R1-004 were not reviewed as fixes. Volume 7 was read at the cited statements and was not edited.

## Issue log

| Problem | Resolution |
| --- | --- |
| None. | The fix stands. This note is the only addition. |
