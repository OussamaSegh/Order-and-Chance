# Volume 10 rewrite in the Volume 1 style: writer brief

The author asked for Volume 10, *Abstraction*, to be reviewed and rewritten
entirely, to the standard **and in the writing style of Volume 1, First
Principles**. "Everything is modifiable: exercises, chapters, titles,
illustrations." Several writers work in parallel on different chapter files in
the same checkout; the lead editor merges, builds and opens one PR.

## What the review found (baseline at aec2eda)

| | Volume 10 now | Volume 1 |
|---|---|---|
| Figures | 34 (about 3 per chapter) | 119 |
| Worked examples (`examplex`) | 0 | 63 |
| Pause-and-think boxes | 12 | many, 2–4 per chapter |
| Workshops | 0 | one per chapter |
| Portraits | 1 (Hilbert) | 31 |
| Chapter-end bridge | "What we proved, and what comes next" summaries | `What this chapter prepares` |

The mathematics is careful and the openings are good. The prose is correct
but dense: long paragraphs that stack definitions, few computed examples, and
many defensive sentences written for a reviewer ("We will not use monads in any
proof", "the text marks them so that they are not mistaken for proofs supplied
here"). Abstract statements arrive before the small case that would make them
obvious. That is what this rewrite fixes.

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
4. Your assigned chapter file in `volume10-abstraction/chapters/`, completely,
   and the chapter before and after it (to write the bridges).
5. `volume10-abstraction/main.tex` and `chapters/preface.tex` for the order.

## The shape of the book (printed chapter number ↔ file ↔ number check)

Part I **Categories**
- 1 `ch01-categories.tex` — `review/volume10-rewrite/check_ch01_categories.py`
- 2 `linear-ch10-tensors.tex` — `check_ch02_kronecker.py`
- 3 `ch02-tensors.tex` — `check_ch03_exactness.py`

Part II **Commutative Algebra**
- 4 `ch03-noetherian.tex` — `check_ch04_noetherian.py`
- 5 `ch04-localisation.tex` — `check_ch05_localisation.py`
- 6 `ch05-dedekind.tex` — `check_ch06_dedekind.py`
- 7 `ch06-homological.tex` — `check_ch07_homological.py`

Part III **Representations**
- 8 `ch07-groupcoh.tex` — `check_ch08_groupcoh.py`
- 9 `ch08-semisimple.tex` — `check_ch09_semisimple.py`
- 10 `ch09-symmetric.tex` — `check_ch10_symmetric.py`
- 11 `ch11-compact.tex` — `check_ch11_compact.py`

The file names do not match the printed numbers. Always use the **printed
number** in prose ("Chapter~4") or, better, `\ref` to a chapter label.

## Freedom

Everything may change: exercises, chapter and section titles, illustrations,
order of exposition. Use that freedom. You may retitle the chapter and its
sections, redraw or replace weak figures (keep the `\label` of any figure you
replace, on the new figure), rewrite any exercise (keep its label and its place
in the list so its number survives), and reorganise the prose inside sections.
The only fixed points are the numbers other volumes cite, below.

## Hard rules (Volumes 11–15 cite Volume 10 by number, mostly Chapter 6)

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
   `volume10-abstraction/figures/c04-<name>.tex` (two-digit printed number).
5. **Proofs** may be rewritten for clarity and to remove repetition, but must
   stay complete and correct. Read each edited proof as a hostile examiner.
   Check every number you add with a short Python computation (sympy, mpmath,
   numpy are installed). Your chapter's `review/volume10-rewrite/check_*.py`
   holds the existing number checks: run it at the end (from inside
   `review/volume10-rewrite/`), and if you change a printed number on purpose,
   update that check. Add checks for the new numbers you print.
6. **Portraits.** Do not add image files. Keep the existing `\portrait{...}`
   call. Where a portrait belongs, put one comment line
   `% PORTRAIT: <Name> — <one-line reason>` at the spot. The lead editor fills
   these from photos already in the repository or freely licensed sources.
7. Touch **only your assigned chapter file**, new figure files you create, and
   your chapter's `review/volume10-rewrite/check_*.py`. Do not edit `main.tex`,
   `common/`, other volumes, other chapters, the preface. Do not run any `git`
   command. Do not run `./build.sh`.

## What each chapter needs (targets, not quotas)

- **Opening in the Volume 1 manner.** Keep the epigraph block and a concrete
  opening (a small experiment the reader can do with a pencil: a computation,
  a picture, a puzzle). Then a short plain paragraph saying what the chapter
  needs and why, in the voice of `ch01-sums.tex` lines 7-19. History in one or
  two checked, dated sentences.
- **6 or more new figures** (TikZ), in `volume10-abstraction/figures/c0N-<name>.tex`,
  included with
  `\begin{figure}[ht]\centering\fig{c0N-<name>}\caption{...what to see...}\label{cN:fig:<name>}\end{figure}`.
  Commutative diagrams, lattices of ideals, Young diagrams, spectra drawn as
  lines of points, chain complexes as rows of boxes, data plots. Colours:
  `MidnightBlue`, `BrickRed`, `black`, `gray`, `white` and tints such as
  `MidnightBlue!15`. `font=\scriptsize` or `\small` labels; `thick` strokes.
  Look at the existing figures in `volume10-abstraction/figures/` for the
  pattern (tikz-cd is available). Data plots: compute the coordinates with
  Python and write them into the TikZ file. Captions say what to see. Refer to
  every figure in the text. Compile each new figure alone (repo root):
  `xelatex -interaction=nonstopmode -halt-on-error -output-directory=/tmp/<you> -jobname=<name> "\def\FIG{volume10-abstraction/figures/<name>}\input{tools/figure.tex}"`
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
  Chapter 11 hands over to Volume 11, *Randomness: Martingales, Limits and
  Ergodicity* (random transpositions shuffling a deck; the eigenvalues come
  from the characters of Chapter 10).
- **3 new exercises** (mix of ★ and ★★), each with hint and full solution.
- **Break up dense paragraphs.** One idea per sentence; one job per paragraph.
  Where a paragraph defines three things, split it and give each a small case.
- **Remove audit residue.** Say once, where it matters, that a result is quoted
  and where it is proved. Do not repeat it in the caption, the hint, the
  solution and the sources. Delete sentences that answer a reviewer.
- **Cross-volume references.** Keep every existing citation to Volumes 1-9
  (they are prerequisites and they resolve). Do not add new citations by number
  to Volumes 11-15; one light "a later volume" is enough where a preview helps.
  Never write "Volume 10" inside Volume 10.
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
`python3 review/volume10-v1-style/check_unit.py volume10-abstraction/chapters/<file>`
and your chapter's number check.
