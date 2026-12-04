# Volume 8 complete rewrite: writer brief

The author asked for Volume 8, *Analysis*, to be reviewed and rewritten
entirely, to the standard **and in the writing style of Volume 1, First
Principles**, in loops of review and rewrite until it is right. Several
writers work in parallel on different chapter files in the same checkout; the
lead editor merges, builds and opens the PRs.

## What the review found (baseline aec2eda)

- 22 units: 16 chapters and 6 appendices, 11.5k lines.
- 92 figures (Volume 1: 119), **0 worked `examplex`** and 21 numbered
  `example` (Volume 1: 63 worked examples), 28 think boxes spread unevenly
  (Chapters 6 and 13 have none), 17 portraits (Volume 1: 31), **no workshops,
  no field guide, no index**.
- Openings are often good stories (the Scottish Café, Bohr's football), but
  then jump to a dense paragraph listing every theorem of the chapter.
- Prose is correct but compressed: long paragraphs that carry three ideas,
  definitions before any example, proofs that skip the number that would let a
  reader check them.
- Each chapter ends with a short "bridge" section (e.g. *Linear forms, then
  orthogonality*) that is an inventory of results, followed by two figures
  dumped at the end with no reference in the text ("rw" figures).
- Audit residue: "that later result is not a premise here", "quoted", "not
  proved in this chapter" repeated in captions, hints and sources.
- Chapter 16 (*The Values of Zeta*) is a problem chapter with unnumbered
  Hints/Solutions and a "Map of the chapter" after the solutions.

## Read first

1. `docs/WRITING-STYLE.md`, especially **Sound human** — mandatory.
2. `docs/agents/mathematician-writer.md`.
3. **The style model is Volume 1.** Before writing, read these passages of
   `volume1-first-principles/chapters/` and match their voice, sentence rhythm
   and apparatus:
   - `ch01-sums.tex` lines 1-40 (epigraph as a question, the concrete opening,
     a short plain map of what the chapter needs and why);
   - `ch01-sums.tex`: the section `Workshop: ...` and `What this chapter prepares`;
   - `ch04-inequalities.tex` opening, workshop and closing bridge;
   - `ch07-linear-algebra.tex` (the linear algebra this volume extends),
     any two `examplex` and two `think` boxes;
   - `ch09-probability.tex` lines 1-70 (how a new subject is motivated).
   What to copy: short declarative sentences, one idea each; a number or small
   case before every general claim; "you" when the reader should check
   something, "we" for shared work; history told in one or two dated, sourced
   sentences; no sentence that only announces structure; examples computed out
   in full.
4. Your assigned chapter file(s) in `volume8-analysis/chapters/`, completely.
5. `volume8-analysis/main.tex` and `chapters/preface.tex` for the book's order.
6. Volume 6 was rewritten this way (PR 436); a finished chapter to imitate is
   `volume6-crossroads/chapters/ch09-erdoskac.tex`.

## The shape of the book (chapter order is frozen: other volumes cite chapters by number)

- Part I **Banach and Hilbert Spaces**: 1 `ch01-banach`, 2 `ch02-hilbert`.
- Part II **Spectral Theory**: 3 `linear-ch05-spectral`, 4 `linear-ch06-svd`,
  5 `linear-ch08-graphs`, 6 `spectral-expansion` (Cheeger), 7 `ch09-expanders`,
  8 `ch03-operators`, 9 `ch04-spectral` (compact operators).
- Part III **Fourier and Tauberian Methods**: 10 `ch05-fourier`,
  11 `ch06-distributions`, 12 `ch07-finite`, 13 `ch08-haar`, 14 `ch09-complex`,
  15 `ch10-tauberian`, 16 `ch11-harder` (problems on the values of zeta).
- Appendices A `linear-ch01-duality`, B `linear-ch02-volume`, C
  `linear-ch03-eigen`, D `linear-ch04-inner`, E `linear-ch11-inequalities`,
  F `linear-ch12-dynamics`.

File names do not match chapter numbers. Refer to chapters with
`Chapter~\ref{...}` only, never by a typed number.

## Freedom

Everything may change: exercises, chapter and section titles, illustrations,
order of exposition inside a chapter. Retitle the chapter and its sections if
a better title exists, redraw or replace weak figures (keep the `\label` of a
replaced figure on the new one), rewrite any exercise (keep its label and its
place in the list), reorganise prose inside sections. The fixed points are
the numbers other volumes cite.

## Hard rules

1. **Numbered statements are frozen.** Every `theorem`, `proposition`,
   `lemma`, `corollary`, `definition`, `example` environment that exists today
   stays, in the same order within its file, with the same environment name and
   `\label`. Improve wording, not mathematical content. Do **not** add new
   numbered statements of those six kinds; use `theoremx`, `propositionx`,
   `lemmax`, `corollaryx`, `definitionx`, `examplex`.
2. **Sections.** Existing numbered content sections keep their order (titles
   may improve). The closing *bridge* section of each chapter (listed below) is
   **replaced** by the Volume 1 pattern: a new `\section{Workshop: <a question>}`
   and then an unnumbered `\section*{What this chapter prepares}`, both just
   before `\section{Exercises}`. Keep any `\label` the old bridge carried, and
   move any figure or idea in it that is worth keeping into the body. The
   bridges: Ch1 *Linear forms, then orthogonality*; Ch2 *Coordinates for an
   operator*; Ch3 *From eigenvalues to singular values*; Ch4 *From stretches
   to graphs*; Ch5 *How much does the second eigenvalue know?*; Ch6 *The tree
   sets the scale*; Ch7 *Beyond finite spectra*; Ch8 *When eigenvectors
   return*; Ch9 *Modes on the line*; Ch10 *Differentiating beyond functions*;
   Ch11 *From tests to finite sums*; Ch12 *Averages without counting measure*;
   Ch13 *From invariant area to local Fourier transforms*; Ch14 *Contours,
   growth and scale*; Ch15 *What the extra hypotheses recover*; Ch16 *From
   values to distributions*. In the appendices the last section is real
   content: keep it, and add the workshop and bridge after it. (If a bridge
   section contains real mathematics, keep that mathematics in a content
   section.)
3. **Exercises are appended.** Existing exercises keep order and labels. New
   exercises go at the end of the list, each with `\begin{hint}{label}` in Hints
   and `\begin{solution}{label}` in Solutions, in the same order, using `\idea`
   and `\writeup` like the existing ones.
4. **Every existing `\label` must still exist.** New labels are unique across
   the volume: prefix them with your file stem, e.g. `ch01-banach:ex:shift`,
   `fig:ch01-banach-ballcorners`.
5. **Proofs** may be rewritten for clarity, but must stay complete and correct.
   Read each edited proof as a hostile examiner. Check every number you add with
   a short Python computation (numpy/scipy/sympy/mpmath/networkx are installed).
   `review/volume8-rewrite/check_chNN_<name>.py` holds the existing number
   checks (chapter numbers there are book numbers; appendices have none). Run
   yours at the end; add checks for the numbers you introduce; if you change a
   printed number on purpose, update that check to match.
6. **Portraits.** Do not add image files. Where a new portrait belongs (a
   mathematician central to the chapter, not already pictured in Volume 8),
   put a single comment line `% PORTRAIT: <Name> — <one-line reason>` at that
   spot. Keep existing `\portrait{...}` calls.
7. Touch **only your assigned files**, new figure files you create, and the
   matching `review/volume8-rewrite/check_*.py`. Do not edit `main.tex`,
   `common/`, other volumes, other chapters or the preface. Do not run any
   `git` command. Do not run `./build.sh`.

## What each chapter needs (targets, not quotas)

- **Opening in the Volume 1 manner.** Epigraph block (a question, or a real
  quotation with its source). A concrete opening: a number, a small computation
  or a story with a date. Then a short plain paragraph saying what the chapter
  needs and why. No paragraph that lists every theorem.
- **4 or more new figures** (TikZ), in
  `volume8-analysis/figures/<stem>-<name>.tex`, included with
  `\begin{figure}[ht]\centering\fig{<stem>-<name>}\caption{...what to see...}\label{fig:<stem>-<name>}\end{figure}`.
  Colours: `MidnightBlue`, `BrickRed`, `black`, `gray`, `white` and tints such
  as `MidnightBlue!15`. `font=\scriptsize` or `\small` labels; `thick` strokes.
  Data plots: compute coordinates in Python and write them into the TikZ file.
  Captions say what to see. Refer to every figure in the text, at the place it
  helps; move the end-of-chapter "rw" figures to where they belong and refer to
  them. Compile each new figure alone (repo root):
  `xelatex -interaction=nonstopmode -halt-on-error -output-directory=/tmp/<you> -jobname=<name> "\def\FIG{volume8-analysis/figures/<name>}\input{tools/figure.tex}"`
  then `pdftoppm -r 110 -png /tmp/<you>/<name>.pdf /tmp/<you>/<name>` and look
  at the PNG with the Read tool. Fix overlaps and clipped labels. The wrapper
  knows `\N \Z \Q \R \C` only: write other macros out in figures. If `xelatex`
  is not installed yet when you start, write the figures and compile them at
  the end; it is being installed.
- **4 or more new worked examples** (`examplex`) with real numbers, computed out
  in full, placed before the general theorem they illustrate. Analysis chapters
  need them most: a concrete operator, a 2×2 or 3×3 matrix, a specific function
  and its transform, a small graph.
- **2 or more new `think` boxes** (Pause and think) where a reader should guess
  first; answer each in the text that follows.
- **Motivate before defining** at the key definitions and theorems.
- **One workshop** `\section{Workshop: <a question>}`: a problem worked the way
  it is found (small cases, a failed attempt, the change of view, the clean
  argument). It may end with `\subsection*{Try it, then take a hint}`.
- **The bridge** `\section*{What this chapter prepares}`: two short paragraphs.
  The first says in plain words what the chapter built (the two or three results
  that matter; no list of lemma numbers). The second names the one question the
  next chapter answers, concretely, with a number or object. Appendices hand
  back to the chapter that uses them.
- **3 new exercises** (mix of ★ and ★★), each with hint and full solution.
- **Remove audit residue.** Say once, where it matters, that a result is quoted
  and where it is proved. Delete sentences that answer a reviewer.
- **Cross-volume references.** Keep every existing citation to Volumes 1-7 and
  to later volumes that already exist (they resolve; `tools/cross_volume_citations.py`
  checks them). Do not add new numbered citations to Volumes 9-15. Never write
  "Volume 8" inside Volume 8.
- **Voice pass** at the end: read it against the Volume 1 passages above. Short
  sentences, concrete, no filler (*delve, robust, comprehensive, seamless,
  leverage, landscape, journey, pivotal, crucial, realm, underscore, intricate,
  "it is important to note"*), no "In this section we will". Do not mention
  notebooks, earlier editions or reviews.
- Keep "Sources and further reading"; add any source you use. Check any
  historical claim you add (date, place, paper) before you write it.

## Report back

Reply with: files changed/created; new figures (file + one-line content); new
examplex/think/workshop/exercise labels; any statement whose wording you
changed; any mathematical concern found in the original (with location) and
what you did; removed labels (should be none); requested portraits. Before
replying, run from the repo root and include the output of
`python3 review/volume8-complete-rewrite/check_unit.py <your files>` and the
matching `review/volume8-rewrite/check_*.py`.
