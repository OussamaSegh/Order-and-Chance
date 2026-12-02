# V9-R3-008 second review

Verdict: **approve**.

Reviewed the book change at `366b092404a562f7013f64c0e4cb6951f053bac1` against base `a9e30d1f777aacb9f6a6e60a5c91ac9bb410e43d`. This note is the only file added after the reviewed commit.

The patch changes only the solution of `ex:twolinkarm` in `volume9-shapes/chapters/ch01-manifolds.tex`. Because the exercise assumes (ell_1>ell_2>0), the denominator (2ell_1ell_2) is positive. Direct comparison with (-1) and (1) gives
[
-1<\frac{|w|^2-ell_1^2-ell_2^2}{2ell_1ell_2}<1
quad\Longleftrightarrowquad
(ell_1-ell_2)^2<|w|^2<(ell_1+ell_2)^2.
]
At the inner and outer boundary circles the quotient is respectively (-1) and (1); outside the closed annulus it lies outside ([-1,1]). Thus the following count of two, one, or zero angle solutions is now justified.

The exercise, hint, existing count, uniqueness of the other angle, label, and figure material are unchanged. No numbering or other volume is touched.

`./build.sh` was not run locally. CI for the final branch head is to be checked separately before merge.
