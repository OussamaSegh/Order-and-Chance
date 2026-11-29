# Volume 8 review loop — handoff

Fresh agents continue from this file alone. The book sources live in `volume8-analysis/`. The intent note is `docs/plan/book-08.md`. Do not edit book source on the tracker branch. A Volume 7 loop may still be open. Do not touch its branches, including `review/v7-loop-tracker`, `review/v7-round1`, `review/v7-round2`, and `review/v7-round3`. Ignore Volume 7 merges on `main` except as the base you branch from.

Round 1 reviewed `8f149efcbe0e4f6ad85fc3a7ae4447116c938dfa`. That SHA was `origin/main` at review time. Volume 8 at that SHA is the text scored in round 1.

Round 2 reviewed `257b78fae7f5d35fdfb6ba1686806424cfdcc8b7`. That SHA is `origin/main` after the squash merge of #363. Volume 8 at that SHA is the text scored in round 2.

- Tracker PR: https://github.com/OussamaSegh/Order-and-Chance/pull/362 (draft), branch `review/v8-loop-tracker`. The head is the tip of that branch.
- Round-1 review PR: https://github.com/OussamaSegh/Order-and-Chance/pull/361 (draft), head `c13ceeab9030fa2d68c090121afb7a44d39ce6b7`, branch `review/v8-round1`, file `docs/review/volume8-round1-review.md`.
- Round-2 review PR: https://github.com/OussamaSegh/Order-and-Chance/pull/374 (draft), head `4a7ce127e19fe63b6181e7fac4e702f58bb25fa1`, branch `review/v8-round2`, file `docs/review/volume8-round2-review.md`.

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
| 2 | `257b78fae7f5d35fdfb6ba1686806424cfdcc8b7` | 8/10 | https://github.com/OussamaSegh/Order-and-Chance/pull/374 head `4a7ce127e19fe63b6181e7fac4e702f58bb25fa1` | open, not merged |

Score reason, short. Round 1 is unchanged: the Hilbert–Schmidt example cited Volume 7, Theorem 9.4 for a rectangle approximation that theorem does not prove, and nine local sentences were false or named the wrong result. The round-1 reviewer did not run `./build.sh`. Round 2 found the ten fixes in the text. Nine replacement sentences close. The projection caption still calls a straight angle obtuse, and nine further sentences name the wrong result. Regression count: 1. The round-2 reviewer did not run `./build.sh`.

## Round 1 issues (closed)

All ten were confirmed against the sources. None is a false positive. All ten are squash-merged. Line numbers below are on the round-1 base `8f149efcbe0e4f6ad85fc3a7ae4447116c938dfa`. `origin/main` is now `257b78fae7f5d35fdfb6ba1686806424cfdcc8b7`.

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

## Fix PRs

Each branch was cut from `48d34714f540f2337c6d68a65a2b3ed3ce1a730d`. Only `volume8-analysis/` was edited. Theorem numbers were not moved. `./build.sh` was not run. No CI result is recorded here.

| Issue | PR | Head | What was checked |
| --- | --- | --- | --- |
| V8-R1-001 | https://github.com/OussamaSegh/Order-and-Chance/pull/363 | `b954ba263c51565b06d0047533e874cfbe436469` | Squash-merged. Merge SHA `257b78fae7f5d35fdfb6ba1686806424cfdcc8b7`, the tip of `origin/main`. The book hunk matches the move at `2216b3076125a17b34550d88a1e0c767774fa3d1`. The example ends at line 74; the rectangle argument follows it. |
| V8-R1-002 | https://github.com/OussamaSegh/Order-and-Chance/pull/364 | `a7bb261f5dd113de8ef5d83b92b4a478a784f4ef` | Squash-merged. Merge SHA `3fa25b05027477c37ea6fa0532aa6cdc0eac4e05`, which is the tip of `origin/main`. Reviewed head unchanged. Caption wording only. |
| V8-R1-003 | https://github.com/OussamaSegh/Order-and-Chance/pull/365 | `1f3aa30866dce90b03592ea89a7e743247191e44` | Squash-merged. Merge SHA `97bb9d1b0f6daa75b0ee14cc1a64dc4a654bac10`, which is on `origin/main`. Reviewed head unchanged. |
| V8-R1-004 | https://github.com/OussamaSegh/Order-and-Chance/pull/366 | `49fe871063c403579d195810689791a844875b8e` | Squash-merged. Merge SHA `a7e6fd736ff407799c55f6c3159055314f345edd`, the tip of `origin/main`. Reviewed head unchanged. |
| V8-R1-005 | https://github.com/OussamaSegh/Order-and-Chance/pull/367 | `6ba7411ee2cde420166fb29dfcfac0885388481c` | Squash-merged. Merge SHA `e33b4c5ca40cc4d9ebe855b178de7332f5747049`, on `origin/main`. The mollifier sentence at line 217 cites Theorems 10.11 and 10.10(b). |
| V8-R1-006 | https://github.com/OussamaSegh/Order-and-Chance/pull/368 | `0c5db8567d1daf90383b23068ec5460281b05816` | Squash-merged. Merge SHA `ba45fe5c3878a05ccdf4775b8fa07811fcba00d2`, on `origin/main`. The book diff matches the reviewed head, including the check at \(p=2\). |
| V8-R1-007 | https://github.com/OussamaSegh/Order-and-Chance/pull/369 | `44a7a4046c9db0ec13b6a266a43c7a5c4dae038e` | Squash-merged. Merge SHA `7219687feb8dcfa642ae620dbb130ac5a2cc6e1f`, on `origin/main`. The book diff matches the reviewed head, including \(|h|\le 6A_R\). |
| V8-R1-008 | https://github.com/OussamaSegh/Order-and-Chance/pull/370 | `5265ee9ac0218411485ad66200fd36d33b70a889` | Squash-merged. Merge SHA `8fee71d0acf43a9c50daea8098d77c15410cdc31`, on `origin/main`. The landed sentence cites Theorem 9.36(c) for \(|\Gamma(iy)|^2\). |
| V8-R1-009 | https://github.com/OussamaSegh/Order-and-Chance/pull/371 | `df4a4574e30382da1971a07d54813b5f805e4b69` | Squash-merged. Merge SHA `5e6226cc6f608d6651c9eb768d6cac45ec336395`, on `origin/main`. The strip identity cites Theorem 9.36(c). |
| V8-R1-010 | https://github.com/OussamaSegh/Order-and-Chance/pull/372 | `ccdd5e532b638808c7d45e818ca19b8f9b67f30e` | Squash-merged. Merge SHA `1251d5989cf9719eb53682493ee0b54f8069b0b6`, the tip of `origin/main`. The book diff matches the reviewed head. The Gram citation is Volume 1, Chapter 7. |

Round 2 re-read every changed passage. Regression count: 1. The residual is V8-R2-001, in the caption changed by V8-R1-002. The other nine replacement sentences close.

## CI runs

V8-R1-002: the author recorded CI green on reviewed head `a7bb261f5dd113de8ef5d83b92b4a478a784f4ef` in tracker comment [issuecomment-7247814298](https://github.com/OussamaSegh/Order-and-Chance/pull/362#issuecomment-7247814298), Actions run [46200236595](https://github.com/OussamaSegh/Order-and-Chance/actions/runs/46200236595). V8-R1-003: [issuecomment-7247855007](https://github.com/OussamaSegh/Order-and-Chance/pull/362#issuecomment-7247855007), run [46200237993](https://github.com/OussamaSegh/Order-and-Chance/actions/runs/46200237993). V8-R1-004: [issuecomment-7247860733](https://github.com/OussamaSegh/Order-and-Chance/pull/362#issuecomment-7247860733), run [46200240027](https://github.com/OussamaSegh/Order-and-Chance/actions/runs/46200240027). V8-R1-005: [issuecomment-7248016350](https://github.com/OussamaSegh/Order-and-Chance/pull/362#issuecomment-7248016350), run [46200241413](https://github.com/OussamaSegh/Order-and-Chance/actions/runs/46200241413). V8-R1-006: [issuecomment-7248021881](https://github.com/OussamaSegh/Order-and-Chance/pull/362#issuecomment-7248021881), run [46200243759](https://github.com/OussamaSegh/Order-and-Chance/actions/runs/46200243759). V8-R1-007: [issuecomment-7248027035](https://github.com/OussamaSegh/Order-and-Chance/pull/362#issuecomment-7248027035), run [46200244094](https://github.com/OussamaSegh/Order-and-Chance/actions/runs/46200244094). V8-R1-008: [issuecomment-7248032266](https://github.com/OussamaSegh/Order-and-Chance/pull/362#issuecomment-7248032266), run [46200245418](https://github.com/OussamaSegh/Order-and-Chance/actions/runs/46200245418). V8-R1-009: [issuecomment-7248036921](https://github.com/OussamaSegh/Order-and-Chance/pull/362#issuecomment-7248036921), run [46200247926](https://github.com/OussamaSegh/Order-and-Chance/actions/runs/46200247926). V8-R1-010: [issuecomment-7248043481](https://github.com/OussamaSegh/Order-and-Chance/pull/362#issuecomment-7248043481), run [46200249511](https://github.com/OussamaSegh/Order-and-Chance/actions/runs/46200249511). This update confirmed those merge SHAs are on `origin/main` and did not re-open those logs. The first V8-R1-001 head `2a07841e9dc4933ce13f6ab737e532580a235322` failed run [46200390629](https://github.com/OussamaSegh/Order-and-Chance/actions/runs/46200390629) because the example box exceeded the text height. That head was not merged. The approved head `b954ba263c51565b06d0047533e874cfbe436469` was squash-merged. The author recorded CI green on that head in tracker comment [issuecomment-7248590542](https://github.com/OussamaSegh/Order-and-Chance/pull/362#issuecomment-7248590542), Actions run [46206824478](https://github.com/OussamaSegh/Order-and-Chance/actions/runs/46206824478): `list`, `debs`, `build (volume8-analysis)`, and `site` success; `publish` skipped. This update confirmed the merge SHA is the tip of `origin/main` and did not re-open that log. The book hunk matches the reviewed move.

## Open issues

Round 2 at `257b78fae7f5d35fdfb6ba1686806424cfdcc8b7`. Line numbers are on that SHA. The review is https://github.com/OussamaSegh/Order-and-Chance/pull/374, head `4a7ce127e19fe63b6181e7fac4e702f58bb25fa1`.

| Issue | Severity | File:line | Problem |
| --- | --- | --- | --- |
| V8-R2-001 | minor | `volume8-analysis/chapters/ch02-hilbert.tex:53` | The caption still calls a straight angle obtuse. The projection inequality allows the angle \(\pi\). |
| V8-R2-002 | minor | `volume8-analysis/chapters/ch09-expanders.tex:202` | Volume 12, Chapter 8, proves the free-group return radius by Schur's test and a Catalan count, not by a generating function. |
| V8-R2-003 | minor | `volume8-analysis/chapters/ch04-spectral.tex:417` | Polynomial density is Corollary 4.20(a) of Volume 7. Theorem 4.19 is Stone–Weierstrass. |
| V8-R2-004 | minor | `volume8-analysis/chapters/ch06-distributions.tex:16` | A smooth cutoff is Theorem 10.11 of Volume 7. Theorem 10.10 is convergence of approximate identities. |
| V8-R2-005 | minor | `volume8-analysis/chapters/ch07-finite.tex:188` | The division property of the minimal polynomial is Volume 3, Proposition 8.5. Proposition 10.9 is the cyclotomic Galois injection. |
| V8-R2-006 | minor | `volume8-analysis/chapters/ch07-finite.tex:210` | Gauss's sign in Volume 5, Theorem 8.14, is Dirichlet's evaluation. Poisson summation is Theorem 8.9. |
| V8-R2-007 | minor | `volume8-analysis/chapters/ch10-tauberian.tex:124` | The same Weierstrass citation: polynomial density is Corollary 4.20(a), not Theorem 4.19. |
| V8-R2-008 | minor | `volume8-analysis/chapters/linear-ch02-volume.tex:319` | `linear:ex:vandermondelgv` is an Exercise. Only the last chapter renames exercises to Problems. |
| V8-R2-009 | minor | `volume8-analysis/chapters/linear-ch02-volume.tex:381` | Pick's theorem is not in Volume 9, Chapter 9, and it is not stated in the series. |
| V8-R2-010 | minor | `volume8-analysis/chapters/linear-ch03-eigen.tex:155` | Volume 3, Chapter 7, proves rational canonical form. It does not prove transpose similarity. |

Counts: 0 critical, 0 major, 10 minor. Nine were confirmed in the cited sources. V8-R2-008 is a false positive; no pull request was opened.

## Round 2 fix PRs

Each branch was cut from `257b78fae7f5d35fdfb6ba1686806424cfdcc8b7`. Only `volume8-analysis/` was edited. Theorem numbers were not moved. None is merged. `./build.sh` was not run. `xelatex` is not installed in the environment that opened these pull requests. `python3 tools/cross_volume_citations.py` was run once, on a throwaway checkout that contained all nine wording changes together, and it exited 0: cross-volume citations match 5448 numbered statements. That run was not repeated on each branch alone. No CI result is recorded here.

| Issue | PR | Head | What changed |
| --- | --- | --- | --- |
| V8-R2-001 | https://github.com/OussamaSegh/Order-and-Chance/pull/375 | `3911594e18d293d0a5e056ddffa669fdb7f1c0aa` | Caption wording only. The angle lies in \([\pi/2,\pi]\). |
| V8-R2-002 | https://github.com/OussamaSegh/Order-and-Chance/pull/376 | `643bb57b3cbe762df5aca6af515b7dba61fdd68b` | Chapter 8 is kept. The sentence names Schur's test and a Catalan lower bound. |
| V8-R2-003 | https://github.com/OussamaSegh/Order-and-Chance/pull/377 | `ff991e0a847780d28e8f0222009b3285f275cd07` | Cites Volume 7, Corollary 4.20(a). |
| V8-R2-004 | https://github.com/OussamaSegh/Order-and-Chance/pull/378 | `0e4330ed98c17c45d4adb2240a0a6571543c5cdc` | Cites Volume 7, Theorem 10.11, and keeps the support reason for the values 0 and 1. |
| V8-R2-005 | https://github.com/OussamaSegh/Order-and-Chance/pull/382 | `043e88d1d2f9c2597b34089bf1be7d0a52513b20` | Irreducibility from the proof of Volume 3, Proposition 10.9; division from Proposition 8.5. |
| V8-R2-006 | https://github.com/OussamaSegh/Order-and-Chance/pull/379 | `f0e61619ccc47c7d7eca4f27453a03aafd4025d1` | Names Dirichlet's evaluation in Volume 5, Theorem 8.14. |
| V8-R2-007 | https://github.com/OussamaSegh/Order-and-Chance/pull/380 | `f1b93c5454a5386db89cef2d3881759a2b370a0f` | Cites Volume 7, Corollary 4.20(a). |
| V8-R2-008 | false positive | — | No pull request. The printed heading is already Problem. See below. |
| V8-R2-009 | https://github.com/OussamaSegh/Order-and-Chance/pull/381 | `e362146c83fdc4f19b9dc9d3c2cfc88dcb068643` | Deletes the Pick sentence. The determinant area stays. |
| V8-R2-010 | https://github.com/OussamaSegh/Order-and-Chance/pull/383 | `b0b137c08048f365f147db7acd7635c1a3801172` | Keeps the pointer to Volume 3, Chapter 7. Drops the transpose-similarity claim. |

V8-R2-008. The label `linear:ex:vandermondelgv` sits on an `exercise` environment in `linear-ch02-volume.tex`, and the cross-reference already says Problem. The printed name is Problem as well. `ch11-harder.tex` sets `\renewcommand{\ocExName}{Problem}` with no group and no later restoration. `volume8-analysis/main.tex` inputs that chapter before the appendix, and this exercise is in the appendix, so the heading macro is already Problem when the exercise is typeset. The exercise box prints `\ocExName`. For the EPUB, `\begin{exname}Problem\end{exname}` switches the name from that point on (`tools/epub.lua`); `tools/epub_prep.py` removes only the PDF renewcommand block. Changing the word to Exercise would disagree with the heading.

## Exact next step

Round 2 is 8/10. Regression count: 1. The review is https://github.com/OussamaSegh/Order-and-Chance/pull/374, head `4a7ce127e19fe63b6181e7fac4e702f58bb25fa1`, file `docs/review/volume8-round2-review.md`. Nine fix pull requests are open. V8-R2-008 is a false positive. `./build.sh` was not run.

Next: a different reviewer writes `docs/review/volume8-r2-NNN-review.md` on each fix branch, for V8-R2-001, V8-R2-002, V8-R2-003, V8-R2-004, V8-R2-005, V8-R2-006, V8-R2-007, V8-R2-009, and V8-R2-010. Do not merge until CI is green on the reviewed head. Do not edit other volumes, and do not change theorem numbers. Leave V8-R2-008 as it stands.
