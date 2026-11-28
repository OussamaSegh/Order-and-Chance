# Volume 6 review loop — handoff

Fresh agents continue from this file alone. The book sources live in `volume6-crossroads/`. The intent note is `docs/plan/book-06.md`. Do not edit book source on the tracker branch.

Round 1 reviewed `1ccf4e181833cf50bb569e31f0e986124ed579b0`. Round 2 reviewed `614400b0061f715658cee0266f0b5b07640a7c77`, the book text after the seven round-1 fix merges. Volume 6 at that SHA is the text scored in round 2. The round-1 review then merged as `24ef1a84c134be92500e6704775cdc074298ae3f` and did not change `volume6-crossroads/`. The round-2 fix branches start from that main.

R1 8/10 #315 (merged `24ef1a84`). R2 9/10 #323. R3 9/10 #332. R4 9/10 #353. R5 9/10 #358. R6 10/10 #373. Round 6 found no regression in #316–#322, #324–#329, #342, #354, #359, or #360. No issue remains. Second review approved heads `26841ff90cf5f625ebebbaeee222ffe0c7865fad` and `18e1fdb395031138af4378f5c75afa9f1e4fd257`, merged as `84ea86c95d6f0a5d57d085b34383bfcb6d214019` and `48d34714f540f2337c6d68a65a2b3ed3ce1a730d`. The second squash is the Volume 6 text of round 6, and it is `origin/main`. This update did not re-read their Actions logs. #354 is merged as `4d9d7fb67990d53d87c43654f9dfbea111a333d3`. That squash is the Volume 6 text of round 5. Later commits on main, through `8f149efcbe0e4f6ad85fc3a7ae4447116c938dfa`, do not change `volume6-crossroads/`. The two fix branches were cut from that main.

- Tracker PR: https://github.com/OussamaSegh/Order-and-Chance/pull/314 (draft), branch `review/v6-loop-tracker`. The head is the tip of that branch.
- Round-1 review PR: https://github.com/OussamaSegh/Order-and-Chance/pull/315 (draft), head `797e63664cc972e362af575ec143f3464475e752`, branch `review/v6-round1`, file `docs/review/volume6-round1-review.md`.
- Round-2 review PR: https://github.com/OussamaSegh/Order-and-Chance/pull/323 (draft), head `6f6d501532670cd3c6e2ee1ac185fd5084678dd7`, branch `review/v6-round2`, file `docs/review/volume6-round2-review.md`. The first posting, head `0219f8a105140fa118d5d6b0066ae7bd06509c58`, said 10/10. The second, head `6909a9f82090c034858fb469fd7d56f73ad8cdb3`, said 9/10 with two minors.
- Round-3 review PR: https://github.com/OussamaSegh/Order-and-Chance/pull/332 (draft), head `f3bc865bd29984234da38fff751669a67300e817`, branch `review/v6-round3`, file `docs/review/volume6-round3-review.md`. Score 9/10. Regression count 0.
- Round-3 fix PR: https://github.com/OussamaSegh/Order-and-Chance/pull/342, head `a802f8cb3bec11b445a82e92deca2c2f6033ac62`, CI run `46178754680` green, merged as `04f6ac3f9d61bae4c69aae8346242a0dd4306fd0`.
- Round-4 review PR: https://github.com/OussamaSegh/Order-and-Chance/pull/353 (draft), head `5381814c7b3ab5099120dda0437ad4a5e5514097`, branch `review/v6-round4`, file `docs/review/volume6-round4-review.md`. Score 9/10. Regression count 0.
- Round-4 fix PR: https://github.com/OussamaSegh/Order-and-Chance/pull/354, reviewed head `2cf768b479e0ec1d6ff2b23f979f56672e13cd6a`, merged as `4d9d7fb67990d53d87c43654f9dfbea111a333d3`. Branched from `b8f3437d9bb38a4d1ada58ab04ba6890962fd9db`.
- Round-5 review PR: https://github.com/OussamaSegh/Order-and-Chance/pull/358 (draft), head `c3c0b9a49fd2acdf37f5ceb30806f20a380035f4`, branch `review/v6-round5`, file `docs/review/volume6-round5-review.md`. Score 9/10. Regression count 0. Base `4d9d7fb67990d53d87c43654f9dfbea111a333d3`.
- Round-5 fix PR: https://github.com/OussamaSegh/Order-and-Chance/pull/359, reviewed head `26841ff90cf5f625ebebbaeee222ffe0c7865fad`, merged as `84ea86c95d6f0a5d57d085b34383bfcb6d214019`. Branched from `8f149efcbe0e4f6ad85fc3a7ae4447116c938dfa`.
- Round-5 fix PR: https://github.com/OussamaSegh/Order-and-Chance/pull/360, reviewed head `18e1fdb395031138af4378f5c75afa9f1e4fd257`, merged as `48d34714f540f2337c6d68a65a2b3ed3ce1a730d`. Branched from `8f149efcbe0e4f6ad85fc3a7ae4447116c938dfa`.
- Round-6 review PR: https://github.com/OussamaSegh/Order-and-Chance/pull/373 (draft), head `7c6e9bdd908ef2a2e95379315415a425496f5f9b`, branch `review/v6-round6`, file `docs/review/volume6-round6-review.md`. Score 10/10. Regression count 0. Base `48d34714f540f2337c6d68a65a2b3ed3ce1a730d`.

## Goal

Bring Volume 6 to 10/10. The loop is: review, then small fix PRs, then a distinct second reviewer for each fix (a note and an issue log under `docs/review/`), then a SHA-guarded squash merge on green CI of the exact reviewed head, then a fresh re-review. At most 6 rounds.

## Rules

- Never fabricate a check, a build, or a CI result. Say what was not checked.
- Never weaken a proof silently.
- Keep theorem numbering stable. If a number must move, update cross-references across the whole series in the same change.
- Do not change caption or diagram typography. Wording and numbers in captions may change.
- Keep numerical checks separate from proofs.
- No releases, no KDP uploads, and no force-push to `main`.
- Do not edit other volumes. Volumes 1–3 are published and locked. Volume 4 stays untouched. Wrong Volume 1 numbers in Volume 6 are fixed by correcting the citation in Volume 6, not by renumbering Volume 1.

## Round and score

| Round | Base SHA | Score | Review | Status |
| --- | --- | --- | --- | --- |
| 1 | `1ccf4e181833cf50bb569e31f0e986124ed579b0` | 8/10 | https://github.com/OussamaSegh/Order-and-Chance/pull/315 head `797e63664cc972e362af575ec143f3464475e752`, merged as `24ef1a84c134be92500e6704775cdc074298ae3f` | first posting 8/10; the merged note corrects the score to 9/10 |
| 2 | `614400b0061f715658cee0266f0b5b07640a7c77` | 9/10 | https://github.com/OussamaSegh/Order-and-Chance/pull/323 head `6f6d501532670cd3c6e2ee1ac185fd5084678dd7` | six minors merged in #324–#329; 0 regressions; the first posting said 10/10 |
| 3 | `ddf23cd89103582fc5879cd3351dfb5b22053df0` | 9/10 | https://github.com/OussamaSegh/Order-and-Chance/pull/332 head `f3bc865bd29984234da38fff751669a67300e817` | one minor; #342 merged `04f6ac3f9d61bae4c69aae8346242a0dd4306fd0`; 0 regressions in #316–#322 and #324–#329 |
| 4 | `04f6ac3f9d61bae4c69aae8346242a0dd4306fd0` | 9/10 | https://github.com/OussamaSegh/Order-and-Chance/pull/353 head `5381814c7b3ab5099120dda0437ad4a5e5514097` | one minor; #354 merged `4d9d7fb67990d53d87c43654f9dfbea111a333d3`; 0 regressions in #316–#322, #324–#329, and #342 |
| 5 | `4d9d7fb67990d53d87c43654f9dfbea111a333d3` | 9/10 | https://github.com/OussamaSegh/Order-and-Chance/pull/358 head `c3c0b9a49fd2acdf37f5ceb30806f20a380035f4` | two minors, merged in #359 as `84ea86c95d6f0a5d57d085b34383bfcb6d214019` and #360 as `48d34714f540f2337c6d68a65a2b3ed3ce1a730d`; 0 regressions in #316–#322, #324–#329, #342, and #354 |
| 6 | `48d34714f540f2337c6d68a65a2b3ed3ce1a730d` | 10/10 | https://github.com/OussamaSegh/Order-and-Chance/pull/373 head `7c6e9bdd908ef2a2e95379315415a425496f5f9b` | no open issue; 0 regressions in #316–#322, #324–#329, #342, #354, #359, and #360 |

Score reason, short. R1 8/10 (#315, merged as `24ef1a84`). That posting named five majors and six minors. Four majors were a chapter-count error: Volume 1 starts at Chapter 0, and those citations were already right. They were withdrawn. The corrected note on #315 scores the volume 9/10: one major, the wrong factor of \(\xi\) in a solution, and six minors. No broken main theorem was found. Those seven fixes are merged. R2 9/10 (#323), with six minor issues and 0 regressions. The first posting said 10/10. A correction then recorded two closing-problem slips, and four further local slips are in the same list. No numbered theorem is among them. Round 2 did not run `./build.sh`. R3 9/10 (#332), on the book text after those six merges. One minor was open, in a remark: with the book’s \(\operatorname{Li}\), the sign of \(\operatorname{Li}(x)-\pi(x)\) changes at \(7\). Regression count 0. Round 3 did not run `./build.sh`. The second review approves #342 at `a802f8cb3bec11b445a82e92deca2c2f6033ac62`. CI run `46178754680` is green: `build (volume6-crossroads)` succeeded and `publish` was skipped. The squash merge is `04f6ac3f9d61bae4c69aae8346242a0dd4306fd0`. R4 9/10 (#353), on that text. One minor remains: `pb:shifted` cites Theorem `thm:mertens3` for the constant \(M\), which is defined in Theorem `thm:mertens2`. Regression count 0. Round 4 did not run `./build.sh`. The second review approved #354 at `2cf768b479e0ec1d6ff2b23f979f56672e13cd6a` and did not change the book line. GitHub reports that head merged as `4d9d7fb67990d53d87c43654f9dfbea111a333d3`, which was `origin/main` when round 5 was scored. This update did not re-read the Actions log. The merger’s tracker comment names a successful `build (volume6-crossroads)` and a skipped `publish`. R5 9/10 (#358), on that text. Two minors remain: the error in the reciprocal sum at \(10^{100}\) is not of size \(1/\log(10^{100})\), and the Romanoff tools line cites Theorem `thm:mertens1` for \(\sum 1/q\). Regression count 0. Round 5 did not run `./build.sh`. The second review approved #359 at `26841ff90cf5f625ebebbaeee222ffe0c7865fad` and #360 at `18e1fdb395031138af4378f5c75afa9f1e4fd257` and did not change either book line. GitHub reports those heads merged as `84ea86c95d6f0a5d57d085b34383bfcb6d214019` and `48d34714f540f2337c6d68a65a2b3ed3ce1a730d`. The second squash is `origin/main`. This update did not re-read their Actions logs. The merger’s tracker comments name a successful `build (volume6-crossroads)` and a skipped `publish` on each reviewed head. R6 10/10 (#373), on `48d34714f540f2337c6d68a65a2b3ed3ce1a730d`. No issue remains. Every `thm:mertens1`, `thm:mertens2`, and `thm:mertens3` reference cites the statement it uses. Regression count 0 in #316–#322, #324–#329, #342, #354, #359, and #360. Round 6 did not run `./build.sh`. This round-6 update did not re-read those Actions logs.


## Fix PRs

| Issue | PR | Head SHA | Status |
| --- | --- | --- | --- |
| V6-R1-001 | — | — | false positive, confirmed: Volume 1, Theorem 9.4 is Cauchy–Schwarz |
| V6-R1-002 | — | — | false positive, confirmed: Volume 1, Theorem 9.3 is AM–GM |
| V6-R1-003 | — | — | false positive, confirmed: Volume 1, Theorem 3.8 is the extreme-value theorem |
| V6-R1-004 | — | — | false positive, confirmed: Volume 1, Proposition 7.4 is the Vandermonde determinant |
| V6-R1-005 | https://github.com/OussamaSegh/Order-and-Chance/pull/316 | `c8133214f6d4b78f7a8e57be295182d414a9cf0c` | merged `07ee61e6c6bb6054eb6abe9e9f595a1d83dd0df1` |
| V6-R1-006 | https://github.com/OussamaSegh/Order-and-Chance/pull/317 | `9ebe8e6cfa22c830c574a8542547adb06a485320` | merged `6f48c1a6d2d821e8bf737552af9c21e682ba9767` |
| V6-R1-007 | https://github.com/OussamaSegh/Order-and-Chance/pull/318 | `da5a229c57eabd4dc2cc1df2b64e16b11c7edfcd` | merged `e89e3e81a1504cf15738158c0502d4e8b16c1cc0` |
| V6-R1-008 | https://github.com/OussamaSegh/Order-and-Chance/pull/319 | `33df0274f64a59a82af25c4a66f79d87741714e3` | merged `807bc0b5bceb26936c1841e0bdc8b6ea514296b6` |
| V6-R1-009 | https://github.com/OussamaSegh/Order-and-Chance/pull/320 | `96fae45769cc1fa6220daab1ef597364cf40ae45` | merged `d7a6b91136588cee99c00d177bd82a14154a4393` |
| V6-R1-010 | https://github.com/OussamaSegh/Order-and-Chance/pull/321 | `b401cc6c9bc899633cdd8ccc7976ba957005c19e` | merged `8dd2da41f42f20dfdbe5d47c14911b7eb378effb` |
| V6-R1-011 | https://github.com/OussamaSegh/Order-and-Chance/pull/322 | `1f71bb5029783fe35b6d560284e0de3d9cccd876` | merged `614400b0061f715658cee0266f0b5b07640a7c77` |

Each row’s head SHA is the head GitHub reports for that merged PR, and it matches the second-review head. Each merge SHA is that PR’s merge commit. When round 2 was scored, `origin/main` was `24ef1a84c134be92500e6704775cdc074298ae3f`, the #315 squash. That commit does not change `volume6-crossroads/`. The book text scored in round 2 remains `614400b0061f715658cee0266f0b5b07640a7c77`, the #322 squash. This update did not re-read the Actions logs. The merger’s tracker comments name a successful `build (volume6-crossroads)` on each reviewed head and a skipped `publish`.

Round-2 fixes, each branched from `24ef1a84c134be92500e6704775cdc074298ae3f`. All six are merged. When those six landed, `origin/main` was `ddf23cd89103582fc5879cd3351dfb5b22053df0`, the #329 squash. It was then `04f6ac3f9d61bae4c69aae8346242a0dd4306fd0`, the #342 squash. It was then `4d9d7fb67990d53d87c43654f9dfbea111a333d3`, the #354 squash. It is now `48d34714f540f2337c6d68a65a2b3ed3ce1a730d`, the #360 squash. Round 6 reviewed that SHA. #323 and #314 were not merged.

| Issue | PR | Head SHA | Status |
| --- | --- | --- | --- |
| V6-R2-001 | https://github.com/OussamaSegh/Order-and-Chance/pull/324 | `22c82f41960a40b4b220699e442f60a657aa96db` | merged `af3f9afbaee7b76237f8b9ad085420fda82d328f` |
| V6-R2-002 | https://github.com/OussamaSegh/Order-and-Chance/pull/325 | `546bbcbe1b2a2bf3c54a9bf056137ce8e1add92b` | merged `63b6dd40c1d1809edf3ae94e7641cff6e84c8703` |
| V6-R2-003 | https://github.com/OussamaSegh/Order-and-Chance/pull/326 | `9eb92d7cbfd8a3276947ebb37baa464159840ad4` | merged `53f3c726c40cea45e8ed5b50b5b85e175384374b` |
| V6-R2-004 | https://github.com/OussamaSegh/Order-and-Chance/pull/327 | `3e3ac1f39f8951e0b35b56093ad3c83b21c1dbfc` | merged `3bdbdeae811c92f605de3c0fd4613c930c70e785` |
| V6-R2-005 | https://github.com/OussamaSegh/Order-and-Chance/pull/328 | `e1fa05aa7ef404d3a37b61177ea03654136d0345` | merged `d525fc4ad976d9ae5fc9601c60decba1f7053ca6` |
| V6-R2-006 | https://github.com/OussamaSegh/Order-and-Chance/pull/329 | `dd717dd4c1f00138a5824613ec73058ce7d5d424` | merged `ddf23cd89103582fc5879cd3351dfb5b22053df0` |

Each head SHA is the second-review commit GitHub reports for that merged PR. On #328 the changed fill is `MidnightBlue!28`, the ink the same figure already uses for multiples of \(p^2\). This update confirmed the merged states and SHAs through GitHub and did not re-read the Actions logs. The merger’s tracker comments name a successful `build (volume6-crossroads)` on each reviewed head and a skipped `publish`.

Round-3 fix, branched from `ddf23cd89103582fc5879cd3351dfb5b22053df0`. The head below is the second-review commit. Its parent is `bd18b60f884db8ada101d072a30f730685c6fbca`, the one-sentence book fix. The second reviewer did not change the book line. CI run `46178754680` is green on that head. Merged as `04f6ac3f9d61bae4c69aae8346242a0dd4306fd0`. This update opened that run: `build (volume6-crossroads)` succeeded and `publish` was skipped.

| Issue | PR | Head SHA | Status |
| --- | --- | --- | --- |
| V6-R3-001 | https://github.com/OussamaSegh/Order-and-Chance/pull/342 | `a802f8cb3bec11b445a82e92deca2c2f6033ac62` | merged `04f6ac3f9d61bae4c69aae8346242a0dd4306fd0`; CI `46178754680` green |

Round-4 fix, branched from `b8f3437d9bb38a4d1ada58ab04ba6890962fd9db`. The head below is the second-review commit. Its parent is `1a4db2f9d467bc0cfcc8c530d2d4101ffe2d1bda`, the three-citation book fix. The second reviewer did not change the book line. GitHub reports the reviewed head merged as `4d9d7fb67990d53d87c43654f9dfbea111a333d3`. This update did not re-read its Actions log. The merger’s tracker comment names a successful `build (volume6-crossroads)` and a skipped `publish`.

| Issue | PR | Head SHA | Status |
| --- | --- | --- | --- |
| V6-R4-001 | https://github.com/OussamaSegh/Order-and-Chance/pull/354 | `2cf768b479e0ec1d6ff2b23f979f56672e13cd6a` | merged `4d9d7fb67990d53d87c43654f9dfbea111a333d3` |

Round-5 fixes, each branched from `8f149efcbe0e4f6ad85fc3a7ae4447116c938dfa`. The heads below are the second-review commits. The parent of `26841ff90cf5f625ebebbaeee222ffe0c7865fad` is `f7adcaf86185b9ac3144f7db6bbdc5558642cb82`, the paragraph in `ch01-mertens.tex`. The parent of `18e1fdb395031138af4378f5c75afa9f1e4fd257` is `9c726f799e13220a12afb5808155a0b9cad0ad4e`, the citation in `ch12-modular.tex`. The second reviewer did not change either book line. GitHub reports both reviewed heads merged, #359 as `84ea86c95d6f0a5d57d085b34383bfcb6d214019` and #360 as `48d34714f540f2337c6d68a65a2b3ed3ce1a730d`. `volume6-crossroads/` at the branch point matches the round-5 text at `4d9d7fb67990d53d87c43654f9dfbea111a333d3`. This update did not re-read their Actions logs. The merger’s tracker comments name a successful `build (volume6-crossroads)` and a skipped `publish` on each reviewed head.

| Issue | PR | Head SHA | Status |
| --- | --- | --- | --- |
| V6-R5-001 | https://github.com/OussamaSegh/Order-and-Chance/pull/359 | `26841ff90cf5f625ebebbaeee222ffe0c7865fad` | merged `84ea86c95d6f0a5d57d085b34383bfcb6d214019` |
| V6-R5-002 | https://github.com/OussamaSegh/Order-and-Chance/pull/360 | `18e1fdb395031138af4378f5c75afa9f1e4fd257` | merged `48d34714f540f2337c6d68a65a2b3ed3ce1a730d` |

V6-R1-001 through V6-R1-004 were checked against Volume 1 and not edited. The second reviewer counted the same shared counter in `main.tex` order and confirms those four identifications. Volume 1 was not edited. `volume1-first-principles/main.tex` sets the chapter counter to \(-1\) before the language chapter, so that chapter is Chapter 0. Theorem, proposition, lemma, corollary, definition, and example share one counter. In `main.tex` order: the extreme-value theorem is item 3.8 of the sequences chapter (a continuous function on a segment attains its supremum and its infimum); AM–GM is Theorem 9.3 and Cauchy–Schwarz is Theorem 9.4 of the inequalities chapter; the Vandermonde determinant is Proposition 7.4 of the linear-algebra chapter. The same numbers are already cited elsewhere: Volume 7 cites Theorem 9.4 for the case \(p=2\) and Theorem 9.6 for Hölder; Volume 11 cites Theorem 3.10 for Rolle; Volumes 9 and 10 cite Proposition 7.4 for Vandermonde; Volume 3 cites Theorem 6.4 for d'Alembert–Gauss. The round-1 numbers are that count with every chapter shifted up by one.

## CI runs

Round 1, the fixer, the second reviewer, and the round-2 reviewer did not run `./build.sh`. The seven round-1 fix PRs’ runs, as named for the earlier update, are `46157051597`, `46157052642`, `46157053523`, `46157052117`, `46157051401`, `46157052179`, and `46157053076`. Each is reported green, with `publish` skipped. This handoff update did not open those logs. Do not treat an unread log as a pass.

The six round-2 fix PRs’ runs, as named for this update, are `46168413975`, `46168415675`, `46168418471`, `46168420732`, `46168420250`, and `46168424691`, one for each of #324 through #329. Each is reported green. This handoff update did not open those logs. Seg accepted the publish-on-push release rebuild, and that acceptance is what let #324–#329 land on `main`. This update did not inspect the release.

## Open issues

None. Round 6 reviewed `volume6-crossroads/` at `48d34714f540f2337c6d68a65a2b3ed3ce1a730d` and found no remaining issue. Regression count 0 in #316–#322, #324–#329, #342, #354, #359, and #360. The review is https://github.com/OussamaSegh/Order-and-Chance/pull/373, head `7c6e9bdd908ef2a2e95379315415a425496f5f9b`. Round 6 did not run `./build.sh`.

V6-R5-001 and V6-R5-002 are closed. The fixes are on `main` at `84ea86c95d6f0a5d57d085b34383bfcb6d214019` and `48d34714f540f2337c6d68a65a2b3ed3ce1a730d`.

| Id | Severity | Location | Problem | Status |
| --- | --- | --- | --- | --- |
| V6-R5-001 | minor | `volume6-crossroads/chapters/ch01-mertens.tex:275` | The reciprocal sum up to \(10^{100}\) is said to differ from \(\log\log(10^{100})+M\) by about \(1/\log(10^{100})\approx0.004\). The main term \(5.7007\) is \(5.70\), and \(0.004<0.005\), but the difference is not that large. Once \(R\) has settled at \(-1.33258\ldots\), the two copies of the limit cancel. At \(10^7\) the difference is \(9.6\times10^{-6}\). | merged (#359) |
| V6-R5-002 | minor | `volume6-crossroads/chapters/ch12-modular.tex:2565` | The tools line of `pb:romanoff` cites Theorem `thm:mertens1` for \(\sum_{q\le p_{J^2}}1/q=\log\log J+O(1)\) at line 2550. That sum is Theorem `thm:mertens2`. The bound \(O((\log J)^5)\) is right once that theorem is cited. | merged (#360) |

V6-R4-001 is closed. The three citations of \(M\) now point at Theorem `thm:mertens2`. The fix is on `main` at `4d9d7fb67990d53d87c43654f9dfbea111a333d3`.

| Id | Severity | Location | Problem | Status |
| --- | --- | --- | --- | --- |
| V6-R4-001 | minor | `volume6-crossroads/chapters/ch12-modular.tex:971` | `pb:shifted` says \(M=0.26149\ldots\) is the constant in Mertens’s theorem and cites Theorem `thm:mertens3`. That constant is defined in Theorem `thm:mertens2`. The product theorem’s constant is \(e^{-\gamma}\). The solution at line 2509 and the tools line at 2528 repeat the citation. The identity is right. | merged (#354) |

V6-R3-001 is closed. The fix is on `main` at `04f6ac3f9d61bae4c69aae8346242a0dd4306fd0`.

| Id | Severity | Location | Problem | Status |
| --- | --- | --- | --- | --- |
| V6-R3-001 | minor | `volume6-crossroads/chapters/ch05-pnt.tex:276` | The remark says no integer is known at which \(\operatorname{Li}(x)-\pi(x)\) changes sign. With \(\operatorname{Li}(x)=\int_2^x\mathrm dt/\log t\), the difference is positive at \(6\) and negative at \(7\). It is positive from \(8\) through \(10^8\). | merged (#342) |

The six round-2 rows below are closed. Each fix is merged on `main` at `ddf23cd89103582fc5879cd3351dfb5b22053df0`. The lines are the pre-fix lines at `614400b0061f715658cee0266f0b5b07640a7c77`.

| Id | Severity | Location | Problem | Status |
| --- | --- | --- | --- | --- |
| V6-R2-001 | minor | `volume6-crossroads/chapters/ch12-modular.tex:2139` | The idea for `pb:twosquares` says \(F^2=\zeta(s)L(s,\chi_4)\). The identity in the problem multiplies by \((1-2^{-s})^{-1}\prod_{p\equiv3\pmod4}(1-p^{-2s})^{-1}\), about \(2.336\) at \(s=1\). | merged (#324) |
| V6-R2-002 | minor | `volume6-crossroads/chapters/ch12-modular.tex:2318` | The solution gives \((\psi(x)-x)/\log x\) the \(66\,112\) sign changes below \(10^8\). That count is the one the problem states for \(\Pi(x)-\operatorname{li}(x)\). The count for \(\psi(x)-x\) is \(65\,162\). | merged (#325) |
| V6-R2-003 | minor | `volume6-crossroads/chapters/ch02-averages.tex:283` | Cramér’s constant is written \(0.6543\ldots\). It is \(0.65428397\ldots\). | merged (#326) |
| V6-R2-004 | minor | `volume6-crossroads/chapters/ch01-mertens.tex:681` | The ratio at \(1000\) is written \(0.996133\ldots\). It is \(0.99613283\ldots\). The four-decimal value \(0.9961\) is right. | merged (#327) |
| V6-R2-005 | minor | `volume6-crossroads/figures/ch01-tenfactorial.tex:19` | The upper block on the prime \(3\) uses the dark ink of multiples of \(p^3\). That block is \(\lfloor 10/9\rfloor=1\), the multiples of \(p^2\). | merged (#328); data correction, existing \(p^2\) ink |
| V6-R2-006 | minor | `volume6-crossroads/chapters/ch03-characters.tex:241` | The beauty note says \(r(n)\) counts ideals for a general real character. For the character modulo \(12\) induced by \(\chi_{-4}\), \(r(3)=1\), and no ideal of \(\mathbb Q(i)\) has norm \(3\). | merged (#329) |

The round-1 rows below are closed. V6-R1-001 through V6-R1-004 were false positives. V6-R1-005 through V6-R1-011 are merged. The note on each fix is `docs/review/volume6-r1-NNN-review.md`. For V6-R1-009 the figure node text changed from “fixed area” to “grows like \(x^2\)”, without a change of font, size, or position. Line numbers below are the pre-fix lines.

| Id | Severity | Location | Problem | Status |
| --- | --- | --- | --- | --- |
| V6-R1-001 | major | `volume6-crossroads/chapters/ch12-modular.tex:1499` | Tools cite Volume 1, Theorem 9.4 as Cauchy–Schwarz. That citation is right. The round-1 count had shifted the chapters up by one. | confirmed false positive |
| V6-R1-002 | major | `volume6-crossroads/chapters/ch12-modular.tex:1691` | Tools cite Volume 1, Theorem 9.3 as AM–GM. That citation is right. | confirmed false positive |
| V6-R1-003 | major | `volume6-crossroads/chapters/ch12-modular.tex:2233` | Tools cite Volume 1, Theorem 3.8 for the extreme-value theorem, including the tools line at 2246. That citation is right. | confirmed false positive |
| V6-R1-004 | major | `volume6-crossroads/chapters/ch12-modular.tex:2410` | Tools cite Volume 1, Proposition 7.4 for Vandermonde determinants. That citation is right. | confirmed false positive |
| V6-R1-005 | major | `volume6-crossroads/chapters/ch06-zeros.tex:759` | Solution says the pole of \(\Gamma(s/2)\) cancels a zero of the polynomial factor. That factor vanishes only at 0 and 1. The pole cancels a zero of \(\zeta\). | merged |
| V6-R1-006 | minor | `volume6-crossroads/chapters/ch06-zeros.tex:183` | Jensen proof calls a neighborhood of the closed disc "slightly smaller". | merged |
| V6-R1-007 | minor | `volume6-crossroads/chapters/ch06-zeros.tex:401` | Says the integral of \(\xi'/\xi\) is real. It is purely imaginary; the count \(2\pi N(T)\) is the imaginary part. | merged |
| V6-R1-008 | minor | `volume6-crossroads/chapters/ch05-pnt.tex:588` | From an \(o(x/\log^2 x)\) error the solution claims an \(O(1/\log^2 x)\) term. The hypothesis gives \(o(1/\log x)\). | merged |
| V6-R1-009 | minor | `volume6-crossroads/chapters/ch05-pnt.tex:196` | Caption says the shaded block has area independent of \(x\). The Euclidean area grows like \(x^2\). The scale-free quantity is the weighted integral. | merged |
| V6-R1-010 | minor | `volume6-crossroads/chapters/ch08-sieves.tex:655` | Says \(\omega(u)/e^{-\gamma}\) tends to infinity as \(u\to 1\). It tends to \(e^{\gamma}\). | merged |
| V6-R1-011 | minor | `volume6-crossroads/chapters/ch10-random.tex:599` | Calls the factor \(1/3\) the cost of independence. Independence costs \(4/9\). The factor \(1/3\) is the distinct-class cost, and that is the comparison that doubles the weight. | merged |

Round 1 first counted 0 critical, 5 major, 6 minor, and the note then withdrew 001–004. The remaining one major and six minors are merged. Round 2’s corrected count is 0 critical, 0 major, 6 minor, and 0 regressions in #316–#322. Those six fixes are merged. Round 3’s count is 0 critical, 0 major, 1 minor, and 0 regressions in #316–#322 and #324–#329. That fix is merged. Round 4’s count is 0 critical, 0 major, 1 minor, and 0 regressions in #316–#322, #324–#329, and #342. Round 4 did not run `./build.sh`. That fix is merged. Round 5’s count is 0 critical, 0 major, 2 minor, and 0 regressions in #316–#322, #324–#329, #342, and #354. Round 5 did not run `./build.sh`. Second review approved #359 at `26841ff90cf5f625ebebbaeee222ffe0c7865fad` and #360 at `18e1fdb395031138af4378f5c75afa9f1e4fd257`. The book lines were not changed by that review. GitHub reports those heads merged as `84ea86c95d6f0a5d57d085b34383bfcb6d214019` and `48d34714f540f2337c6d68a65a2b3ed3ce1a730d`. Round 6’s count is 0 critical, 0 major, 0 minor, and 0 regressions in #316–#322, #324–#329, #342, #354, #359, and #360. Round 6 did not run `./build.sh`. This update did not re-read their Actions logs.

## Exact next step

Round 6 scores Volume 6 at 10/10. No open issue remains. Next: coordinator merges review-only PRs and tracker. Do not reopen V6-R1-001–004. Do not edit book source on this tracker branch.
