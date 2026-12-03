# Volume 3 follow-up: more figures and worked examples

Volume 3 (*Symmetry*) was rewritten and merged (PR #432). The author wants it filled out
further. Volume 1 has 119 figures and 63 worked examples; Volume 3 has 82 figures and
68 examples. Each writer adds figures and worked examples to the assigned files.

## Read first

1. `docs/WRITING-STYLE.md` (house voice, **Sound human**) and `docs/agents/mathematician-writer.md`.
2. `review/volume3-complete-rewrite/BRIEF.md`: all of its **hard rules** still apply
   (frozen numbered statements, sections, exercises and labels; unique prefixed labels;
   no git; no `./build.sh`; touch only your files plus new figure files).
3. Your assigned chapter file(s), completely, and the figures they already use.

## Targets per chapter

- **3 new figures** (Appendix A: 2). Put each where a reader would otherwise have to draw
  the picture themselves: a lattice of subgroups, a coset picture, an orbit, a Cayley graph,
  a field tower, a matrix with its structure shaded, a polygon or solid with its symmetry
  axes, a graph of a polynomial, a small table drawn as a picture. Do **not** duplicate an
  existing figure. Each figure must teach one thing; its caption says what to see.
- **1 or 2 new worked examples** (`examplex`) with real numbers, where the text is
  abstract for longest. Two in chapters with 5 or fewer examples now (Ch 4, 5, 12, App A).
- Refer to every new figure in the text (`Figure~\ref{fig:...}`).

## Figure rules (same as before)

- File `volume3-symmetry/figures/<stem>-<name>.tex`, included as
  `\begin{figure}[ht]\centering\fig{<stem>-<name>}\caption{...}\label{fig:<stem>-<name>}\end{figure}`.
  Use a new name that does not exist yet (`ls volume3-symmetry/figures/`).
- Colours only `MidnightBlue`, `BrickRed`, `black`, `gray`, `white` and tints; `thick`
  strokes; `font=\scriptsize` or `\small`. Inside figures write `\mathbb F`, `\mathfrak S`
  explicitly (only `\N \Z \Q \R \C` are known standalone).
- Compile each new figure alone (repo root), then look at the PNG and fix overlaps:
  `xelatex -interaction=nonstopmode -halt-on-error -output-directory=/tmp/<you> -jobname=<name> "\def\FIG{volume3-symmetry/figures/<name>}\input{tools/figure.tex}"`
  then `pdftoppm -r 110 -png /tmp/<you>/<name>.pdf /tmp/<you>/<name>` and Read the PNG.
- Keep figures moderate in height (the book caps them at about half a page).
- Check every number and label in a figure against the mathematics. A wrong figure is
  worse than none.

## Report back

Files changed and created; each new figure (file, one-line content); new `examplex` (one
line each); any concern. Before replying run from the repo root and include the output:
`python3 review/volume3-complete-rewrite/check_unit.py <your chapter files>`
