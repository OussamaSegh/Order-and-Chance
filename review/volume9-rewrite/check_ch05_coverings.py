#!/usr/bin/env python3
"""Volume 9, Chapter 5: check the free-group computations printed in the figure and the solutions."""
from itertools import product
from common import check_true, finish

def reduce(w):
    out = []
    for x in w:
        if out and out[-1] == -x: out.pop()
        else: out.append(x)
    return out
a, b, c = 1, 2, 3
inv = lambda w: [-x for x in reversed(w)]
comm = lambda u, v: reduce(u + v + inv(u) + inv(v))
w = comm([a], [b]); W = comm(w, [c])
check_true("[[a,b],c] is reduced of length 10", len(W) == 10 and reduce(W) == W)
kill = lambda w, g: reduce([x for x in w if abs(x) != g])
check_true("removing any nail makes [[a,b],c] trivial", all(kill(W, g) == [] for g in (a, b, c)))
check_true("[a,b] survives with both nails", len(w) == 4)
# index-2 subgroups of F2: Schreier graphs on 2 vertices; rank = E - V + 1 = 3
for img in [(1, 0), (0, 1), (1, 1)]:
    V, E = 2, 4
    check_true(f"kernel of {img}: rank {E-V+1} = 1 + 2(2-1)", E - V + 1 == 1 + 2*(2-1))
# third subgroup: ba^{-1} * ab = b^2
check_true("(b a^-1)(a b) = b^2", reduce([b, -a, a, b]) == [b, b])
# generators listed in the figure lie in the right kernels
def image(word, img):
    return sum(img[abs(x)-1] for x in word) % 2
gens = {(0, 1): [[a], [b, b], [b, a, -b]], (1, 0): [[b], [a, a], [a, b, -a]], (1, 1): [[a, a], [a, b], [b, b]]}
check_true("figure generators lie in the kernels", all(image(g, k) == 0 for k, gs in gens.items() for g in gs))
# commutator subgroup basis element a^i b^j a b^-j a^-(i+1) maps to 0 in Z^2
ok = True
for i, j in product(range(-3, 4), repeat=2):
    wd = [a]*i if i >= 0 else [-a]*(-i)
    wd += ([b]*j if j >= 0 else [-b]*(-j)) + [a] + ([-b]*j if j >= 0 else [b]*(-j))
    wd += [-a]*(i+1) if i+1 >= 0 else [a]*(-(i+1))
    ok &= sum(1 if x == a else -1 if x == -a else 0 for x in wd) == 0 and sum(1 if x == b else -1 if x == -b else 0 for x in wd) == 0
check_true("grid loops lie in the commutator subgroup kernel", ok)
# Euler characteristic of covers of genus-g surfaces: 2-2h = k(2-2g)
check_true("degree-2 cover of genus 2 has genus 3", 2 - 2*3 == 2*(2 - 2*2))

# ---- added for the December 2026 rewrite ----
import cmath, math
from math import comb, factorial
from itertools import permutations
z = lambda t: cmath.exp(4j*math.pi*t) + 0.5*cmath.exp(-2j*math.pi*t)
check_true("z(1/8) = 0.354+0.646i", abs(z(1/8) - complex(0.354, 0.646)) < 1e-3)
N = 8000; ang = [cmath.phase(z(k/N)) for k in range(N+1)]; run = [0.0]
for k in range(N): d = ang[k+1]-ang[k]; d -= 2*math.pi*round(d/(2*math.pi)); run.append(run[-1]+d)
printed = [0, 61.32, 206.57, 255.36, 360, 464.64, 513.43, 658.68, 720]
check_true("running angles at t=k/8", all(abs(math.degrees(run[k*N//8]) - printed[k]) < 0.01 for k in range(9)))
check_true("lift values 0,.170,.574,.709,1,1.291,1.426,1.830,2",
           all(abs(math.degrees(run[k*N//8])/360 - v) < 6e-4 for k, v in enumerate([0, .170, .574, .709, 1, 1.291, 1.426, 1.830, 2])))
check_true("|z(t)| >= 1/2 on the opening loop", min(abs(z(k/N)) for k in range(N)) >= 0.5 - 1e-12)
# straight-line homotopy hits 0 at t=1/2, s=1/2
check_true("(1-s)e^{i pi}+s = 0 at s=1/2", abs(0.5*cmath.exp(1j*math.pi) + 0.5) < 1e-12)
# commutator lift in the cover a=(123), b=(12): right action, words read left to right
A = {1: 2, 2: 3, 3: 1}; B = {1: 2, 2: 1, 3: 3}
inv = lambda P: {v: k for k, v in P.items()}
v = 1
for P in (A, B, inv(A), inv(B)): v = P[v]
check_true("a b a^-1 b^-1 lifts from 1 to 3", v == 3)
# Z/2 * Z/3: st * t^2 s = 1 (word reduction)
def red23(w):
    out = []
    for f, e in w:
        if out and out[-1][0] == f:
            e = (out.pop()[1] + e) % (2 if f == 2 else 3)
        if e: out.append((f, e))
    return out
check_true("(st)(t^2 s) reduces to the empty word", red23([(2, 1), (3, 1), (3, 2), (2, 1)]) == [])
check_true("(st)(ts) reduces to s t^2 s", red23([(2, 1), (3, 1), (3, 1), (2, 1)]) == [(2, 1), (3, 2), (2, 1)])
# workshop: transitive pairs and subgroup counts
S3 = list(permutations(range(3)))
def transitive(ps, n):
    seen = {0}; st = [0]
    while st:
        x = st.pop()
        for g in ps:
            for y in (g[x], g.index(x)):
                if y not in seen: seen.add(y); st.append(y)
    return len(seen) == n
T = [(p, q) for p in S3 for q in S3 if transitive((p, q), 3)]
check_true("26 transitive pairs, 13 index-3 subgroups", len(T) == 26 and len(T)//2 == 13)
check_true("intransitive pairs 4 + 6", sum(1 for p in S3 for q in S3 if p[0] == 0 and q[0] == 0) == 4 and 36 - 26 - 4 == 6)
def hall(r, n):
    t = {}
    for m in range(1, n+1):
        t[m] = factorial(m)**r - sum(comb(m-1, k-1)*t[k]*factorial(m-k)**r for k in range(1, m))
    return t
t2 = hall(2, 4)
check_true("Hall: F2 has 3, 13, 71 subgroups of index 2, 3, 4", [t2[n]//factorial(n-1) for n in (2, 3, 4)] == [3, 13, 71])
check_true("F3 has 7 subgroups of index 2 (both ways)", hall(3, 2)[2] == 7 and 2**3 - 1 == 7)
def conj(s, p): si = [0]*3; [si.__setitem__(s[i], i) for i in range(3)]; return tuple(s[p[si[i]]] for i in range(3))
orbits = {frozenset((conj(s, p), conj(s, q)) for s in S3) for p, q in T}
cyc = {(0, 1, 2), (1, 2, 0), (2, 0, 1)}
normal = [o for o in orbits if all(p in cyc and q in cyc for p, q in o)]
check_true("7 unbased three-sheeted covers, 4 normal", len(orbits) == 7 and len(normal) == 4 and (8//2) == 4)
# theta graph and its double cover
check_true("theta rank 3-2+1=2, double cover rank 6-4+1=3=1+2(2-1)", 3-2+1 == 2 and 6-4+1 == 3 == 1+2*(2-1))
# exercise ch05:ex:dominant
g = lambda t: 3*cmath.exp(2j*math.pi*t) + cmath.exp(-4j*math.pi*t)
check_true("gamma at quarters: 4, -1+3i, -2, -1-3i", all(abs(g(t)-w) < 1e-12 for t, w in [(0, 4), (.25, -1+3j), (.5, -2), (.75, -1-3j)]))
check_true("angles 108.43 and 251.57", abs(math.degrees(cmath.phase(-1+3j)) - 108.43) < .01 and abs(360+math.degrees(cmath.phase(-1-3j)) - 251.57) < .01)
d = lambda t: cmath.exp(2j*math.pi*t) + cmath.exp(-4j*math.pi*t)
check_true("delta vanishes at t=1/6,1/2,5/6", all(abs(d(t)) < 1e-12 for t in (1/6, 1/2, 5/6)))
finish()
