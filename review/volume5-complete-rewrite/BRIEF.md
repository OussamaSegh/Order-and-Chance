# Volume 5 complete rewrite: writer brief

The author asked for Volume 5, *Calculation*, to be rewritten entirely, in exactly the
writing style of Volume 1, *First Principles*, and brought up to Volume 1's standard.
Everything may change: prose, proofs, titles, figures, exercises. The only limits are
the numbering rules below, because Volumes 6–15 cite Volume 5 by theorem number
more than 300 times. Several writers work in parallel on different files in the same
checkout; the lead editor merges, builds and opens one PR.

The editorial review this rewrite answers is summarised at the end of this brief.

## Read first

1. `docs/WRITING-STYLE.md` (the house voice, including **Sound human**) — mandatory.
2. `docs/agents/mathematician-writer.md`.
3. **The style model: Volume 1.** Read, in `volume1-first-principles/chapters/`:
   - `ch01-sums.tex` completely (opening, sections, its workshop
     `Workshop: a pattern is a suspect, not a verdict`, and `What this chapter prepares`);
   - the opening and the workshop of `ch02-complex-roots.tex`
     (`Workshop: a turn is not a place`) and of `ch04-inequalities.tex`;
   - the end of `ch09-probability.tex`.
   Match its voice exactly: short declarative sentences, one idea each; a concrete
   number or picture before every definition; "you" when the reader should check
   something; history told in two or three plain sentences with dates; no
   summary-voice abstractions ("these tools reveal…"); proofs that say why each step
   is taken. Read your chapter against a Volume 1 chapter paragraph by paragraph
   before you finish.
4. Your assigned chapter file(s) in `volume5-calculation/chapters/`, completely.
5. `volume5-calculation/main.tex` for the order of the book.

## The shape of the book

Chapter order and numbering stay as they are (other volumes cite them):

- Part I **Series and Products**: 1 Finite Calculus, 2 Generating Functions,
  3 Classic Series and Infinite Products.
- Part II **Integrals and Transforms**: 4 Integration Techniques (with
  `bbp-borwein.tex` input inside it), 5 Gamma and Beta, 6 Fourier Series, 7 DFT and
  FFT, 8 Fourier Transform and Poisson Summation, 9 Complex Analysis.
- Part III (to be renamed by the lead): 10 Zeta, 11 Asymptotics,
  12 Hardy–Ramanujan (`hardy-ramanujan.tex`), 13 Arithmetic–Geometric Mean (`ch12-agm.tex`).
- Appendix A **Problems Across the Volume** (`closing-problems.tex`): the 36 closing
  problems that used to sit at the end of Chapter 13. The lead owns it.
- Back matter: Field Guide (lead), index, sources.

Chapter titles may be improved (tell the lead in your report); the `\label{ch:…}` stays.

## Hard rules (other volumes cite Volume 5 by number)

1. **Numbered statements are frozen.** Every `theorem`, `proposition`, `lemma`,
   `corollary`, `definition`, `example` environment that exists today stays, in the
   same order within its file, with the same environment name and the same `\label`.
   You may improve wording, but not the mathematical content of the statement.
   Do **not** add new numbered statements of those six kinds. Use the unnumbered
   forms `theoremx`, `propositionx`, `lemmax`, `corollaryx`, `definitionx`, `examplex`.
2. **Numbered sections keep their order** (Section 5.4 is cited, for example).
   You may reword a title slightly. The one exception: replace the numbered section
   `What we proved, and what comes next` with the Volume 1 ending (below).
3. **Existing exercises keep their order and labels** (Exercises 2.3, 5.7, 6.5, 10.2
   and 10.3 are cited from other volumes). You may rewrite an exercise's wording,
   hint and solution freely, as long as it stays correct and its label stays.
   New exercises go at the end of the list, each with a `\begin{hint}{label}` in Hints
   and a `\begin{solution}{label}` in Solutions, in the same order, using `\idea`
   (How to find it) and `\writeup` (Write-up) like the existing ones.
4. **Every existing `\label` must still exist.** New labels must be unique across the
   whole volume: prefix them with your chapter stem, e.g. `ch07:ex:bitrev`,
   `fig:ch07-bitrev`.
5. **Proofs** may be rewritten for clarity and to remove repetition, but must stay
   complete and correct. Read each edited proof as a hostile examiner. Check every
   number you print (use `python3` for arithmetic; never guess digits).
6. **No portraits.** Where a portrait belongs, put a single comment line
   `% PORTRAIT: <Name> — <one-line reason>` and nothing else. The lead adds them.
   Keep the existing `\portrait{...}` lines.
7. Touch **only your assigned files** plus new figure files you create. Do not edit
   `main.tex`, `common/`, other volumes, or other chapters. Do not run any `git`
   command except the self-check script. Do not run `./build.sh`.

## What each chapter needs (targets, not quotas)

- A concrete opening: a number to check, a small case or a question, before the
  first definition. Keep the epigraph block (`\begin{center}\itshape ... \end{center}`);
  prefer a formula hook over a quotation, as in Chapters 1, 3–7.
- **4 or more new figures** (TikZ). Put each in
  `volume5-calculation/figures/<stem>-<name>.tex` and include with
  `\begin{figure}[ht]\centering\fig{<stem>-<name>}\caption{...takeaway...}\label{fig:<stem>-<name>}\end{figure}`.
  Use only colours `MidnightBlue`, `BrickRed`, `black`, `gray`, `white` (tints like
  `MidnightBlue!15` are fine); `font=\scriptsize`/`\small` labels; `thick` strokes.
  Captions say what to see, not "Figure of X". Refer to every figure in the text.
  Compute plotted data numerically (pgfplots or precomputed coordinates), never by eye.
  Compile each new figure alone (from the repo root), into your own temp directory:
  `xelatex -interaction=nonstopmode -halt-on-error -output-directory=<tmp> -jobname=<name> "\def\FIG{volume5-calculation/figures/<name>}\input{tools/figure.tex}"`
  then look at it (`pdftoppm -r 110 -png ...` and Read the PNG). Fix overlaps.
  The standalone wrapper knows `\N \Z \Q \R \C` but not the book's other macros.
- **4 or more new worked examples** (`examplex`) with real numbers, worked the way a
  reader would do them by hand. The book is about *calculation*: show the calculation.
- **2 or more new `think` boxes** (Pause and think) where a reader should guess first,
  each answered in the text that follows.
- Motivate before defining at the chapter's key definitions and theorems.
- **One workshop section**: `\section{Workshop: <a short claim, V1 style>}` placed
  after the last content section and before the chapter's ending — a problem worked
  the way it is found: small cases, a failed attempt, the change of view, then the
  clean argument.
- **The Volume 1 ending**: replace `\section{What we proved, and what comes next}` by
  `\section*{What this chapter prepares}` after the workshop, before `\section{Exercises}`.
  Say in plain sentences what the chapter built and where it returns, then end with an
  unnumbered paragraph starting `\noindent\emph{The next question.}` that asks the one
  question the next chapter answers (Chapter 13 hands over to Volume 6).
- **3 new exercises** (mix of ★ and ★★), each with hint and full solution.
- Remove repetition and audit-residue sentences that defend the text to a reviewer
  ("is a preview", "nothing later depends on it", "the unnumbered proposition on the
  first positive zeros of cosine", "this is not a hidden prerequisite") unless the
  reader needs them. One plain "Volume N returns to this" is enough.
- **Voice pass** at the end: short sentences, concrete, no filler (*delve, robust,
  comprehensive, seamless, leverage, landscape, journey, pivotal, crucial, realm,
  underscore, tapestry, unlock, "it is important to note"*), no "In this section we
  will". Do not mention notebooks, reviews or earlier editions.
- Cross-volume references: prefer Volumes 1–3 (published) and Volume 4 (the
  prerequisite). Keep forward references to Volumes 6–15 light. Volume 1 numbers its
  chapters from 0 (Ch 0 Language, 1 Sums, 2 Counting, 3 Sequences, 4 Orders,
  5 Complex numbers, 6 Polynomials, 7 Linear algebra, 8 Calculus, 9 Inequalities,
  10 Probability). Volume 3: Ch 3 is Group Actions and Counting (it has |GL_n(F_q)|),
  Ch 9 Finite Fields, Ch 11 Characters, Ch 13 Symmetry Diagonalises.
- Keep "Sources and further reading". Check any historical claim you add.

## Report back

When done, reply with: files changed/created; new figures (file + one-line content);
new examplex/think/workshop/exercise labels; any statement whose wording you changed;
any mathematical concern you found in the original (with location) and what you did;
proposed chapter title change if any; portraits requested; labels removed (should be
none). Before replying, run from the repo root and include the output of:
`python3 review/volume5-complete-rewrite/check_unit.py <your chapter files>`.

## Review summary (what this rewrite answers)

Volume 5 had 20 worked examples (Volume 1: 63), 65 figures (119), 12 portraits (31),
27 Pause-and-think boxes (39), no workshops (12) and no field guide. Chapters 5, 7, 8,
10, 12 and 13 had no worked example. Openings were already strong; keep their
concrete hooks. Chapter 9 cited Volume 3, Chapter 9 for the count of bases over
F_q: it is Volume 3, Chapter 3.
