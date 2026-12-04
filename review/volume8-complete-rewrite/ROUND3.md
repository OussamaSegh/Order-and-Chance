# Volume 8, round 3: read it as a book

Rounds 1 and 2 (PRs 439, 440) rewrote and checked each unit on its own.
Round 3 reads a whole Part in order, as a reader would, and fixes in place
what only shows up across chapters. Hard rules of `BRIEF.md` still hold.

Read `docs/WRITING-STYLE.md` (Sound human) first. Then read your units in
book order, start to finish, and fix:

1. **Notation and terms.** The same object must have the same symbol and the
   same name across your units (inner-product convention, norms, Fourier
   normalisation e(x)=e^{2πix}, adjacency vs Laplacian eigenvalue order,
   spectrum notation). Where a unit uses a different convention, either align
   it or say so once, plainly, at first use.
2. **Repetition.** The same fact, story or example told twice: keep the
   better telling, replace the other with a short back-reference.
3. **Flow.** Each chapter opening picks up where the previous bridge left
   off. Forward references point to the right place.
4. **Sound human pass.** Read aloud in your head. Fix any sentence that a
   good human writer would not write: stacked abstractions, rhythm that is
   all the same length, "This shows that", "Thus" chains, defensive asides.
5. Any mathematical or factual error you meet: fix it and add a check to the
   unit's `review/volume8-rewrite/check_*.py`.

Do not compile figures this round unless you change one. Finish with
`check_unit.py` (PASS), `check_unnumbered_refs.py` (0) and the unit check
scripts. Report in under 250 words: what you fixed, worst 3 named.
