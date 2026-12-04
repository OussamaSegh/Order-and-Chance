# Volume 6 complete rewrite: writer brief

The author asked for Volume 6, *Crossroads*, to be rewritten entirely, to the
standard **and in the writing style of Volume 1, First Principles**. Several
writers work in parallel on different chapter files in the same checkout; the
lead editor merges, builds and opens one PR. The editorial review behind this
brief found: strong concrete openings; only 2 worked examples (Volume 1 has 63);
48 figures (Volume 1 has 119); no workshops; one think box per chapter; chapter
bridges that read as inventories of theorem numbers; and many defensive
"not proved in this chapter / quoted here / not a theorem of this chapter"
sentences written for a reviewer, not a reader.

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
4. Your assigned chapter file(s) in `volume6-crossroads/chapters/`, completely.
5. `volume6-crossroads/main.tex` and `chapters/preface.tex` for the book's order.

## The shape of the book (unchanged except Chapter 13)

- Part I **Counting Primes**: 1 Mertens's Theorems, 2 Arithmetic Functions on
  Average, 3 Dirichlet Characters and L-Functions, 4 Dirichlet's Theorem,
  5 The Prime Number Theorem.
- Part II **Zeros and Explicit Formulas**: 6 The Zeros of zeta, 7 The Explicit
  Formula and the Riemann Hypothesis.
- Part III **Sieves and Randomness**: 8 Sieves, 9 The Erdős-Kac Theorem,
  10 Random Models of the Primes, 11 Exponential Sums, 12 A Taste of Modular Forms.
- Part IV **Problems Across the Book**: 13 (the 43 former closing problems of
  Chapter 12, moved by the lead editor; the lead editor handles this chapter).

Chapter 12 now ends at its own six exercises. Do not refer to "closing problems
after this chapter's exercises"; refer to Chapter~\ref{ch:problems} if needed.

## Freedom

The author says everything in this volume may change: exercises, chapter and
section titles, illustrations, order of exposition. Use that freedom. You may
retitle the chapter and its sections, redraw or replace weak figures (keep the
`\label` of any figure you replace, on the new figure), rewrite any exercise
(keep its label and its place in the list so its number survives), and
reorganise the prose inside sections. The only fixed points are the numbers
other volumes cite, listed below.

## Hard rules (other volumes cite Volume 6 by number)

1. **Numbered statements are frozen.** Every `theorem`, `proposition`, `lemma`,
   `corollary`, `definition`, `example` environment that exists today stays, in
   the same order within its file, with the same environment name and `\label`.
   You may improve wording, not the mathematical content of the statement.
   Do **not** add new numbered statements of those six kinds. Use the unnumbered
   forms `theoremx`, `propositionx`, `lemmax`, `corollaryx`, `definitionx`,
   `examplex`.
2. **Sections.** Existing numbered content sections keep their order (titles may improve).
   The section `What we proved, and what comes next` (or Chapter 1's
   `Three sums, and the question they leave open`) is **replaced** by the
   Volume 1 pattern: a new `\section{Workshop: <a question>}` and then an
   unnumbered `\section*{What this chapter prepares}`, both just before
   `\section{Exercises}`. (No other volume cites Volume 6 by section number.)
3. **Exercises are appended.** Existing exercises keep order and labels. New
   exercises go at the end of the list, each with `\begin{hint}{label}` in Hints
   and `\begin{solution}{label}` in Solutions, in the same order, using `\idea`
   (How to find it) and `\writeup` (Write-up) like the existing ones.
4. **Every existing `\label` must still exist.** New labels are unique across the
   volume: prefix them with your chapter stem, e.g. `ch04:ex:fivemod`,
   `fig:ch04-filter`.
5. **Proofs** may be rewritten for clarity and to remove repetition, but must
   stay complete and correct. Read each edited proof as a hostile examiner.
   Check every number you add with a short Python computation (sympy/mpmath/
   numpy are installed). `review/volume6-rewrite/check_<stem>.py` holds the
   existing number checks for your chapter: run it at the end, and if you
   change a printed number on purpose, update that check to match.
6. **Portraits.** Do not add image files. Where a new portrait belongs, put a
   single comment line `% PORTRAIT: <Name> — <one-line reason>`. Keep the
   existing `\portrait{...}` calls.
7. Touch **only your assigned files** plus new figure files you create and the
   matching `review/volume6-rewrite/check_<stem>.py`. Do not edit `main.tex`,
   `common/`, other volumes, other chapters, the preface, index or sources. Do
   not run any `git` command. Do not run `./build.sh`.

## What each chapter needs (targets, not quotas)

- **Opening in the Volume 1 manner.** Keep the epigraph block and the existing
  concrete opening if it is good (most are). Then a short plain paragraph saying
  what the chapter needs and why, in the voice of `ch01-sums.tex` lines 7-19.
  Cut opening sentences that defend the text ("None of the proofs below uses
  that reading", "this chapter does not treat the letter as a theorem").
- **4 or more new figures** (TikZ), in
  `volume6-crossroads/figures/<stem>-<name>.tex`, included with
  `\begin{figure}[ht]\centering\fig{<stem>-<name>}\caption{...what to see...}\label{fig:<stem>-<name>}\end{figure}`.
  Colours: `MidnightBlue`, `BrickRed`, `black`, `gray`, `white` and tints such as
  `MidnightBlue!15`. `font=\scriptsize` or `\small` labels; `thick` strokes.
  Data plots: compute the coordinates with Python and write them into the TikZ
  file (see existing figures in that folder for the pattern). Captions say what
  to see. Refer to every figure in the text. Compile each new figure alone
  (repo root):
  `xelatex -interaction=nonstopmode -halt-on-error -output-directory=/tmp/<you> -jobname=<name> "\def\FIG{volume6-crossroads/figures/<name>}\input{tools/figure.tex}"`
  then `pdftoppm -r 110 -png /tmp/<you>/<name>.pdf /tmp/<you>/<name>` and look at
  the PNG with the Read tool. Fix overlaps and clipped labels. The wrapper knows
  `\N \Z \Q \R \C` only: write other macros out in figures. If `xelatex` is not
  installed yet when you start, write the figures and come back to compile them
  at the end; it is being installed.
- **4 or more new worked examples** (`examplex`) with real numbers, computed out
  in full, placed before the general theorem they illustrate.
- **2 or more new `think` boxes** (Pause and think) where a reader should guess
  first; answer each in the text that follows.
- **Motivate before defining** at the chapter's key definitions and theorems.
- **One workshop section** `\section{Workshop: <a question>}`: a problem worked
  the way it is found (small cases, a failed attempt, the change of view, the
  clean argument), as in Volume 1. It may end with a `\subsection*{Try it, then
  take a hint}` as Volume 1 does.
- **The bridge** `\section*{What this chapter prepares}`: two short paragraphs.
  The first says in plain words what the chapter built (name the two or three
  results that matter; do not list every lemma number). The second names the
  one question the next chapter answers, concretely, with a number or object.
  Model: `volume1-first-principles/chapters/ch04-inequalities.tex` line 705.
  Chapter 12 hands over to Chapter 13's problems and to the volumes beyond.
- **3 new exercises** (mix of ★ and ★★), each with hint and full solution.
- **Remove audit residue.** Say once, where it matters, that a result is quoted
  and where it is proved. Do not repeat it in the caption, the hint, the
  solution and the sources. Delete sentences that answer a reviewer.
- **Notation.** In Chapter 2 keep `\tau` for the divisor function, but you need
  not apologise for it twice. In Chapter 12 the upper half-plane variable is
  `\tau`; leave the one sentence that separates it from Ramanujan's function.
- **Cross-volume references.** Keep every existing citation to Volumes 1-5
  (they are prerequisites and they resolve). Do not add new citations to
  Volumes 7-15; one light "a later volume" is enough where a preview helps.
  Never write "Volume 6" inside Volume 6.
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
what you did; a list of removed labels (should be none). Before replying, run
from the repo root and include the output of:
`python3 review/volume6-complete-rewrite/check_unit.py <your files>`
and `python3 review/volume6-rewrite/check_<stem>.py` for each chapter.
