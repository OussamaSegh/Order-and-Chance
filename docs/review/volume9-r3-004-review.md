# V9-R3-004 second review

Verdict: **approve**.

Reviewed the book change at `7bf8b316e80f001f0da7b7fb9394fce2477f7ada` against base `a9e30d1f777aacb9f6a6e60a5c91ac9bb410e43d`. This note is the only file added after the reviewed commit.

The patch changes only the complex-eigenfunction paragraph in the proof of Green's formula in `volume9-shapes/chapters/ch04-curvature.tex`. With (f=u+iv) and (lambda=\alpha+i\beta), the displayed real equations for (Delta u) and (Delta v) have the correct signs. Applying the real bilinear identity to ((u,u)) and ((v,v)) and adding gives
[
\alpha\int|f|^2=\int(|du|^2+|dv|^2).
]
Symmetry also gives (int(u\Delta v-v\Delta u)=0), while direct substitution makes the integrand (-\beta|f|^2). Since (f\ne0), the integral of (|f|^2) is positive, so (eta=0). The Rayleigh quotient then proves the real eigenvalue is nonnegative. This closes the exact gap reported in V9-R3-004.

The proposition statement and label, zero-eigenfunction argument, following torus theorem, figures, captions, and other files are unchanged. No other volume is edited.

`./build.sh` was not run locally. CI for the final branch head is to be checked separately before merge.
