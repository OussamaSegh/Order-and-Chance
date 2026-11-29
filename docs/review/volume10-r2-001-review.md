# V10-R2-001 second review

Verdict: **approve**. The fix was not changed.

Reviewed the fix at `9600bcfd52ea7258320893bc6f8ad4ce8c9138ea`. Its parent is `09721cfbdfa09c10b3b314596982c7f82b00da1c`. This note does not change that book text. It is the only file added after that commit.

## What was checked

The diff against `09721cfbdfa09c10b3b314596982c7f82b00da1c` is one sentence in `volume10-abstraction/chapters/ch05-dedekind.tex`, line 112, inside the proof of Theorem `thm:dvr` under the heading “Normality produces a principal maximal ideal.” `git diff --check` on that range is clean. `volume10-abstraction/chapters/ch04-localisation.tex` has the same blob `7c0c7703ef014d817736e3fc680c6c006eb787d9` on both commits. `volume9-shapes/` is byte-identical between them. No other path differs.

Theorem `thm:dvr` still begins at line 88. Its statement, label, and four enumerations are the parent text. The sentence before the change is unchanged: the only prime of \(R/(x)\) is \(\mathfrak m/(x)\). The appeal to “Chapter 5's nilradical calculation” is gone. The new sentence cites `Exercise~\ref{ex:localiff}` and records that the unique prime of \(R/(x)\) is the nilradical of \(R/(x)\), so every element of that ideal is nilpotent. Every following sentence of the proof is the parent text, including the finitely generated ideal, the product of \(n_1+\cdots+n_k\) generators, and \(\mathfrak m^N\subseteq(x)\), and the rest of (b) implies (c).

In `volume10-abstraction/main.tex` the numbered chapters run Categories, the matrix-multiplication chapter, Tensors and Exactness, Noetherian Rings, Localisation and Dimension, then Dedekind Domains. No chapter counter is reset. `common/interior-boxes.tex` gives exercises their own `exo` counter, reset by chapter, and prints `\thechapter.\arabic{exo}`. In `ch04-localisation.tex` the exercises begin at line 497. `ex:subringsq` is the first, `ex:golden` the second, and `ex:localiff` at line 505 the third, so the reference is Exercise 5.3. The label sits on that exercise environment, and it is the only `ex:localiff` label. The statement ends by asking for the deduction that the intersection of all prime ideals of \(R\) consists precisely of its nilpotent elements. The printed solution, later in the same file, proves both directions: a nilpotent lies in every prime by repeated use of primeness, and a non-nilpotent \(f\) gives a nonzero \(R_f\) whose maximal ideal contracts to a prime of \(R\) avoiding \(f\).

Chapter 5's main text still has no such identification. It defines a primary ideal and proves, in Lemma `lem:primaryradical`, that the radical of a primary ideal is prime. The radical of an ideal, and the proof that it is an ideal, remain the binomial argument in Chapter 4. Citing the exercise supplies the missing name. The nilpotence used for \(\mathfrak m^N\subseteq(x)\) is the same conclusion the generation step already uses. The statement of Theorem `thm:dvr` is unchanged, and Theorem `thm:dedekind` is untouched.

No caption, diagram, or other theorem, proposition, lemma, corollary, definition, example, or exercise number or label is in the diff.

On the same SHA, Build books run [46298826494](https://github.com/OussamaSegh/Order-and-Chance/actions/runs/46298826494) was read through the jobs API. Each job was completed. `list`, `debs`, `build (volume10-abstraction)`, `build (volume9-shapes)`, and `site` have conclusion success. `publish` has conclusion skipped. The log text was not read. The Volume 10 compile is `build (volume10-abstraction)`.

## What was not checked

`./build.sh` was not run locally. The log text of run 46298826494 was not read. The rest of Theorem `thm:dedekind` was not re-derived. `python3 tools/cross_volume_citations.py` was not run. The other round-2 issues were not reviewed.

## Issue log

| Problem | Resolution |
| --- | --- |
| None. | The fix stands. This note is the only addition. |
