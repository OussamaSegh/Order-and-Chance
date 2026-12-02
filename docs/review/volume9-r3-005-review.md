# V9-R3-005 second review

Verdict: **approve**.

Reviewed the book change at `20a9aba560426f9ec5fd49ad5aa4e797124f4263` against base `a9e30d1f777aacb9f6a6e60a5c91ac9bb410e43d`. This note is the only file added after the reviewed commit.

The patch changes only part (c) of the solution of `ex:girard` in `volume9-shapes/chapters/ch04-curvature.tex`. The six lunes cover every point of the sphere once, with the triangle (T) and its antipode (T') each counted two additional times. Their total area is therefore
[
4\pi+2(|T|+|T'|).
]
The antipodal map (x\mapsto-x) is an orthogonal isometry of the sphere, hence preserves spherical area and gives (|T'|=|T|). Substitution recovers
(4(\alpha+\beta+\gamma)=4\pi+4|T|), and therefore Girard's formula.

Parts (a), (b), and (d), the exercise and hint, the numerical estimate, labels, captions, and other files are unchanged. No other volume is edited.

`./build.sh` was not run locally. CI for the final branch head is to be checked separately before merge.
