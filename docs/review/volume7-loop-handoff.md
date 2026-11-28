# Volume 7 review loop — handoff

Fresh agents continue from this file alone. The book sources live in `volume7-spaces/`. The intent note is `docs/plan/book-07.md`. Do not edit book source on the tracker branch. A Volume 6 loop is running in parallel. Do not touch its branches, including `review/v6-loop-tracker` and `review/v6-round1`. Ignore Volume 6 merges on `main`.

Round 2 reviewed `b8f3437d9bb38a4d1ada58ab04ba6890962fd9db`. That SHA is `origin/main` after the squash merge of #352. Volume 7 at that SHA is the text scored in round 2.

Round 3 reviewed `a52c5f278babcfc8f543e83f7e49277293b9c6bf`. That SHA is `origin/main` after the squash merge of #356. Volume 7 at that SHA is the text scored in round 3.

- Tracker PR: https://github.com/OussamaSegh/Order-and-Chance/pull/331 (draft), branch `review/v7-loop-tracker`. The head is the tip of that branch.
- Round-1 review PR: https://github.com/OussamaSegh/Order-and-Chance/pull/330 (draft), head `7d021f907c2d2948f0a9ec5fe80974645dc2204a`, branch `review/v7-round1`, file `docs/review/volume7-round1-review.md`.
- Round-2 review PR: https://github.com/OussamaSegh/Order-and-Chance/pull/355 (draft), head `6799f92bcc3cbc5463e9faccb21bde759e665638`, branch `review/v7-round2`, file `docs/review/volume7-round2-review.md`.
- Round-3 review PR: https://github.com/OussamaSegh/Order-and-Chance/pull/357 (draft), head `1174f15e3bfaac6563fca008e32421e2699bea2d`, branch `review/v7-round3`, file `docs/review/volume7-round3-review.md`.

## Goal

Bring Volume 7 to 10/10. The loop is: review, then one small fix PR per issue, then a distinct second reviewer per fix (a note and an issue log in `docs/review/volume7-rN-NNN-review.md` on the fix branch), then a SHA-guarded squash merge once CI is green on the exact reviewed head, then a fresh re-review that also checks every earlier-changed passage for regressions. At most 6 rounds. At the end, merge the review-only draft PRs and the tracker, and confirm main CI is green.

## Rules

- Never fabricate a check, a build, or a CI result. Say what was not checked.
- Never weaken a proof silently.
- Keep theorem numbering stable. If a number must move, update cross-references across the whole series in the same change.
- Do not change caption or diagram typography. Wording and numbers in captions may change.
- Keep numerical checks separate from proofs.
- No KDP uploads, and no force-push to `main`.
- Do not edit other volumes. Wrong numbers in another volume are fixed by correcting the citation in Volume 7, not by renumbering that volume.
- Do not touch the Volume 6 branches.
- Volume 1 sets the chapter counter to \(-1\), so its first chapter is Chapter 0. Theorem, proposition, lemma, corollary, definition, and example share one counter. Check a cross-volume citation against the source before flagging it.
- Jordan is a chapter of Volume 7, so the printed numbers are one chapter later than the plan's "Theorem 8.6 / 8.8". Fubini is Theorem 9.6 and change of variables is Theorem 9.8. Do not renumber them.

## Round and score

| Round | Base SHA | Score | Review | Status |
| --- | --- | --- | --- | --- |
| 1 | `af3f9afbaee7b76237f8b9ad085420fda82d328f` | 8/10 | https://github.com/OussamaSegh/Order-and-Chance/pull/330 head `7d021f907c2d2948f0a9ec5fe80974645dc2204a` | open, not merged |
| 2 | `b8f3437d9bb38a4d1ada58ab04ba6890962fd9db` | 9/10 | https://github.com/OussamaSegh/Order-and-Chance/pull/355 head `6799f92bcc3cbc5463e9faccb21bde759e665638` | open, not merged |
| 3 | `a52c5f278babcfc8f543e83f7e49277293b9c6bf` | 10/10 | https://github.com/OussamaSegh/Order-and-Chance/pull/357 head `1174f15e3bfaac6563fca008e32421e2699bea2d` | open, not merged |

Score reason, short. Round 1 is unchanged: one false numbered statement and eighteen local sentences, score 8/10. Round 2 found those nineteen fixes in place and no regression. One minor citation remains: the preface debt table says Volume 5, Chapter 5 named Fubini and the change of variables, and that chapter does not. The round-2 reviewer did not run `./build.sh`. Round 3 found that citation corrected, re-read every round-1 and round-2 passage, and re-derived the Jordan chain, the later steps of the change of variables, and Tychonoff's maximality argument. No remaining issue. Regression count: 0. The round-3 reviewer did not run `./build.sh`.

## R1 fix merges

All nineteen round-1 fixes are squash-merged on `main`. The tip after #352 is `b8f3437d9bb38a4d1ada58ab04ba6890962fd9db`. Merge SHAs are the ones recorded in the tracker comments [issuecomment-7244852275](https://github.com/OussamaSegh/Order-and-Chance/pull/331#issuecomment-7244852275) and [issuecomment-7244900351](https://github.com/OussamaSegh/Order-and-Chance/pull/331#issuecomment-7244900351). Those comments record CI green on every reviewed head: list, debs, build (`volume7-spaces`), and site success, with publish skipped. This handoff does not re-open those Actions logs.

| Issue | PR | Reviewed head | Merge SHA |
| --- | --- | --- | --- |
| V7-R1-001 | https://github.com/OussamaSegh/Order-and-Chance/pull/333 | `0ec88ad46020af6577cc20e3cb7f2fe33a5cc72d` | `1d49b9c06c5387fec65e6d65a48d7f37ded51b74` |
| V7-R1-002 | https://github.com/OussamaSegh/Order-and-Chance/pull/334 | `25b77fc30bb2b7a6b9e9c916e4fc5a2a13ffb84a` | `14371e40432f2e3b816ca9e948a1de95dfd5eb61` |
| V7-R1-003 | https://github.com/OussamaSegh/Order-and-Chance/pull/335 | `3ebe465f069a4d1d0a09faa7850818d92d8f558a` | `edb090e1fb13a5138b180f3da9808bf41ad02e68` |
| V7-R1-004 | https://github.com/OussamaSegh/Order-and-Chance/pull/336 | `60409477c25a39cd512152a52b0eb78d83807515` | `7177e2f350f3ef7c8b809fcb7b91eb9f5904c1a9` |
| V7-R1-005 | https://github.com/OussamaSegh/Order-and-Chance/pull/337 | `85e906f5fc22d1af7636c1dd1d82b40ac7c92e08` | `98ad240288b288e14cd82dd5908e08031567140b` |
| V7-R1-006 | https://github.com/OussamaSegh/Order-and-Chance/pull/338 | `ecb8161d715317ac1bf823e2d377f6a7d4b3ed7d` | `b9b72fc475306b1f20beb8f5ff923a576446b031` |
| V7-R1-007 | https://github.com/OussamaSegh/Order-and-Chance/pull/339 | `ce42db37c3090ad92036cea19c31ac671e21901b` | `cd21ffb643839609c7e6de24b97f410cd4da2112` |
| V7-R1-008 | https://github.com/OussamaSegh/Order-and-Chance/pull/340 | `e06c06927342f969a96c867a499f1ef93ce065f5` | `bb085ba4f868541bb3406fc927d2748248043eed` |
| V7-R1-009 | https://github.com/OussamaSegh/Order-and-Chance/pull/341 | `80619bb924af5435f861953be26c3b54f4be019c` | `e7ea740cfe3ca7693393a7f43c62329cc56eb6ac` |
| V7-R1-010 | https://github.com/OussamaSegh/Order-and-Chance/pull/343 | `3b94c5803a2c3d422a001a95d76d76ce3276378f` | `9b363074cdc5236d000effbe89b435f7d7e5d5f2` |
| V7-R1-011 | https://github.com/OussamaSegh/Order-and-Chance/pull/344 | `43861b9403e3b3906f2c6e718b185ccfd61b5615` | `55f18f8d2ec8b4f9429478f3be08b192e26026ec` |
| V7-R1-012 | https://github.com/OussamaSegh/Order-and-Chance/pull/345 | `d7c7cee143a26f1e9d33af4b931a8ca60439696a` | `1b016dd50302cf792cc929840ab8b6d75339b23e` |
| V7-R1-013 | https://github.com/OussamaSegh/Order-and-Chance/pull/346 | `fc26906e4859c2d5120a03b83551b91572060f52` | `f159dc7b6c6ec0ea7f2577947d9ea8ee2cc633c4` |
| V7-R1-014 | https://github.com/OussamaSegh/Order-and-Chance/pull/347 | `bf7a61d77fa4b51f043917c4e8d5da0fdd0a778d` | `e9d112454f02541a945a6b3e8742234073bdccb2` |
| V7-R1-015 | https://github.com/OussamaSegh/Order-and-Chance/pull/348 | `efcf11bd964b9bdf0e0749ecaaed4b9f5b1cbfd2` | `3f85400cb50e0c99a5e993aafa8ac9f715a749d7` |
| V7-R1-016 | https://github.com/OussamaSegh/Order-and-Chance/pull/349 | `99b02388fecb612e37d7b8f330d200ed40181625` | `dc1afb9fd1e150cea33c66c7541111ed96bf60f5` |
| V7-R1-017 | https://github.com/OussamaSegh/Order-and-Chance/pull/350 | `13d1f01116c31377208d9b363f85a5d1a3064af5` | `228e3a1edf7aac30afb9190cb128fd1868621a0b` |
| V7-R1-018 | https://github.com/OussamaSegh/Order-and-Chance/pull/351 | `45ea677f558887da1d6e221c1116330e665dca2d` | `0a327eb248788d72eba28da704bdc88a402ac653` |
| V7-R1-019 | https://github.com/OussamaSegh/Order-and-Chance/pull/352 | `8056df8d74f49c47972c3c2a0121a8909d264bf9` | `b8f3437d9bb38a4d1ada58ab04ba6890962fd9db` |

Round 2 re-read every changed passage. Regression count: 0.

## CI runs

The two tracker comments above record CI green on every round-1 fix PR. Rounds 2 and 3 did not re-open those logs and did not run `./build.sh`. Do not treat an unread log as a pass by this reviewer.

## Open issues

None. The nineteen round-1 issues and the one round-2 issue are merged.

Counts: 0 critical, 0 major, 0 minor.

## R2 fix

Squash-merged. The reviewed head was `13af898de45d67ebe5e39f257d6ea50cacd742d0`. The merge SHA is `a52c5f278babcfc8f543e83f7e49277293b9c6bf`, recorded in tracker comment [issuecomment-7245587212](https://github.com/OussamaSegh/Order-and-Chance/pull/331#issuecomment-7245587212). That comment records CI green on the reviewed head. This handoff does not re-open that Actions log. The fixer did not run `./build.sh`.

| Issue | PR | Reviewed head | Merge SHA |
| --- | --- | --- | --- |
| V7-R2-001 | https://github.com/OussamaSegh/Order-and-Chance/pull/356 | `13af898de45d67ebe5e39f257d6ea50cacd742d0` | `a52c5f278babcfc8f543e83f7e49277293b9c6bf` |

Round 3 re-read this passage with the nineteen round-1 passages. Regression count: 0.

## Exact next step

Round 3 is 10/10. The review is https://github.com/OussamaSegh/Order-and-Chance/pull/357, head `1174f15e3bfaac6563fca008e32421e2699bea2d`, file `docs/review/volume7-round3-review.md`. No book source is changed. `./build.sh` was not run.

Next: coordinator merges review-only PRs and tracker.
