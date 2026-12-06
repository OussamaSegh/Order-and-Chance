import sys; sys.path.insert(0,'.')
import math, numpy as np
from common import primes_upto
from lchi4_zeros import zeros
F='/home/user/Order-and-Chance/volume15-order-and-chance/figures/'
P = primes_upto(60000); P=P[P>2]
# 1. race to 100
pr=[int(p) for p in P if p<=100]
d=0; pts=[(0,0)]
for p in pr:
    pts.append((p,d)); d += 1 if p%4==3 else -1; pts.append((p,d))
pts.append((100,d))
sx=0.115; sy=0.5
s="\\begin{tikzpicture}[font=\\scriptsize]\n"
s+=f"\\draw[gray,->] (0,0)--({100*sx+0.4:.2f},0) node[right]{{$x$}};\n\\draw[gray,->] (0,-0.3)--(0,{4.6*sy:.2f}) node[above right]{{$\\pi(x;4,3)-\\pi(x;4,1)$}};\n"
for k in range(0,5): s+=f"\\draw[gray] (-0.08,{k*sy:.2f})--(0,{k*sy:.2f}) node[left]{{${k}$}};\n"
for k in range(0,101,20): s+=f"\\draw[gray] ({k*sx:.2f},-0.08)--({k*sx:.2f},0) node[below=5pt]{{${k}$}};\n"
s+="\\draw[MidnightBlue,thick] "+" -- ".join(f"({x*sx:.3f},{y*sy:.3f})" for x,y in pts)+";\n"
for p in pr:
    c="BrickRed" if p%4==1 else "MidnightBlue"
    s+=f"\\fill[{c}] ({p*sx:.3f},{-0.22:.2f}) circle (1.1pt);\n"
s+=f"\\node[BrickRed,anchor=west] at ({40*sx:.2f},{5.4*sy:.2f}) {{red dots: primes $4n+1$}};\n"
s+=f"\\node[MidnightBlue,anchor=west] at ({40*sx:.2f},{4.9*sy:.2f}) {{blue dots: primes $4n+3$}};\n"
s+="\\end{tikzpicture}\n"; open(F+'v15c13-race100.tex','w').write(s)
# 2. race to 30000, min and max per bin of 100
cum=np.cumsum(np.where(P%4==3,1,-1)); 
xs=[];mins=[];maxs=[]
for b in range(0,30000,120):
    m=(P>b)&(P<=b+120)
    if m.any(): xs.append(b+120); mins.append(cum[m].min()); maxs.append(cum[m].max())
sx=11.5/30000; sy=0.06
s="\\begin{tikzpicture}[font=\\scriptsize]\n"
s+=f"\\draw[gray,->] (0,0)--({11.9:.2f},0) node[right]{{$x$}};\n\\draw[gray,->] (0,-0.3)--(0,{35*sy:.2f});\n"
for k in range(0,31,10): s+=f"\\draw[gray] (-0.08,{k*sy:.2f})--(0,{k*sy:.2f}) node[left]{{${k}$}};\n"
for k in range(0,30001,5000): s+=f"\\draw[gray] ({k*sx:.2f},-0.08)--({k*sx:.2f},0) node[below]{{${k}$}};\n"
s+="\\fill[MidnightBlue!25] "+" -- ".join(f"({x*sx:.3f},{y*sy:.3f})" for x,y in zip(xs,maxs))+" -- "+" -- ".join(f"({x*sx:.3f},{y*sy:.3f})" for x,y in zip(xs[::-1],mins[::-1]))+" -- cycle;\n"
s+="\\draw[MidnightBlue,thick] "+" -- ".join(f"({x*sx:.3f},{y*sy:.3f})" for x,y in zip(xs,mins))+";\n"
s+=f"\\draw[BrickRed,thick,->] ({26861*sx:.3f},{1.4:.2f})--({26861*sx:.3f},{-1*sy+0.05:.3f});\n\\node[BrickRed,above] at ({26861*sx:.3f},1.4) {{$x=26861$: $-1$}};\n"
s+="\\end{tikzpicture}\n"; open(F+'v15c13-race30000.tex','w').write(s)
print('max diff',max(maxs),'min before 26800',min(mn for x,mn in zip(xs,mins) if x<26800))
# 3. zoom 26780..26960
lo,hi=26825,26875; sel=P[(P>lo)&(P<=hi)]; base=int(cum[P<=lo][-1])
sx=10/(hi-lo); sy=0.55; x0=lo
d=base; pts=[(lo,d)]
for p in sel:
    pts.append((int(p),d)); d+= 1 if p%4==3 else -1; pts.append((int(p),d))
pts.append((hi,d))
s="\\begin{tikzpicture}[font=\\scriptsize]\n"
s+=f"\\draw[gray] (0,0)--({(hi-lo)*sx:.2f},0);\n\\node[gray,anchor=east] at (-0.05,0) {{$0$}};\n"
for k in [-1,1,2]: s+=f"\\draw[gray] (-0.08,{k*sy:.2f})--(0,{k*sy:.2f}) node[left]{{${k}$}};\n"
s+=f"\\draw[gray,->] (0,{-1.5*sy:.2f})--(0,{3.6*sy:.2f});\n"
s+="\\draw[MidnightBlue,thick] "+" -- ".join(f"({(x-x0)*sx:.3f},{y*sy:.3f})" for x,y in pts)+";\n"
for p in sel:
    c="BrickRed" if p%4==1 else "MidnightBlue"; yl=-1.5*sy-0.05
    s+=f"\\node[{c},rotate=60,anchor=east,font=\\tiny] at ({(p-x0)*sx:.3f},{yl:.3f}) {{{p}}};\n"
s+="\\end{tikzpicture}\n"; open(F+'v15c13-lead.tex','w').write(s)
print('zoom primes',list(sel),'base',base)
# 4. prime powers up to 100 on a number line
pp=[]
for p in primes_upto(100):
    p=int(p)
    if p==2: continue
    k=1;q=p
    while q<=100: pp.append((q,k)); k+=1;q*=p
sx=0.115
s="\\begin{tikzpicture}[font=\\scriptsize]\n"
s+=f"\\draw[gray] (0,0)--({100*sx:.2f},0);\n\\draw[gray] (0,-1.2)--({100*sx:.2f},-1.2);\n"
s+="\\node[anchor=east] at (-0.1,0) {$4n+1$};\n\\node[anchor=east] at (-0.1,-1.2) {$4n+3$};\n"
for k in range(0,101,10): s+=f"\\draw[gray] ({k*sx:.2f},-1.25)--({k*sx:.2f},-1.15); \\node[gray,below] at ({k*sx:.2f},-1.25) {{{k}}};\n"
for q,k in sorted(pp):
    y=0 if q%4==1 else -1.2
    if k==1: s+=f"\\fill[MidnightBlue] ({q*sx:.3f},{y}) circle (1.3pt);\n"
    else:
        s+=f"\\fill[BrickRed] ({q*sx:.3f},{y}) circle (2pt);\n\\node[BrickRed,above=1pt] at ({q*sx:.3f},{y}) {{${int(round(q**(1/k)))}^{k}$}};\n"
s+="\\end{tikzpicture}\n"; open(F+'v15c13-squares.tex','w').write(s)
# 5. amplitudes and cumulative sum
z=np.array(zeros(40)); r=np.sqrt(.25+z**2); a=2/r; cs=np.cumsum(a); n=10
sx=0.9; sy=3.0
s="\\begin{tikzpicture}[font=\\scriptsize]\n"
s+=f"\\draw[gray,->] (0,0)--({(n+0.6)*sx:.2f},0) node[right]{{$k$}};\n\\draw[gray,->] (0,0)--(0,{1.6*sy:.2f});\n"
for v in [0.5,1.0,1.5]: s+=f"\\draw[gray] (-0.08,{v*sy:.2f})--(0,{v*sy:.2f}) node[left]{{${v}$}};\n"
s+=f"\\draw[BrickRed,dashed] (0,{sy:.2f})--({(n+0.5)*sx:.2f},{sy:.2f}) node[right]{{head start $1$}};\n"
for k in range(n):
    x=(k+1)*sx
    s+=f"\\fill[MidnightBlue!35,draw=MidnightBlue] ({x-0.25:.3f},0) rectangle ({x+0.25:.3f},{a[k]*sy:.3f});\n\\node[below] at ({x:.3f},0) {{{k+1}}};\n"
s+="\\draw[black,thick] "+" -- ".join(f"({(k+1)*sx:.3f},{cs[k]*sy:.3f})" for k in range(n))+";\n"
for k in range(n): s+=f"\\fill ({(k+1)*sx:.3f},{cs[k]*sy:.3f}) circle (1.3pt);\n"
s+=f"\\node[anchor=south east] at ({6*sx:.3f},{cs[5]*sy+0.05:.3f}) {{$k=6$: $1.0047$}};\n"
s+="\\end{tikzpicture}\n"; open(F+'v15c13-amplitudes.tex','w').write(s)
print('amps',a[:10],cs[:10])
# 6. E(u) vs E_T with 1, 6, all zeros below 300 on u in [9.6,10.8]
z=np.array(zeros(300)); rho=0.5+1j*z
us=np.linspace(9.6,10.8,241)
Pa=np.array(P)
def E(u):
    x=math.exp(u); m=Pa<=x
    return u/math.sqrt(x)*(np.sum(m&(Pa%4==3))-np.sum(m&(Pa%4==1)))
def ET(u,N): return 1+2*np.sum((np.exp(1j*z[:N]*u)/rho[:N]).real)
sx=11/1.2; sy=1.6; ymin=-0.6
def Y(v): return (v-ymin)*sy
s="\\begin{tikzpicture}[font=\\scriptsize]\n"
s+=f"\\draw[gray,->] (0,0)--(11.4,0) node[right]{{$u=\\log x$}};\n\\draw[gray,->] (0,0)--(0,{Y(2.9):.2f});\n"
for v in [-0.5,0,0.5,1,1.5,2]: s+=f"\\draw[gray] (-0.08,{Y(v):.3f})--(0,{Y(v):.3f}) node[left]{{${v}$}};\n"
for v in [9.6,10.0,10.4,10.8]: s+=f"\\draw[gray] ({(v-9.6)*sx:.3f},-0.08)--({(v-9.6)*sx:.3f},0) node[below]{{${v}$}};\n"
s+=f"\\draw[gray,dashed] (0,{Y(0):.3f})--(11,{Y(0):.3f});\n"
for N,sty in [(1,"gray,thick"),(6,"BrickRed,thick,dashed"),(len(z),"BrickRed,thick")]:
    s+=f"\\draw[{sty}] "+" -- ".join(f"({(u-9.6)*sx:.3f},{Y(ET(u,N)):.3f})" for u in us[::2])+";\n"
ue=sorted(list(us)+[math.log(26861)-1e-9,math.log(26861)+1e-9,math.log(26863)-1e-9,math.log(26863)+1e-9])
s+="\\draw[MidnightBlue,thick] "+" -- ".join(f"({(u-9.6)*sx:.3f},{Y(E(u)):.3f})" for u in ue)+";\n"
s+=f"\\draw[black,->] ({(math.log(26861)-9.6)*sx:.3f},{Y(-0.45):.3f})--({(math.log(26861)-9.6)*sx:.3f},{Y(-0.12):.3f});\n\\node[below] at ({(math.log(26861)-9.6)*sx:.3f},{Y(-0.45):.3f}) {{$26861$}};\n"
lx=0.3; s+=f"\\node[anchor=west,MidnightBlue] at ({lx},{Y(2.8):.2f}) {{$E(u)$, the true race}};\n\\node[anchor=west,gray] at ({lx},{Y(2.6):.2f}) {{one wave}};\n\\node[anchor=west,BrickRed] at ({lx+3.2},{Y(2.8):.2f}) {{dashed: six waves}};\n\\node[anchor=west,BrickRed] at ({lx+3.2},{Y(2.6):.2f}) {{solid: all $203$ waves below height $300$}};\n"
s+="\\end{tikzpicture}\n"; open(F+'v15c13-fewzeros.tex','w').write(s)
print('E range', min(E(u) for u in us), max(E(u) for u in us), min(ET(u,203) for u in us), max(ET(u,203) for u in us))
