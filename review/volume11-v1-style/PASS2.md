# Volume 11, second review pass: reviewer brief

The Volume 1 style rewrite of Volume 11 is merged (PR 451). This pass reads it
as a hostile examiner and as a first-time reader, and fixes what it finds in
place. All rules of `BRIEF.md` in this folder still hold (frozen numbered
statements, labels, exercise positions; `cN:` prefixes; touch only your
chapter files, their figures and their `review/volume11-rewrite/check_*.py`;
no git commands except read-only `git diff`/`git show`; no `./build.sh`).

## What to do, for each chapter you are assigned

1. **Mathematics.** Read every proof, worked example, think-box answer,
   workshop and new solution line by line. Is each step justified, are the
   hypotheses used actually stated, does each displayed number follow? Recompute
   every number with Python. Look hardest at the new material (examplex,
   workshops, new exercises, captions), which nobody has reviewed yet.
2. **Hand-offs.** Read the end of the previous chapter and the start of the
   next. The bridge must promise what the next chapter actually opens with, and
   a chapter must not claim the previous one "ended with" or "proved" something
   it did not. Fix your own side; report a mismatch on the other side.
3. **Rendered pages.** The built book is `build/volume11-randomness/main.pdf`
   (built from the merged source). Find your chapter's pages with
   `pdftotext -layout` and render them: `pdftoppm -r 70 -f A -l B -png ...`
   into `/tmp/<you>/`. Look at every page with figures. Check: figures near the
   text that cites them, no float pile-ups at chapter end, no labels clipped or
   overlapping, captions readable, no overfull lines. Fix in source (placement
   `[ht]`/`[t]`, figure size, label positions).
4. **Voice.** Volume 1 voice (see `docs/WRITING-STYLE.md`, *Sound human*):
   short sentences, a small case before the general claim, no sentences that
   answer a reviewer, no filler words, no "In this section we". Repetition
   across neighbouring paragraphs (the same fact said twice) is a common fault
   after a rewrite: cut it.
5. **References.** Every `\ref` resolves to the right thing (check that a
   "Theorem~\ref{x}" really points at a theorem). No "Example~\ref" to an
   examplex. Each figure is referred to in the text.
6. Run `python3 review/volume11-v1-style/check_unit.py <files>`, your chapters'
   number checks (from inside `review/volume11-rewrite/`), and
   `python3 -m pytest -q tools/test_volume4_phase2_downstream_source_truth.py tools/test_volume4_phase3_volume11_citations.py`.
   Compile each figure you change, alone, and look at it.

## Report back

A short list: errors fixed (location, what was wrong, the fix), layout fixes,
cross-chapter mismatches you could not fix on your side, and the check outputs.
