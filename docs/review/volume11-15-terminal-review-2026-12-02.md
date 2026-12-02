# Volumes 11–15 terminal loop review

## Outcome

The review loop for Volumes 11 through 15 is closed at **10/10** on main
commit `3e20c7ae3fa01322687048b40d688746f4984eac`.

| Volume | Earlier scored read | Earlier findings | Fix review | Current source-tree SHA | Terminal findings |
| --- | ---: | --- | --- | --- | --- |
| 11 — Randomness | 8/10 | 2 major, 7 minor | PR #264; two gaps repaired in the second review | `6c7f1717d8b28a1e95b41f40d8fc6b249c3a04ac` | 0 critical, 0 major, 0 minor |
| 12 — Random Motion | 9/10 | 4 minor | PR #265; no second-review defect | `a046ae848f78473ed143ee4deb4d5a9d223506de` | 0 critical, 0 major, 0 minor |
| 13 — Arithmetic | 8/10 | 1 major, 7 minor | PR #266; four proof gaps repaired in the second review | `6de72014ea29236ce45002ec549d4677c9b8a033` | 0 critical, 0 major, 0 minor |
| 14 — The Primes | 7/10 | 2 major, 6 minor | PR #267; one false pointer repaired in the second review | `501544d580505d1b8697c590331e7fbb96096777` | 0 critical, 0 major, 0 minor |
| 15 — Order and Chance | 8/10 | 11 minor | PR #268; two gaps repaired in the second review | `9d1b9391a334dace291cf694744fe6dd5fbd8cf0` | 0 critical, 0 major, 0 minor |

The earlier scored reads are
`docs/review/series-sequential-review/volume11.md` through `volume15.md`.
Their independent fix reviews are
`docs/review/volume11-fix-second-review-2026-11-22.md` through
`volume15-fix-second-review-2026-11-22.md`. This terminal pass did not merely
count those records: it reread every later source delta and reran the current
mathematical audits.

## Current-source delta read

The source changes after the exact heads recorded by the independent fix
reviews are small and were read in context.

- **Volume 11:** `ch04-clt.tex`. The span-one qualification and lattice
  statement are correct. Applying the local limit theorem to the Bernoulli
  count gives the factor `2/sqrt(n)` on the reachable parity lattice.
- **Volume 12:** `ch05-analysis.tex` and `ch11-logcorrelated.tex`. The exit-time
  argument justifies integrability before bounded convergence. The zeta
  maximum is now correctly stated as tightness for a uniformly sampled height;
  the two Arguin–Bourgade–Radziwiłł papers give the matching upper and lower
  bounds.
- **Volume 13:** `ch02-ideals.tex` and `ch10-cft.tex`. The integral basis for
  `Q(cuberoot(10))`, the quotient ring modulo 3, and
  `3 O = p^2 q` agree. The Volume 3 lemma pointer is corrected.
- **Volume 14:** `ch03-sieves.tex` and `ch09-maynard.tex`. The twin-prime parity
  discussion now distinguishes a proposed Chowla-based analogue from the
  proved two-list obstruction. The rational enclosure for `log(274)` certifies
  `M_582 > 4`, and the 582-prime tuple count and diameter are recomputed.
- **Volume 15:** `ch02-cramer.tex` and `ch14-meeting.tex`. The ledger now
  separates leading terms, proved bounds, conditional laws, quoted theorems,
  and conjectures. The Cramér gap statement uses the actual almost-sure limsup
  theorem rather than an informal largest-gap claim.

No new source defect was found in these deltas, and no earlier repair
regressed.

## Verification

- All 71 chapter audit scripts in `review/volume11-rewrite` through
  `review/volume15-rewrite` passed. Their numerical checks include the local
  limit example, Brownian exit times, the pure-cubic factorisation, the
  rational `M_582` certificate, and every Volume 15 ledger computation.
- The Volume 15 Chapter 2 checker formerly built an enclosing 510-million-entry
  sieve and an integer prefix array larger than 4 GB. It now sieves the 1,000
  short intervals independently, retains only the 51 required prefix counts,
  and reproduces every plotted point with bounded memory.
- `python3 tools/cross_volume_citations.py` passed and matched 5,448 numbered
  statements. Relied-on references in the changed passages were also read in
  context.
- The five volumes contain 2,144 labels in total, with zero duplicates and no
  TODO/FIXME marker.
- `git diff --check` passed.

The old `review/volume*-complete-rewrite` preservation guards compare the
repository with their pre-fix rewrite snapshots. They correctly report later
accepted edits as changes and are not current-source correctness failures.
Their example, figure-presence, and numerical subchecks passed.

The local TeX installation does not contain `xelatex.fmt`, so this pass does
not claim a new local PDF build. The terminal score concerns the current source,
proofs, examples, references, and executable audits. Publication, external
refereeing, and KDP upload remain outside this review.

## Terminal rule

The loop stops because every earlier finding is repaired, the combined later
delta has been reread, the executable and structural gates pass, and the open
finding count is zero. A new review round is required only if one of the five
source-tree SHAs changes.
