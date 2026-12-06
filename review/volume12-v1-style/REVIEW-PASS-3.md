# Volume 12, review pass 3: whole-Part reading and the printed page

Passes 1 and 2 are merged. This pass reads one whole Part at a time, in
order, as a reader would, and looks at the typeset pages. The hard rules of
`BRIEF.md` still bind. Fix in place; touch only your Part's chapter files,
their figures and their number checks; no git; no `./build.sh`.

1. **Read the Part straight through** (`volume12-random-motion/chapters/`, in
   the order of `main.tex`). Mark anything a reader meets twice (the same
   history, the same example, the same reminder) and keep it in one place,
   pointing back from the other. Notation must be the same across the Part
   (intervals as `]a,b[`, `\mathbb E`, `\dd`, brackets `\langle M\rangle`,
   filtrations). A result used before it is proved, or proved twice, is an
   error.
2. **Look at the printed pages.** The current build is
   `dist/Volume 12 - Random Motion.pdf` (426 pages; find your Part's page
   range with `pdftotext` or the table of contents). Render pages with
   `pdftoppm -r 60 -png -f <a> -l <b>` into `/tmp/<you>/` and look at every
   page that holds a figure, a portrait, or a box. Fix: figures with clipped
   or overlapping labels, unreadably small text, a figure far (more than two
   pages) from its first reference, a portrait that crowds a page, a box that
   leaves most of a page empty before it. Fix in source (shorter caption,
   `[t]` placement, split a long `examplex`, move the figure to after its
   first reference). Do not change `main.tex` or `common/`.
3. **Exercises.** Star ratings consistent within the Part (★ one idea,
   ★★ two steps or a known trick, ★★★ a real problem). Every hint helps without
   giving the answer away; every solution's `\idea` says how to find it.
4. Run `check_unit.py` on every file you touched and the matching
   `review/volume12-rewrite/check_*.py`.

Report: what you changed (by file), any page-level problem you could not fix
in source, under 40 lines.
