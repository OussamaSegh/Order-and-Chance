# Volume 2 rewrite in the Volume 1 style: writer brief

The author asked for Volume 2, *The Integers*, to be rewritten to the standard
**and in the writing style of Volume 1, First Principles**, as was done for
Volumes 3-15. "Everything is modifiable: exercises, chapters, titles,
illustrations." Several writers work in parallel on different chapter files in
the same checkout; the lead editor merges, builds and opens the PR.

## What the review found (baseline at d5e779c, 6 December 2026)

Volume 2 is the shortest book in the series: 363 printed pages, against a series
average near 525 (Volume 13 is 572, Volume 1 about 480). The figures pass
(PR 443) already brought it to 85 figures and 98 `examplex`. What it lacks:

| | Volume 2 now | Volume 1 |
|---|---|---|
| Workshop section per chapter | 1 optional (Ch. 8); some short `Proof workshop` subsections | one per chapter |
| Chapter-end bridge `What this chapter prepares` | 0 (an `\emph{The next question.}` paragraph instead) | every chapter |
| Pause-and-think boxes | 3-5 per chapter | 2-4 per chapter |
| Portraits | 5 | 31 |
| Pages per chapter | about 30 | about 45 |

The mathematics is careful. The prose is correct but often compressed: long
paragraphs that stack a definition, a lemma and a remark; proofs that skip the
small case that makes them obvious; and sentences written for a reviewer
("Every reduction preserves the symbol with its accumulated sign", "does not
certify"). The book needs room to breathe: more computed examples, more
pictures, a real workshop and a bridge in every chapter, and exposition that
shows the small case before the general claim. **Target: each chapter grows by
about 8-12 printed pages (roughly 300-450 source lines), all of it substance.**

## Read first

1. `docs/WRITING-STYLE.md`, especially **Sound human** — mandatory.
2. `docs/agents/mathematician-writer.md`.
3. **The style model is Volume 1.** Before writing, read these passages of
   `volume1-first-principles/chapters/` and match their voice, sentence rhythm
   and apparatus:
   - `ch01-sums.tex` lines 1-40 (epigraph as a question, the concrete opening,
     a short plain map of what the chapter needs and why);
   - `ch02-counting.tex` lines 356-430 (`Workshop: remove the restriction by
     changing the objects` and `What this chapter prepares`);
   - `ch02-complex-roots.tex` lines 318-360 and 653-665 (workshop; bridge);
   - `ch09-probability.tex` lines 1-70 (how a subject is motivated before the
     definitions), and any two `examplex` and two `think` boxes there.
   What to copy: short declarative sentences, one idea each; a number or small
   case before every general claim; "you" when the reader should check
   something, "we" for shared work; history told in one or two dated, sourced
   sentences; no sentence that only announces structure; examples computed out
   in full.
4. Your assigned chapter file in `volume2-integers/chapters/`, completely, its
   figures in `volume2-integers/figures/`, and the chapter before and after it
   (to write the bridges).
5. `volume2-integers/main.tex` and `chapters/preface.tex` for the order.

## The shape of the book (printed chapter number <-> file)

Part I **The Arithmetic of Integers**
- 1 `ch01-divisibility.tex` — Divisibility and the Euclidean Algorithm
- 2 `ch02-primes.tex` — Primes
- 3 `ch03-congruences.tex` — Congruences
- 4 `ch04-arithmetic-functions.tex` — Arithmetic Functions

Part II **Patterns in Remainders**
- 5 `ch05-primitive-roots.tex` — Primitive Roots and the Multiplicative Group
- 6 `ch06-quadratic-reciprocity.tex` — Quadratic Residues and Reciprocity

Part III **Equations in Integers**
- 7 `ch07-sums-of-squares.tex` — Sums of Squares
- 8 `ch09-diophantine.tex` — Diophantine Equations
- 9 `ch08-continued-fractions.tex` — Continued Fractions and Pell's Equation
- 10 `ch10-gaussian-eisenstein.tex` — Gaussian and Eisenstein Integers

Part IV **The Hidden Structure**
- 11 `ch14-characters.tex` — Characters, Euler Products and the Sieve

The file names do not match the printed numbers from Chapter 8 on. Always use
the **printed number** in prose, or better `Chapter~\ref{ch:...}`. The tests in
`tools/test_volume2_chNN_*.py` use printed numbers (`ch08` = Diophantine).

## Freedom

Everything may change: exercises, chapter and section titles, illustrations,
order of exposition inside a section. Use that freedom. You may retitle the
chapter and its sections, redraw or replace weak figures (keep the `\label` of
any figure you replace, on the new figure), rewrite any exercise (keep its label
and its place in the list so its number survives), and reorganise prose inside
sections. The only fixed points are the numbers other volumes cite and the
phrases the tests pin, below.

## Hard rules (Volumes 3-15 cite Volume 2 by number, about 200 times)

1. **Numbered statements are frozen.** Every `theorem`, `proposition`, `lemma`,
   `corollary`, `definition`, `example` environment that exists today stays, in
   the same order within its file, with the same environment name and `\label`.
   You may improve wording, not the mathematical content of the statement.
   Do **not** add new numbered statements of those six kinds. Use the unnumbered
   forms `theoremx`, `propositionx`, `lemmax`, `corollaryx`, `definitionx`,
   `examplex`.
2. **Sections.** Existing numbered sections keep their order (titles may
   improve, but a section title pinned by a test stays verbatim). Add, just
   before `\section{Exercises}`, a new `\section{Workshop: <a question>}` and
   then an unnumbered `\section*{What this chapter prepares}`. The existing
   `\emph{The next question.}` paragraph moves into that bridge (rewrite it).
   Existing `\subsection*{Proof workshop: ...}` subsections stay where they are
   (tests pin them before the optional sections); the new Workshop is a
   different, larger thing.
3. **Exercises are appended.** Existing exercises (and `problem`s) keep order
   and labels. New exercises go at the end of the list, each with
   `\begin{hint}{label}` in Hints and `\begin{solution}{label}` in Solutions, in
   the same order, using `\idea` and `\writeup` like the existing ones.
4. **Every existing `\label` must still exist.** New labels are unique across the
   volume: prefix them with `c<printed chapter number>`, e.g. `c4:ex:twisted`,
   `c4:fig:staircase`, `c4:sec:workshop`. New figure files are
   `volume2-integers/figures/c04-<name>.tex` (two-digit **printed** number).
5. **Proofs** may be rewritten for clarity, but must stay complete and correct.
   Read each edited proof as a hostile examiner. Check every number you add with
   a short Python computation in `/tmp` (sympy, mpmath, numpy are installed).
6. **Tests.** `tools/test_volume2_*.py` and `tools/test_cross_volume_citations.py`
   pin many exact phrases, labels, figure contents and exercise keys in this
   volume. Run, from the repo root,
   `python3 -m pytest -q tools/test_volume2_*.py tools/test_cross_volume_citations.py`
   before you finish. Every failure that points at **your** file and comes from
   a phrase, environment or figure you changed: restore the pinned text (it
   records a reviewed correctness or dependency decision), or keep its meaning
   and tell me exactly which assertion you think should move and why. Ignore
   failures in `test_volume2_dependency_review.py` that are only line numbers or
   context hashes, and failures caused by other chapters: the lead editor
   refreshes those. Do not edit tests.
7. **Portraits.** Do not add image files. Keep every existing `\portrait{...}` /
   `\portraits{...}` call. Where a portrait belongs (a mathematician the chapter
   tells a story about), put one comment line
   `% PORTRAIT: <Name> — <one-line reason>` at the spot. The lead editor fills
   these from freely licensed sources.
8. Touch **only your assigned chapter file** and new figure files you create.
   Do not edit `main.tex`, `common/`, other volumes, other chapters, the
   preface, tests. Do not run any `git` command. Do not run `./build.sh`.

## Volume 2 specifics

- **`examplex` is unnumbered.** Never write `Example~\ref{...}` for one; give
  it a title and refer to it in words ("the worked example on 1001 above").
- **EPUB constraints.** Put accent arguments in braces (`\'{e}`, `\"{o}`, not
  `\'e`, `\"o`) in any new text; do not put `\qedhere` inside display math; a
  box title containing `[` or `]` must be wrapped in braces: `[{...}]`.
- **Unicode.** Never put Unicode math symbols (√, ∈, ≡) in LaTeX source.
- **Level.** Volume 2 is the second book: the reader knows Volume 1 (induction,
  sums, counting, complex numbers, polynomials, a little linear algebra and
  probability) and nothing of group theory beyond what Volume 1 and this book
  introduce. Keep every argument at that level.

## What each chapter needs (targets, not quotas)

- **Opening in the Volume 1 manner.** Keep the epigraph block and a concrete
  opening (a small experiment the reader can do with a pencil). Then a short
  plain paragraph saying what the chapter needs and why, in the voice of
  `ch01-sums.tex` lines 7-19. History in one or two checked, dated sentences.
- **5 or more new figures** (TikZ), in `volume2-integers/figures/c0N-<name>.tex`
  (or `c1N-` for Chapters 10-11), a bare `tikzpicture` with no preamble,
  included with
  `\begin{figure}[ht]\centering\fig{c0N-<name>}\caption{...what to see...}\label{cN:fig:<name>}\end{figure}`.
  Ideas: residue clocks, lattices and lattice points, divisor posets, sieve
  grids, Euclid's algorithm as a rectangle cut into squares, power tables mod p
  coloured by order, Legendre symbol sign rows, the Gauss lemma half-system,
  the Eisenstein lattice-point count, Farey/Stern-Brocot trees,
  continued-fraction staircases and Klein polygons, the Pell hyperbola with its
  unit orbit, descent ladders, Gaussian primes in the plane, data plots
  (pi(x) against x/log x, average of d(n), Mertens' sum, prime races mod 4).
  Colours: the names the existing figures use (`MidnightBlue`, `BrickRed`,
  `Goldenrod`, `ForestGreen`, `Plum`, `teal`, `Cyan`, `black`, `gray` and their
  `!NN` tints). `font=\small` or `\footnotesize`; `thick` strokes; no wider than
  about 12 cm. Data plots: compute the coordinates with Python and write them
  into the TikZ file with a `%` comment on line 1 saying it is generated.
  Captions say what to see. Refer to every figure in the text. Compile each new
  figure alone (repo root): `review/volume2-figures/compile_figure.sh <name>`
  and look at `/tmp/v2fig/<name>.png` with the Read tool. Fix overlaps and
  clipped labels. The wrapper knows `\N \Z \Q \R \C` only. If `xelatex` is not
  there yet (`command -v xelatex`), write the figures first and compile them at
  the end; it is being installed.
- **4 or more new worked examples** (`examplex`) with real numbers, computed out
  in full, placed *before* the general definition or theorem they illustrate.
- **2 or more new `think` boxes** where a reader should guess first; answer each
  in the text that follows.
- **Motivate before defining** at the chapter's key definitions and theorems:
  one small case, then the general statement.
- **One workshop section** `\section{Workshop: <a question>}`, 2-4 printed
  pages: a problem worked the way it is found (small cases, a failed attempt,
  the change of view, the clean argument), as in Volume 1. It may end with
  `\subsection*{Try it, then take a hint}` as Volume 1 does.
- **The bridge** `\section*{What this chapter prepares}`: two short paragraphs.
  The first says in plain words what the chapter built (name the two or three
  results that matter; do not list lemma numbers). The second names the one
  question the next chapter answers, concretely, with a number or object.
  Chapter 11 hands over to Volume 3, *Symmetry* (groups, from the symmetries of
  a square to Sylow; the groups `(Z/nZ)^x` of this book are its first examples).
- **3 or more new exercises** (mix of one and two stars), each with hint and full
  solution.
- **Break up dense paragraphs.** One idea per sentence; one job per paragraph.
  Where a paragraph defines three things, split it and give each a small case.
- **Remove audit residue.** Say once, where it matters, that a result is quoted
  and where it is proved. Delete sentences that answer a reviewer.
- **Cross-volume references.** Keep every existing citation to other volumes
  unless it is wrong. Never write "Volume 2" inside Volume 2.
- **Voice pass** at the end: read it against the Volume 1 passages above. Short
  sentences, concrete, no filler (*delve, robust, comprehensive, seamless,
  leverage, landscape, journey, pivotal, crucial, realm, underscore, intricate,
  "it is important to note"*), no "In this section we will". Do not mention
  notebooks, earlier editions or reviews.
- Keep "Sources and further reading"; add any source you use. Check any
  historical claim you add (date, place, paper) before you write it.

## Report back

Keep the report short. Reply with: new figures (file + one-line content); new
examplex/think/workshop/exercise labels; any statement whose wording you
changed; any mathematical concern you found in the original (with location) and
what you did; portraits requested; test assertions you think should move. Before
replying, run from the repo root and include the output of
`python3 review/volume2-v1-style/check_unit.py volume2-integers/chapters/<file>`
and the last lines of the pytest run above.

## Loop 2: fresh hostile review (after PR 465)

You did not write these chapters. Read each assigned chapter top to bottom as a
hostile examiner and a first-time reader of Volume 2, then fix what you find in
place. Priorities, in order:

1. **Mathematics.** Recompute every number, table and figure coordinate in the
   new material (workshops, examplex, think answers, new exercises, captions)
   with Python in `/tmp`. Check every proof step, every hint against its
   solution, every "Try it" answer. Fix errors; report each one.
2. **Figures.** Compile each `cNN-*` figure (xelatex command in the brief),
   look at the PNG, check it matches the text and caption, fix overlaps.
3. **Flow.** The new material was inserted by different writers into older
   text: remove repetition between the opening, the workshop and the bridge;
   make each bridge name the next chapter's actual first question; make sure a
   worked example comes before the claim it illustrates; no forward use of a
   result as a premise.
4. **Voice.** Volume 1 voice (short declarative sentences, a number before a
   claim). Delete leftovers written for a reviewer, filler, and any sentence
   that only announces structure.

All hard rules above still apply (frozen numbered statements, labels, order of
exercises, test pins, no git, touch only your chapter files and their figures).
Do not add new exercises in this loop; small new examplex or figures only where
a real gap exists. Report: errors found and fixed (location, what), other
changes in one line each, check_unit output, pytest tail.
