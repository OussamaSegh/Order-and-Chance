# V9-R3-007 second review

Verdict: **approve**.

Reviewed the book change at `446b5f8c2f2ad25c19cc84041ee6c4bd4a56f170` against base `a9e30d1f777aacb9f6a6e60a5c91ac9bb410e43d`. This note is the only file added after the reviewed commit.

The patch changes only the crossing check after `ex:cassini` in `volume9-shapes/chapters/ch01-manifolds.tex`. For
(f(x,y)=(x^2+y^2)^2-2(x^2-y^2)),
[
f(0,y)=y^4+2y^2>0qquad(y\ne0).
]
Every neighbourhood of the origin therefore contains points outside the level set (f=0), while the origin itself lies on it. The level set is not open. Together with the two existing branches through the origin, whose initial velocities ((1,1)) and ((1,-1)) are independent, this excludes the possible local submanifold dimensions: it is neither a point nor open, and an invertible chart derivative cannot send both branch velocities into one line.

The example label, implicit-function construction, figure command, caption, and all other files are unchanged. No numbering or other volume is touched.

`./build.sh` was not run locally. CI for the final branch head is to be checked separately before merge.
