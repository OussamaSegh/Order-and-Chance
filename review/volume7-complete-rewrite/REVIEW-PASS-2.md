# Volume 7, review pass 2: brief for independent reviewers

The chapters were just rewritten to the brief in `BRIEF.md` (same folder). You
are a fresh reader. Review your assigned files as a hostile examiner and as a
careful student, then **fix what you find directly in the files**. The hard
rules of `BRIEF.md` still hold (frozen numbered statements, labels, exercise
order; touch only your files, their figures and their number checks; no git,
no ./build.sh).

Check, in this order:
1. **Correctness.** Every proof step, every computed number (re-run with Python
   and add to the number check if missing), every example and exercise
   solution. Every `think` box is answered right after it. Every figure is
   referred to in the text, and its caption matches what it draws (compile and
   look at any figure you doubt).
2. **Voice against Volume 1** (`volume1-first-principles/chapters/ch01-sums.tex`
   1-40 and 663-705; `docs/WRITING-STYLE.md` "Sound human"): short declarative
   sentences, no announcing sentences, no filler, no defensive or reviewer-facing
   sentences, no repetition of the same point in text, caption, hint and
   solution. Cut padding. Fix sentences that are long chains of clauses.
3. **Flow.** Does each new worked example sit before the theorem it
   illustrates? Is anything introduced twice, or used before it is defined? Does
   the workshop read as a search (small cases, a failed try, the change of
   view)? Does the bridge name a concrete next question?
4. **History.** Any date, place or paper you can verify with a web search,
   verify; fix or soften what is wrong. Remove claims you cannot support.

Report back briefly: what you fixed (with the kind of fix and location), any
mathematical error found, what remains for the author, and the output of
`python3 review/volume7-complete-rewrite/check_unit.py <your files>` and the
chapters' number checks (table in `BRIEF.md`).
