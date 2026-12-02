# Volume 9 review, round 4

Reviewed main at `ebce1a60d5c4430103a5a3fafb40ae8056d4323b`.

**Score: 10/10.** Counts: 0 critical, 0 major, 0 minor. Regression count: 0.

## Scope

This pass reviewed the combined Volume 9 loop diff from
`00c1695fe63887d81af681e2c11d33ab0520c63b` through the round-3 merge tip,
rather than the isolated fix branches. Every changed book passage from rounds
1--3 was read with its surrounding statement, proof or solution. The nine
round-3 repairs are present together on main:

- the lift-endpoint citation and the unitary-eigenvalue citation;
- flat-torus (L^2) orthogonality and the complex-eigenvalue Green argument;
- the Girard antipodal-area count and normal-section curvature derivation;
- the Cassini non-openness check and two-link-arm boundary comparison;
- the tangent-space differential in the hairy-ball proof.

The earlier Sard, shoelace, Haar uniqueness, skew-lines, Hermite quotient,
Bézout tangent, Cassini-caption and spherical-count repairs remain correct.
No repair changes a theorem number, label, figure command or unrelated volume.

The repository's earlier complete Volume 9 review records already cover all 302
original formal statements and all 288 exercise/hint/solution sets. This round
used those records as the baseline and checked the complete review-loop delta
for regressions and new local gaps.

## Verification

- All twelve `review/volume9-rewrite/check_*.py` numerical/mathematical audit
  scripts exited 0.
- `python3 tools/cross_volume_citations.py` exited 0 against 5,448 numbered
  statements. This checker verifies that a cited number and kind exist; it does
  not by itself prove that the cited statement is semantically the required fact.
- Duplicate-label, TODO/FIXME and `git diff --check` scans were clean.
- Each round-3 fix branch had an independent approval note and a successful
  exact-final-head `Build books` run before its SHA-guarded squash merge:
  #418 run 46315088815; #419 46915565876; #420 46915590310;
  #421 46915582396; #422 46915587909; #423 46915593678;
  #424 46915806617; #425 46915606710; #426 46915575995.
  In each run the non-skipped jobs succeeded and `publish` was skipped.

A combined local `./build.sh --pdf-only volume9-shapes` attempt did not reach
the manuscript: the selected environment's TeX installation has no
`xelatex.fmt`. No local build success is claimed. The exact-head CI builds
above supplied the production build evidence for each merged change.

## Verdict

No open mathematical issue remains in the Volume 9 review loop. Stop at round
4 under the loop rule.
