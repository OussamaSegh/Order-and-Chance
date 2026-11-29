# V8-R3-001 independent review

Verdict: **the corrected paragraph still needs a distinct review.** This note does not approve it. The same author wrote the correction and this note, so the handoff's bar for a distinct reviewer is not met.

The paragraph at `67b6d28ae6eed0377c1c4bdbd506a4cb4ee545fc` was not approved. That head rewrote line 39 and then approved the rewrite. This review read that text as a claim and replaced the paragraph.

## SHAs

- Issue base, and `origin/main` when this review was written: `637bb8e7701a90fe2986a9a4dd7d86e4200d9947`
- Author's fix: `666658ad5497d74b835ca69e0d40098378bf27b9`
- Rewrite approved in `docs/review/volume8-r3-001-review.md`: `497a4c8e74779935801c4bcd158838d78fa2717b`
- Head that carried that approval: `67b6d28ae6eed0377c1c4bdbd506a4cb4ee545fc`
- Corrected book text: `c3bf5adda51faf782b2e3f11e0eb13bfe292e265`

`c3bf5adda51faf782b2e3f11e0eb13bfe292e265` is the corrected book text. Line 39 there is the paragraph quoted below. Its parent `ed68e08c7b5a70704fdc1173b3f83c2afdcf59e7` is an earlier wording of the same line; `c3bf5adda51faf782b2e3f11e0eb13bfe292e265` names absolute homogeneity and the scaling of the coordinate sum.

The review note was committed as `d520873d1f079ed1dd8811db90f20578e77106da`, whose parent is the corrected book text. That commit adds this file and does not change the book. The following commit only records that hash. It does not change line 39. A commit cannot contain its own hash, so the branch tip is not written in this file. The tip is the child of `d520873d1f079ed1dd8811db90f20578e77106da`.

## Corrected line 39

```
In finite dimension, all norms are equivalent. Choose a basis $(e_i)$ and write $x=\sum_i x_i e_i$. Take any norm on the space, and give the coordinate vector $(x_i)$ the length that norm assigns to $x$. That length is zero only when $x=0$, and the expansion is unique, so only the zero coordinate vector has length zero. The identity $\|\lambda x\|=|\lambda|\,\|x\|$ and the triangle inequality carry over, and $x$ keeps its length, so the chosen norm becomes a norm on $\mathbb K^n$. Volume~7, Corollary~4.6 says that any two norms on $\mathbb K^n$ are Lipschitz equivalent. Lipschitz equivalence means that each is at most a constant times the other, so the same constants compare the original norms. For a linear map from this finite-dimensional space into a normed space, linearity and the triangle inequality give $\|Tx\|\le\sum_i|x_i|\|Te_i\|$. Each $|x_i|$ is at most $\sum_j|x_j|$, so $\|Tx\|\le(\sum_i\|Te_i\|)\sum_i|x_i|$. The sum $\sum_i|x_i|$ is a norm on the coordinates: it vanishes only when every coordinate is zero, it scales by $|\lambda|$, and it satisfies the triangle inequality. The given norm is another norm on those coordinates, so the equivalence gives $\sum_i|x_i|\le C\|x\|$ for some constant $C$, and therefore $\|Tx\|\le C(\sum_i\|Te_i\|)\|x\|$. Every linear map from a finite-dimensional normed space into a normed space is bounded. The unit ball gives us a way to recognise when that finite-dimensional picture has ended.
```

## Decisions

The sentence on `origin/main`, line 39, is: "In finite dimension, all norms are equivalent and every linear map is bounded (Volume~7, Corollary~4.6)." The unit-ball sentence follows it. The issue asked to cite Corollary 4.6 for the equivalence of norms, derive boundedness from that equivalence, and leave the corollary number alone. It did not ask to delete the equivalence.

1. Dropping the reader-facing fact is a silent drop of content the issue asked to keep. At `497a4c8e74779935801c4bcd158838d78fa2717b`, and still at `67b6d28ae6eed0377c1c4bdbd506a4cb4ee545fc`, line 39 never says that in finite dimension all norms are equivalent. It compares the coordinate sum with the one norm carried from the domain. That is one pair on $\mathbb K^n$. It does not say that any two norms on a finite-dimensional space are equivalent. `git grep` on `637bb8e7701a90fe2986a9a4dd7d86e4200d9947` finds the words "all norms are equivalent" once under `volume8-analysis/`, at this line. The same search on `67b6d28ae6eed0377c1c4bdbd506a4cb4ee545fc` finds none. Three later sentences in `linear-ch12-dynamics.tex` (lines 35, 69, and 338) still use the name "norm equivalence". They were not edited.

2. Identifying the domain with $\mathbb K^n$ before the citation is a correct use of the numbered statement, and the two bounds on $Tx$ are correct. Corollary 4.6, label `cor:norms`, says: any two norms on $\R^n$, or on $\C^n$, are Lipschitz equivalent; every finite-dimensional normed space is therefore complete; its compact subsets are exactly its closed bounded subsets. The numbered statement does not say that every linear map is bounded, and it does not say that any two norms on an abstract finite-dimensional space are equivalent. The proof's last sentence carries one norm across a basis. Line 15 of this chapter sets $\mathbb K=\R$ or $\C$. After a basis is chosen, the given norm and $\sum_i|x_i|$ are both norms on $\mathbb K^n$, so the first sentence of the corollary applies to that pair. Lipschitz equivalence, defined in Volume 7, Chapter 2, as $c\,d\le d'\le C\,d$ for constants $0<c\le C$, gives both directions. One direction is $\sum_i|x_i|\le C\|x\|$. Linearity, the triangle inequality, and $\|\lambda y\|=|\lambda|\,\|y\|$ give $\|Tx\|\le\sum_i|x_i|\,\|Te_i\|$. Each $|x_i|$ is at most $\sum_j|x_j|$, so that sum is at most $\bigl(\sum_i\|Te_i\|\bigr)\sum_i|x_i|$. The author's sentence at `666658ad` skipped the middle sum. The rewrite wrote it. Both inequalities hold. The author's citation did not: it attached Corollary 4.6 to equivalence of norms on the abstract domain, which the numbered statement does not say.

3. The rewrite is longer than the one sentence the issue asked for, and it still omits the equivalence fact. A bare "all norms are equivalent (Volume~7, Corollary~4.6)" would put an abstract claim under a statement that is only about $\R^n$ and $\C^n$. The corrected paragraph states the abstract fact, cites the corollary for norms on $\mathbb K^n$, and derives the operator bound in the same paragraph. It does not add a numbered theorem. It is longer than the original sentence because the transport has to be on the page. A later reader may still find a shorter wording. This note does not certify that the wording is the shortest possible.

The boundedness claim is the one the issue asked to keep: every linear map from a finite-dimensional normed space into a normed space is bounded. The constant $C\sum_i\|Te_i\|$ is finite because the basis is finite. That is the definition of boundedness in line 26. The unit-ball sentence is the original sentence. Line 53 is unchanged.

## What was checked

The handoff `docs/review/volume8-loop-handoff.md` was read on `review/v8-loop-tracker` at `56b6a094b3e7bc3d038a6c6934da8e69448ed957`. The issue was read in `docs/review/volume8-round3-review.md` on `review/v8-round3` at `1a8301dda3616a63f64bc7f23a9315092bf5fbae`. The note `docs/review/volume8-r3-001-review.md` was read on `67b6d28ae6eed0377c1c4bdbd506a4cb4ee545fc` as a claim.

Line 39 was read on `637bb8e7701a90fe2986a9a4dd7d86e4200d9947`, on `666658ad5497d74b835ca69e0d40098378bf27b9`, on `497a4c8e74779935801c4bcd158838d78fa2717b`, and on `67b6d28ae6eed0377c1c4bdbd506a4cb4ee545fc`. From the issue base to `67b6d28ae6eed0377c1c4bdbd506a4cb4ee545fc`, the book diff is that one line. From `67b6d28ae6eed0377c1c4bdbd506a4cb4ee545fc` to `c3bf5adda51faf782b2e3f11e0eb13bfe292e265`, the book diff is again that one line. The file still has 439 lines. Line 53 is the same bytes at the issue base, at `666658ad`, at `497a4c8`, at `67b6d28`, and at `c3bf5add`. `git diff --check` on the book edit was clean. The new line has no `\label`, `\caption`, or `\begin`.

Volume 7, `main.tex`, enters `\mainmatter` and then inputs `ch01-sets`, `ch02-metric`, `ch03-topology`, and `ch04-compact`, with no chapter-counter offset. Theorem, proposition, lemma, corollary, definition, and example share one counter, in `common/interior-boxes.tex`. In `ch04-compact.tex` the environments before `cor:norms` are a definition, Proposition `prop:compactbasic`, Proposition `prop:finiteproduct`, Theorem `thm:heineborel`, and Corollary `cor:extreme`. That count makes `cor:norms` Corollary 4.6. The chapter was not compiled, so this is the counter setup, not a TeX log. The statement and the proof were read at lines 90–99. The Lipschitz definition was read in `volume7-spaces/chapters/ch02-metric.tex`. Lines 15–60 of `ch01-banach.tex` were read, including the norm axioms, the definition of a bounded operator, and the unchanged Riesz sentence.

`python3 tools/cross_volume_citations.py` was run on the tree at `c3bf5adda51faf782b2e3f11e0eb13bfe292e265` and exited 0: cross-volume citations match 5448 numbered statements. The checker confirms that a cited number exists and has the cited kind. It does not test whether the statement is the fact the sentence names.

The new paragraph was read aloud. It names the equivalence, the basis, the citation, the two bounds, and the operator conclusion, in that order. It has no stock opener and no hollow intensifier.

## What was not checked

`./build.sh` was not run. The chapter was not compiled. `xelatex` is not on `PATH`, and `latex` is not on `PATH`. No Actions log was opened when this note was written. This note does not record a CI result. The proof of Riesz's lemma was not re-derived. The rest of Theorem `thm:rieszcompact`, past the unchanged line 53, was not re-derived. The proof of Corollary 4.6 was read; the proof of the extreme-value corollary was not re-read past its use inside that proof. Theorem 4.8 was not re-audited. The three "norm equivalence" sentences in `linear-ch12-dynamics.tex` were read and were not re-proved. Captions and diagram files were not opened. No sample of random maps was run. No other book line was edited. No other volume was edited. The Volume 7 loop branches were not touched. The tracker branch was not edited.
