# V9-R3-001 second review

Verdict: **approve**. The fix was not changed.

Reviewed the fix at `91f8a2ceb64e90bff4b096239b855fc408b17f94`. This note does not change that book text. It is the only file added after that commit.

## What was checked

Corollary `cor:liftendpoints` in `volume9-shapes/chapters/ch05-coverings.tex` says that lifts from the same starting point of homotopic paths have the same endpoint and are homotopic with endpoints fixed, and hence that \(p_*\) is injective. Its proof lifts a homotopy square whose left and right edges project to constant paths, so the comparison keeps the endpoints fixed. A nullhomotopic based loop is homotopic to the constant path. That constant path lifts to the constant path at the chosen start, and the shared endpoint is that start, so the lift closes.

Proposition `prop:fibre` says that when the total space is path-connected, the monodromy action on the fibre over the basepoint is transitive, the stabilizer of the basepoint is \(H=p_*\pi_1\), and \(\tilde x_0\cdot g\mapsto Hg\) identifies the fibre with the right cosets of \(H\). The index of \(H\) is the cardinality of the fibre. The spin sentence uses the closed lift. That fact is the corollary.

In the proof of `thm:spin`, lines 428–429 say that a nullhomotopic loop would have a closed lift, by Corollary `cor:liftendpoints`, and that the full turn is therefore not nullhomotopic. The lift is still \(e^{\theta X(u)}=\cos(\theta/2)I+2\sin(\theta/2)X(u)\) for \(|u|=1\). At \(\theta=2\pi\) it equals \(-I\). At \(4\pi\) the lift returns to \(I\). Its closed loop contracts in \(S^3\), and projection of that contraction contracts the two-turn loop in \(SO(3)\). Those sentences match the parent byte for byte. The theorem statement, from the title "the spin double cover" through the two-turn sentence, and the label `thm:spin`, match the parent byte for byte. No earlier line of the file changed, so the theorem number is unchanged.

The three captions in `ch07-liegroups.tex` match the parent byte for byte, including the ball model and the spin-lift figure. The figure commands are unchanged. No figure file is in the diff.

The diff of `91f8a2ceb64e90bff4b096239b855fc408b17f94` against `a9e30d1f777aacb9f6a6e60a5c91ac9bb410e43d` is that one citation in `volume9-shapes/chapters/ch07-liegroups.tex`. `git diff-tree -r` lists that path alone. The parent of the reviewed commit is `a9e30d1f777aacb9f6a6e60a5c91ac9bb410e43d`. Putting `Proposition~\ref{prop:fibre}` back in place of `Corollary~\ref{cor:liftendpoints}` restores the parent file. `git diff --check` on that range is clean. Proposition `prop:fibre` remains the citation in the classification argument of `ch05-coverings.tex`, where the proposition identifies the covering subgroup as \(H\). That file is blob `41c083b8beaa3dd22a27748e3c53717368b67fb5` at both commits.

After `git fetch origin main`, `origin/main` is `a9e30d1f777aacb9f6a6e60a5c91ac9bb410e43d`. The `volume9-shapes` tree at `origin/main` and at that commit is `2b615b38168dee2be949a3904e06a688bf942667`. The branch `fix/v9-r3-001` was still `91f8a2ceb64e90bff4b096239b855fc408b17f94` when this note was written.

On the same SHA, Build books run [46311242412](https://github.com/OussamaSegh/Order-and-Chance/actions/runs/46311242412) was read through the jobs API after the run status was `completed` and the run conclusion was `success`. The jobs `list`, `debs`, `build (volume9-shapes)`, and `site` have status `completed` and conclusion `success`. The job `publish` has status `completed` and conclusion `skipped`. The log text was not read.

## What was not checked

`./build.sh` was not run. The chapter was not compiled locally. The log text of run 46311242412 was not read. The exponential series for \(e^{\theta X(u)}\) was not re-summed. The contraction of the closed lift in \(S^3\) was not redrawn. `python3 tools/cross_volume_citations.py` was not run. The other round-3 issues were not reviewed.

## Issue log

| Problem | Resolution |
| --- | --- |
| None. | The fix stands. This note is the only addition. |
