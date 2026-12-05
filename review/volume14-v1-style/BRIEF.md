# Volume 14 rewrite in the Volume 1 style: writer brief

The author asked for Volume 14, *The Primes*, to be reviewed and rewritten
entirely, to the standard **and in the writing style of Volume 1, First
Principles**, as was done for Volumes 7–10 in December 2026. "Everything is
modifiable: exercises, chapters, titles, illustrations." Several writers work
in parallel on different chapter files in the same checkout; the lead editor
merges, builds and opens the PR.

## What the review found (baseline at 8b29831)

| | Volume 14 now | Volume 1 |
|---|---|---|
| Figures | 53 (about 4 per chapter) | 119 |
| Worked examples (`examplex`) | 0 | 63 |
| Pause-and-think boxes | 14 (one per chapter, none in Ch 5–6) | 2–4 per chapter |
| Workshops | 0 | one per chapter |
| Portraits | 0 | 31 |
| Chapter-end bridge | "What we proved, and what comes next" | `What this chapter prepares` |

The mathematics is serious and mostly careful, and the openings already start
from a number (the gap of 281 after 436 273 009). What is missing is the
teaching apparatus: no computed example ever comes before a sieve weight, a
density estimate or a Gowers norm; general statements arrive before the small
case that makes them obvious; long paragraphs stack three estimates at once;
"quoted"/"proved here" bookkeeping is repeated in captions, hints and
solutions. That is what this rewrite fixes. The level stays graduate: do not
water down any proof. Add the small cases *around* the proofs.

## Read first

1. `docs/WRITING-STYLE.md`, especially **Sound human** — mandatory.
2. `docs/agents/mathematician-writer.md`.
3. **The style model is Volume 1.** Before writing, read these passages of
   `volume1-first-principles/chapters/` and match their voice, rhythm and
   apparatus:
   - `ch01-sums.tex` lines 1-40 (epigraph as a question, concrete opening,
     short plain map of what the chapter needs and why);
   - `ch01-sums.tex` lines 663-705 (`Workshop: a pattern is a suspect, not a
     verdict` and `What this chapter prepares`);
   - `ch04-inequalities.tex` lines 1-30 and 671-711;
   - `ch09-probability.tex` lines 1-70, and any two `examplex` and two `think`
     boxes there.
   Also look at one rewritten later volume for how this was done at graduate
   level: `volume10-abstraction/chapters/ch05-dedekind.tex` (examplex before
   lemmas, think boxes answered in the next paragraph, workshop, bridge).
   What to copy: short declarative sentences, one idea each; a number or small
   case before every general claim; "you" when the reader should check
   something, "we" for shared work; history in one or two dated, checked
   sentences; no sentence that only announces structure; examples computed out
   in full.
4. Your assigned chapter files in `volume14-primes/chapters/`, completely, and
   the chapters just before and after (for the bridges).
5. `volume14-primes/main.tex` and `chapters/preface.tex` for the order.

## The shape of the book (printed number ↔ file ↔ number check)

Part I **Zeros and Sieves**
- 1 `ch01-zeros.tex` — `review/volume14-rewrite/check_ch01_zeros.py`
- 2 `ch02-siegel.tex` — `check_ch02_siegel.py`
- 3 `ch03-sieves.tex` — `check_ch03_sieves.py`
- 4 `ch04-largesieve.tex` — `check_ch04_largesieve.py`
- 5 `ch05-expsums.tex` — `check_ch05_expsums.py`

Part II **Additive Problems and Bounded Gaps**
- 6 `waring.tex` — `check_ch06_waring.py`
- 7 `three-primes.tex` — `check_ch07_threeprimes.py`
- 8 `ch08-gpy.tex` — `check_ch08_gpy.py`
- 9 `ch09-maynard.tex` — `check_ch09_maynard.py`

Part III **Structure in the Primes**
- 10 `ch10-halasz.tex` — `check_ch10_halasz.py`
- 11 `ch11-additive.tex` — `check_ch11_additive.py`
- 12 `ch12-roth.tex` — `check_ch12_roth.py`
- 13 `ch13-gowers.tex` — `check_ch13_gowers.py`
- 14 `ch14-critical.tex` — `check_ch14_critical.py`

Use the **printed number** in prose ("Chapter~8") or, better, `\ref` to the
chapter label (`ch:zeros`, etc.).

## Freedom

Everything may change: exercises, chapter and section titles, illustrations,
order of exposition inside a section. Use that freedom. You may retitle the
chapter and its sections, redraw or replace weak figures (keep the `\label` of
any figure you replace, on the new figure), rewrite any exercise (keep its
label and its place in the list so its number survives), and reorganise the
prose inside sections. The only fixed points are the numbers other volumes
cite, below.

## Hard rules (Volume 15 and others cite Volume 14 by number)

1. **Numbered statements are frozen.** Every `theorem`, `proposition`, `lemma`,
   `corollary`, `definition`, `example` environment that exists today stays, in
   the same order within its file, with the same environment name and `\label`.
   You may improve wording, not the mathematical content of the statement.
   Do **not** add new numbered statements of those kinds. Use the unnumbered
   forms `theoremx`, `propositionx`, `lemmax`, `corollaryx`, `definitionx`,
   `examplex`.
2. **Sections.** Existing numbered content sections keep their order (titles
   may improve). The section `What we proved, and what comes next` is
   **replaced** by the Volume 1 pattern: a new `\section{Workshop: <a
   question>}` and then an unnumbered `\section*{What this chapter prepares}`,
   both placed just before `\section{Exercises}`. Keep any `\label` that sat in
   the replaced section.
3. **Exercises are appended.** Existing exercises keep order and labels. New
   exercises go at the end of the list, each with `\begin{hint}{label}` in
   Hints and `\begin{solution}{label}` in Solutions, in the same order, using
   `\idea` and `\writeup` like the existing ones.
4. **Every existing `\label` must still exist.** New labels are unique across
   the volume: prefix them with `c<printed chapter number>:`, e.g.
   `c8:ex:twin`, `c8:fig:weights`, `c8:eg:tuple`, `c8:sec:workshop`. New
   figure files are `volume14-primes/figures/c08-<name>.tex` (two-digit printed
   number).
5. **`examplex` is unnumbered.** Never write `Example~\ref{c8:eg:...}`: it
   prints a section number. Refer to it by words ("the example of the
   tuple $(0,2,6)$ above") or by `page~\pageref{...}`.
6. **Proofs** may be rewritten for clarity and to remove repetition, but must
   stay complete and correct. Read each edited proof as a hostile examiner.
   Check every number you add with a short Python computation (sympy, mpmath,
   numpy, scipy are installed). Your chapter's `review/volume14-rewrite/check_*.py`
   holds the existing number checks: run it at the end (from inside
   `review/volume14-rewrite/`), and if you change a printed number on purpose,
   update that check. Add checks for the new numbers you print, in the same
   file.
7. **EPUB-safe LaTeX.** The EPUB math renderer needs braced accent arguments
   (`\hat{\chi}`, `\bar{z}`, `\tilde{f}`, never `\hat\chi`), and rejects
   `\qedhere` inside display math. Formal boxes (`examplex`, `think`, theorem
   environments) cannot break across pages: keep each `examplex` under about
   two-thirds of a page; split a long one in two. No TikZ `ball color`,
   shading or opacity: flat fills only (KDP print parity check).
8. **Portraits.** Do not add image files. Where a portrait belongs (once per
   chapter, the mathematician the chapter is really about, near where their
   idea enters), put one comment line
   `% PORTRAIT: <Name> — <one-line reason>` at that spot. The lead editor fills
   these from photos already in the repository or freely licensed sources.
9. Touch **only your assigned chapter files**, new figure files you create, and
   your chapters' `review/volume14-rewrite/check_*.py`. Do not edit
   `main.tex`, `common/`, the preface, other volumes or other chapters. Do not
   run any `git` command. Do not run `./build.sh`.

## What each chapter needs (targets, not quotas)

- **Opening in the Volume 1 manner.** Keep the epigraph block and a concrete
  opening (a computation the reader can redo: a table of gaps, a sieve run by
  hand on 1–100, a sum of three primes for 21, a set without progressions).
  Then a short plain paragraph saying what the chapter needs and why. History
  in one or two checked, dated sentences.
- **5 or more new figures** (TikZ), in
  `volume14-primes/figures/c0N-<name>.tex` (or `c1N-`), included with
  `\begin{figure}[ht]\centering\fig{c0N-<name>}\caption{...what to see...}\label{cN:fig:<name>}\end{figure}`.
  Data plots computed in Python (prime counts in short intervals, the sieve
  weights $\lambda_d$, $|S(\alpha)|$ on the circle with major arcs shaded,
  partial sums of $\mu$, zeros of $\zeta$ plotted, $3$-AP-free sets, a Gowers
  box), schematic diagrams (zero-density rectangles, major/minor arc split,
  the parity problem as two columns). Colours: `MidnightBlue`, `BrickRed`,
  `black`, `gray`, `white` and tints such as `MidnightBlue!15`.
  `font=\scriptsize` or `\small` labels; `thick` strokes. Look at the existing
  figures in `volume14-primes/figures/` for the pattern. Compute coordinates
  with Python and write them into the TikZ file (keep files under ~400 points).
  Captions say what to see. Refer to every figure in the text. Compile each
  new figure alone (repo root):
  `xelatex -interaction=nonstopmode -halt-on-error -output-directory=/tmp/<you> -jobname=<name> "\def\FIG{volume14-primes/figures/<name>}\input{tools/figure.tex}"`
  then `pdftoppm -r 110 -png /tmp/<you>/<name>.pdf /tmp/<you>/<name>` and look
  at the PNG with the Read tool. Fix overlaps and clipped labels. The wrapper
  knows `\N \Z \Q \R \C` only: write other macros out in figures. If `xelatex`
  is not installed yet when you start (check `command -v xelatex`), write the
  figures first and compile them at the end; it is being installed.
- **5 or more new worked examples** (`examplex`) with real numbers, computed
  out in full, placed *before* the general statement they illustrate. Here
  "real numbers" means: Selberg's sieve weights for $D=10$ written out;
  $\sum_{n\le 100}\mu(n)$; the singular series for $(0,2)$ and $(0,2,6)$;
  $r_3(21)$ counted; $|A+A|$ for $A=\{1,2,4,8\}$; the $U^2$ norm of a set in
  $\Z/7$; a mollified $\zeta$ value; a Kloosterman sum mod $7$.
- **3 or more new `think` boxes** where a reader should guess first; answer
  each in the text that follows.
- **Motivate before defining** at the key definitions and theorems: one small
  case, then the general statement.
- **One workshop section** `\section{Workshop: <a question>}`: a problem
  worked the way it is found (small cases, a failed attempt, the change of
  view, the clean argument), as in Volume 1. It may end with
  `\subsection*{Try it, then take a hint}`.
- **The bridge** `\section*{What this chapter prepares}`: two short
  paragraphs. The first says in plain words what the chapter built (name the
  two or three results that matter; do not list lemma numbers). The second
  names the one question the next chapter answers, concretely, with a number
  or object. Model: `volume1-first-principles/chapters/ch04-inequalities.tex`
  near line 705. Chapter 14 hands over to Volume 15, *Order and Chance*
  (which regularities a random model predicts, which a theorem guarantees,
  which are only believed: Cramér's model, GUE statistics).
- **3 new exercises** (mix of ★ and ★★), each with hint and full solution.
- **Break up dense paragraphs.** One idea per sentence; one job per paragraph.
- **Remove audit residue.** Say once, where it matters, that a result is
  quoted and where it is proved. Do not repeat it in the caption, the hint,
  the solution and the sources. Delete sentences that answer a reviewer.
- **Cross-volume references.** Keep every existing citation to other volumes
  by number (CI checks that they resolve). Do not add new citations by
  statement number to other volumes; "Volume~6" alone is fine. Never write
  "Volume 14" inside Volume 14.
- **Voice pass** at the end: read it aloud in your head against the Volume 1
  passages. Short sentences, concrete, no filler (*delve, robust,
  comprehensive, seamless, leverage, landscape, journey, pivotal, crucial,
  realm, underscore, intricate, "it is important to note"*), no "In this
  section we will". Do not mention notebooks, earlier editions or reviews.
- Keep "Sources and further reading"; add any source you use. Check any
  historical claim you add (date, place, paper) before you write it; if you
  cannot check it, leave it out.

## Report back

Reply with: new figures (file + one-line content); new
examplex/think/workshop/exercise labels; any statement whose wording you
changed; any mathematical concern you found in the original (with location)
and what you did; portraits requested; removed labels (should be none). Before
replying, run from the repo root and include the output of
`python3 review/volume14-v1-style/check_unit.py volume14-primes/chapters/<file>`
and your chapters' number checks.
