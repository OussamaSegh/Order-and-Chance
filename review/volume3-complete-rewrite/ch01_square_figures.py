import math, sys
OUT = sys.argv[1]
def vpos(k, R=1.0):
    a = 2*math.pi*(k % 4)/4
    return R*math.cos(a), R*math.sin(a)

def square(cx, cy, perm, title, R=0.62):
    # perm: label j (1..4) -> vertex index
    s = []
    pts = " -- ".join(f"({cx+vpos(k,R)[0]:.3f},{cy+vpos(k,R)[1]:.3f})" for k in range(4))
    s.append(f"\\fill[MidnightBlue!8] {pts} -- cycle;")
    s.append(f"\\draw[MidnightBlue,thick] {pts} -- cycle;")
    for j in range(1,5):
        k = perm[j]
        x,y = vpos(k,R); lx,ly = vpos(k,R+0.27)
        if j == 1:
            s.append(f"\\fill[BrickRed] ({cx+x:.3f},{cy+y:.3f}) circle (2.2pt);")
            s.append(f"\\node[font=\\scriptsize,text=BrickRed] at ({cx+lx:.3f},{cy+ly:.3f}) {{$1$}};")
        else:
            s.append(f"\\fill[MidnightBlue] ({cx+x:.3f},{cy+y:.3f}) circle (1.3pt);")
            s.append(f"\\node[font=\\scriptsize] at ({cx+lx:.3f},{cy+ly:.3f}) {{${j}$}};")
    s.append(f"\\fill[black] ({cx},{cy}) circle (0.6pt);")
    s.append(f"\\node[font=\\small] at ({cx},{cy-R-0.78:.3f}) {{{title}}};")
    return s

def rot(a):   # r^a : v_k -> v_{k+a}
    return {j:(j-1+a)%4 for j in range(1,5)}
def refl(a):  # s r^a : v_k -> v_{-(k+a)}
    return {j:(-(j-1+a))%4 for j in range(1,5)}

# Figure: eight positions of the square
L = ["% The eight symmetries of a square, drawn as the eight positions of a labelled square.",
     "% Vertex j starts at e^{2 pi i (j-1)/4}; r is the quarter turn, s the reflection z -> conj z, and sr^a means r^a first.",
     "\\begin{tikzpicture}"]
names_r = ["$e$","$r$","$r^2$","$r^3$"]
names_s = ["$s$","$sr$","$sr^2$","$sr^3$"]
for a in range(4):
    L += square(2.1*a, 0, rot(a), names_r[a])
    L += square(2.1*a, -3.05, refl(a), names_s[a])
L.append("\\node[anchor=east,font=\\small,align=right] at (-1.1,0) {rotations};")
L.append("\\node[anchor=east,font=\\small,align=right] at (-1.1,-3.05) {reflections};")
L.append("\\draw[BrickRed,densely dashed] (-0.7,-3.05) -- (0.7,-3.05);")
L.append("\\end{tikzpicture}")
open(f"{OUT}/ch01-square-moves.tex","w").write("\n".join(L)+"\n")

# Figure: r then s versus s then r
def compose(f, g):  # first g then f, as vertex maps on labels: label j at position g[j] then apply f's vertex action
    return f
L = ["% Order matters: sr (first r, then s) and rs (first s, then r) put the marked corner in different places.",
     "\\begin{tikzpicture}"]
start = rot(0)
# row 1: start -> r -> s (gives sr)
row = [(start,"start"),(rot(1),"after $r$"),(refl(1),"then $s$: $sr$")]
for i,(p,t) in enumerate(row):
    L += square(3.4*i, 0, p, t)
    if i: L.append(f"\\draw[->,thick,BrickRed] ({3.4*i-2.2:.2f},0) -- ({3.4*i-1.2:.2f},0) node[midway,above,font=\\scriptsize] {{{'$r$' if i==1 else '$s$'}}};")
# rs: first s then r: v_k -> v_{1-k}
s_only = refl(0)
rs = {j:(1-(j-1))%4 for j in range(1,5)}
row = [(start,"start"),(s_only,"after $s$"),(rs,"then $r$: $rs$")]
for i,(p,t) in enumerate(row):
    L += square(3.4*i, -3.3, p, t)
    if i: L.append(f"\\draw[->,thick,MidnightBlue] ({3.4*i-2.2:.2f},-3.3) -- ({3.4*i-1.2:.2f},-3.3) node[midway,above,font=\\scriptsize] {{{'$s$' if i==1 else '$r$'}}};")
L.append("\\end{tikzpicture}")
open(f"{OUT}/ch01-order-matters.tex","w").write("\n".join(L)+"\n")
print("ok")
