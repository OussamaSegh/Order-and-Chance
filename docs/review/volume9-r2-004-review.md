# V9-R2-004 second review

Verdict: **approve**. The fix was not changed.

Reviewed the fix at `95700915966be336c4dc32dab9c4de356e394587`. This note does not change that book text. It is the only file added after that commit.

## What was checked

The parent of that commit is `09721cfbdfa09c10b3b314596982c7f82b00da1c`. When this note was written, `origin/main` was that same commit, and `origin/fix/v9-r2-004` was the reviewed commit. The tree `volume9-shapes/` at `origin/main` and the tree at the parent are the same object, `3c31bdee5a4843e3d2969a8592521556dd6fa870`. The diff against the parent is one hunk in the solution of `geometry:ex:hermite` in `volume9-shapes/chapters/geometry-ch09-lattices.tex`: fourteen lines inserted and five lines deleted. `git diff --check` on that range is clean. No other path is in the diff. Volume 3 is untouched.

The exercise environment, including the label `geometry:ex:hermite` and the displayed inequality \(\lambda_1^2\le(4/3)^{(n-1)/2}(\det\Lambda)^{2/n}\), is byte-identical to the parent, and so is the hint. Nothing earlier in the file changed, so the exercise number is unchanged. From “Project orthogonally” through the end of that solution, the text is byte-identical to the parent. That stretch contains the orthogonal projection, the inductive display, and
\[
|b_1|^{2n/(n-1)}\le(4/3)^{n/2}(\det\Lambda)^{2/(n-1)}.
\]
Every `\caption`, `\label`, and `\fig` line in the file matches the parent. The diff contains no caption, figure command, or TikZ environment. The parent solution uses the word “saturated” in the rank sentence. The revised file does not contain that word.

Read the solution in that file and Volume 3, Theorem 7.6 (`thm:structure` in `volume3-symmetry/chapters/ch07-modules.tex`). `volume3-symmetry/main.tex` opens `\mainmatter` after a starred preface. The seventh `\chapter` is `chapters/ch07-modules.tex`. A part steps the part counter and leaves the chapter counter alone. Theorem, proposition, lemma, corollary, definition, and example share one counter. Before `thm:structure`, that chapter numbers the module definition, Example `ex:modules`, Theorem `thm:normindex`, Theorem `thm:smith`, and Lemma `lem:subfree`. The structure theorem is Theorem 7.6. It says a finitely generated module over a PID is isomorphic to \(R^s\) plus cyclic torsion summands \(R/(d_i)\), and that the rank \(s\) and the invariant factors are determined by the module. It does not evaluate this rank as \(n-1\).

The lattice definition in this chapter writes a full lattice in \(\mathbb R^n\) as \(\mathbb Z b_1+\cdots+\mathbb Z b_n\) for a real basis, equal to \(B\mathbb Z^n\). Those generators are a \(\mathbb Z\)-basis, so the sentence “By definition, \(\Lambda\) is free of rank \(n\)” is that definition. For \(n\ge 1\) the same chapter produces a shortest nonzero vector and denotes its positive length by \(\lambda_1\).

The solution keeps the proof that \(\Lambda/\mathbb Z b_1\) is torsion-free: if \(kx=mb_1\) with \(k\ne 0\), then \(x\) lies on the line and is already an integer multiple of \(b_1\). It keeps the sentence that the quotient is a finitely generated abelian group, so Volume 3, Theorem 7.6 makes it free. Let the free rank be \(s\). A basis of the quotient then has \(s\) classes. Lifting those classes and adjoining \(b_1\) gives \(s+1\) vectors. They generate \(\Lambda\): the class of any lattice vector is an integer combination of the quotient basis, so the vector differs from that combination of the lifts by an element of \(\mathbb Z b_1\). An integer relation among those vectors descends to the quotient because the class of \(b_1\) is zero. The images of the lifts are a basis, so every lift coefficient is zero. The remaining integer multiple of \(b_1\) is the zero vector. The solution states that \(b_1\ne 0\) in \(\mathbb R^n\), and concludes that the integer is zero. Those \(s+1\) vectors are a \(\mathbb Z\)-basis of \(\Lambda\). Uniqueness of rank in Theorem 7.6 forces \(s+1=n\). Only after that equality does the solution index the lifts \(b_2,\ldots,b_n\), and with \(b_1\) they form a group basis.

The unchanged induction still passes from \(\tfrac34|b_1|^2\le|y|^2\) and the displayed bound on \(|y|^2\) to the displayed power \(|b_1|^{2n/(n-1)}\). The last sentence raises that inequality to the power \((n-1)/n\), which is the exercise.

On the same SHA, Build books run [46300664370](https://github.com/OussamaSegh/Order-and-Chance/actions/runs/46300664370) was read through the jobs API. The run completed. The jobs are `list` (completed, success), `debs` (completed, success), `build (volume9-shapes)` (completed, success), `build (volume10-abstraction)` (completed, success), `site` (completed, success), and `publish` (completed, skipped). The Volume 9 compile is `build (volume9-shapes)`. Its step “Build 7 x 10 reading PDF with cover, print PDF, EPUB and publishing assets” completed with success. The log text was not read. The commit diff does not contain `volume10-abstraction/`.

## What was not checked

`./build.sh` was not run locally. The log text of run 46300664370 was not read. `python3 tools/cross_volume_citations.py` was not run. The other round-2 issues were not reviewed. GitHub Actions on the commit that adds this note had not been read when the note was written.

## Issue log

| Problem | Resolution |
| --- | --- |
| None. | The fix stands. This note is the only addition. |
