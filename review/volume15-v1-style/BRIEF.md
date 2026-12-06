# Volume 15 rewrite to the Volume 1 standard: writer brief

The author asked for Volume 15, *Order and Chance*, to be reviewed and rewritten
entirely, to the standard **and in the writing style of Volume 1, First
Principles**. Several writers work in parallel on different chapter files in the
same checkout; the lead editor merges, builds and opens one PR. This follows the
Volume 7–10 rewrites (see `review/volume7-complete-rewrite/BRIEF.md`,
`review/volume10-v1-style/BRIEF.md`).

Starting point: main at `8b29831`. The editorial review behind this brief found:
the mathematics is careful, and much of it is proved; but the prose is
compressed and written like a ledger. Openings often state what the chapter
files and where ("Cramér's model is defined in Chapter 2; the distribution of
ω(n) is proved in Chapter 3 ...") instead of showing a computation. Whole
volume: 54 figures (Volume 1 has 119), **9 `examplex`** (Volume 1 has 63),
16 think boxes, **no portraits** (Volume 1 has 31), one workshop, no
`What this chapter prepares` bridges (each chapter ends with `What we proved,
and what comes next`). Many sentences are written for a reviewer, not a reader
("is not proved again here", "A computation that agrees with a conjecture is a
computation", "the hypothesis is in the heading"). Odd metaphors ("This floor is
the section through the building") should go.

## Units, files and printed chapter numbers

Several chapters pull in section files (`ra-*.tex`, `moments-zeta.tex`) with
`\input`. A unit is the chapter file plus the section files it inputs.

| Unit | Files | Printed chapter | Number check (`review/volume15-rewrite/`) |
| --- | --- | --- | --- |
| 1 | `ch01-integers.tex`, `ra-anatomy.tex` | 1 Order and chance in the integers | `check_ch01_integers.py` |
| 2 | `ch02-cramer.tex`, `ra-largemoduli.tex`, `ra-gaps.tex` | 2 Models of the primes | `check_ch02_models.py` |
| 3 | `ch03-divisors.tex`, `ra-additive.tex`, `ra-selbergdelange.tex`, `ra-erdoskac.tex` | 3 Independent prime divisors | `check_ch03_divisors.py` |
| 4 | `ch04-multiplicative.tex`, `ra-randommult.tex`, `ra-polynomials.tex` | 4 Random multiplicative functions | `check_ch04_multiplicative.py` |
| 5 | `ch05-short.tex` | 5 Primes in short intervals | `check_ch05_short.py` |
| 6 | `ch06-sieves.tex` | 6 Sieves as probability | `check_ch06_sieves.py` |
| 7 | `ch07-classgroups.tex`, `ra-cohenlenstra.tex`, `ra-symmoments.tex` | 7 Random groups in arithmetic | `check_ch07_classgroups.py` |
| 8 | `ch08-ranks.tex` | 8 Ranks of elliptic curves | `check_ch08_ranks.py` |
| 9 | `ch09-gue.tex`, `moments-zeta.tex` | 9 Random matrices and the zeros of zeta | `check_ch09_gue.py` |
| 10 | `ch10-moments.tex`, `ra-moments.tex` | 10 Moments of L-functions | `check_ch10_moments.py` |
| 11 | `ch11-values.tex`, `ra-bohrjessen.tex`, `ra-selberg.tex` | 11 Value distribution | `check_ch11_values.py` |
| 12 | `ch12-pseudorandom.tex` | 12 Pseudorandomness | `check_ch12_pseudorandom.py` |
| 13 | `ch13-bias.tex`, `ra-bias.tex` | 13 When order wins | `check_ch13_bias.py` |
| 14 | `ch14-meeting.tex` | 14 The meeting (the Research Workshop; last chapter of the series) | `check_ch14_meeting.py` |

Use `\ref{ch:...}` for chapter references, never a typed number. Run the
number check from inside `review/volume15-rewrite/` (`cd review/volume15-rewrite && python3 check_chNN_*.py`).

## Read first

1. `docs/WRITING-STYLE.md`, especially **Sound human**: mandatory.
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
   Also read one finished rewrite at a research level close to this one:
   `volume10-abstraction/chapters/ch05-dedekind.tex` or
   `volume7-spaces/chapters/ch10-radon.tex`.
4. Your unit's files in `volume15-order-and-chance/chapters/`, completely.
5. `volume15-order-and-chance/main.tex` and `chapters/preface.tex` for the
   book's order.

## Freedom

The author says everything in this volume may change: exercises, chapter and
section titles, illustrations, order of exposition. Use that freedom. You may
retitle the chapter and its sections, redraw or replace weak figures (keep the
`\label` of any figure you replace, on the new figure), rewrite any exercise
(keep its label and its place in the list so its number survives), and
reorganise the prose inside sections. The fixed points are the chapter order
(other volumes cite "Volume 15, Chapter N") and the numbered statements that
other chapters of this volume cite.

## Hard rules

1. **Numbered statements are frozen.** Every `theorem`, `proposition`, `lemma`,
   `corollary`, `definition`, `example` environment that exists today stays, in
   the same order within its file, with the same environment name and `\label`.
   You may improve wording, not the mathematical content of the statement.
   Do **not** add new numbered statements of those six kinds. Use the unnumbered
   forms `theoremx`, `propositionx`, `lemmax`, `corollaryx`, `definitionx`,
   `examplex`. Conjecture environments may be reworded but keep their labels.
2. **Sections.** Existing numbered content sections keep their order (titles may
   improve). The closing section `What we proved, and what comes next` is
   **replaced** by the Volume 1 pattern: a new `\section{Workshop: <a question>}`
   and then an unnumbered `\section*{What this chapter prepares}`, both placed
   just before `\section{Exercises}`. If a label sits on the old closing
   section, keep it on the new bridge. Where a unit's exercises live in a
   section file, put the workshop and bridge there, before its Exercises.
3. **Exercises are appended.** Existing exercises keep order and labels. New
   ones go at the end of the list, each with `\begin{hint}{label}` in Hints and
   `\begin{solution}{label}` in Solutions, in the same order, in the format the
   existing ones use.
4. **Every existing `\label` must still exist.** New labels are unique across
   the volume: prefix them with your chapter number, e.g. `c05:ex:pairs`,
   `fig:v15c05-pairs`.
5. **Proofs** may be rewritten for clarity and to remove repetition, but must
   stay complete and correct. Read each edited proof as a hostile examiner.
   Check every number you add with a short Python computation (sympy, mpmath,
   numpy are installed). Run your unit's number check at the end; if you change
   a printed number on purpose, update that check to match, and add checks for
   the new numbers you print. A conjecture stays labelled as one; never present
   a quoted or conditional result as proved.
6. **Portraits.** Do not add or download image files. You may add
   `\portrait{<name>}{<caption>}` for a file that already exists in some
   volume's `photos/` folder (the lead editor copies it into
   `volume15-order-and-chance/photos/`). Names available and likely useful here:
   `erdos kac selberg chebyshev mertens brun hardy ramanujan riemann vinogradov
   mangoldt dirichlet gauss poisson kolmogorov levy renyi polya vallee-poussin
   hadamard markov lyapunov weyl wiener hecke galois frobenius euler dedekind
   kronecker minkowski`. Copy the caption wording from that volume's
   `\portrait` call (`grep -rn 'portrait{selberg' volume*/chapters`). Each
   person gets one portrait in the whole volume; the unit that owns their
   central result takes it (Selberg: Ch 11; Erdős and Kac: Ch 3; Brun: Ch 6;
   Chebyshev: Ch 13; Hardy and Ramanujan: Ch 1 or Ch 5 as fits; Riemann: Ch 9).
   For anyone else (Cramér, Dickman, Buchstab, Kubilius, Montgomery, Dyson,
   Gallagher, Bohr, Jessen, ...), put a single comment line
   `% PORTRAIT: <Name> — <one-line reason>` where the portrait belongs; the
   editor fetches it. No portraits of living people.
7. Touch **only your unit's files** plus new figure files you create and your
   unit's `review/volume15-rewrite/check_<...>.py`. Do not edit `main.tex`,
   `common/`, other volumes, other chapters or the preface. Do not run any
   `git` command. Do not run `./build.sh`.

## What each chapter needs (targets, not quotas)

- **Opening in the Volume 1 manner.** Keep (or write) an epigraph block that is
  a question, and open with something concrete the reader can compute: a
  count of primes in a window, the divisors of a specific integer, a class
  group of a small discriminant, a value of a character sum. Then a short plain
  paragraph saying what the chapter needs and why, in the voice of
  `ch01-sums.tex` lines 7-19. Cut opening paragraphs that only file statements
  ("X is Chapter n, Y is Volume m and is not proved again here"); say where a
  quoted result is proved once, at the point of use.
- **5 or more new figures** (TikZ), in
  `volume15-order-and-chance/figures/v15cNN-<name>.tex` (NN = printed chapter
  number, two digits; do not overwrite an existing file), included with
  `\begin{figure}[ht]\centering\fig{v15cNN-<name>}\caption{...what to see...}\label{fig:v15cNN-<name>}\end{figure}`.
  Look at existing figures in that folder for the pattern. Colours:
  `MidnightBlue`, `BrickRed`, `black`, `gray`, `white` and tints such as
  `MidnightBlue!15`. Flat fills only (no `ball color`, shading or opacity: they
  fail the print check). `font=\scriptsize` or `\small` labels; `thick`
  strokes. Data plots: compute coordinates with Python (keep each plot to a few
  hundred points at most) and write them into the TikZ file. Captions say what
  to see. Refer to every figure in the text. Compile each new figure alone
  (repo root):
  `xelatex -interaction=nonstopmode -halt-on-error -output-directory=/tmp/<you> -jobname=<name> "\def\FIG{volume15-order-and-chance/figures/<name>}\input{tools/figure.tex}"`
  then `pdftoppm -r 110 -png /tmp/<you>/<name>.pdf /tmp/<you>/<name>` and look
  at the PNG with the Read tool. Fix overlaps and clipped labels. The wrapper
  knows `\N \Z \Q \R \C` only: write other macros out in figures. Keep figures
  at most `\textwidth` (the page is 7 x 10 in).
- **5 or more new worked examples** (`examplex`) with real numbers, computed
  out in full, placed before the general theorem they illustrate. In this
  volume a worked example is usually a specific count checked by hand or by a
  short computation: ω(n) for the integers in a window, Ψ(x,y) for small x,
  the singular series 𝔖({0,2}) to four digits, a Selberg sieve weight for
  z = 5, the 3-part of the class groups of the first few imaginary quadratic
  fields, a 2-Selmer rank by hand, the pair correlation of ten zeros,
  the second moment of a character sum mod 7, the race between primes 3 and 1
  mod 4 up to 100. Keep each `examplex` under about two-thirds of a page: the
  box cannot break across pages, so split a long one into two.
  `examplex` is unnumbered: never write "Example~\ref{...}" for one; refer to
  it in words ("the example above") or put a `\label` on the nearest section.
- **2 or more new `think` boxes** (Pause and think) where a reader should
  guess first; answer each in the text that follows.
- **Motivate before defining** at the chapter's key definitions (singular
  series, Kubilius model, Steinhaus function, sieve dimension, Cohen–Lenstra
  measure, Selmer group, form factor, Gowers norm, logarithmic density): one
  concrete problem that the definition solves, before the definition.
- **One workshop section** `\section{Workshop: <a question>}`: a problem worked
  the way it is found (small cases, a failed attempt, the change of view, the
  clean argument), as in Volume 1. It may end with a
  `\subsection*{Try it, then take a hint}` as Volume 1 does.
- **The bridge** `\section*{What this chapter prepares}`: two short paragraphs.
  The first says in plain words what the chapter built (name the two or three
  results that matter; do not list every lemma number). The second names the
  one question the next chapter answers, concretely, with a number or object.
  Model: `volume1-first-principles/chapters/ch04-inequalities.tex` line 705.
  Chapter 14 is the last chapter of the whole series: its bridge looks back
  over the fifteen volumes and names the open questions the reader can take up.
- **3 new exercises** (mix of ★ and ★★), each with hint and full solution.
- **Remove audit residue.** Say once, where it matters, that a result is quoted
  and where it is proved. Do not repeat it in the caption, the hint, the
  solution and the sources. Delete sentences that answer a reviewer.
- **Cross-volume references.** Keep every existing citation to Volumes 1–14
  (they resolve) unless you rewrite the passage, and then keep the citation's
  target. A new citation must name a statement you have checked exists with
  that number in that volume (`grep` it). Never write "Volume 15" inside
  Volume 15; write "this volume" or "Chapter~\ref{...}".
- **Voice pass** at the end: read it aloud in your head against the Volume 1
  passages above. Short sentences, concrete, no filler (*delve, robust,
  comprehensive, seamless, leverage, landscape, journey, pivotal, crucial,
  realm, underscore, intricate, "it is important to note"*), no "In this
  section we will". Do not mention notebooks, earlier editions or reviews.
- Keep "Sources and further reading"; add any source you use. Check any
  historical claim you add (date, place, paper) before you write it; if you
  cannot check it, leave it out.
- **EPUB-safe LaTeX.** Braced accent arguments (`\mathring{\Q}`, `\hat{\C}`,
  `\tilde{\chi}`, never `\hat\C`); no `\qedhere` inside display math.

## Report back

Reply with: files changed/created; new figures (file + one-line content); new
examplex/think/workshop/exercise labels; any statement whose wording you
changed; any mathematical concern you found in the original (with location)
and what you did; portraits added or requested; a list of removed labels
(should be none). Before replying, run from the repo root and include the
output of `python3 review/volume15-v1-style/check_unit.py <your files>` and
your unit's number check.
