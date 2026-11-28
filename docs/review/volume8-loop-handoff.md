# Volume 8 review loop — handoff

Fresh agents continue from this file alone. The book sources live in `volume8-analysis/`. The intent note is `docs/plan/book-08.md`. Do not edit book source on the tracker branch. A Volume 7 loop may still be open. Do not touch its branches, including `review/v7-loop-tracker`, `review/v7-round1`, `review/v7-round2`, and `review/v7-round3`. Ignore Volume 7 merges on `main` except as the base you branch from.

Round 1 reviewed `8f149efcbe0e4f6ad85fc3a7ae4447116c938dfa`. That SHA is `origin/main` at review time. Volume 8 at that SHA is the text scored in round 1.

- Tracker PR: https://github.com/OussamaSegh/Order-and-Chance/pull/362 (draft), branch `review/v8-loop-tracker`. The head is the tip of that branch.
- Round-1 review PR: https://github.com/OussamaSegh/Order-and-Chance/pull/361 (draft), head `c13ceeab9030fa2d68c090121afb7a44d39ce6b7`, branch `review/v8-round1`, file `docs/review/volume8-round1-review.md`.

## Goal

Bring Volume 8 to 10/10. The loop is: review, then one small fix PR per issue, then a distinct second reviewer per fix (a note `docs/review/volume8-rR-NNN-review.md` on the fix branch), then a SHA-guarded squash merge once CI is green on the exact reviewed head, then a fresh re-review that also checks every earlier-changed passage for regressions. At most 6 rounds. At the end, merge the review-only draft PRs and the tracker, and confirm main CI is green.

## Rules

- One fix PR per issue. Do not bundle issues.
- A distinct second reviewer writes `docs/review/volume8-rR-NNN-review.md` on each fix branch. The author of the fix does not review it.
- CI must be green on the exact reviewed head before a squash merge. Record the reviewed head and the merge SHA in a tracker comment. Do not merge a later commit that the reviewer did not read.
- Re-review each round, including a regression check of every passage changed in earlier rounds. Stop at 10/10 or after round 6.
- Never fabricate a check, a build, or a CI result. Say what was not checked.
- Never weaken a proof silently.
- Keep theorem numbering stable. If a number must move, update cross-references across the whole series in the same change.
- Do not change caption or diagram typography. Wording and numbers in captions may change.
- Keep numerical checks separate from proofs.
- No releases, no KDP uploads, and no force-push to `main`.
- Do not edit other volumes. Wrong numbers in another volume are fixed by correcting the citation in Volume 8, not by renumbering that volume.
- Do not touch the Volume 7 branches.
- Volume 1 sets the chapter counter to \(-1\), so its first chapter is Chapter 0. Theorem, proposition, lemma, corollary, definition, and example share one counter. Check a cross-volume citation against the source before flagging it. `python3 tools/cross_volume_citations.py` checks that a number exists and has the right kind. It does not check definitions, examples, or whether the existing statement is the fact the sentence names.

## Round and score

| Round | Base SHA | Score | Review | Status |
| --- | --- | --- | --- | --- |
| 1 | `8f149efcbe0e4f6ad85fc3a7ae4447116c938dfa` | 8/10 | https://github.com/OussamaSegh/Order-and-Chance/pull/361 head `c13ceeab9030fa2d68c090121afb7a44d39ce6b7` | open, not merged |

Score reason, short. No numbered theorem is false. The Hilbert–Schmidt example cites Volume 7, Theorem 9.4 for a rectangle approximation that theorem does not prove, and nine local sentences are false or name the wrong result. The round-1 reviewer did not run `./build.sh`.

## Open issues

All ten are open. None is merged. Line numbers are on `8f149efcbe0e4f6ad85fc3a7ae4447116c938dfa`.

| Issue | Severity | File:line | Problem |
| --- | --- | --- | --- |
| V8-R1-001 | major | `volume8-analysis/chapters/ch03-operators.tex:72` | Volume 7, Theorem 9.4 does not approximate product sets by rectangles. The Hilbert–Schmidt compactness step, reused at `ch04-spectral.tex:309`, does not close. |
| V8-R1-002 | minor | `volume8-analysis/chapters/ch02-hilbert.tex:53` | The caption says every supporting angle is obtuse. The inequality is \(\le 0\), so right angles occur. |
| V8-R1-003 | minor | `volume8-analysis/chapters/spectral-expansion.tex:272` | Connectedness and trace zero give \(\lambda>0\), not \(\lambda<d\). The exercise already assumes \(\lambda<d\). |
| V8-R1-004 | minor | `volume8-analysis/chapters/ch05-fourier.tex:204` | Exercise 10.1 of Volume 7 is general Young, not an endpoint. The endpoints are Proposition 10.9. |
| V8-R1-005 | minor | `volume8-analysis/chapters/ch05-fourier.tex:217` | Theorem 10.10(b) is uniform convergence. Smooth compactly supported approximants are Theorem 10.11. |
| V8-R1-006 | minor | `volume8-analysis/chapters/ch07-finite.tex:484` | The two-square criterion for primes \(p\ge 7\) is not checked at \(p=2\). The solution says both directions are proved. |
| V8-R1-007 | minor | `volume8-analysis/chapters/ch09-complex.tex:204` | Volume 6, Lemma 6.5 bounds derivatives of \(h\), not the modulus of \(h\). The constant \(6A_R\) is right and comes from the coefficient bound in that proof. |
| V8-R1-008 | minor | `volume8-analysis/chapters/ch09-complex.tex:305` | Volume 5, Theorem 5.13 is real reflection. \(\|\Gamma(iy)\|^2\) needs Theorem 9.36(c). |
| V8-R1-009 | minor | `volume8-analysis/chapters/ch09-complex.tex:471` | The same real theorem is cited for \(\Gamma(s)\Gamma(1-s)\) on a complex line. Cite Theorem 9.36(c). |
| V8-R1-010 | minor | `volume8-analysis/chapters/ch11-harder.tex:405` | The Gram matrix is Volume 1, Chapter 7, not Chapter 8. Chapter 8 is calculus. The Chapter 0 offset was applied. |

Counts: 0 critical, 1 major, 9 minor.

## CI runs

No fix has been opened. This handoff does not record a CI result. Do not treat an unread log as a pass.

## Exact next step

Round 1 is 8/10. The review is https://github.com/OussamaSegh/Order-and-Chance/pull/361, head `c13ceeab9030fa2d68c090121afb7a44d39ce6b7`, file `docs/review/volume8-round1-review.md`. No book source is changed. `./build.sh` was not run.

Next: fixer opens one PR per issue, starting with V8-R1-001 only. Branch from `8f149efcbe0e4f6ad85fc3a7ae4447116c938dfa`. A different reviewer writes `docs/review/volume8-r1-001-review.md` on that fix branch. Do not merge until CI is green on the reviewed head. Do not edit other volumes, and do not change theorem numbers.
