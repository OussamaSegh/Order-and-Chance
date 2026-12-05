# Volume 8, round 2: hostile review and fix

Round 1 (PR 439) rewrote every unit. Round 2 reads each unit cold, as a
demanding reader and referee, and fixes what it finds in place. The hard rules
of `BRIEF.md` still hold (frozen numbered statements, labels, section order,
exercise order; touch only your files, their figures and their check scripts;
no git, no ./build.sh).

Read `docs/WRITING-STYLE.md` (Sound human), then Volume 1
`volume1-first-principles/chapters/ch04-inequalities.tex` in full as the
voice standard. Then read each assigned unit start to finish and fix:

1. **Mathematics.** Every worked example, think-box answer, workshop and new
   exercise solution: recompute every number in Python. Every proof: read as a
   hostile examiner; fill any step a careful student could not supply. Add
   checks to the unit's `review/volume8-rewrite/check_*.py` for numbers you
   verify or change.
2. **Voice.** Sentences that are long, abstract, or carry two ideas: split
   them. Any sentence that announces structure, defends the text, or answers
   a reviewer: cut it. Filler words, "note that", "it is easy to see",
   "clearly", "we now turn to": cut or replace. Stacked hedges: cut.
   Paragraphs that open with a definition before any example: put the small
   case first.
3. **Apparatus.** Each think box is answered in the text right after it. Each
   figure is referred to in the text before or where it appears, and its
   caption says what to see. Each workshop actually shows a failed attempt
   and a change of view. The bridge's "next question" matches what the next
   chapter (book order in BRIEF.md) actually opens with; fix your side if not.
4. **Figures.** Compile each figure of the unit (command in BRIEF.md), look at
   the PNG, fix clipped labels, overlaps and unreadable text.
5. **History.** Every date, name and place: check it (web search is
   available); fix or remove what you cannot confirm.
6. A `\ref` to an `examplex` label must read "the worked example in
   Section~\ref{...}" (run `python3 review/volume8-complete-rewrite/check_unnumbered_refs.py`).

Finish with `python3 review/volume8-complete-rewrite/check_unit.py <files>`
(RESULT: PASS) and the unit check scripts. Report in under 300 words: what
you fixed (by category, with the worst 3 items named), anything you could not
resolve, and the check output.
