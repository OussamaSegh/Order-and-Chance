# V8-R3-001 distinct review

Verdict: **approve**.

This review did not write the book text. The paragraph below was already on the branch. This note does not rewrite it, and it is not a review of a line this reviewer composed.

The earlier history is not an approval of the current line. `666658ad5497d74b835ca69e0d40098378bf27b9` is the original wording of the fix. `497a4c8e74779935801c4bcd158838d78fa2717b` rewrote line 39 and dropped the reader-facing fact that in finite dimension all norms are equivalent; `67b6d28ae6eed0377c1c4bdbd506a4cb4ee545fc` approved that rewrite. That pair is not a review of the current text. `ed68e08c7b5a70704fdc1173b3f83c2afdcf59e7` and then `c3bf5adda51faf782b2e3f11e0eb13bfe292e265` restored the equivalence fact and wrote the paragraph reviewed here. The note on that correction, `docs/review/volume8-r3-001-b-review.md`, says the correction still needs a distinct review. This is that review. The two earlier notes were read as claims and checked against the sources.

## SHAs

- Base, and `origin/main` when this review was written: `637bb8e7701a90fe2986a9a4dd7d86e4200d9947`
- Book text read: `c3bf5adda51faf782b2e3f11e0eb13bfe292e265`
- Head read: `5fc210fcf85df6949b0f511f532dd0a048ae8a6d`

The file `volume8-analysis/chapters/ch01-banach.tex` is the same blob at the book-text commit and at the head read (`59f37273fc38c2e604624d74ca61e7770ffe9998`). Line 39 at those two commits is the same line. `d520873d1f079ed1dd8811db90f20578e77106da` adds `docs/review/volume8-r3-001-b-review.md`. `5fc210fcf85df6949b0f511f532dd0a048ae8a6d` records that note's hash. Neither commit changes the book.

The review note was committed as `007ea4f76bbd5f76b15b73dbebdd0baa5bf0a9a1`, whose parent is `5fc210fcf85df6949b0f511f532dd0a048ae8a6d`. That commit adds this file and does not change the book. The following commit only records that hash. It does not change line 39 or this verdict. A commit cannot contain its own hash, so the branch tip is not written in this file. The tip is the child of `007ea4f76bbd5f76b15b73dbebdd0baa5bf0a9a1`.

## Line 39 reviewed

```
In finite dimension, all norms are equivalent. Choose a basis $(e_i)$ and write $x=\sum_i x_i e_i$. Take any norm on the space, and give the coordinate vector $(x_i)$ the length that norm assigns to $x$. That length is zero only when $x=0$, and the expansion is unique, so only the zero coordinate vector has length zero. The identity $\|\lambda x\|=|\lambda|\,\|x\|$ and the triangle inequality carry over, and $x$ keeps its length, so the chosen norm becomes a norm on $\mathbb K^n$. Volume~7, Corollary~4.6 says that any two norms on $\mathbb K^n$ are Lipschitz equivalent. Lipschitz equivalence means that each is at most a constant times the other, so the same constants compare the original norms. For a linear map from this finite-dimensional space into a normed space, linearity and the triangle inequality give $\|Tx\|\le\sum_i|x_i|\|Te_i\|$. Each $|x_i|$ is at most $\sum_j|x_j|$, so $\|Tx\|\le(\sum_i\|Te_i\|)\sum_i|x_i|$. The sum $\sum_i|x_i|$ is a norm on the coordinates: it vanishes only when every coordinate is zero, it scales by $|\lambda|$, and it satisfies the triangle inequality. The given norm is another norm on those coordinates, so the equivalence gives $\sum_i|x_i|\le C\|x\|$ for some constant $C$, and therefore $\|Tx\|\le C(\sum_i\|Te_i\|)\|x\|$. Every linear map from a finite-dimensional normed space into a normed space is bounded. The unit ball gives us a way to recognise when that finite-dimensional picture has ended.
```

On `637bb8e7701a90fe2986a9a4dd7d86e4200d9947`, the same line is: "In finite dimension, all norms are equivalent and every linear map is bounded (Volume~7, Corollary~4.6). The unit ball gives us a way to recognise when that finite-dimensional picture has ended."

## Line 53

Line 53 is byte-identical to `637bb8e7701a90fe2986a9a4dd7d86e4200d9947`. It is also byte-identical at `c3bf5adda51faf782b2e3f11e0eb13bfe292e265` and at `5fc210fcf85df6949b0f511f532dd0a048ae8a6d`. The chapter file has 439 lines at the base and at the head read. From the base to the head read, the only change under `volume8-analysis/` is line 39 of `chapters/ch01-banach.tex`.

## The three questions

1. The equivalence fact is still there. The paragraph opens with "In finite dimension, all norms are equivalent." The next sentences derive that fact rather than delete it. Any norm on the finite-dimensional space is carried to the coordinates of one basis: the coordinate vector is given the length of \(x\), that length is zero only for the zero coordinate vector because \(\|x\|=0\) only when \(x=0\) and the expansion is unique, and \(\|\lambda x\|=|\lambda|\,\|x\|\) together with the triangle inequality carry over. The carried length is therefore a norm on \(\mathbb K^n\). Corollary 4.6 says that any two norms on \(\mathbb K^n\) are Lipschitz equivalent, and the carry preserves length, so the same constants compare the norms on the original space. A search for the words "all norms are equivalent" under `volume8-analysis/` at the head read finds them once, on this line. They are absent from the rewrite at `497a4c8e74779935801c4bcd158838d78fa2717b`.

2. The citation matches the numbered statement, and the operator bound follows from it. In `volume7-spaces/main.tex`, `\mainmatter` inputs `ch01-sets`, `ch02-metric`, `ch03-topology`, and `ch04-compact`, with no chapter-counter offset. There is no `\setcounter{chapter}` in that volume or in `common/`. Theorem, proposition, lemma, corollary, definition, and example share one counter, in `common/interior-boxes.tex`. In `volume7-spaces/chapters/ch04-compact.tex` the environments before `cor:norms` are a definition, Proposition `prop:compactbasic`, Proposition `prop:finiteproduct`, Theorem `thm:heineborel`, and Corollary `cor:extreme`. That count makes `cor:norms` Corollary 4.6. The next definition and Theorem `thm:compactmetric` are 4.7 and 4.8. The chapter was not compiled, so this is the counter setup, not a TeX log.

   The numbered statement says: any two norms on \(\R^n\), or on \(\C^n\), are Lipschitz equivalent; every finite-dimensional normed space is therefore complete; its compact subsets are exactly its closed bounded subsets. It does not say that every linear map on a finite-dimensional space is bounded. Line 15 of this chapter sets \(\mathbb K=\R\) or \(\C\), so \(\mathbb K^n\) is the space named in the first sentence of the corollary. The paragraph cites Corollary 4.6 only after the chosen norm has become a norm on \(\mathbb K^n\), and only for Lipschitz equivalence of norms on \(\mathbb K^n\). Lipschitz equivalence is defined in Volume 7, Chapter 2, as \(c\,d\le d'\le C\,d\) for constants \(0<c\le C\). "Each is at most a constant times the other" is that comparison.

   The two bounds on \(Tx\) are correct. Linearity gives \(Tx=\sum_i x_i Te_i\). The triangle inequality and \(\|\lambda y\|=|\lambda|\,\|y\|\) give \(\|Tx\|\le\sum_i|x_i|\,\|Te_i\|\). The paragraph names linearity and the triangle inequality for that display. The factor \(|x_i|\) is the identity \(\|\lambda y\|=|\lambda|\,\|y\|\) from line 19, which this paragraph already uses for the carried norm. The displayed bound has the same shape as the first display in the proof of Corollary 4.6. The inequality is true. Each \(|x_i|\) is at most \(\sum_j|x_j|\), so \(\|Tx\|\le\bigl(\sum_i\|Te_i\|\bigr)\sum_i|x_i|\). That second bound is correct.

   The coordinate sum is at most \(C\) times the given norm once both live on \(\mathbb K^n\). The sum \(\sum_i|x_i|\) vanishes only at the origin, scales by \(|\lambda|\), and satisfies the triangle inequality, so it is a norm on the coordinates. The carried length is another norm on those coordinates, and the length of the coordinates is \(\|x\|\). Corollary 4.6 therefore supplies a constant \(C\), independent of \(x\), with \(\sum_i|x_i|\le C\|x\|\). Hence \(\|Tx\|\le C\bigl(\sum_i\|Te_i\|\bigr)\|x\|\). The basis is finite, so the constant is finite.

   The conclusion is the one the issue asked to keep: every linear map from a finite-dimensional normed space into a normed space is bounded. Boundedness is the definition in line 26. The codomain is any normed space, not only a Banach space. The claim is not cut down to endomorphisms or to one special norm. It is not a silent weakening. The unit-ball sentence is the original sentence.

3. The paragraph is an acceptable repair in the house voice, and it is the repair this review approves. The issue asked to cite Corollary 4.6 for equivalence of norms and to derive boundedness from that equivalence, without adding a numbered result. No `\label`, `\caption`, or `\begin` was added. The paragraph is much longer than the original sentence because the numbered statement is about norms on \(\mathbb K^n\): the carry has to be on the page, and the coordinate sum has to be a norm before the corollary applies to the pair. Those sentences are the repair. A later reader might shorten the wording of the two axiom checks. This review does not. Cutting them back to an assertion that each object "is a norm" would take the reason for the citation off the page. The sentences are short, each one is a step, and the paragraph has no stock opener and no hollow intensifier. It was read aloud.

## What was checked

The handoff `docs/review/volume8-loop-handoff.md` was read on `review/v8-loop-tracker` at `56b6a094b3e7bc3d038a6c6934da8e69448ed957`. The issue was read in `docs/review/volume8-round3-review.md` on `review/v8-round3` at `1a8301dda3616a63f64bc7f23a9315092bf5fbae`. `docs/review/volume8-r3-001-review.md` and `docs/review/volume8-r3-001-b-review.md` were read on `5fc210fcf85df6949b0f511f532dd0a048ae8a6d` as claims.

Line 39 was read on `637bb8e7701a90fe2986a9a4dd7d86e4200d9947` and at the head. The bytes of line 39 at the head were compared with the bytes at `c3bf5adda51faf782b2e3f11e0eb13bfe292e265`; they match. Line 53 was compared the same way and matches the base. `git diff --check` on `637bb8e7701a90fe2986a9a4dd7d86e4200d9947` `5fc210fcf85df6949b0f511f532dd0a048ae8a6d` is clean. The book diff is one line and adds no numbered environment.

The statement and the proof of Corollary 4.6 were read at lines 90–99 of `volume7-spaces/chapters/ch04-compact.tex`. The Lipschitz definition was read in `volume7-spaces/chapters/ch02-metric.tex`. Lines 15–60 of `ch01-banach.tex` were read, including the norm axioms, the definition of a bounded operator, and the unchanged Riesz sentence.

`python3 tools/cross_volume_citations.py` was run on this tree and exited 0: cross-volume citations match 5448 numbered statements. The checker confirms that a cited number exists and has the cited kind. It does not test whether the statement is the fact the sentence names. The match of Corollary 4.6 to `cor:norms` was read in the source, as above.

Actions run [46256025363](https://github.com/OussamaSegh/Order-and-Chance/actions/runs/46256025363) was looked up with `gh run view`. It is Build books on head `5fc210fcf85df6949b0f511f532dd0a048ae8a6d`: `list`, `debs`, `build (volume8-analysis)`, and `site` success; `publish` skipped; conclusion success. That run is not an approval of the prose. This note does not record a CI result for the commit that adds the note. That run starts on the push.

## What was not checked

`./build.sh` was not run. The chapter was not compiled. `xelatex` is not on `PATH`, and neither is `latex` or `pdflatex`. The proof of Riesz's lemma was not re-derived. The rest of Theorem `thm:rieszcompact`, past the unchanged line 53, was not re-derived. The proof of Corollary 4.6 was read; the proof of the extreme-value corollary was not re-read past its use inside that proof. The proof of Theorem 4.8 was not re-audited. Captions and diagram files were not opened. No sample of random maps was run. No book line was edited. No other volume was edited. The Volume 7 loop branches were not touched. The tracker branch was not edited. `docs/review/volume8-r3-001-review.md` and `docs/review/volume8-r3-001-b-review.md` were not overwritten.
