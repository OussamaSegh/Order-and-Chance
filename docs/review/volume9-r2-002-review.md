# V9-R2-002 second review

Verdict: **approve**. The fix was not changed.

Reviewed the fix at `96024fd00361c03a79fe124eed98864166bfae46`. Its parent is `09721cfbdfa09c10b3b314596982c7f82b00da1c`. At the time of this note, `origin/main` was still that parent, and the `volume9-shapes/` tree was `3c31bdee5a4843e3d2969a8592521556dd6fa870` at both commits. This note does not change that book text. It is the only file added after that commit.

## What was checked

Theorem `thm:haarcompact` still states that a compact metrizable group \(G\) with a right-invariant Borel probability \(\mu\) satisfies \(\nu=\nu(G)\mu\) for every finite left-invariant Borel measure \(\nu\), and that a compact matrix Lie group has exactly one left-invariant Borel probability. The name, the label, and that statement are unchanged. The diff adds and removes no numbered environment, so the printed number is unchanged.

The proof still obtains \(\int f\,\mathrm d\nu=\nu(G)\int f\,\mathrm d\mu\) for continuous \(f\). For a nonempty compact \(K\), the functions \(\max(0,1-jd(x,K))\) still decrease to \(\mathbf1_K\). The changed sentence keeps the dominated-convergence clause and the citation of Volume~8, Theorem~13.3. It replaces the words Borel regularity with Volume~7, Theorem~7.5.

That is the right use of Theorem 7.5. The two finite measures are \(\nu\) and \(\nu(G)\mu\). Dominated convergence, which the sentence keeps, gives equality on nonempty compact sets, and both measures give the empty set measure zero. On a compact metrizable group the compact sets are a \(\pi\)-system, and they are the closed sets, so they generate the Borel \(\sigma\)-algebra. The group itself is one compact of finite measure, so the constant exhaustion \(G,G,\ldots\) meets the hypothesis of Theorem 7.5. The citation of Theorem 13.3 remains the pattern of that passage.

Volume 8, `main.tex` inputs `chapters/ch08-haar.tex` as the thirteenth numbered chapter. The preface is unnumbered, and the appendix follows this chapter. Theorem, proposition, lemma, corollary, definition, and example share one counter. The third statement in that chapter is Theorem `thm:haaruniq`: Haar measures on an abelian group differ by a positive scalar. Its proof obtains \(\mu(K)=c\nu(K)\) by dominated convergence, then says the compact sets form a \(\pi\)-system containing a countable cover of finite measure and generate the Borel \(\sigma\)-algebra, and cites Volume 7, Theorem 7.5. Borel regularity is not named in that proof.

Volume 7, `main.tex` inputs `chapters/ch06-measures.tex` as the seventh numbered chapter. The Jordan chapter is the sixth, and `jordan-polygon.tex` adds no chapter. The fifth shared statement is Theorem `thm:uniq6`: measures that agree on a \(\pi\)-system agree on the generated \(\sigma\)-algebra when the space is an increasing union of finite-measure sets from that \(\pi\)-system. The twelfth is Proposition `prop:regularity`, inner and outer regularity for Lebesgue measure on \(\R^d\).

The diff against `09721cfbdfa09c10b3b314596982c7f82b00da1c` is line 175 of `volume9-shapes/chapters/ch08-haar.tex` (1 insertion, 1 deletion). `git diff-tree -r` shows no other path. `git diff --check` on that range is clean. The figure commands `\fig{ch08-cue}`, `\fig{v9-ch08-jacobian-square}`, and `\fig{v9-ch08-count-variance}`, with their captions and labels, are outside the diff. No other volume is in the diff. V9-R2-001, V9-R2-003, V9-R2-004, and V9-R2-005 sit in other files and are outside this commit.

On the same SHA, Build books run [46300576787](https://github.com/OussamaSegh/Order-and-Chance/actions/runs/46300576787) was read through the jobs API. `list` completed with conclusion success. `debs` completed with conclusion success. `build (volume9-shapes)` completed with conclusion success; its step that runs `./build.sh` for that volume succeeded. `build (volume10-abstraction)` completed with conclusion success. `site` completed with conclusion success. `publish` completed with conclusion skipped. The log text was not read.

## What was not checked

`./build.sh` was not run in this workspace. The chapter was not compiled locally. The log text of run 46300576787 was not read, so the reason the matrix also built Volume 10 was not opened. The Fubini identity was read and not re-derived. The rest of Volume 9 was not re-proved. `python3 tools/cross_volume_citations.py` was not run. V9-R2-001, V9-R2-003, V9-R2-004, and V9-R2-005 were not reviewed. Volume 7 and Volume 8 were not edited.

## Issue log

| Problem | Resolution |
| --- | --- |
| None. | The fix stands. This note is the only addition. |
