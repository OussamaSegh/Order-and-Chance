# Volume 7 complete rewrite: writer brief

The author asked for Volume 7, *Spaces*, to be reviewed and rewritten entirely,
to the standard **and in the writing style of Volume 1, First Principles**.
Several writers work in parallel on different chapter files in the same
checkout; the lead editor merges, builds and opens one PR. This follows the
Volume 3–6 rewrites (PRs 432–436; see `review/volume6-complete-rewrite/`).

The editorial review behind this brief found: the mathematics is careful and
complete; openings are historical but often state the plan instead of showing a
small computation; there are **no worked `examplex`** anywhere (Volume 1 has 63)
and only 5 numbered examples; 58 figures (Volume 1 has 119); **no workshops**;
one or two think boxes per chapter; chapter ends that are a `The next question`
section or a single sentence instead of a bridge; many defensive sentences
written for a reviewer ("Those decompositions are quoted here as warnings, and
no proof in this chapter depends on them", "Every argument in this chapter is
proved from the definitions below").

## File stems and printed chapter numbers (they differ)

| File | Printed chapter | Number checks |
| --- | --- | --- |
| `ch01-sets.tex` | 1 Sets, Choice and the Real Numbers | `review/volume7-rewrite/check_ch01_sets.py` |
| `ch02-metric.tex` | 2 Metric Spaces and Completeness | `check_ch02_metric.py` |
| `ch03-topology.tex` | 3 Topological Spaces | `check_ch03_topology.py` |
| `ch04-compact.tex` | 4 Compactness | `check_ch04_compact.py` |
| `ch05-baire.tex` | 5 Baire's Theorem | `check_ch05_baire.py` |
| `jordan.tex` (+ `jordan-polygon.tex`, input from it) | 6 The Jordan Curve Theorem | `check_ch06_jordan.py` |
| `ch06-measures.tex` | 7 Measures | `check_ch07_measures.py` |
| `ch07-integral.tex` | 8 The Lebesgue Integral | `check_ch08_integral.py` |
| `ch08-products.tex` | 9 Product Measures and Change of Variables | `check_ch09_products.py` |
| `ch09-lp.tex` | 10 $L^p$ Spaces | `check_ch10_lp.py` |
| `ch10-radon.tex` | 11 Differentiation and Radon–Nikodym | `check_ch11_radon.py` |
| `ch11-metricmeasures.tex` | 12 Measures on Metric Spaces | `check_ch12_metricmeasures.py` |
| `ch12-harder.tex` | 13 Almost every number (a problems chapter) | `check_ch13_harder.py` |

When the text says "Chapter 7" it means the printed number. Use `\ref{ch:...}`
for chapter references, never a typed number.

## Read first

1. `docs/WRITING-STYLE.md`, especially **Sound human** — mandatory.
2. `docs/agents/mathematician-writer.md`.
3. **The style model is Volume 1.** Before writing, read these passages of
   `volume1-first-principles/chapters/` and match their voice, sentence rhythm
   and apparatus:
   - `ch01-sums.tex` lines 1-40 (epigraph as a question, the concrete opening,
     a short plain map of what the chapter needs and why);
   - `ch01-sums.tex` lines 663-705 (`Workshop: a pattern is a suspect, not a
     verdict` and `What this chapter prepares`);
   - `ch04-inequalities.tex` lines 1-30 and 671-711 (opening; workshop;
     closing bridge);
   - `ch09-probability.tex` lines 1-70 (how a new subject is motivated before
     the definitions), and any two `examplex` and two `think` boxes there.
   What to copy: short declarative sentences, one idea each; a number or small
   case before every general claim; "you" when the reader should check
   something, "we" for shared work; history told in one or two dated, sourced
   sentences; no sentence that only announces structure; examples that are
   computed out in full.
   Also look at one rewritten chapter of Volume 6 (for example
   `volume6-crossroads/chapters/ch04-dirichlet.tex`) to see the finished pattern
   in a book at this level.
4. Your assigned chapter file(s) in `volume7-spaces/chapters/`, completely.
5. `volume7-spaces/main.tex` and `chapters/preface.tex` for the book's order.

## Freedom

The author says everything in this volume may change: exercises, chapter and
section titles, illustrations, order of exposition. Use that freedom. You may
retitle the chapter and its sections, redraw or replace weak figures (keep the
`\label` of any figure you replace, on the new figure), rewrite any exercise
(keep its label and its place in the list so its number survives), and
reorganise the prose inside sections. The only fixed points are the numbers
other volumes cite (Volumes 8–15 cite Volume 7 by number about 230 times).

## Hard rules

1. **Numbered statements are frozen.** Every `theorem`, `proposition`, `lemma`,
   `corollary`, `definition`, `example` environment that exists today stays, in
   the same order within its file, with the same environment name and `\label`.
   You may improve wording, not the mathematical content of the statement.
   Do **not** add new numbered statements of those six kinds. Use the unnumbered
   forms `theoremx`, `propositionx`, `lemmax`, `corollaryx`, `definitionx`,
   `examplex`.
2. **Sections.** Existing numbered content sections keep their order (titles may
   improve). A closing section such as `The next question` or `What is proved,
   and the next question` is **replaced** by the Volume 1 pattern: a new
   `\section{Workshop: <a question>}` and then an unnumbered
   `\section*{What this chapter prepares}`, both just before
   `\section{Exercises}`. Where a chapter has no such section, add the two
   before `\section{Exercises}`. (No other volume cites Volume 7 by section.)
   `ch12-harder.tex` is a problems chapter with no Exercises section: keep its
   problem sections in order, replace `The results, and the next volume` with
   the workshop and a bridge to Volume 8, *Analysis*, placed before
   `\section*{Hints}`.
3. **Exercises are appended.** Existing exercises (and problems in
   `ch12-harder.tex`) keep order and labels. New ones go at the end of the list,
   each with `\begin{hint}{label}` in Hints and `\begin{solution}{label}` in
   Solutions, in the same order, using `\idea` (How to find it) and `\writeup`
   (Write-up) like the existing ones.
4. **Every existing `\label` must still exist.** New labels are unique across the
   volume: prefix them with your file stem, e.g. `ch04:ex:cantorcube`,
   `fig:ch04-lebesguenumber`.
5. **Proofs** may be rewritten for clarity and to remove repetition, but must
   stay complete and correct. Read each edited proof as a hostile examiner.
   Check every number you add with a short Python computation (sympy/mpmath/
   numpy are installed). Run the chapter's number check (table above) at the
   end; if you change a printed number on purpose, update that check to match,
   and add checks for the new numbers you print.
6. **Portraits.** Do not add or download image files. Keep every existing
   `\portrait{...}` call. You may add `\portrait{<name>}{<caption>}` for a file
   that already exists in some volume's `photos/` folder (the lead editor
   copies it into `volume7-spaces/photos/`): available names include
   `banach bolzano cauchy dirichlet fredholm haar hadamard hilbert minkowski
   riemann schwarz poisson gauss euler fourier lagrange chebyshev kac erdos`.
   Copy the caption wording from that volume's `\portrait` call. For anyone
   else, put a single comment line `% PORTRAIT: <Name> — <one-line reason>` where
   the portrait belongs; the editor fetches it.
7. Touch **only your assigned files** plus new figure files you create and the
   matching `review/volume7-rewrite/check_<...>.py`. Do not edit `main.tex`,
   `common/`, other volumes, other chapters, the preface, index or sources. Do
   not run any `git` command. Do not run `./build.sh`.

## What each chapter needs (targets, not quotas)

- **Opening in the Volume 1 manner.** Keep the epigraph block (a question) and
  open with something concrete the reader can do or compute: a sequence of
  rationals, a distance, a curve, a set whose length is in doubt. Then a short
  plain paragraph saying what the chapter needs and why, in the voice of
  `ch01-sums.tex` lines 7-19. Keep history to dated, sourced sentences. Cut
  opening sentences that defend the text.
- **5 or more new figures** (TikZ), in
  `volume7-spaces/figures/<stem>-<name>.tex`, included with
  `\begin{figure}[ht]\centering\fig{<stem>-<name>}\caption{...what to see...}\label{fig:<stem>-<name>}\end{figure}`.
  Look at existing figures in that folder for the pattern. Colours:
  `MidnightBlue`, `BrickRed`, `black`, `gray`, `white` and tints such as
  `MidnightBlue!15`. `font=\scriptsize` or `\small` labels; `thick` strokes.
  Data plots: compute coordinates with Python and write them into the TikZ
  file. Captions say what to see. Refer to every figure in the text. Compile
  each new figure alone (repo root):
  `xelatex -interaction=nonstopmode -halt-on-error -output-directory=/tmp/<you> -jobname=<name> "\def\FIG{volume7-spaces/figures/<name>}\input{tools/figure.tex}"`
  then `pdftoppm -r 110 -png /tmp/<you>/<name>.pdf /tmp/<you>/<name>` and look at
  the PNG with the Read tool. Fix overlaps and clipped labels. The wrapper knows
  `\N \Z \Q \R \C` only: write other macros out in figures. If `xelatex` is not
  installed yet when you start, write the figures and come back to compile them
  at the end; it is being installed.
- **5 or more new worked examples** (`examplex`) with real numbers, computed out
  in full, placed before the general theorem they illustrate. In this volume a
  worked example is often a specific set, sequence, function or space checked
  by hand: the first ten terms of a Cauchy sequence of rationals, the balls of
  the 3-adic metric around 0, a cover of $[0,1]$ with no finite subcover of
  $(0,1]$, the outer measure of a specific set, a simple-function approximation
  computed at five points, a density computed explicitly.
- **2 or more new `think` boxes** (Pause and think) where a reader should guess
  first; answer each in the text that follows.
- **Motivate before defining** at the chapter's key definitions (σ-algebra,
  outer measure, open set, compactness, measurable function, $L^p$ norm,
  absolute continuity, weak convergence): one concrete problem that the
  definition solves, before the definition.
- **One workshop section** `\section{Workshop: <a question>}`: a problem worked
  the way it is found (small cases, a failed attempt, the change of view, the
  clean argument), as in Volume 1. It may end with a `\subsection*{Try it, then
  take a hint}` as Volume 1 does.
- **The bridge** `\section*{What this chapter prepares}`: two short paragraphs.
  The first says in plain words what the chapter built (name the two or three
  results that matter; do not list every lemma number). The second names the
  one question the next chapter answers, concretely, with a number or object.
  Model: `volume1-first-principles/chapters/ch04-inequalities.tex` line 705.
- **3 new exercises** (mix of ★ and ★★), each with hint and full solution.
- **Remove audit residue.** Say once, where it matters, that a result is quoted
  and where it is proved. Do not repeat it in the caption, the hint, the
  solution and the sources. Delete sentences that answer a reviewer ("no proof
  in this chapter depends on it", "Every argument in this chapter is proved",
  "this is not used below").
- **Cross-volume references.** Keep every existing citation to Volumes 1-6
  (they are prerequisites and they resolve) and existing forward pointers. Do
  not add new numbered citations to Volumes 8-15; one light "a later volume" is
  enough where a preview helps. Never write "Volume 7" inside Volume 7.
- **Voice pass** at the end: read it aloud in your head against the Volume 1
  passages above. Short sentences, concrete, no filler (*delve, robust,
  comprehensive, seamless, leverage, landscape, journey, pivotal, crucial,
  realm, underscore, intricate, "it is important to note"*), no "In this section
  we will". Do not mention notebooks, earlier editions or reviews.
- Keep "Sources and further reading"; add any source you use. Check any
  historical claim you add (date, place, paper) before you write it.

## Report back

Reply with: files changed/created; new figures (file + one-line content); new
examplex/think/workshop/exercise labels; any statement whose wording you
changed; any mathematical concern you found in the original (with location) and
what you did; portraits added or requested; a list of removed labels (should be
none). Before replying, run from the repo root and include the output of:
`python3 review/volume7-complete-rewrite/check_unit.py <your files>`
and the chapter's number check(s) from the table.
