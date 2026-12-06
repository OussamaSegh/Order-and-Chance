# Volume 11, third pass: whole-Part reading

Loops 1 and 2 (PRs 451, 457) rewrote and checked each chapter on its own. This
pass reads each Part from start to finish, as a student would, and fixes what
only shows up across chapters. `BRIEF.md` rules still hold (frozen numbered
statements, labels, exercise positions; `cN:` prefixes; no git commands except
read-only `git diff`/`git show`; no `./build.sh`). Touch only the chapter files
of your Part, their figures and their `review/volume11-rewrite/check_*.py`.

Look for:
1. **Notation drift.** The same object written two ways in different chapters
   (`\mathbb E` vs `E`, `\ln` vs `\log`, `d_{TV}` vs `\|\cdot\|`, `S_n` centred or
   not, `\varepsilon_n` vs `\epsilon_n`). Pick the majority form for the Part and
   say what you chose.
2. **Repeats.** The same fact, example or definition explained in full in two
   chapters. Keep the fuller one and replace the other with a one-line pointer.
3. **Forward and backward promises.** "As we will see in Chapter k", "recall
   from Chapter j": check each one lands on something real.
4. **Difficulty jumps.** A place where a reader who has read only the earlier
   chapters cannot follow: a term used before it is defined, a tool used that the
   volume never introduced. Add the missing sentence or pointer.
5. **Rhythm.** Openings that all start the same way; bridges that all end with
   the same formula ("The next question is ..."); vary them so the Part reads as
   one book.
6. **Exercises.** Star ratings consistent across the Part; no two exercises in
   the Part asking the same thing.
7. **Rendered book.** `build/volume11-randomness/main.pdf` is current. Skim
   your Part's pages at `pdftoppm -r 50` for anything odd at page level (a float
   left far from its text, a widowed heading, a page mostly blank).

Run `check_unit.py` on your files, your chapters' number checks, and the two
citation tests before reporting. Report a short list of fixes by category.
