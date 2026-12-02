# V9-R3-009 second review

Verdict: **approve**.

Reviewed the book change at `ef39ae34222f3087786aae2a4093197c037eb49f` against base `a9e30d1f777aacb9f6a6e60a5c91ac9bb410e43d`. This note is the only file added after the reviewed commit.

The patch changes only the hairy-ball proof in `volume9-shapes/chapters/ch02-flows.tex`. Differentiating
(|f_t(x)|^2=(1+t^2)|x|^2)
in the ambient direction (h) gives
[
\langle f_t(x),Df_t(x)h\rangle=(1+t^2)\langle x,h\rangle.
]
For (h\in x^\perp), this places (Df_t(x)h) in (f_t(x)^\perp). Ambient injectivity of (Df_t=I+tDv) makes the restriction injective; the two tangent spaces both have dimension (n), so the restriction is an isomorphism. Positive scalar normalization to (g_t) preserves the target orthogonal complement and invertibility. The subsequent inverse-function-theorem step is therefore justified.

The theorem statement, label, volume argument, polynomial contradiction, figures, captions, and other files are unchanged. No other volume is edited.

`./build.sh` was not run locally. CI for the final branch head is to be checked separately before merge.
