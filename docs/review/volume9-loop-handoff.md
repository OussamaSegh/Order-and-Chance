# Volume 9 review loop — closed at 10/10

## Outcome

The Volume 9 review loop is complete. It stopped after round 4 under the
terminal-score rule.

- Final score: **10/10**
- Open findings: **0 critical, 0 major, 0 minor**
- Regression findings: **0**
- Terminal source-tree SHA: `ebce1a60d5c4430103a5a3fafb40ae8056d4323b`
- Terminal review: PR #428, `docs/review/volume9-round4-review.md`

The loop changed only `volume9-shapes` and its review records. It did not
renumber statements, change figure commands, edit another volume, publish a
release, or upload to KDP.

## Review rounds

| Round | Reviewed base | Score | Findings | Review PR | Result |
| --- | --- | ---: | ---: | --- | --- |
| 1 | `00c1695fe63887d81af681e2c11d33ab0520c63b` | 9/10 | 6 minor | #393 | merged as `f9a579182f71efb0cce77deee86fdb5f2ee8d181` |
| 2 | `09721cfbdfa09c10b3b314596982c7f82b00da1c` | 9/10 | 5 minor | #408 | merged as `b9c21f72f7b608ed9c0a278174a1e5bd0893d6a2` |
| 3 | `a9e30d1f777aacb9f6a6e60a5c91ac9bb410e43d` | 9/10 | 9 minor | #417 | merged as `b73becac7aba98bf2387f04b0748a30766f7b7d5` |
| 4 | `ebce1a60d5c4430103a5a3fafb40ae8056d4323b` | **10/10** | **0** | #428 | merged as `ca364fabdae5d22689f679e7243b05bce788a261` |

Round 4 read the combined loop delta, including every earlier changed passage,
rather than treating the final fixes in isolation.

## Round-3 fixes and exact-head CI

Each round-3 issue had its own pull request and an independent second-review
note. Every non-skipped job in the cited exact-final-head `Build books` run
succeeded; `publish` was skipped. Each merge was SHA guarded and squashed.

| Fix PR | Build run | Merge SHA |
| --- | ---: | --- |
| #418 | 46315088815 | `8065e312d473a0f8fcbcfa7a20b5cd7f6fde97e0` |
| #419 | 46915565876 | `ebce1a60d5c4430103a5a3fafb40ae8056d4323b` |
| #420 | 46915590310 | `a5de018a3ccc0ff565d0fd620149048d16768c4b` |
| #421 | 46915582396 | `4fd05123585e06f374a0db7dae3a917d1c0172fd` |
| #422 | 46915587909 | `c35f30b550cc73b5825e05c619a6b41019ff181d` |
| #423 | 46915593678 | `4af9779f2235fb16ef3e48db9b03dbecb8f91e4b` |
| #424 | 46915806617 | `0cb3c3c309c42921d417ab5b3e5c82b958346f06` |
| #425 | 46915606710 | `3aa52bc6c0db55f048443d6a49016aec223246ff` |
| #426 | 46915575995 | `afd45754c2eb94edeef24ac212301f9fb9501119` |

## Terminal verification

- All twelve `review/volume9-rewrite/check_*.py` audit scripts exited 0.
- `python3 tools/cross_volume_citations.py` exited 0 and matched 5,448
  numbered statements. That check proves number/kind existence, not semantic
  suitability; relied-on citations were also read in context.
- Duplicate-label, TODO/FIXME, and `git diff --check` scans were clean.
- The combined local `./build.sh --pdf-only volume9-shapes` attempt did not
  reach the manuscript because the selected local TeX installation lacked
  `xelatex.fmt`. No local build success is claimed. The exact-head CI runs
  above are the production build evidence for the merged source changes.

## Status

Closed. No further Volume 9 fix or review round is required unless the source
changes after the terminal SHA.
