# Volume 3 complete rewrite: writer brief

The author asked for Volume 3, *Symmetry: Groups, Rings and Fields*, to be rewritten
entirely and brought up to the standard of Volume 1, *First Principles*. The
approved plan is summarised here. Several writers work in parallel on different
files in the same checkout; the lead editor merges, builds and opens one PR.

## Read first

1. `docs/WRITING-STYLE.md` (the house voice, including **Sound human**) — mandatory.
2. `docs/agents/mathematician-writer.md`.
3. Your assigned chapter file(s) in `volume3-symmetry/chapters/`, completely.
4. For tone and apparatus, read in Volume 1 at least the opening of
   `volume1-first-principles/chapters/ch01-sums.tex` and its section
   `Workshop: a pattern is a suspect, not a verdict`, plus the closing section
   `What this chapter prepares`.
5. `volume3-symmetry/main.tex` for the new order of the book (below).

## The new shape of the book

- Part I **Groups**: 1 Groups as Symmetries, 2 Homomorphisms and Quotients (retitled),
  3 Group Actions and Counting, 4 The Symmetric Group, 5 Sylow's Theorems (retitled).
- Part II **Rings and Modules**: 6 Rings and Ideals, 7 Modules over a Principal Ideal Domain.
- Part III **Fields and Galois Theory**: 8 Field Extensions, 9 Finite Fields, 10 Galois Theory.
- Part IV **Groups as Matrices**: 11 Representations and Characters,
  12 Quaternions and Rotations (retitled), 13 Symmetry Diagonalises (was Appendix B,
  file `linear-ch09-symmetry.tex`).
- Appendices: A Positive Matrices (`linear-ch07-perron.tex`),
  B The Linear Algebra Method (`combinatorial.tex`, was Appendix C).
- The old Appendix D (`paley.tex`, Hadamard matrices) becomes the final section of
  Chapter 9, *Finite Fields*; `paley.tex` is no longer input by `main.tex`.
- The lead editor writes the preface, a new Field Guide to Symmetry, the afterword,
  jacket copy, index, portraits, and fixes citations in other volumes.

If your text refers to "Appendix B/C/D" or to Chapters by number, update it to the new shape.

## Hard rules (other volumes cite Volume 3 by number)

1. **Numbered statements are frozen.** Every `theorem`, `proposition`, `lemma`,
   `corollary`, `definition`, `example` environment that exists today stays, in the
   same order within its file, with the same environment name and the same `\label`.
   You may improve wording, but not the mathematical content of the statement.
   Do **not** add new numbered statements of those six kinds. Use the unnumbered
   forms `theoremx`, `propositionx`, `lemmax`, `corollaryx`, `definitionx`, `examplex`.
   (Exception: chapter 13 / appendix files and the Paley material move as whole units,
   so their numbers change anyway; still keep their order and labels.)
2. **Sections are frozen.** Existing numbered `\section`s keep order and titles.
   New sections (the workshop) go after the last existing content section and before
   `\section{Exercises}`. Subsections and unnumbered headings are free.
3. **Exercises are appended.** Existing exercises keep order and labels. New exercises
   go at the end of the exercise list, each with a `\begin{hint}{label}` in the Hints
   section and a `\begin{solution}{label}` in the Solutions section, in the same order,
   using `\idea` (How to find it) and `\writeup` (Write-up) like the existing ones.
4. **Every existing `\label` must still exist** (anything may `\ref` it). New labels
   must be unique across the whole volume: prefix them with your chapter stem, e.g.
   `ch04:ex:shuffle`, `fig:ch04-wiring`.
5. **Proofs** may be rewritten for clarity and to remove repetition, but must stay
   complete and correct. Read each edited proof as a hostile examiner.
6. **No portraits.** Where a portrait belongs, put a single comment line
   `% PORTRAIT: <Name> — <one-line reason>` and nothing else. The lead editor adds them.
7. Touch **only your assigned files** plus new figure files you create. Do not edit
   `main.tex`, `common/`, other volumes, or other chapters. Do not run any `git`
   command. Do not run `./build.sh` (others are writing; the lead builds at the end).

## What each chapter needs (targets, not quotas)

- A concrete opening: a picture, a small case or a question, before the first
  definition. Keep the epigraph style (`\begin{center}\itshape ... \end{center}`).
- **4 or more new figures** (TikZ). Put each in `volume3-symmetry/figures/<stem>-<name>.tex`
  and include with
  `\begin{figure}[ht]\centering\fig{<stem>-<name>}\caption{...takeaway...}\label{fig:<stem>-<name>}\end{figure}`.
  Use only colours `MidnightBlue`, `BrickRed`, `black`, `gray`, `white` (tints like
  `MidnightBlue!15` are fine); `font=\scriptsize`/`\small` labels; `thick` strokes.
  Captions say what to see, not "Figure of X". Refer to every figure in the text.
  Compile each new figure alone to check it (from the repo root):
  `xelatex -interaction=nonstopmode -halt-on-error -output-directory=/tmp/<you> -jobname=<name> "\def\FIG{volume3-symmetry/figures/<name>}\input{tools/figure.tex}"`
  then look at it (`pdftoppm -r 110 -png ...` and view the PNG). Fix overlaps.
  The standalone wrapper knows `\N \Z \Q \R \C` but not the book's other macros:
  inside figures write `\mathbb F`, `\mathfrak S` etc. explicitly.
- **3 or more new worked examples** (`examplex`) with real numbers.
- **2 or more new `think` boxes** (Pause and think) where a reader should guess first.
- Motivate before defining at the chapter's key definitions and theorems.
- **One workshop section**: `\section{Workshop: <a question>}` before Exercises — a
  problem worked the way it is found: small cases, a failed attempt, the change of
  view, then the clean argument (V1 style).
- **A closing bridge** at the end of the main text (end of the workshop section):
  an unnumbered paragraph starting `\noindent\emph{The next question.}` that names what
  the chapter prepared and the one question the next chapter answers.
  (Chapter 13 hands over to the Appendices/afterword; appendices end with where the idea returns.)
- **3 new exercises** (mix of ★ and ★★), each with hint and full solution.
- Remove repetition and audit-residue sentences that defend the text to a reviewer
  ("this is not a hidden prerequisite", "the sources record…") unless the reader needs them.
- **Voice pass** at the end: short sentences, concrete, "you" when the reader should
  check, no filler (*delve, robust, comprehensive, seamless, leverage, landscape,
  journey, pivotal, crucial, realm, underscore, "it is important to note"*), no
  "In this section we will". Do not mention notebooks or earlier editions.
- Cross-volume references: prefer Volumes 1–3 (published). Avoid pointing to
  Volumes 4–15 except one light "a later volume" preview where it truly helps.
- Keep "Sources and further reading". Check any historical claim you add.

## Report back

When done, reply with: files changed/created; new figures (file + one-line content);
new examplex/think/workshop/exercise labels; any statement whose wording you changed;
any mathematical concern you found in the original (with location) and what you did;
a list of labels you removed (should be none) and new labels added.
Before replying, run this self-check from the repo root and include its output:
`python3 review/volume3-complete-rewrite/check_unit.py <your files>`.
