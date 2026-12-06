# Volume 13 rewrite in the Volume 1 style: writer brief

The author asked for Volume 13, *Arithmetic*, to be reviewed and rewritten
entirely, to the standard **and in the writing style of Volume 1, First
Principles**, as was done for Volumes 6-10. "Everything is modifiable:
exercises, chapters, titles, illustrations." Several writers work in parallel on
different chapter files in the same checkout; the lead editor merges, builds and
opens the PR.

## What the review found (baseline at 8b29831)

| | Volume 13 now | Volume 1 |
|---|---|---|
| Figures | 69 (about 4 per chapter) | 119 |
| Worked examples (`examplex`) | 27, all in Chapters 1, 2 and 8; none in the other 14 | 63 |
| Pause-and-think boxes | 38, one per chapter in Part IV | 2-4 per chapter |
| Workshops | 0 | one per chapter |
| Portraits | 1 (Minkowski) | 31 |
| Chapter-end bridge | "What we proved, and what comes next", placed *after* the Solutions, listing theorem labels | `What this chapter prepares`, before the Exercises |

The mathematics is careful and the openings are strong (dated history, a real
question in the epigraph). The prose is correct but dense: long paragraphs that
stack definitions and results, abstract statements before the small case that
would make them obvious, very few computed examples after Chapter 2, and
defensive sentences written for a reviewer ("was quoted, not proved", "labelled
... as the prediction it is"). That is what this rewrite fixes.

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
   sentences; no sentence that only announces structure; examples computed out
   in full.
   For a finished Volume 1-style rewrite of a neighbouring subject, look at
   `volume10-abstraction/chapters/ch05-dedekind.tex` (Dedekind domains, class
   groups): same apparatus, same register.
4. Your assigned chapter file in `volume13-arithmetic/chapters/`, completely,
   and the chapter before and after it (to write the bridges).
5. `volume13-arithmetic/main.tex` and `chapters/preface.tex` for the order.

## The shape of the book (printed chapter number <-> file <-> number check)

Part I **Number Fields**
- 1 `ch11-algebraic.tex` (Quadratic Fields) — `review/volume13-rewrite/check_ch01_quadratic.py`
- 2 `ch12-ideals-quadratic.tex` — `check_ch02_ideals_quadratic.py`
- 3 `ch01-number-fields.tex` — `check_ch03_number_fields.py`
- 4 `ch02-ideals.tex` — `check_ch04_ideals.py`
- 5 `ch03-geometry.tex` — `check_ch05_geometry.py`
- 6 `ch04-units.tex` — `check_ch06_units.py`
- 7 `ch05-cyclotomic.tex` — `check_ch07_cyclotomic.py`

Part II **Local and Global**
- 8 `ch12-padic.tex` — `check_ch08_padic.py`
- 9 `ch06-local.tex` — `check_ch09_local.py`
- 10 `ch07-hasse.tex` — `check_ch10_hasse.py`
- 11 `ch08-zeta.tex` — `check_ch11_zeta.py`

Part III **Adeles and Tate's Thesis**
- 12 `ch09-tate.tex` — `check_ch12_tate.py`
- 13 `ch10-cft.tex` — `check_ch13_cft.py`

Part IV **Elliptic Curves and Modular Forms**
- 14 `ch11-curves.tex` — `check_ch14_curves.py`
- 15 `ch12-elliptic.tex` — `check_ch15_elliptic.py`
- 16 `ch13-finite.tex` — `check_ch16_finite.py`
- 17 `ch14-modular.tex` — `check_ch17_modular.py`

The file names do not match the printed numbers. Always use the **printed
number** in prose ("Chapter~4") or, better, `\ref` to a chapter label.

## Freedom

Everything may change: exercises, chapter and section titles, illustrations,
order of exposition. Use that freedom. You may retitle the chapter and its
sections, redraw or replace weak figures (keep the `\label` of any figure you
replace, on the new figure), rewrite any exercise (keep its label and its place
in the list so its number survives), and reorganise the prose inside sections.
The only fixed points are the numbers other volumes cite, below.

## Hard rules (Volumes 14 and 15 cite Volume 13 by number)

1. **Numbered statements are frozen.** Every `theorem`, `proposition`, `lemma`,
   `corollary`, `definition`, `example` environment that exists today stays, in
   the same order within its file, with the same environment name and `\label`.
   You may improve wording, not the mathematical content of the statement.
   Do **not** add new numbered statements of those six kinds. Use the unnumbered
   forms `theoremx`, `propositionx`, `lemmax`, `corollaryx`, `definitionx`,
   `examplex`.
2. **Sections.** Existing numbered content sections keep their order (titles may
   improve). The section `What we proved, and what comes next` is **replaced** by
   the Volume 1 pattern: a new `\section{Workshop: <a question>}` and then an
   unnumbered `\section*{What this chapter prepares}`, both just before
   `\section{Exercises}`. Keep any `\label` that sat in the replaced section.
3. **Exercises are appended.** Existing exercises keep order and labels. New
   exercises go at the end of the list, each with `\begin{hint}{label}` in Hints
   and `\begin{solution}{label}` in Solutions, in the same order, using `\idea`
   and `\writeup` like the existing ones.
4. **Every existing `\label` must still exist.** New labels are unique across the
   volume: prefix them with `c<printed chapter number>`, e.g. `c4:ex:twisted`,
   `c4:fig:staircase`, `c4:sec:workshop`. New figure files are
   `volume13-arithmetic/figures/c04-<name>.tex` (two-digit printed number).
5. **Proofs** may be rewritten for clarity and to remove repetition, but must
   stay complete and correct. Read each edited proof as a hostile examiner.
   Check every number you add with a short Python computation (sympy, mpmath,
   numpy are installed; `/usr/bin/python3.12` also has PARI through cypari2, handy for class groups, units and point counts). Your chapter's `review/volume13-rewrite/check_*.py`
   holds the existing number checks: run it at the end (from inside
   `review/volume13-rewrite/`), and if you change a printed number on purpose,
   update that check. Add checks for the new numbers you print.
6. **Portraits.** Do not add image files. Keep the existing `\portrait{...}`
   call. Where a portrait belongs, put one comment line
   `% PORTRAIT: <Name> — <one-line reason>` at the spot. The lead editor fills
   these from photos already in the repository or freely licensed sources.
7. Touch **only your assigned chapter file**, new figure files you create, and
   your chapter's `review/volume13-rewrite/check_*.py`. Do not edit `main.tex`,
   `common/`, other volumes, other chapters, the preface. Do not run any `git`
   command. Do not run `./build.sh`.


## Volume 13 specifics

- **Where the bridge goes.** In this volume "What we proved, and what comes
  next" sits *after* the Solutions. Delete it there. Put the new
  `\section{Workshop: ...}` and `\section*{What this chapter prepares}` just
  before `\section{Exercises}`. Keep any `\label` that sat in the deleted section.
- **Pinned phrases.** `tools/test_cross_volume_citations.py` requires these
  exact strings; keep them verbatim in the files named:
  - `ch12-ideals-quadratic.tex`: `the B\'ezout property in a Euclidean domain, proved in Volume~2, Theorem~10.3` (and never write `Theorem~1.4`);
  - `ch12-elliptic.tex`: `$x^4+y^4=z^2$ has no positive integer solution (Volume~2, Theorem~8.2)` and `Proposition~\ref{prop:congruent}` (and never `square area. Which numbers`);
  - `ch05-cyclotomic.tex`: `Volume~3, Exercise~10.1` (never `Exercise~10.8`);
  - `ch02-ideals.tex`: `Volume~3, Theorem~10.6 and Exercise~10.1`;
  - `ch11-curves.tex`: `Volume~3, Theorem~6.18` and `Volume~3, Proposition~6.17`;
  - `ch01-number-fields.tex`: `Volume~3, Theorem~8.20`.
  The checker below tests them.
- **Labels and files.** New labels use the prefix `c<printed number>:`, e.g.
  `c7:ex:kummer37`, `c7:fig:gausssum`, `c7:sec:workshop`. New figure files are
  `volume13-arithmetic/figures/c07-<name>.tex` (two-digit printed number).
- **`examplex` is unnumbered.** Never write `Example~\ref{...}` for one; give
  it a title and refer to it in words ("the worked example on Q(√−5) above").
- **EPUB constraints.** Put accent arguments in braces (`\'{e}`, `\"{o}`, not
  `\'e`, `\"o`) in any new text, and do not put `\qedhere` inside display math.
- **Unicode.** Write `\'{e}` etc. or UTF-8 letters in prose as the file already
  does; never put Unicode math symbols (√, ∈) in LaTeX source.

## What each chapter needs (targets, not quotas)

- **Opening in the Volume 1 manner.** Keep the epigraph block and a concrete
  opening (a small experiment the reader can do with a pencil: a computation,
  a picture, a puzzle). Then a short plain paragraph saying what the chapter
  needs and why, in the voice of `ch01-sums.tex` lines 7-19. History in one or
  two checked, dated sentences.
- **6 or more new figures** (TikZ), in `volume13-arithmetic/figures/c0N-<name>.tex`,
  included with
  `\begin{figure}[ht]\centering\fig{c0N-<name>}\caption{...what to see...}\label{cN:fig:<name>}\end{figure}`.
  Lattices and fundamental domains, the log-unit lattice, primes drawn as
  points of Spec with fibres above p, p-adic trees and discs, Newton
  polygons, sign tables of Hilbert symbols, point clouds of curves over F_p,
  the chord-tangent law, the upper half-plane with the fundamental domain,
  data plots (prime counts, class numbers, a_p histograms). Colours:
  `MidnightBlue`, `BrickRed`, `black`, `gray`, `white` and tints such as
  `MidnightBlue!15`. `font=\scriptsize` or `\small` labels; `thick` strokes.
  Look at the existing figures in `volume13-arithmetic/figures/` for the
  pattern (tikz-cd is available). Data plots: compute the coordinates with
  Python and write them into the TikZ file. Captions say what to see. Refer to
  every figure in the text. Compile each new figure alone (repo root):
  `xelatex -interaction=nonstopmode -halt-on-error -output-directory=/tmp/<you> -jobname=<name> "\def\FIG{volume13-arithmetic/figures/<name>}\input{tools/figure.tex}"`
  then `pdftoppm -r 110 -png /tmp/<you>/<name>.pdf /tmp/<you>/<name>` and look
  at the PNG with the Read tool. Fix overlaps and clipped labels. The wrapper
  knows `\N \Z \Q \R \C` only: write other macros out in figures. If `xelatex`
  is not installed yet when you start, write the figures first and come back to
  compile them at the end; it is being installed (check `command -v xelatex`).
- **5 or more new worked examples** (`examplex`) with real numbers or small
  explicit objects, computed out in full, placed *before* the general
  definition or theorem they illustrate. In this volume "real numbers" means:
  a specific ring such as Z[√−5] or k[x,y]/(xy), a specific module, a 3×3
  table, a specific tableau, a specific cocycle on Z/2.
- **3 or more new `think` boxes** (Pause and think) where a reader should guess
  first; answer each in the text that follows.
- **Motivate before defining** at the chapter's key definitions and theorems:
  one small case, then the general statement.
- **One workshop section** `\section{Workshop: <a question>}`: a problem worked
  the way it is found (small cases, a failed attempt, the change of view, the
  clean argument), as in Volume 1. It may end with `\subsection*{Try it, then
  take a hint}` as Volume 1 does.
- **The bridge** `\section*{What this chapter prepares}`: two short paragraphs.
  The first says in plain words what the chapter built (name the two or three
  results that matter; do not list lemma numbers). The second names the one
  question the next chapter answers, concretely, with a number or object.
  Model: `volume1-first-principles/chapters/ch04-inequalities.tex` line 705.
  Chapter 17 hands over to Volume 14, *The Primes* (its first chapter,
  "Zeros and Primes in Short Intervals", asks whether there is always a prime
  between x and x+√x).
- **3 new exercises** (mix of ★ and ★★), each with hint and full solution.
- **Break up dense paragraphs.** One idea per sentence; one job per paragraph.
  Where a paragraph defines three things, split it and give each a small case.
- **Remove audit residue.** Say once, where it matters, that a result is quoted
  and where it is proved. Do not repeat it in the caption, the hint, the
  solution and the sources. Delete sentences that answer a reviewer.
- **Cross-volume references.** Keep every existing citation to Volumes 1-9
  (they are prerequisites and they resolve). Do not add new citations by number
  to Volumes 14-15; one light "a later volume" is enough where a preview helps.
  Never write "Volume 13" inside Volume 13. Keep every existing citation to
  Volumes 1-12 exactly as it is unless it is wrong.
- **Voice pass** at the end: read it aloud in your head against the Volume 1
  passages above. Short sentences, concrete, no filler (*delve, robust,
  comprehensive, seamless, leverage, landscape, journey, pivotal, crucial,
  realm, underscore, intricate, "it is important to note"*), no "In this section
  we will". Do not mention notebooks, earlier editions or reviews.
- Keep "Sources and further reading"; add any source you use. Check any
  historical claim you add (date, place, paper) before you write it.

## Report back

Reply with: new figures (file + one-line content); new examplex/think/workshop/
exercise labels; any statement whose wording you changed; any mathematical
concern you found in the original (with location) and what you did; portraits
requested; a list of removed labels (should be none). Before replying, run from
the repo root and include the output of
`python3 review/volume13-v1-style/check_unit.py volume13-arithmetic/chapters/<file>`
and your chapter's number check (run from inside `review/volume13-rewrite/`
with `/usr/bin/python3.12 check_chNN_*.py`: that interpreter has PARI/cypari2 and sympy).
