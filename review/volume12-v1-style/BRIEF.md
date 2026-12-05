# Volume 12 rewrite in the Volume 1 style: writer brief

The author asked for Volume 12, *Random Motion*, to be reviewed and rewritten
entirely, to the standard **and in the writing style of Volume 1, First
Principles**, as was done for Volumes 7–10. Everything is modifiable:
exercises, chapter and section titles, illustrations, order of exposition
inside a chapter. Several writers work in parallel on different chapter files
in the same checkout; the lead editor merges, builds and opens the PR.

## What the review found (baseline at 8b29831)

| | Volume 12 now | Volume 1 |
|---|---|---|
| Figures | 44 (about 4 per chapter) | 119 |
| Worked examples (`examplex`) | 0 | 63 |
| Pause-and-think boxes | 13 (one per chapter) | 2–4 per chapter |
| Workshops | 0 | one per chapter |
| Portraits | 0 | 31 |
| Chapter-end bridge | "What we proved, and what comes next" summaries listing theorem numbers | `What this chapter prepares` |

The mathematics is serious and the historical openings are good (Brown,
Einstein, Perrin, Wiener). The prose is correct but dense: paragraphs of
six-line sentences that stack three definitions, reminders that run to a page,
almost no computed examples, and many sentences written for a reviewer
("each statement says what it is", "admitted with its sources", "not a
substitute for..."). A general statement arrives before the small case that
would make it obvious. That is what this rewrite fixes.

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
   For a model of a *rewritten advanced* chapter in this style, skim
   `volume11-randomness/chapters/` or `volume10-abstraction/chapters/ch05-dedekind.tex`.
4. Your assigned chapter file in `volume12-random-motion/chapters/`,
   completely, and the chapter before and after it (to write the bridges).
5. `volume12-random-motion/main.tex` and `chapters/preface.tex` for the order.

## The shape of the book (printed number = file number here)

Part I **Brownian Motion**
- 1 `ch01-gaussian.tex` — `review/volume12-rewrite/check_ch01_gaussian.py`
- 2 `ch02-paths.tex` — `check_ch02_paths.py`

Part II **Stochastic Calculus**
- 3 `ch03-martingales.tex` — `check_ch03_martingales.py`
- 4 `ch04-ito.tex` — `check_ch04_ito.py`
- 5 `ch05-analysis.tex` — `check_ch05_analysis.py`
- 6 `ch06-sde.tex` — `check_ch06_sde.py`
- 7 `ch07-levy.tex` — `check_ch07_levy.py`

Part III **Networks and Random Matrices**
- 8 `ch08-networks.tex` — `check_ch08_networks.py`
- 9 `ch09-semicircle.tex` — `check_ch09_semicircle.py`
- 10 `ch10-cue.tex` — `check_ch10_cue.py`
- 11 `ch11-logcorrelated.tex` (+ `brw-halfmoment.tex`, input inside it) — `check_ch11_logcorrelated.py`

Appendix A `spectral.tex` (Spectral Graph Theory) — `check_appA_spectral.py`

## Freedom

Everything may change: exercises, chapter and section titles, illustrations,
order of exposition. Use that freedom. You may retitle the chapter and its
sections, redraw or replace weak figures (keep the `\label` of any figure you
replace, on the new figure), rewrite any exercise (keep its label and its place
in the list so its number survives), shorten the opening `reminder` box to what
the chapter really uses, and reorganise the prose inside sections. The only
fixed points are the numbers other volumes cite, below.

## Hard rules (Volumes 8, 14 and 15 cite Volume 12 by number: Theorems 10.4, 10.10, 10.11, Proposition 10.6, Theorem 11.6, Chapters 1 and 8–11)

1. **Numbered statements are frozen.** Every `theorem`, `proposition`, `lemma`,
   `corollary`, `definition`, `example` environment that exists today stays, in
   the same order within its file, with the same environment name and `\label`.
   You may improve wording, not the mathematical content of the statement.
   Do **not** add new numbered statements of those six kinds. Use the unnumbered
   forms `theoremx`, `propositionx`, `lemmax`, `corollaryx`, `definitionx`,
   `examplex`.
2. **`examplex` is unnumbered.** Never write `Example~\ref{...}` for an
   `examplex`; write "the example above", or give it a `\label` and say
   "the example on page~\pageref{...}". (`Example~\ref` is fine for the old
   numbered `example` environments.)
3. **Sections.** Existing numbered content sections keep their order (titles may
   improve). The section `What we proved, and what comes next` is **replaced** by
   the Volume 1 pattern: a new `\section{Workshop: <a question>}` and then an
   unnumbered `\section*{What this chapter prepares}`, both just before
   `\section{Exercises}`. Keep any `\label` that sat in the replaced section.
4. **Exercises are appended.** Existing exercises keep order and labels. New
   exercises go at the end of the list, each with `\begin{hint}{label}` in Hints
   and `\begin{solution}{label}` in Solutions, in the same order, using `\idea`
   and `\writeup` like the existing ones.
5. **Every existing `\label` must still exist.** New labels are unique across the
   volume: prefix them with `c<printed chapter number>` (appendix: `cA`), e.g.
   `c4:ex:tanaka`, `c4:fig:staircase`, `c4:sec:workshop`. New figure files are
   `volume12-random-motion/figures/c04-<name>.tex` (two-digit number; appendix `cA-<name>.tex`).
6. **Pinned phrases.** `tools/test_volume4_phase2_downstream_*.py` require some
   phrases verbatim, each on one source line, in `ch02-paths.tex`,
   `ch03-martingales.tex`, `ch11-logcorrelated.tex` and `spectral.tex`. The
   checker below lists and tests them. Keep them word for word (you may rewrite
   the sentence around them).
7. **Proofs** may be rewritten for clarity and to remove repetition, but must
   stay complete and correct. Read each edited proof as a hostile examiner.
   Check every number you add with a short Python computation (sympy, mpmath,
   numpy, scipy, networkx are installed). Your chapter's
   `review/volume12-rewrite/check_*.py` holds the existing number checks: run it
   at the end (from inside `review/volume12-rewrite/`), and if you change a
   printed number on purpose, update that check. Add checks for the new numbers
   you print, in the same file.
8. **EPUB renderer limits.** Write accents with braces (`\hat{\C}`,
   `\mathring{X}`, `\tilde{B}`), never `\hat\C`. Do not use `\qedhere` inside
   display math. Formal boxes (`examplex`, `think`, theorem-like) do not break
   across pages: keep each `examplex` under about 25 printed lines; split a long
   one into two. In TikZ use flat fills, no `ball color` shading or opacity.
9. Touch **only your assigned chapter file** (and `brw-halfmoment.tex` for
   Chapter 11), new figure files you create, and your chapter's
   `review/volume12-rewrite/check_*.py`. Do not edit `main.tex`, `common/`,
   other volumes, other chapters, the preface. Do not run any `git` command.
   Do not run `./build.sh`.

## Portraits

Photos already in `volume12-random-motion/photos/`. Place one with
`\portrait{<name>}{<credit>}` near where the person enters the story (usually
the opening or the section that carries the name), with the credit exactly as
below. Each portrait is used **once in the volume**; use only the ones assigned
to your chapter.

| Chapter | name | credit |
|---|---|---|
| 1 | brown | Robert Brown (1773--1858). After a painting by Henry William Pickersgill. Public domain, via Wikimedia Commons. |
| 1 | einstein | Albert Einstein (1879--1955), 1947. Photograph by Orren Jack Turner. Library of Congress, Prints and Photographs Division. Public domain. |
| 1 | wiener | Norbert Wiener (1894--1964). Photograph by Konrad Jacobs. Mathematisches Forschungsinstitut Oberwolfach, photo 4520. CC BY-SA 2.0 de. |
| 1 | kolmogorov | Andrey Kolmogorov (1903--1987). Photograph by Konrad Jacobs. Mathematisches Forschungsinstitut Oberwolfach, photo 7493. CC BY-SA 2.0 de. |
| 2 | levy | Paul L\'evy (1886--1971). Photograph by Konrad Jacobs. Mathematisches Forschungsinstitut Oberwolfach, photo 2531. CC BY-SA 2.0 de. |
| 3 | doob | Joseph L.~Doob (1910--2004), 1969. Photograph by Konrad Jacobs. Mathematisches Forschungsinstitut Oberwolfach, photo 919. CC BY-SA 2.0 de. |
| 5 | fourier | Joseph Fourier (1768--1830). Engraving by Am\'ed\'ee Geille, after Julien-L\'eopold Boilly. Public domain. |
| 5 | kac | Mark Kac (1914--1984). Photograph by Konrad Jacobs. Mathematisches Forschungsinstitut Oberwolfach. CC BY-SA 2.0 de. |
| 5 | laplace | Pierre-Simon Laplace (1749--1827). Coloured engraving, nineteenth century. Public domain, via Wikimedia Commons. |
| 7 | markov | Andrey Markov (1856--1922). Photograph, 1886, photographer unknown. Public domain, via Wikimedia Commons. |
| 7 | poisson | Sim\'eon Denis Poisson (1781--1840). Lithograph by Fran\c cois-S\'eraphin Delpech, after Nicolas Eustache Maurin. Public domain. |
| 8 | kirchhoff | Gustav Robert Kirchhoff (1824--1887). Nineteenth-century photograph, artist unknown; Smithsonian Libraries. Public domain, via Wikimedia Commons. |
| 8 | polya | George P\'olya (1887--1985). Photograph, before 1935. ETH-Bibliothek Z\"urich, Bildarchiv. Public domain, via Wikimedia Commons. |
| 10 | weyl | Hermann Weyl (1885--1955). ETH-Bibliothek Z\"urich, Bildarchiv, Portr\_00890. CC BY-SA 3.0. |
| 10 | haar | Alfr\'ed Haar (1885--1933). Photographer and date unknown. Public domain, via Wikimedia Commons. |
| 10 | riemann | Bernhard Riemann (1826--1866). Photograph, 1863. Public domain, via Wikimedia Commons. |

You may add one short sentence to a credit saying why the person matters here
(as Volume 6 does for Weyl). For anyone else who belongs in your chapter and
has no photo here (Itô, Wigner, Dyson, Langevin, Bachelier, Kahane, Kesten,
Feynman, Girsanov, Tanaka, Marchenko, Pastur...), put one comment line
`% PORTRAIT: <Name> — <one-line reason>` at the spot; do not add image files.

## What each chapter needs (targets, not quotas)

- **Opening in the Volume 1 manner.** Keep the epigraph block (a question) and
  a concrete opening (a small experiment the reader can do with a pencil or a
  coin: a computation, a picture, a puzzle). Then a short plain paragraph
  saying what the chapter needs and why, in the voice of `ch01-sums.tex`
  lines 7-19. History in one or two checked, dated sentences. Trim the
  `reminder` box to what the chapter actually uses, in short items.
- **6 or more new figures** (TikZ), in `volume12-random-motion/figures/c0N-<name>.tex`,
  included with
  `\begin{figure}[ht]\centering\fig{c0N-<name>}\caption{...what to see...}\label{cN:fig:<name>}\end{figure}`.
  Simulated paths (fix a seed, compute with numpy, write the coordinates into
  the TikZ file, at most ~400 points per curve), histograms against densities,
  networks with voltages, eigenvalue plots, trees. Colours:
  `MidnightBlue`, `BrickRed`, `black`, `gray`, `white` and tints such as
  `MidnightBlue!15`. `font=\scriptsize` or `\small` labels; `thick` strokes.
  Look at the existing figures in `volume12-random-motion/figures/` for the
  pattern. Captions say what to see. Refer to every figure in the text.
  Compile each new figure alone (repo root):
  `xelatex -interaction=nonstopmode -halt-on-error -output-directory=/tmp/<you> -jobname=<name> "\def\FIG{volume12-random-motion/figures/<name>}\input{tools/figure.tex}"`
  then `pdftoppm -r 110 -png /tmp/<you>/<name>.pdf /tmp/<you>/<name>` and look
  at the PNG with the Read tool. Fix overlaps and clipped labels. The wrapper
  knows `\N \Z \Q \R \C` only: write other macros out in figures. If `xelatex`
  is not installed yet when you start, write the figures first and come back to
  compile them at the end; it is being installed (check `command -v xelatex`).
- **5 or more new worked examples** (`examplex`) with real numbers or small
  explicit objects, computed out in full, placed *before* the general
  definition or theorem they illustrate. Here that means: a three-step random
  walk and its exact law; the covariance matrix of $(B_1,B_2,B_3)$; a
  two-point Itô sum computed by hand; $\int_0^1 B\,dB$ on a partition of four
  points; the effective resistance of a 2×2 grid; the eigenvalues of a
  specific 3×3 symmetric matrix; the characteristic polynomial of a 2×2
  unitary; a branching walk of depth 3 drawn and counted.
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
  Chapter 11 hands over to Volume 13, *Arithmetic*: zeta is one function with
  an Euler product, and Volume 13 shows it has a family (Dedekind zeta,
  Dirichlet and Hecke $L$-functions, zeta of curves over finite fields, where
  RH is a theorem). Keep the sentence about Katz and Sarnak. Appendix A's
  bridge points back to Chapter 8.
- **3 new exercises** (mix of ★ and ★★), each with hint and full solution.
- **Break up dense paragraphs.** One idea per sentence; one job per paragraph.
  Where a paragraph defines three things, split it and give each a small case.
  Source lines: one sentence or clause per line is fine; do not leave
  500-character lines.
- **Remove audit residue.** Say once, where it matters, that a result is quoted
  and where it is proved (this volume admits a few research results in
  Chapters 10–11: keep them clearly marked, once). Do not repeat it in the
  caption, the hint, the solution and the sources. Delete sentences that answer
  a reviewer.
- **Cross-volume references.** Keep every existing citation to Volumes 1-11
  (they are prerequisites and they resolve). Do not add new citations by
  number to Volumes 13-15; one light "a later volume" is enough where a preview
  helps. Never write "Volume 12" inside Volume 12.
- **Voice pass** at the end: read it aloud in your head against the Volume 1
  passages above. Short sentences, concrete, no filler (*delve, robust,
  comprehensive, seamless, leverage, landscape, journey, pivotal, crucial,
  realm, underscore, intricate, "it is important to note"*), no "In this
  section we will". Do not mention notebooks, earlier editions or reviews.
- Keep "Sources and further reading"; add any source you use. Check any
  historical claim you add (date, place, paper) before you write it; if you
  cannot check it, leave it out.

## Report back

Reply with: new figures (file + one-line content); new examplex/think/workshop/
exercise labels; any statement whose wording you changed; any mathematical
concern you found in the original (with location) and what you did; portraits
placed and requested; a list of removed labels (should be none). Before
replying, run from the repo root and include the output of
`python3 review/volume12-v1-style/check_unit.py volume12-random-motion/chapters/<file>`
and your chapter's number check. Keep the report under 60 lines.
