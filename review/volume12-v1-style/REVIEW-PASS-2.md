# Volume 12, review pass 2

The Volume 1-style rewrite is merged (PR 452). This pass reads it again with
fresh eyes, as an independent reviewer who did not write it, and fixes what it
finds in place. The hard rules of `BRIEF.md` still bind (frozen numbered
statements, labels, exercise order, pinned phrases; touch only your files; no
git; no `./build.sh`).

Read in this order, for each assigned chapter:

1. **Mathematics as a hostile examiner.** Every proof step, every hypothesis,
   every inequality direction, every constant. Every number printed in prose,
   captions, examples, think-box answers, workshops and solutions: recompute it
   (the chapter's `review/volume12-rewrite/check_*.py` covers many; add a check
   for any you recompute that is not there). A solution must solve the
   exercise as stated.
2. **The reader's path.** Does each example come before the statement it
   motivates? Is every symbol defined before use? Is every `think` box
   answered right after it? Does every figure match its caption and get
   referred to? Are cross-references to other chapters right (chapter numbers,
   theorem labels, "the example above" pointing at something that is above)?
3. **Hand-offs.** The opening of your chapter against the bridge of the
   chapter before, and your bridge against the next chapter's opening: the
   question named must be the one the next chapter opens with. Remove
   repetition between neighbouring chapters (the same example or the same
   history told twice).
4. **Voice** (`docs/WRITING-STYLE.md`, Sound human): short sentences, no
   filler, no sentences addressed to a reviewer, no "In this section we",
   no template summaries. Long source lines broken at sentence ends.
5. **Facts.** Dates, names, places, papers. If a claim cannot be checked
   (web search is available), remove it rather than guess.

Report: errors found and fixed (with location), smaller edits in a short list,
anything you could not resolve, and the output of `check_unit.py` and the
number check for each file. Keep the report under 50 lines.
