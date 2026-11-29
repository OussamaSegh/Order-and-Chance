# Volume 9 review loop — handoff

Fresh agents continue from this file and the tracking pull request alone. The book sources live in `volume9-shapes`. The intent note is `docs/plan/book-09.md`. Do not edit book source on the tracker branch. A Volume 10 review loop is running in parallel. Do not touch its branches or its book: `review/v10-loop-tracker`, `review/v10-round1`, any `fix/v10-*` branch, and `volume10-abstraction/`. Do not touch the Volume 7 or Volume 8 loop branches: `review/v7-loop-tracker`, `review/v7-round1`, `review/v7-round2`, `review/v7-round3`, `review/v8-loop-tracker`, `review/v8-round1` through `review/v8-round6`, and any `fix/v7-*` or `fix/v8-*` branch.

## Goal

Bring Volume 9 to 10/10. The loop is: independent review, then one small fix pull request per issue (do not bundle), then a distinct second reviewer per fix who writes a note under `docs/review/` on the fix branch, then a SHA-guarded squash merge only when every non-skipped CI job is green on the exact reviewed head, then a fresh re-review that also checks every earlier-changed passage for regressions. Stop at 10/10 or after round 6, whichever comes first. At the end, Nori merges the review-only draft PRs and the tracker. Agents do not merge.

## Rules

- The author of a fix does not review it. Never call a self-review independent.
- Do not merge a later commit that the reviewer did not read. Do not merge anything. Nori merges.
- Never fabricate a check, a build, or a CI result. Say what was not checked. If you did not run `./build.sh`, say so.
- Never weaken a proof silently. Do not ask to drop content.
- Keep theorem numbering and labels stable. If a number must move, that is not this change; report it. Do not renumber.
- Do not change caption or diagram typography. Wording and numbers in captions may be proposed as a fix, not made by the reviewer.
- Keep numerical checks separate from proofs.
- No releases, no KDP uploads, and no force-push to `main`.
- Do not edit other volumes. Wrong numbers in another volume are fixed by correcting the citation in this volume, not by editing that volume.
- Do not touch these branches: `review/v7-loop-tracker`, `review/v7-round1`, `review/v7-round2`, `review/v7-round3`, `review/v8-loop-tracker`, `review/v8-round1` through `review/v8-round6`, and any `fix/v7-*` or `fix/v8-*` branch.
- A Volume 10 review loop is running in parallel. Do not touch `review/v10-loop-tracker`, `review/v10-round1`, or any `fix/v10-*` branch. Do not edit Volume 10.
- Volume 1 sets the chapter counter to \(-1\), so its first chapter is Chapter 0. Theorem, proposition, lemma, corollary, definition, and example share one counter. Check a cross-volume citation against the source before flagging it. `python3 tools/cross_volume_citations.py` only checks that a number exists and has the cited kind. It does not check definitions, examples, or whether the existing statement is the fact the sentence names. If you run it, report the exit code and that limitation.
- Do not edit book source on the tracker branch or on a review-round branch.

## Repository

- Repo: `github.com/OussamaSegh/Order-and-Chance`
- Loop base: `00c1695fe63887d81af681e2c11d33ab0520c63b`
- That SHA was `origin/main` when this handoff was opened.
- Tracker branch: `review/v9-loop-tracker`
- Tracker pull request: https://github.com/OussamaSegh/Order-and-Chance/pull/391 (draft). Do not merge.
- Sources: `volume9-shapes`
- Intent: `docs/plan/book-09.md`

This opening did not run `./build.sh`. No CI result is recorded here.

## Rounds

| Round | Base SHA | Score | Review | Status |
| --- | --- | --- | --- | --- |
| 1 | `00c1695fe63887d81af681e2c11d33ab0520c63b` | unknown until the round-1 review lands | forthcoming on branch `review/v9-round1` as `docs/review/volume9-round1-review.md` | not scored |

## Already on main

Historical record only. These notes are not the score of this loop. Round 1 of this loop has not been scored yet.

| Item | Record |
| --- | --- |
| 13 November independent scored read, overall 8 | `docs/review/volume9-independent-scored-read-2026-11-13.md` |
| Series sequential review, 9/10, V9-001 through V9-004 | `docs/review/series-sequential-review/volume9.md` |
| Fix PR #262 | merge `c4ae7e17587709a0b8d3883cc3de6959791ded3f`. Second review: `docs/review/volume9-fix-second-review-2026-11-22.md` |

## Next step

Wait for the round-1 independent review on `review/v9-round1`. Do not open a fix before that review exists. Nori launches fix authors and second reviewers. Agents do not merge.

## Do not

- Edit other volumes.
- Close or reopen review logs already on `main`.
- Upload to KDP or make a release.
- Force-push `main`.
