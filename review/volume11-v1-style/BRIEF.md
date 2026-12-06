# Volume 11 rewrite in the Volume 1 style: writer brief

The author asked for Volume 11, *Randomness*, to be reviewed and rewritten
entirely, to the standard **and in the writing style of Volume 1, First
Principles**, as was done for Volumes 7–10. "Everything is modifiable:
exercises, chapters, titles, illustrations." Several writers work in parallel on
different chapter files in the same checkout; the lead editor merges, builds and
opens the PR.

## What the review found (baseline at 8b29831)

| | Volume 11 now | Volume 1 |
|---|---|---|
| Figures | 58 (about 4 per chapter) | 119 |
| Worked examples (`examplex`) | 0 | 63 |
| Pause-and-think boxes | 20 (1–2 per chapter) | 2–4 per chapter |
| Workshops | 0 | one per chapter |
| Portraits | 0 | 31 |
| Chapter-end bridge | "What we proved, and what comes next" | `What this chapter prepares` |
| Field guide | none | yes |

The mathematics is careful (an earlier pass fixed many hypotheses) and the
epigraph questions are good. The prose is correct but dense: long paragraphs
that stack hypotheses, few computed examples, theorems before the small case
that makes them obvious, and leftover audit sentences that answer a reviewer
("the text marks them so that they are not mistaken for proofs", "we quoted
and did not prove" repeated in several places). That is what this rewrite fixes.

## Read first

1. `docs/WRITING-STYLE.md`, especially **Sound human** — mandatory.
2. `docs/agents/mathematician-writer.md`.
3. **The style model is Volume 1.** Before writing, read these passages of
   `volume1-first-principles/chapters/` and match their voice, rhythm and
   apparatus:
   - `ch01-sums.tex` lines 1-40 (epigraph as a question, concrete opening, a
     short plain map of what the chapter needs and why);
   - `ch01-sums.tex` lines 663-705 (`Workshop: a pattern is a suspect, not a
     verdict` and `What this chapter prepares`);
   - `ch04-inequalities.tex` lines 1-30 and 671-711;
   - `ch09-probability.tex` lines 1-70, and any two `examplex` and two `think`
     boxes there.
   Copy: short declarative sentences, one idea each; a number or small case
   before every general claim; "you" when the reader should check something,
   "we" for shared work; history in one or two dated, sourced sentences; no
   sentence that only announces structure; examples computed out in full.
   A good recent example of the result is any chapter of
   `volume10-abstraction/chapters/` (rewritten this way last week).
4. Your assigned chapter file in `volume11-randomness/chapters/`, completely,
   and the chapter before and after it (for the bridges).
5. `volume11-randomness/main.tex` and `chapters/preface.tex` for the order.

## The shape of the book (printed chapter ↔ file ↔ number check in review/volume11-rewrite/)

Part I **Invariance Principles**
- 1 `ch01-zero-one.tex` — `check_ch01_zero_one.py`
- 2 `ch02-lln.tex` — `check_ch02_lln.py`
- 3 `ch03-donsker.tex` — `check_ch03_donsker.py`
- 4 `ch04-clt.tex` — `check_ch04_clt.py`

Part II **Stable Laws** (and quantitative approximation)
- 5 `ch05-stable.tex` — `check_ch05_stable.py`
- 6 `ch06-stein.tex` — `check_ch06_stein.py`
- 7 `ch07-ldp.tex` — `check_ch07_ldp.py`
- 8 `ch08-concentration.tex` — `check_ch08_concentration.py`

Part III **Martingales and Ergodic Theory**
- 9 `ch09-martingales.tex` — `check_ch09_martingales.py`
- 10 `ch10-ergodic.tex` — `check_ch10_ergodic.py`
- 11 `ch11-modphi.tex` — `check_ch11_modphi.py`
- 12 `ch12-permutations.tex` — `check_ch12_permutations.py`
- 13 `shuffling.tex` **and** `riffle-cutoff.tex` (input inside it) — `check_ch13_shuffling.py`
- 14 `ch13-harder.tex` (Sums of Random Pieces, a problems chapter) — `check_ch14_problems.py`

The file names do not match the printed numbers for 13 and 14. Always use the
**printed number** in prose, or better `\ref` to a chapter label.

## Freedom

Everything may change: exercises, chapter and section titles, illustrations,
order of exposition inside a section. Use that freedom. You may retitle the
chapter and its sections, redraw or replace weak figures (keep the `\label` of
any figure you replace, on the new figure), rewrite any exercise (keep its
label and its place in the list so its number survives), and reorganise the
prose inside sections. The only fixed points are the numbers other volumes cite.

## Hard rules (Volumes 12–15 cite Volume 11 by number about 60 times)

1. **Numbered statements are frozen.** Every `theorem`, `proposition`, `lemma`,
   `corollary`, `definition`, `example` environment that exists today stays, in
   the same order within its file, with the same environment name and `\label`.
   You may improve wording, not the mathematical content. Do **not** add new
   numbered statements of those six kinds; use the unnumbered forms
   `theoremx`, `propositionx`, `lemmax`, `corollaryx`, `definitionx`, `examplex`.
   `examplex` is unnumbered: never write "Example~\ref{...}" to an examplex
   (refer to it in words, "the worked example on page~\pageref{...}" or just
   "the coin example above").
2. **Sections.** Existing numbered content sections keep their order (titles may
   improve). The section `What we proved, and what comes next` is **replaced**
   by the Volume 1 pattern: a new `\section{Workshop: <a question>}` then an
   unnumbered `\section*{What this chapter prepares}`, both just before
   `\section{Exercises}`. Keep any `\label` that sat in the replaced section.
   Chapter 14 (problems chapter) keeps its own structure; add a workshop only if
   it fits, and replace or keep "Map of the chapter" as you judge best, ending
   with a `What this chapter prepares` bridge into Volume 12.
3. **Exercises are appended.** Existing exercises keep order and labels. New
   exercises go at the end of the list, each with `\begin{hint}{label}` in Hints
   and `\begin{solution}{label}` in Solutions, in the same order, using `\idea`
   and `\writeup` like the existing ones.
4. **Every existing `\label` must still exist.** New labels are unique across the
   volume: prefix them `c<printed chapter number>:`, e.g. `c4:ex:twisted`,
   `c4:fig:staircase`, `c4:sec:workshop`. New figure files are
   `volume11-randomness/figures/c04-<name>.tex` (two-digit printed number).
5. **Cross-volume citation strings stay verbatim.** Repository tests pin phrases
   such as `Volume~4, Theorem~11.4`, `Volume~4, Theorem~11.10`,
   `Volume~4 (Theorem~11.13)`, `Berry--Esseen theorem (proved in Volume~11, Chapter~4)`,
   `Kolmogorov's maximal inequality`, `even if the supremum is never attained`,
   `conditional mean zero`, `matching lower bound follows`,
   `\theta_x=\ln\frac{x(1-p)}{p(1-x)}`, `M_i=\mathbb E[F\mid X_1,\dots,X_i]`,
   `\mathbf1_{\{J\ge j\}}`, `Volume~4, Exercise~1.1`. Keep every existing
   citation to Volumes 1–10 and keep these exact phrases somewhere in the
   relevant argument. Run `python3 -m pytest -q tools/test_volume4_phase2_downstream_source_truth.py tools/test_volume4_phase3_volume11_citations.py`
   at the end; it must still pass for your file.
6. **Proofs** may be rewritten for clarity and to remove repetition, but must
   stay complete and correct. Read each edited proof as a hostile examiner.
   Check every number you add with a short Python computation (sympy, mpmath,
   numpy, scipy are installed). Run your chapter's check (from inside
   `review/volume11-rewrite/`); if you change a printed number on purpose,
   update that check. Add checks for the new numbers you print.
7. **Portraits.** Do not add image files. Where a portrait belongs (the person
   the chapter's main theorem is named after, at the point their story is
   told), put one comment line `% PORTRAIT: <Name> — <one-line reason>`. Two or
   three per chapter at most. The lead editor fills them.
8. Touch **only your assigned chapter file(s)**, new figure files you create,
   and your chapter's `review/volume11-rewrite/check_*.py`. Do not edit
   `main.tex`, `common/`, other volumes, other chapters, the preface. Do not run
   any `git` command. Do not run `./build.sh`.
9. The EPUB renderer needs braced accent arguments (`\mathring{\Q}`, `\hat{f}`,
   `\tilde{X}`, never `\hat f` with an unbraced macro argument such as `\hat\mu`)
   and rejects `\qedhere` inside display math. Write braces in new text.

## What each chapter needs (targets, not quotas)

- **Opening in the Volume 1 manner.** Keep the epigraph block and a concrete
  opening (an experiment with a pencil or a coin: a computation, a picture, a
  puzzle). Then a short plain paragraph saying what the chapter needs and why,
  in the voice of `ch01-sums.tex` lines 7-19. History in one or two checked,
  dated sentences.
- **5 or more new figures** (TikZ/pgfplots), in
  `volume11-randomness/figures/c0N-<name>.tex`, included with
  `\begin{figure}[ht]\centering\fig{c0N-<name>}\caption{...what to see...}\label{cN:fig:<name>}\end{figure}`.
  Simulated paths with a fixed seed, histograms against a density, distribution
  functions, tail plots on log scale, tree diagrams for filtrations, shuffles as
  card diagrams, rate functions, cycle diagrams. Colours: `MidnightBlue`,
  `BrickRed`, `black`, `gray`, `white` and tints such as `MidnightBlue!15`.
  `font=\scriptsize` or `\small` labels; `thick` strokes. Look at the existing
  figures in `volume11-randomness/figures/` for the pattern. Data plots: compute
  the coordinates with Python (fixed seed) and write them into the TikZ file
  (keep each file under ~400 coordinates). Captions say what to see. Refer to
  every figure in the text. Compile each new figure alone (repo root):
  `xelatex -interaction=nonstopmode -halt-on-error -output-directory=/tmp/<you> -jobname=<name> "\def\FIG{volume11-randomness/figures/<name>}\input{tools/figure.tex}"`
  then `pdftoppm -r 110 -png /tmp/<you>/<name>.pdf /tmp/<you>/<name>` and look
  at the PNG with the Read tool. Fix overlaps and clipped labels. The wrapper
  knows `\N \Z \Q \R \C` only: write other macros out in figures. If `xelatex`
  is not installed yet when you start (check `command -v xelatex`), write the
  figures first and compile them at the end; it is being installed.
- **5 or more new worked examples** (`examplex`) with real numbers, computed
  out in full, placed *before* the general definition or theorem they
  illustrate: three dice, a 10-step walk, a specific heavy-tailed law with
  numbers, a 4-card deck, a two-state chain, the permutation (1 3)(2 4 5).
- **3 or more new `think` boxes** where a reader should guess first; answer
  each in the text that follows.
- **Motivate before defining** at the key definitions and theorems: one small
  case, then the general statement.
- **One workshop section** `\section{Workshop: <a question>}`: a problem worked
  the way it is found (small cases, a failed attempt, the change of view, the
  clean argument), as in Volume 1. It may end with
  `\subsection*{Try it, then take a hint}`.
- **The bridge** `\section*{What this chapter prepares}`: two short paragraphs.
  The first says in plain words what the chapter built (name the two or three
  results that matter; no lemma numbers lists). The second names the one
  question the next chapter answers, concretely, with a number or object.
  Model: `volume1-first-principles/chapters/ch04-inequalities.tex` near line 705.
  Chapter 14 hands over to Volume 12, *Random Motion* (the geometry of
  Brownian paths: how rough is a path, where does it go, what does it hit).
- **3 new exercises** (mix of ★ and ★★), each with hint and full solution.
- **Break up dense paragraphs.** One idea per sentence; one job per paragraph.
- **Remove audit residue.** Say once, where it matters, that a result is quoted
  and where it is proved. Delete sentences that answer a reviewer.
- **Cross-volume references.** Keep every existing citation to Volumes 1–10.
  Do not add new citations by number to Volumes 12–15. Never write
  "Volume 11" inside Volume 11 (except inside the pinned phrase in rule 5).
- **Voice pass** at the end: read it aloud in your head against the Volume 1
  passages. Short sentences, concrete, no filler (*delve, robust,
  comprehensive, seamless, leverage, landscape, journey, pivotal, crucial,
  realm, underscore, intricate, "it is important to note"*), no "In this
  section we will". Do not mention notebooks, earlier editions or reviews.
- Keep "Sources and further reading"; add any source you use. Check any
  historical claim you add (date, place, paper) before you write it.

## Report back

Reply with: new figures (file + one-line content); new examplex/think/workshop/
exercise labels; any statement whose wording you changed; any mathematical
concern you found in the original (with location) and what you did; portraits
requested; removed labels (should be none). Before replying, run from the repo
root and include the output of
`python3 review/volume11-v1-style/check_unit.py volume11-randomness/chapters/<file>`
and your chapter's number check.
