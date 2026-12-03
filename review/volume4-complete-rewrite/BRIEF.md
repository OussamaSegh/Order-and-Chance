# Volume 4 complete rewrite: writer brief

The author asked for Volume 4, *Chance: The Logic of Uncertainty*, to be rewritten
completely, in **the same writing style as Volume 1, *First Principles***, and said that
everything may change: exercises, chapters, titles, illustrations. Several writers
work in parallel on different files in the same checkout; the lead editor merges,
builds and opens one PR. The editorial review that motivates this rewrite is
summarised at the end of this file.

## Read first

1. `docs/WRITING-STYLE.md` (the house voice, including **Sound human**) — mandatory.
2. `docs/agents/mathematician-writer.md`.
3. **The style model: Volume 1.** Before you write a line, read in
   `volume1-first-principles/chapters/`:
   - `ch01-sums.tex`: the whole opening (epigraph to the first `\section`), the section
     `Workshop: a pattern is a suspect, not a verdict`, and `What this chapter prepares`;
   - `ch09-probability.tex` (printed Chapter 10, *First Probability*): its opening, one
     full section of your choice, and its closing. This is the chapter your reader has
     just finished, so match its voice exactly and reuse its examples where they help.
   Copy the *voice*: short declarative sentences, one idea each; a concrete number or
   picture before every abstraction; "you" when the reader should check something;
   questions the reader can try before the answer; wonder without cheerleading.
4. Your assigned chapter file(s) in `volume4-chance/chapters/`, completely.
5. `volume4-chance/main.tex` for the order of the book.

## What Volume 1's voice looks like (excerpts)

Opening of Volume 1, Chapter 1:

> Here is the sentence. For every integer $n\ge1$, $1^3+\dots+n^3=(1+\dots+n)^2$.
> The first four cases are easy to compute by hand. For $n=1$ both sides are $1$.
> For $n=2$, the left side is $1+8=9$ and the right side is $3^2$. [...] The pattern
> is real for these four numbers. The sentence claims every larger $n$ as well.

Workshop:

> The sequence $1,2,4,8,16$ looks like the powers of two. It is also the start of
> many other rules. A finite list cannot say which rule comes next. Five correct
> values are an alibi. They are not a verdict.

Closing (`\section*{What this chapter prepares}`):

> The sentence "for every positive integer $n$" now has a method behind it. [...]
> The binomial coefficient has a second job, and the next chapter takes it up. It
> counts. The question changes from "what is the sum?" to "how many objects are there?"

Note what is absent: no "In this section we will", no defensive sentences aimed at a
reviewer, no lists of what is *not* used.

## The book's order (unchanged)

Part I *The Language of Chance*: 1 counting/probability spaces (`ch01-counting`),
2 random variables (`ch02-discrete`), 3 generating functions (`ch03-generating`).
Part II *The Laws of Uncertainty*: 4 concentration (`ch04-inequalities`),
5 continuous chance (`ch05-continuous` + `ch05-geometric`), 6 the bell curve (`ch06-clt`),
7 entropy (`ch07-entropy`).
Part III *Chance in Motion*: 8 random walks (`ch07-walks`), 9 Markov chains (`ch08-markov`),
10 the Poisson clock (`ch09-poisson`), 11 martingales (`ch10-martingales`),
12 Brownian motion (`ch11-brownian`).
Part IV *Chance Reveals Structure*: 13 the probabilistic method (`ch12-method`),
14 random graphs (`ch14-graphs`). Appendix A (was lettered B): extremal problems and
Ramsey theory (`extremal`). The lead editor writes the preface, a Field Guide to
Chance, an afterword, jacket copy, index and portraits.

Chapter numbers are printed numbers. File names carry old numbers; ignore that.

## Hard rules (about 120 citations in Volumes 5–15 cite Volume 4 by number)

You may change chapter titles, section titles, all prose, all proofs' wording, all
figures and captions, and exercise wording. To keep those citations valid:

1. **Numbered statements keep their place.** Every `theorem`, `proposition`, `lemma`,
   `corollary`, `definition`, `example` environment that exists today stays, in the
   same order within its file, with the same environment name and the same `\label`.
   Improve the wording freely; keep the mathematical content of the statement.
   Do **not** add new numbered statements of those six kinds. Use the unnumbered
   forms `theoremx`, `propositionx`, `lemmax`, `corollaryx`, `definitionx`, `examplex`.
2. **Numbered sections keep their count and order** (section titles may change).
   New sections (the workshop) go after the last existing content section and before
   `\section{Exercises}`. Subsections and unnumbered headings are free.
3. **Exercises: keep the existing ones in order with their labels; append new ones.**
   You may rewrite an existing exercise's wording, hint and solution, but these
   exercises are cited by number elsewhere and must keep their mathematical task:
   1.1, 5.7, 6.1, 6.4, 6.8, 8.8, 9.8, 12.3, 13.4 (printed numbers). New exercises
   go at the end of the list, each with `\begin{hint}{label}` and
   `\begin{solution}{label}` in the same order, using `\idea` (How to find it) and
   `\writeup` (Write-up) like the existing ones. Grade with the existing star syntax.
4. **Every existing `\label` must still exist.** New labels must be unique across the
   volume: prefix them `c<NN>:` with the printed chapter number (`c09:ex:shuttle`,
   `c12:sec:workshop`); appendix `cA:`.
5. **Proofs** may be rewritten for clarity, but must stay complete and correct. Read
   each edited proof as a hostile examiner. The book's promise stands: every step in a
   proof is proved in this volume or in Volume 1.
6. **No portraits.** Where a portrait belongs, put one comment line
   `% PORTRAIT: <Name> — <one-line reason>` and nothing else. The lead adds them.
7. Touch **only your assigned files** plus figure files you create or reuse. Do not
   edit `main.tex`, `common/`, `tools/`, other volumes, or other chapters. Do not run
   any `git` command. Do not run `./build.sh`.

## What each chapter needs (targets, not quotas)

- **A concrete opening** before the first definition: a small experiment worked by
  hand, a picture, or a question with a number in it, as in Volume 1. Keep the
  epigraph form (`\begin{center}\itshape ... \end{center}`). Do not open with a list of
  Volume 1 chapter numbers; one light back-reference is plenty.
- **4 or more new figures**, and reuse the unused figures assigned to you where they
  still fit (check them against the current text; fix or drop them). New figures go
  in `volume4-chance/figures/c<NN>-<name>.tex`, included with
  `\begin{figure}[ht]\centering\fig{c<NN>-<name>}\caption{...}\label{fig:c<NN>-<name>}\end{figure}`.
  Colours: `MidnightBlue`, `BrickRed`, `black`, `gray`, `white` and tints
  (`MidnightBlue!15`); the palette maps them to the book's charcoal and rust. Use
  `font=\footnotesize` labels and `thick` strokes. Captions say what to see, in one or
  two sentences; do not add "this is not sampled data / not a proof" disclaimers.
  Refer to every figure in the text. Compile each figure alone (repo root) once TeX is
  available (`command -v xelatex`):
  `xelatex -interaction=nonstopmode -halt-on-error -output-directory=/tmp/<you> -jobname=<name> "\def\FIG{volume4-chance/figures/<name>}\input{tools/figure.tex}"`
  then `pdftoppm -r 110 -png` and look at the PNG with the Read tool. Fix overlaps.
  Inside figures write `\mathbb E`, `\mathbb P` etc. explicitly (only `\N \Z \Q \R \C`
  are defined there). If `xelatex` is not installed yet, write carefully and say so.
- **4 or more new worked examples** (`examplex`) with real numbers, especially before
  each main theorem.
- **2 or 3 `think` boxes** (Pause and think) where the reader should guess first.
- **One `beauty` box** (Why this is beautiful) where a result earns it.
- **Motivate before stating.** No section may open directly on a theorem or
  definition; give the question first.
- **One workshop section**: `\section{Workshop: <a question>}` before Exercises — a
  problem worked the way it is found: small cases, a failed attempt, the change of
  view, then the clean argument (Volume 1 style). A `\subsection*{Try it, then take a
  hint}` mission, as in Volume 1, is welcome.
- **A closing bridge**: `\section*{What this chapter prepares}` after the workshop
  and before `\section{Exercises}`, two or three short paragraphs: what the chapter
  built, and the one concrete question the next chapter answers.
- **3 or more new exercises** (★ and ★★), each with hint and full solution.
- **Cut the review residue.** The old text is full of sentences that defend it to an
  auditor: "It is not an extra assumption." "This is not an informal exchange…",
  "X is proved in Volume 11 and is not used here", "the proof above is the one that
  citation points to", captions that say what a picture is *not*. Remove them unless
  a reader genuinely needs the warning; then say it once, positively.
- **Forward references**: prefer Volumes 1–3 (published). Avoid naming Volumes 5–15;
  where a preview truly helps, say "a later volume" once. Volume 3 (*Symmetry*) may be
  cited for context (it is published): its afterword diagonalises the two-state chain,
  its Appendix A proves Perron–Frobenius and treats Markov chains and PageRank, its
  Chapter 4 is the symmetric group. Context only: no proof step may depend on it.
- **Voice pass** at the end: read aloud; short sentences; no filler (*delve, robust,
  comprehensive, seamless, leverage, landscape, journey, pivotal, crucial, realm,
  underscore, "it is important to note", "in this section we"*). Do not mention
  notebooks, earlier editions, reviews or reviewers.
- Keep `Sources and further reading`. Check any historical claim you add
  (dates, attributions); if unsure, leave it out.

## Report back

Reply with: files changed/created; new figures (file + one-line content) and which
unused figures you reused or dropped; counts of new examplex/think/beauty/exercises;
any statement whose wording you changed; any mathematical concern you found in the
original (location) and what you did; portraits requested; and the output of
`python3 review/volume4-complete-rewrite/check_unit.py <your chapter files>` (must PASS).

## The review, in brief

Against Volume 1 (119 figures, 63 worked examples, 31 portraits, 39 Pause-and-think,
workshops in 12 chapters, a field guide), Volume 4 had 42 figures, 19 worked examples,
no portraits, 4 Pause-and-think (none after Chapter 3), no workshops, no beauty boxes,
45 "It is not…" sentences, and six sections opening directly on a theorem
(Arrival times, Thinning…, Martingales and stopping, Square-summable martingales,
ABRACADABRA, Scaling/variation/reflection). Parts III–IV had 3 worked examples in all.
Chapter 5 ended on Volume 9, Chapter 12 on Volume 12, Chapter 14 on a caveat.
