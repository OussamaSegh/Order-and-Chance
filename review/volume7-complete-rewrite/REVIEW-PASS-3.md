# Volume 7, review pass 3: read each Part straight through

Passes 1 and 2 rewrote and checked each chapter on its own. This pass reads a
whole Part from start to finish, the way a reader meets it, to catch drift
between chapters. The rules of `BRIEF.md` still hold (frozen numbered
statements, labels, exercise order; touch only your Part's files, their
figures and number checks; no git, no ./build.sh). Fix what you find directly.

Read in printed order (`volume7-spaces/main.tex`). Look for:
1. **Drift between chapters.** Notation that changes (closure bar vs overline,
   ]a,b[ vs (a,b), λ vs λ_1, |·|_p), a term defined twice or used before its
   chapter defines it, a fact re-proved instead of cited, a historical story
   told twice, the same example or figure idea reused.
2. **Hand-offs.** Each "What this chapter prepares" names a question; check
   that the next chapter's opening actually picks it up, with the same object
   or number. Fix whichever side is off.
3. **Rhythm.** Openings, workshops and bridges should not all use the same
   sentence pattern. Vary where it reads mechanical. Cut anything a reader of
   the previous chapter already knows.
4. **Cross-references.** `\ref` to the right statement; "Chapter~\ref{...}"
   rather than typed numbers; no "Volume 7" inside the volume.
5. **Difficulty curve.** Exercise stars consistent across chapters; a ★ that is
   harder than a ★★ elsewhere gets re-starred (star changes keep the label and
   position).
6. Anything else wrong that passes 1–2 missed: correctness first.

Report briefly: what you fixed, by kind and location; any error; what remains
for the author; and the output of `check_unit.py` on your files and your
chapters' number checks.
