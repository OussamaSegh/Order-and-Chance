"""Volume 13, Chapter 2 (ideals in quadratic fields): e^{pi sqrt163}, the class-number-one list, the first irregular prime,
the splitting data of Exercise factor5, the forms of discriminant -20 and Exercise fermat5."""
import math
from mpmath import mp, mpf, exp, pi, sqrt
from sympy import bernoulli, primerange, legendre_symbol, isprime
from common import check, check_true, finish

mp.dps = 50
v = exp(pi * sqrt(163))
check_true("e^{pi sqrt163} = 262537412640768743.99999999999925...", str(v).startswith("262537412640768743.99999999999925"))

def classno(D):
    """number of reduced primitive positive definite forms of discriminant D<0"""
    h = 0
    a = 1
    while 3 * a * a <= -D:
        for b in range(-a + 1, a + 1):
            if (b * b - D) % (4 * a): continue
            c = (b * b - D) // (4 * a)
            if c < a or math.gcd(math.gcd(a, b), c) != 1: continue
            if b < 0 and (a == c): continue
            h += 1
        a += 1
    return h
def fund_disc(d): return d if d % 4 == 1 else 4 * d
sqfree = [d for d in range(-1, -400, -1) if all(d % (q * q) for q in range(2, 21))]
one = [d for d in sqfree if classno(fund_disc(d)) == 1]
check_true(f"class number one d in [-400,-1]: {one}", one == [-1, -2, -3, -7, -11, -19, -43, -67, -163])
check_true("h(Q(sqrt-5)) = 2", classno(-20) == 2)
irr = [p for p in primerange(3, 200) if any(bernoulli(k).p % p == 0 for k in range(2, p - 2, 2))]
check_true(f"first irregular prime is 37 (irregular <200: {irr})", irr[0] == 37)
# Exercise factor5
check_true("-5 = 2 = 3^2 mod 7", (-5) % 7 == 9 % 7)
check_true("13^2 = 169 = 5*29+24 = -5 mod 29", 169 == 5 * 29 + 24 and 169 % 29 == (-5) % 29)
check_true("(-5/11) = -1", legendre_symbol(-5 % 11, 11) == -1)
check_true("3+2sqrt-5 = 29 - 2(13 - sqrt-5)", (29 - 26, 2) == (3, 2))
f = lambda u, v: 2 * u * u + 2 * u * v + 3 * v * v
check_true("f(1,0),f(0,1),f(1,-1),f(1,1) = 2,3,3,7", (f(1, 0), f(0, 1), f(1, -1), f(1, 1)) == (2, 3, 3, 7))
check_true("f never 1", all(f(u, v) != 1 for u in range(-20, 21) for v in range(-20, 21)))
rep1 = lambda n: any(n - 5 * y * y >= 0 and math.isqrt(n - 5 * y * y) ** 2 == n - 5 * y * y for y in range(0, math.isqrt(n // 5) + 1))
check_true("29=9+20, 41=36+5, 61=16+45", rep1(29) and rep1(41) and rep1(61))
check_true("6=1+5, 14=9+5, 46=1+45, 86=81+5", all(rep1(2 * p) for p in (3, 7, 23, 43)))
for p in primerange(3, 3000):
    if p == 5: continue
    check_true(f"p={p}: x^2+5y^2 iff p=1,9 mod 20", rep1(p) == (p % 20 in (1, 9))) if p < 60 else None
bad = [p for p in primerange(3, 20000) if p != 5 and rep1(p) != (p % 20 in (1, 9))]
check_true("x^2+5y^2 iff p=1,9 mod 20, all p < 20000", not bad)
# split/second form for split primes
bad2 = [p for p in primerange(3, 5000) if p != 5 and legendre_symbol((-5) % p, p) == 1 and
        rep1(p) == any(f(u, v) == p for u in range(-80, 81) for v in range(-80, 81))]
check_true("each split prime is represented by exactly one of the two forms (p<5000)", not bad2)
check_true("x^2+5 = y^3: no solution |x| < 10^5", all(round((x * x + 5) ** (1 / 3)) ** 3 != x * x + 5 for x in range(100000)))

# ---- numbers printed in the rewritten chapter ----
import re, os
from itertools import product as iprod
here = os.path.dirname(__file__) or '.'
norms = lambda B: sorted({a*a + 5*b*b for a in range(0, 20) for b in range(0, 10) if 0 < a*a + 5*b*b <= B})
check_true("norms up to 30", norms(30) == [1,4,5,6,9,14,16,20,21,24,25,29,30])
check_true("b=1: 5,6,9,14,21,30; b=2: 20,21,24,29; b=3 >= 45", [5+a*a for a in range(6)] == [5,6,9,14,21,30] and [20+a*a for a in range(4)] == [20,21,24,29])
N60 = norms(60)
check_true("workshop list of a^2+5b^2 up to 60", N60 == [1,4,5,6,9,14,16,20,21,24,25,29,30,36,41,45,46,49,54,56])
src = open(os.path.join(here, '../../volume13-arithmetic/figures/c02-norms.tex')).read()
filled = sorted(int(n) for n in re.findall(r'fill=MidnightBlue,text=white,minimum size=0.55cm,inner sep=0pt\] at \([^)]*\) \{(\d+)\}', src))
check_true("Figure c02-norms fills exactly the norms up to 60", filled == N60)
check_true("think: 4, 9, 49 norms; 42 not (42,37,22)", all(n in norms(60) for n in (4, 9, 49)) and 42 not in norms(60) and [42-5*b*b for b in range(3)] == [42,37,22])
check_true("2,3,7 missing; 6,14,21 present; primes in list 5,29,41; 11k missing", all(n not in N60 for n in (2,3,7,11,22,33,44,55,23)) and all(n in N60 for n in (6,14,21,46)) and [n for n in N60 if all(n % q for q in range(2, n)) and n > 1] == [5,29,41])
# ideals of Z[s], s^2=-5, as Z-lattices in coordinates (a,b); HNF via sympy
from sympy import Matrix
from sympy.matrices.normalforms import hermite_normal_form
def mul(x, y): return (x[0]*y[0] - 5*x[1]*y[1], x[0]*y[1] + x[1]*y[0])
def ideal(*gens):
    vecs = []
    for g in gens: vecs += [g, mul(g, (0, 1))]
    H = hermite_normal_form(Matrix(vecs).T)
    return tuple(tuple(int(v) for v in H.row(i)) for i in range(H.rows)), abs(int(Matrix(vecs).T.rank() == 2 and H.det()))
def prod(I, J):
    return ideal(*[mul(x, y) for x in I[2] for y in J[2]])
def mk(*gens):
    h, n = ideal(*gens); return (h, n, list(gens))
def mkp(I, J):
    g = [mul(x, y) for x in I[2] for y in J[2]]; h, n = ideal(*g); return (h, n, g)
P, Q, Qb = mk((2,0),(1,1)), mk((3,0),(1,1)), mk((3,0),(1,-1))
eq = lambda I, J: I[0] == J[0]
check_true("index of P, Q = 2, 3; of (2), (6) = 4, 36", (P[1], Q[1], mk((2,0))[1], mk((6,0))[1]) == (2, 3, 4, 36))
check_true("P^2=(2), QQb=(3), PQ=(1+s), PQb=(1-s)", eq(mkp(P,P), mk((2,0))) and eq(mkp(Q,Qb), mk((3,0))) and eq(mkp(P,Q), mk((1,1))) and eq(mkp(P,Qb), mk((1,-1))))
check_true("P = {a = b mod 2}, Q = {a = b mod 3}", all(((a - b) % 2 == 0) == (P[0][0][0]*0 == 0 and ((a - b) % 2 == 0)) for a in range(4) for b in range(4)) and ideal((2,0),(1,1))[0] == ((2,1),(0,1)) and ideal((3,0),(1,1))[0] == ((3,1),(0,1)))
check_true("(1+s)^2 = -4+2s; 2 = (2+2s)-(-4+2s)-4", mul((1,1),(1,1)) == (-4,2) and (2+4-4, 2-2) == (2, 0))
# Hurwitz gcds
from math import gcd
hur = lambda a, b: gcd(gcd(a[0]**2+5*a[1]**2, b[0]**2+5*b[1]**2), 2*mul(a,(b[0],-b[1]))[0])
check_true("Hurwitz gcd: P -> gcd(4,6,4)=2, Q -> gcd(9,6,6)=3, R=(7,3+s) -> gcd(49,14,42)=7", (hur((2,0),(1,1)), hur((3,0),(1,1)), hur((7,0),(3,1))) == (2,3,7))
R7 = mk((7,0),(3,1)); R7b = mk((7,0),(3,-1))
check_true("(7)=R Rbar, R != Rbar, a^2+5b^2 != 7", eq(mkp(R7,R7b), mk((7,0))) and not eq(R7, R7b) and 7 not in norms(60))
# divisors of (6): 12 ideals, the principal ones are those with an even number of factors
from sympy import legendre_symbol as ls
def is_principal(I):
    n = I[1]
    for a in range(-40, 41):
        for b in range(-20, 21):
            if a*a + 5*b*b == n and eq(mk((a, b)), I): return True
    return False
divs = {}
for i, j, k in iprod(range(3), range(2), range(2)):
    I = mk((1, 0))
    for _ in range(i): I = mkp(I, P)
    for _ in range(j): I = mkp(I, Q)
    for _ in range(k): I = mkp(I, Qb)
    divs[(i, j, k)] = I
check_true("12 distinct ideals divide (6)", len({I[0] for I in divs.values()}) == 12)
check_true("principal divisors of (6) = even number of factors (6 of them)", all(is_principal(I) == ((i + j + k) % 2 == 0) for (i, j, k), I in divs.items()))
check_true("figure norms 2,3,3 / 4,6,6,9 / 12,12,18 / 36", sorted(I[1] for (i,j,k), I in divs.items() if i+j+k == 3) == [12,12,18] and sorted(I[1] for (i,j,k), I in divs.items() if i+j+k == 2) == [4,6,6,9])
# fibres figure: first ten primes
fib = {}
for p in [2,3,5,7,11,13,17,19,23,29]:
    if p in (2, 5): fib[p] = 'ram'
    elif ls((-5) % p, p) == 1: fib[p] = 'split'
    else: fib[p] = 'inert'
nonpr = [p for p in fib if fib[p] != 'inert' and not any(a*a+5*b*b == p for a in range(8) for b in range(4))]
check_true(f"non-principal fibres above {nonpr}", nonpr == [2,3,7,23])
check_true("twice each is a norm: 4, 6, 14, 46", all(2*p in norms(60) for p in nonpr))
check_true("inert among first ten: 11,13,17,19; 5 principal ramified", [p for p in fib if fib[p]=='inert'] == [11,13,17,19])
check_true("(-5/11): (-1/11)=-1, (5/11)=(11/5)=1", ls(10,11) == -1 and ls(5,11) == 1 and ls(11 % 5, 5) == 1)
# Z[s]/(1+s) = Z/6, Z[s]/Q has 3 classes
check_true("(1+s): index 6, integers in it are 6Z", mk((1,1))[1] == 6 and ideal((1,1))[0][0][0] == 6)
check_true("u=-2 in P, v=3 in Q (a = b mod 2, mod 3)", (-2 - 0) % 2 == 0 and (3 - 0) % 3 == 0)
# rounding and the cover band
check_true("N(gamma - kappa) >= 3/2 at gamma=(1+s)/2", min((0.5-x)**2 + 5*(0.5-y)**2 for x in range(-3,4) for y in range(-3,4)) == 1.5)
import itertools
unc = []
for i in range(0, 201):
    for j in range(0, 201):
        x, y = i/200, j/200*5**.5
        dmin = min((x-a)**2 + (y-b*5**.5)**2 for a in (-1,0,1,2) for b in (-1,0,1,2))
        if dmin >= 1: unc.append((x, y))
check_true("uncovered set meets the line x=0 (band, not isolated gaps)", any(x == 0 for x, y in unc) and any(abs(x-0.5) < 1e-9 for x, y in unc))
check_true("uncovered points lie within 0.26 of height s5/2", all(abs(y - 5**.5/2) < 0.26 for x, y in unc))
def dbl_ok(x, y):
    X, Y = 2*x, 2*y/5**.5
    return (X - round(X))**2 + 5*(Y - round(Y))**2 < 1
check_true("doubling every uncovered point gives norm < 1", all(dbl_ok(x, y) for x, y in unc))
check_true("hm5 thresholds: sqrt(3/20) > 3/8, 1/4+5/16 = 9/16", (3/20)**.5 > 3/8 and 1/4 + 5/16 == 9/16)
check_true("sqrt-6 thresholds: 1/sqrt8 > 0.35, 1/4+6*0.09 = 0.79", 1/8**.5 > 0.35 and abs(0.25 + 6*0.09 - 0.79) < 1e-12)
check_true("h(Q(sqrt-6)) = 2", classno(-24) == 2)
# class number figure
srcc = open(os.path.join(here, '../../volume13-arithmetic/figures/c02-classnumbers.tex')).read()
figh = {int(a): int(b) for a, b in re.findall(r'\((\d+),(\d+)\)', srcc.split('circle (1.3pt)')[0].split('\\foreach \\p in {')[-1])}
for a in (1,2,3,7,11,19,43,67,163): figh[a] = 1
comp = {n: classno(fund_disc(-n)) for n in range(1, 201) if all(n % (q*q) for q in range(2, 15))}
check_true("Figure c02-classnumbers matches h(Q(sqrt -n)) for squarefree n <= 200", figh == comp)
check_true("max h = 20 at n = 194", max(comp.values()) == 20 and [n for n in comp if comp[n] == 20] == [194])
# forms figure
fA = lambda u, v: u*u + 5*v*v
inside = lambda F: sorted({F(u, v) for u in range(-5, 6) for v in range(-5, 6) if 0 < F(u, v) <= 10})
check_true("values <=10: f -> 1,4,5,6,9; g -> 2,3,7,8,10", inside(fA) == [1,4,5,6,9] and inside(f) == [2,3,7,8,10])
check_true("N(2u+(1+s)v) = 2 g(u,v)", all(mul((2*u+v, v), (2*u+v, -v))[0] == 2*f(u, v) for u in range(-5,6) for v in range(-5,6)))
# workshop proposition, brute force
def kind(p):
    if p == 5: return 'pr'
    if p == 2: return 'odd'
    if ls((-5) % p, p) == -1: return 'inert'
    return 'pr' if rep1(p) else 'odd'
from sympy import factorint
def crit(n):
    fa = factorint(n)
    return all(e % 2 == 0 for p, e in fa.items() if kind(p) == 'inert') and sum(e for p, e in fa.items() if kind(p) == 'odd') % 2 == 0
check_true("proposition: n = a^2+5b^2 iff criterion, all n <= 6000", all(rep1(n) == crit(n) for n in range(1, 6001)))
check_true("odd-class split primes 3,7,23,43,47; principal 29,41,61", [p for p in primerange(3, 50) if kind(p) == 'odd'] == [3,7,23,43,47] and [p for p in primerange(3, 70) if kind(p) == 'pr' and p != 5] == [29,41,61])
check_true("2021 = 43*47 = 39^2+5*10^2", 2021 == 43*47 == 39**2 + 500)
check_true("2022 = 2*3*337, 337 = 17 mod 20; 2023 = 7*17^2; 2029 prime = 9 mod 20", 2022 == 2*3*337 and 337 % 20 == 17 and 2023 == 7*289 and isprime(2029) and 2029 % 20 == 9)
check_true("2029 = 43^2+5*6^2, first b is 6", 2029 - 180 == 1849 == 43**2 and all(math.isqrt(2029-5*b*b)**2 != 2029-5*b*b for b in range(6)))
check_true("2022-5b^2, 2023-5b^2 never squares, 0<=b<=20", all(math.isqrt(n-5*b*b)**2 != n-5*b*b for n in (2022, 2023) for b in range(21)))
# exercises
check_true("a^2-10b^2 never +-2, +-5", not any(a*a - 10*b*b in (2,-2,5,-5) for a in range(-200,201) for b in range(-70,71)))
check_true("norms46: 23,18,3; 46=1+45; 69=49+20; 8^2 = 18 = -5 mod 23", [23-5*b*b for b in range(3)] == [23,18,3] and 46 == 1+45 and 69 == 49+20 and 64 % 23 == 18 == (-5) % 23)
check_true("pq checks: 9=4+5, 21=1+20, 2021", 9 == 4+5 and 21 == 1+20 and all(rep1(p*q) for p in primerange(3,200) for q in primerange(3,200) if p % 20 in (3,7) and q % 20 in (3,7)))
check_true("x^2+5 = y^3 congruences: x odd -> 6 mod 8, cubes mod 8 are 0,1,3,5,7", {(x*x+5) % 8 for x in range(1, 100, 2)} == {6} and {y**3 % 8 for y in range(8)} == {0,1,3,5,7})
finish()
