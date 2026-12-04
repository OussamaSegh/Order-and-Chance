"""Volume 10, Chapter 1: the finite checks behind Theorem thm:notnatural and Exercise ex:f2plane."""
import itertools
from common import check_true, finish

# thm:notnatural: lambda^2 = 1 for every nonzero lambda exactly when |K| <= 3 (prime fields 2, 3, 5, 7).
for p in (2, 3, 5, 7):
    allsq1 = all(l * l % p == 1 for l in range(1, p))
    check_true(f"F_{p}: every nonzero square is 1 iff p<=3", allsq1 == (p <= 3))
# F_4 = F_2[w]/(w^2+w+1), elements a+bw as pairs (a, b)
def mul4(x, y):
    a, b = x; c, d = y  # (a+bw)(c+dw) = ac + (ad+bc)w + bd w^2, w^2 = w+1
    return ((a * c + b * d) % 2, (a * d + b * c + b * d) % 2)
check_true("F_4: some nonzero square is not 1", any(mul4(x, x) != (1, 0) for x in [(1, 0), (0, 1), (1, 1)]))

def vecs(n): return list(itertools.product((0, 1), repeat=n))
def add(u, v): return tuple((a + b) % 2 for a, b in zip(u, v))
def indep(u, v): return any(u) and any(v) and u != v

# ex:f2plane: eta(v)(w) = 1 iff v, w independent is linear in w and in v, bijective onto V*, GL_2-invariant.
V = vecs(2)
eta = {v: tuple(int(indep(v, w)) for w in V) for v in V}
lin_w = all(eta[v][V.index(add(w1, w2))] == (eta[v][V.index(w1)] + eta[v][V.index(w2)]) % 2 for v in V for w1 in V for w2 in V)
lin_v = all(eta[add(v1, v2)] == tuple((a + b) % 2 for a, b in zip(eta[v1], eta[v2])) for v1 in V for v2 in V)
check_true("eta(v) is a linear form", lin_w)
check_true("eta is additive in v", lin_v)
check_true("eta is injective", len(set(eta.values())) == 4)

# dimension 3: no nonzero GL_3(F_2)-invariant bilinear form B(v,w) depending only on (v==w, independent)
V3 = vecs(3)
found = []
for c, d in itertools.product((0, 1), repeat=2):
    B = lambda v, w: 0 if not any(v) or not any(w) else (c if v == w else d)
    if all(B(v, add(w1, w2)) == (B(v, w1) + B(v, w2)) % 2 for v in V3 for w1 in V3 for w2 in V3):
        found.append((c, d))
check_true("dimension 3 over F_2: only the zero invariant form", found == [(0, 0)])
# ---- numbers printed in the rewritten chapter (opening, examples, workshop, new exercises) ----
from math import gcd, factorial
def cyc(n): return (list(range(n)), lambda a, b: (a + b) % n, 0)
def dprod(G, H):
    return ([(a, b) for a in G[0] for b in H[0]], lambda x, y: (G[1](x[0], y[0]), H[1](x[1], y[1])), (G[2], H[2]))
pm = lambda a, b: tuple(a[b[i]] for i in range(len(b)))
def perm_group(gens, n):
    E = {tuple(range(n))}
    while True:
        N = E | {pm(x, g) for x in E for g in gens}
        if N == E: return (sorted(E), pm, tuple(range(n)))
        E = N
S3 = perm_group([(1, 0, 2), (0, 2, 1)], 3)
D4 = perm_group([(1, 2, 3, 0), (3, 2, 1, 0)], 4)
QT = {('1','1'):(1,'1'),('1','i'):(1,'i'),('1','j'):(1,'j'),('1','k'):(1,'k'),('i','1'):(1,'i'),('i','i'):(-1,'1'),('i','j'):(1,'k'),('i','k'):(-1,'j'),
      ('j','1'):(1,'j'),('j','i'):(-1,'k'),('j','j'):(-1,'1'),('j','k'):(1,'i'),('k','1'):(1,'k'),('k','i'):(1,'j'),('k','j'):(-1,'i'),('k','k'):(-1,'1')}
def qmul(a, b):
    s, z = QT[(a[1], b[1])]
    return (a[0] * b[0] * s, z)
Q8 = ([(s, z) for s in (1, -1) for z in '1ijk'], qmul, (1, '1'))
def pw(G, g, n):
    r = G[2]
    for _ in range(n): r = G[1](r, g)
    return r
def H(G, n): return sum(1 for g in G[0] if pw(G, g, n) == G[2])
def commuting(G): return sum(1 for a in G[0] for b in G[0] if G[1](a, b) == G[1](b, a))
Z6 = cyc(6)
check_true("Fig homcount: Hom(Z/n, Z/6) = 1,2,3,2,1,6", [H(Z6, n) for n in range(1, 7)] == [1, 2, 3, 2, 1, 6])
check_true("Fig homcount: Hom(Z/n, S3) = 1,4,3,4,1,6", [H(S3, n) for n in range(1, 7)] == [1, 4, 3, 4, 1, 6])
check_true("ex s3ab: commutators of S3 are exactly A3", {pm(pm(a, b), pm(tuple(sorted(range(3), key=lambda i: a[i])), tuple(sorted(range(3), key=lambda i: b[i])))) for a in S3[0] for b in S3[0]} == {(0, 1, 2), (1, 2, 0), (2, 0, 1)})
check_true("Mat_Q inverse of [[2,1],[1,1]] is [[1,-1],[-1,2]]", [[2*1+1*-1, 2*-1+1*2], [1*1+1*-1, 1*-1+1*2]] == [[1, 0], [0, 1]])
check_true("ex detsquare: det 13 unit mod 25, reductions agree at 3", (27 - 14) == 13 and 13 * 2 % 25 == 1 and (12 - 4) % 5 == 3 == 13 % 5)
check_true("ex pairs: 6^2 = 4*9 = 36; 6! = 720", 6**2 == 4 * 9 == 36 and factorial(6) == 720)
check_true("evaluation: 5^2+3*5 = 40 = 5 mod 7", (25 + 15) % 7 == 5)
check_true("ex currying: 2^6 = 8^2 = 64; (C1xC2)^B: 4^3 = 8*8", 2**6 == 8**2 == 64 and 4**3 == 8 * 8)
G1 = dprod(cyc(4), cyc(4)); G2 = dprod(cyc(2), Q8)
check_true("workshop: same cyclic counts for n=1..24", all(H(G1, n) == H(G2, n) for n in range(1, 25)))
check_true("workshop: counts 1 (odd), 4 (2 mod 4), 16 (0 mod 4)", all(H(G1, n) == (1 if n % 2 else 4 if n % 4 else 16) for n in range(1, 25)))
def homV4(G):
    inv = [g for g in G[0] if pw(G, g, 2) == G[2]]
    return sum(1 for a in inv for b in inv if G[1](a, b) == G[1](b, a))
check_true("workshop: Hom(Z2xZ2, -) = 16 for both", homV4(G1) == homV4(G2) == 16)
check_true("workshop: commuting pairs 256 vs 160", commuting(G1) == 256 and commuting(G2) == 160)
cent = lambda G, g: sum(1 for h in G[0] if G[1](g, h) == G[1](h, g))
check_true("workshop: 4 central elements, 12 with centraliser 8", sorted(cent(G2, g) for g in G2[0]) == [8] * 12 + [16] * 4)
check_true("workshop: 16-3-1 = 12 elements of order 4", all(sum(1 for g in G[0] if pw(G, g, 4) == G[2] and pw(G, g, 2) != G[2]) == 12 for G in (G1, G2)))
order8 = {"Z8": cyc(8), "Z4xZ2": dprod(cyc(4), cyc(2)), "Z2^3": dprod(dprod(cyc(2), cyc(2)), cyc(2)), "D4": D4, "Q8": Q8}
pairs = {k: (H(G, 2), H(G, 4)) for k, G in order8.items()}
check_true("mission: order-8 counts (2,4),(4,8),(8,8),(6,8),(2,8)", list(pairs.values()) == [(2, 4), (4, 8), (8, 8), (6, 8), (2, 8)] and len(set(pairs.values())) == 5)
check_true("(Z2*Z3)^ab = Z6: gcd(2,3)=1", gcd(2, 3) == 1)
check_true("c1:ex:homcount: |Hom(Z/m,Z/n)| = gcd(m,n) for m,n<=20", all(H(cyc(n), m) == gcd(m, n) for m in range(1, 21) for n in range(1, 21)))
check_true("c1:ex:homcount: images for m=12,n=18 are 0,3,...,15", [g for g in range(18) if 12 * g % 18 == 0] == [0, 3, 6, 9, 12, 15])
check_true("c1:ex:noradj: (12)(13) != (13)(12)", pm((1, 0, 2), (2, 1, 0)) != pm((2, 1, 0), (1, 0, 2)))
for name, G, e6 in (("S3", S3, 0), ("Z6", Z6, 2)):
    check_true(f"c1:ex:exactorder: E(6) for {name} = {e6}", H(G, 6) - H(G, 3) - H(G, 2) + H(G, 1) == e6 == sum(1 for g in G[0] if all(pw(G, g, k) != G[2] for k in range(1, 6))))
finish()
