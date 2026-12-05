# Volume 2 figures pass: writer brief

The author asked to bring Volume 2, *The Integers*, up to Volume 1's standard
for illustrations. A count on main (4 December 2026) found:

| | Vol 1 | Vol 2 |
|---|---|---|
| Figures | 119 | 39 |
| Figures per 10,000 words | 8.3 | 4.0 |
| Worked examples (`example` + `examplex`) | 63 | 97 |
| Portraits | 31 | 3 |
| Field guide figures | 3 | 0 |

Worked examples are already plentiful, except in Chapter 1 (4) and Chapter 3
(6 for 11,200 words). The job is **figures**, plus a few worked examples in
those two chapters. Portraits are handled separately by the lead editor: do
not add `\portrait` calls.

Several writers work in parallel on different chapter files in the same
checkout. Touch only your own chapter file and new figure files whose names
start with your chapter's prefix. Do not edit tests, registers, `main.tex`,
other chapters, or anything outside `volume2-integers/`. Do not commit; the lead
editor commits, builds and opens the pull request.

## Read first

1. `docs/WRITING-STYLE.md`, especially **Illustrations** and **Sound human**.
2. `docs/design/interior.md`, the section on figures and the palette table.
3. Your chapter file, completely, and its existing figures in
   `volume2-integers/figures/`.
4. Two Volume 1 chapters for how figures are used:
   `volume1-first-principles/chapters/ch01-sums.tex` and
   `ch02-counting.tex`. Notice that a figure is placed where the text needs
   it, the text points to it (`Figure~\ref{fig:...}`), and the caption states
   the takeaway in one or two sentences, not "Figure of X".

## What a good new figure is

- It shows something the prose is doing the heavy lifting for: a lattice, a
  table of residues, a cycle of powers, a number line with marked classes, a
  descent shrinking, a continued-fraction staircase, a factor tree, a sieve
  grid, a plot of a count against its estimate.
- Every number in it is correct. Compute coordinates, residues, counts and
  labels with a short Python script, not by hand, and keep the script out of
  the repo (use `/tmp`). If a figure is generated, say so in a `%` comment on
  its first line, as `ch07-disc.tex` does.
- It is referenced in the prose right where it helps, with one sentence that
  tells the reader what to look at.
- Its caption states the takeaway, and uses the palette's colour words
  (charcoal, rust, coral, ochre, brown, dark grey, light grey) when it names
  colours. In the source, use the colour names the existing figures use
  (`MidnightBlue`, `BrickRed`, `Goldenrod`, `ForestGreen`, `Plum`, `teal`,
  `Cyan` and their `!NN` tints); `common/figure-palette.tex` maps them.
- Match existing stroke weights and sizes: look at two figures already in
  `volume2-integers/figures/`. Keep labels at `\small` or `\footnotesize`, keep
  the plate no wider than about 12 cm at natural size, and keep text inside the
  picture short.
- Do not draw something the text does not discuss, and do not duplicate an
  existing figure.

## Mechanics

- New file: `volume2-integers/figures/chNN-short-name.tex`, a bare
  `tikzpicture` (or `tikzpicture` with `axis`), no preamble. `NN` is your
  file's prefix (`ch14` for the characters chapter).
- Insert it in the chapter with

  ```
  \begin{figure}[ht]
  \centering
  \fig{chNN-short-name}
  \caption{Takeaway sentence. Second sentence if needed.}
  \label{fig:chNN-short-name}
  \end{figure}
  ```

- **Compile every new figure** with
  `review/volume2-figures/compile_figure.sh chNN-short-name` from the
  repository root, then look at the PNG it writes (`/tmp/v2fig/*.png`) with the
  Read tool. Fix overlaps, clipped labels and anything unreadable. A figure that
  has not compiled cleanly is not done.
- Packages available in figures: `tikz` (libraries `arrows.meta`, `calc`,
  `positioning`, `decorations.pathreplacing`) and `pgfplots` (compat 1.18), plus
  `amsmath`, `amssymb`, and the macros `\N \Z \Q \R \C`. Nothing else.

## Hard rules

1. **No numbered statement may be added, removed or moved.** Do not add
   `theorem`, `proposition`, `lemma`, `corollary`, `definition`, `example` or
   `exercise` environments, and do not delete any. Other volumes cite Volume 2
   by number. New worked examples use the unnumbered `examplex` environment.
2. Do not change the mathematics of existing statements, proofs, exercises,
   hints or solutions. You may add one or two sentences of prose to introduce a
   figure.
3. Do not rename or remove existing labels or figure files.
4. `examplex` is unnumbered: never write `Example~\ref{}` to one.
5. Voice: plain, short sentences, as in `docs/WRITING-STYLE.md`. No "In this
   figure we will explore". Wonder is allowed; cheerleading is not.
6. Keep page weight sensible: a figure should earn its place.

## When you finish

Reply with: the list of new figure files, where each one sits (section),
what it shows in one line, the script check you ran on its numbers, any new
`examplex` you added, and anything you were unsure about.
