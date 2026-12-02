# Volume 10 review, round 4

Reviewed main at `87f0f554cb166150d736e35449e874af69ab6e44`.

**Score: 10/10.** Counts: 0 critical, 0 major, 0 minor. Regression count: 0.

## Scope

This pass reviewed the combined Volume 10 loop diff from
`00c1695fe63887d81af681e2c11d33ab0520c63b` through the round-3 merge tip,
rather than the isolated fix branches. Every changed book passage from rounds
1--3 was read with its surrounding statement, proof, example or solution.

The five round-1 repairs remain correct: the incomparability argument for the
type-(b) primes of `Z[x]`; the dimension citation for `Z[sqrt(-5)]`; the
conjugation computation in Schreier's extension construction; the kernel
generator in the cyclic cohomology solution; and the row-column intersection
in the transposition-character proof. The round-2 nilradical citation still
names the exercise that proves the intersection-of-primes statement. The two
round-3 repairs now derive the uniformiser form on the fraction field and apply
the dihedral relation to a linear character rather than to the group element.

The repository's earlier complete Volume 10 review covers all 180 formal
statements and all 116 exercise/hint/solution sets. This round used that record
as the baseline and checked the complete review-loop delta for regressions and
new local gaps. The source still contains 11 chapters, 336 labels, 116 hints
and 116 solutions. No repair changes a statement number, label, figure command
or another volume.

## Verification

- All eleven `review/volume10-rewrite/check_*.py` mathematical audit scripts
  exited 0.
- `python3 tools/cross_volume_citations.py` exited 0 against 5,448 numbered
  statements. The checker verifies that a cited number and kind exist; it does
  not by itself establish that the statement is semantically the required fact.
  The citations introduced or relied on by the loop repairs were also read in
  context.
- Duplicate-label, explicit-reference, TODO/FIXME and `git diff --check` scans
  were clean. Every exercise has one hint and one solution.
- Each fix branch had an independent approval note and a successful
  exact-final-head `Build books` run before its SHA-guarded squash merge:
  #401 run 46291692052; #402 46291585561; #403 46293168737;
  #404 46291825847; #405 46293575392; #407 46301709784;
  #415 46312277091; #416 46312757004. In every run all non-skipped
  jobs succeeded and `publish` was skipped.

A combined local `./build.sh --pdf-only volume10-abstraction` attempt did not
reach the manuscript: the selected environment's TeX installation has no
`xelatex.fmt`. No local build success is claimed. The exact-head CI builds
above supply the production build evidence for every merged source change.

## Verdict

No open mathematical issue remains in the Volume 10 review loop. Stop at round
4 under the loop rule.
