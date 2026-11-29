# Volume 10 review loop — handoff

This file is the state of the Volume 10 fix-and-review loop. Fresh agents continue from this file and from the tracking pull request alone.

The book sources live in `volume10-abstraction`. The intent note is `docs/plan/book-10.md`. Do not edit book source on the tracker branch. Do not edit book source on a review-round branch.

A Volume 9 review loop is running in parallel. Do not edit `volume9-shapes`. Do not touch `review/v9-loop-tracker`, `review/v9-round1`, or any `fix/v9-*` branch.

Do not touch the Volume 7 or Volume 8 loop branches listed in the rules.

- Tracker pull request: https://github.com/OussamaSegh/Order-and-Chance/pull/392 (draft), branch `review/v10-loop-tracker`. The head is the tip of that branch.

## Goal

Bring Volume 10 to 10/10. The loop is: independent review, then one small fix pull request per issue (do not bundle), then a distinct second reviewer per fix who writes a note under `docs/review/` on the fix branch, then a SHA-guarded squash merge only when every non-skipped CI job is green on the exact reviewed head, then a fresh re-review that also checks every earlier-changed passage for regressions. Stop at 10/10 or after round 6, whichever comes first. At the end, Nori merges the review-only draft PRs and the tracker. Agents do not merge.

## Rules

- The author of a fix does not review it. Never call a self-review independent.
- Do not merge a later commit that the reviewer did not read. Do not merge anything. Nori merges. Nori squash-merges only when every non-skipped CI job is green on the exact reviewed head: `gh pr merge --squash --match-head-commit <SHA>`.
- Never fabricate a check, a build, or a CI result. Say what was not checked. If you did not run `./build.sh`, say so.
- Never weaken a proof silently. Do not ask to drop content.
- Keep theorem numbering and labels stable. If a number must move, that is not this change; report it. Do not renumber.
- Do not change caption or diagram typography. Wording and numbers in captions may be proposed as a fix, not made by the reviewer.
- Keep numerical checks separate from proofs.
- No releases, no KDP uploads, and no force-push to `main`.
- Do not edit other volumes. Wrong numbers in another volume are fixed by correcting the citation in this volume, not by editing that volume.
- Do not touch these branches: `review/v7-loop-tracker`, `review/v7-round1`, `review/v7-round2`, `review/v7-round3`, `review/v8-loop-tracker`, `review/v8-round1` through `review/v8-round6`, and any `fix/v7-*` or `fix/v8-*` branch.
- Volume 1 sets the chapter counter to \(-1\), so its first chapter is Chapter 0. Theorem, proposition, lemma, corollary, definition, and example share one counter. Check a cross-volume citation against the source before flagging it. `python3 tools/cross_volume_citations.py` only checks that a number exists and has the cited kind. It does not check definitions, examples, or whether the existing statement is the fact the sentence names. If you run it, report the exit code and that limitation.
- Do not edit book source on the tracker branch or on a review-round branch.
- Score out of 10. Critical = false statement or broken proof. Major = genuine gap or a wrong citation of a needed result. Minor = local slip or a missing one-line reason. 10/10 means nothing open.

## Repository

- Repo: `github.com/OussamaSegh/Order-and-Chance`
- Loop base: `00c1695fe63887d81af681e2c11d33ab0520c63b`. That SHA is `origin/main` when this handoff was opened. Do not update this branch onto a newer `main`.
- Sources: `volume10-abstraction`
- Intent: `docs/plan/book-10.md`
- Tracker branch: `review/v10-loop-tracker`

This opening did not run `./build.sh`. No CI job was read. This file records no CI result.

## Round and score

| Round | Base SHA | Score | Review | Status |
| --- | --- | --- | --- | --- |
| 1 | `00c1695fe63887d81af681e2c11d33ab0520c63b` | unknown | forthcoming on branch `review/v10-round1` as `docs/review/volume10-round1-review.md` | not scored |

The score stays unknown until the round-1 review lands. Do not invent one.

## Already on main

Historical record only. This is not the loop score.

Round 1 of this loop has not been scored yet.

The series sequential review scores the volume 9/10 and lists V10-001 through V10-006 in `docs/review/series-sequential-review/volume10.md`.

Fix PR #263 merged as `07b84738c6e195d2fb00fd7b35f15e441c23a0ea`. The second review is `docs/review/volume10-fix-second-review-2026-11-22.md`.

After that merge, `volume10-abstraction/chapters/ch07-groupcoh.tex` changed in `68261d60d6ec4196c692eaed0e310d1cd815954c`, and `volume10-abstraction/chapters/ch09-symmetric.tex` changed in `19883eefef35f625fb83a3d560766353a514e1c9`. Round 1 must read the current files. Do not treat those later commits as reviewed.

## Next step

Wait for the round-1 independent review on `review/v10-round1`. The file is `docs/review/volume10-round1-review.md`. Do not open a fix before that review exists. Nori launches fix authors and second reviewers. Agents do not merge.

## Do not

- Edit other volumes.
- Close or reopen review logs already on main.
- Upload to KDP or make a release.
- Force-push `main`.
