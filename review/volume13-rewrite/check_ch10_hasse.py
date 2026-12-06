"""Volume 13, Chapter 10 (Hasse-Minkowski): Hilbert symbols by the formulas checked against brute force, the epigraph form
2x^2+7y^2=3z^2 (fails exactly at 2 and 7), 13x^2+7y^2=z^2, the three-squares exceptions and density 5/6, Ramanujan's form
x^2+2y^2+3z^2, Selmer's cubic at p=3, Serre-style product formula sample."""
import itertools, sympy
from common import check, check_true, finish

def split(a, p):
    k = 0
    while a % p == 0: a //= p; k += 1
    return k, a
def leg(u, p): return 1 if pow(u % p, (p - 1) // 2, p) == 1 else -1
def hilbert(a, b, p):
    if p == 0:  # real place
        return -1 if a < 0 and b < 0 else 1
    al, u = split(a, p); be, v = split(b, p)
    if p != 2:
        s = (-1) ** (al * be * (p - 1) // 2)
        return s * leg(u, p) ** be * leg(v, p) ** al
    eps = lambda x: ((x - 1) // 2) % 2
    om = lambda x: ((x * x - 1) // 8) % 2
    return (-1) ** ((eps(u) * eps(v) + al * om(v) + be * om(u)) % 2)
def brute(a, b, p, k):
    # z^2 = a x^2 + b y^2 primitive solution mod p^k (necessary condition, k large enough to be decisive here)
    M = p**k
    for x, y, z in itertools.product(range(M), repeat=3):
        if (x % p or y % p or z % p) and (z * z - a * x * x - b * y * y) % M == 0:
            return 1
    return -1
ok = True
for p, k in [(3, 3), (5, 2), (2, 4)]:
    for a in [-1, 2, 3, 5, 6, -6, 10, 7, 15]:
        for b in [-1, 2, 3, 5, 7, 10, -3]:
            # brute force on primitive solutions mod p^k approximates isotropy; compare
            if hilbert(a, b, p) != brute(a, b, p, k + (2 if p == 2 else 1)):
                ok = False; print("mismatch", a, b, p)
check_true("Hilbert symbol formulas agree with brute force (p=2,3,5)", ok)
# epigraph: 2x^2+7y^2-3z^2: isotropic over Q_v iff (-ac,-bc)_v=1 with a=2,b=7,c=-3 -> (6,21)_v
places = [0] + list(sympy.primerange(2, 200))
fails = [v for v in places if hilbert(6, 21, v) == -1]
check_true("2x^2+7y^2=3z^2 fails exactly at 2 and 7", fails == [2, 7])
fails13 = [v for v in places if hilbert(13, 7, v) == -1]
check_true("13x^2+7y^2=z^2 fails exactly at 7 and 13", fails13 == [7, 13])
check_true("squares mod 13 and mod 7", sorted({x * x % 13 for x in range(1, 13)}) == [1, 3, 4, 9, 10, 12]
           and sorted({x * x % 7 for x in range(1, 7)}) == [1, 2, 4])
# three squares
N = 3000
s3 = {x*x + y*y + z*z for x in range(55) for y in range(55) for z in range(55)}
def excluded(n):
    while n % 4 == 0: n //= 4
    return n % 8 == 7
check_true("n <= 3000 is a sum of three squares iff not 4^a(8b+7)", all((n in s3) == (not excluded(n)) for n in range(1, N + 1)))
X = 10**6
cnt = sum(1 for n in range(1, X + 1) if not excluded(n))
check("proportion of sums of three squares up to 10^6 (5/6)", cnt / X, 5 / 6, 1e-4)
# Ramanujan's form x^2+2y^2+3z^2
r = {x*x + 2*y*y + 3*z*z for x in range(60) for y in range(45) for z in range(35)}
def excl_r(n):
    while n % 4 == 0: n //= 4
    return n % 16 == 10
check_true("x^2+2y^2+3z^2 represents n <= 2000 iff not 4^a(16b+10)", all((n in r) == (not excl_r(n)) for n in range(1, 2001)))
check_true("7 not a sum of 3 rational squares, 14 is", excluded(7) and not excluded(14) and excluded(28))
# Selmer at 3
check_true("4^{-1} = 7 mod 27, -5/4 = 19, 7^3 = 19 mod 27, 147 = 3*49", (4 * 7) % 27 == 1 and (-5 * 7) % 27 == 19 and 343 % 27 == 19 and 147 == 3 * 49)

# ---- numbers added in the Volume 1-style rewrite ----
from fractions import Fraction as Fr
import math
s3small = {x*x + y*y + z*z for x in range(6) for y in range(6) for z in range(6)}
check_true("opening: up to 30 exactly 7,15,23,28 are not sums of three squares", [n for n in range(1, 31) if n not in s3small] == [7, 15, 23, 28])
check_true("figure threesq: exceptions up to 64", [n for n in range(1, 65) if excluded(n)] == [7, 15, 23, 28, 31, 39, 47, 55, 60, 63])
check_true("mod 8: squares are 0,1,4 and three of them miss only 7",
           sorted({x*x % 8 for x in range(8)}) == [0, 1, 4] and sorted({(a+b+c) % 8 for a in (0,1,4) for b in (0,1,4) for c in (0,1,4)}) == list(range(7)))
check_true("x^2+4xy+y^2 = (x+2y)^2-3y^2, det -3",
           all(x*x+4*x*y+y*y == (x+2*y)**2-3*y*y for x in range(-5, 6) for y in range(-5, 6)) and 1*1-2*2 == -3)
check_true("(-1,-1) is -1 at infinity and 2, +1 at 3", [hilbert(-1, -1, v) for v in (0, 2, 3)] == [-1, -1, 1])
check_true("-2 = 1 mod 3 (Hensel start for sqrt(-2) in Z_3)", (-2) % 3 == 1)
# figure c10-hilbert3: classes 1,2,3,6 of Q_3
tab = [[hilbert(a, b, 3) for b in (1, 2, 3, 6)] for a in (1, 2, 3, 6)]
check_true("figure hilbert3 table", tab == [[1,1,1,1],[1,1,-1,-1],[1,-1,-1,1],[1,-1,1,-1]])
# figure c10-places
rows = {(-1,-1):[-1,-1,1,1,1,1,1], (-1,3):[1,-1,-1,1,1,1,1], (6,21):[1,-1,1,1,-1,1,1], (13,7):[1,1,1,1,-1,1,-1]}
check_true("figure places rows (v = inf,2,3,5,7,11,13) and nothing beyond",
           all([hilbert(a, b, v) for v in (0,2,3,5,7,11,13)] == r and all(hilbert(a, b, v) == 1 for v in sympy.primerange(17, 500)) for (a, b), r in rows.items()))
check_true("epigraph: (6,21)_3 = (-1)(2/3)(7/3) = 1, (6/7) = -1, 21 = 5 mod 8", hilbert(6, 21, 3) == 1 and leg(6, 7) == -1 and 21 % 8 == 5)
# figure c10-represent: classes of Q_2 represented by sums of 1..4 squares
cls = [1, 2, 5, 10, -1, -2, -5, -10]
def eps2(a, b): return hilbert(a, b, 2)
rep2 = [c for c in cls if eps2(c, -1) == 1]
rep3 = [c for c in cls if c != -1]  # n=3, d=1, eps=1 != (-1,-1)_2: misses only a=-d=-1
check_true("figure represent: <1,1> over Q_2 represents 1,2,5,10", rep2 == [1, 2, 5, 10] and hilbert(-1, -1, 2) == -1)
check_true("x^2+y^2 = -1 has no solution mod 8 with odd-ish scaling (2-adic check)",
           not any((x*x + y*y + 1) % 16 == 0 for x in range(16) for y in range(16)))
# approximation example
check_true("approx example: 4327 prime, x = 6183/4327, x-1 = 2^6*29/4327, 6183 = 27*229",
           sympy.isprime(4327) and 81 % 16 == 1 and 81 % 27 == 0 and 81*4327 - 432*797 == 6183
           and 6183 - 4327 == 2**6 * 29 and 6183 == 27 * 229 and abs(6183/4327 - math.sqrt(2)) < 0.015 and 432/4327 < 0.1)
# descents
check_true("descent 41: 17^2-2 = 41*7, 3^2-2 = 7, (17+r2)(3-r2) = 49-14r2, 7^2-2*2^2 = 41",
           17**2 - 2 == 41*7 and 3**2 - 2 == 7 and 17*3 - 2 == 49 and -17 + 3 == -14 and 49 - 8 == 41 and 8 + 41 == 49)
check_true("descent 73: 32^2-2 = 73*14, 4^2-2 = 14, (32+r2)(4-r2) = 126-28r2, 9^2-2*2^2 = 73",
           32**2 - 2 == 73*14 and 4**2 - 2 == 14 and 32*4 - 2 == 126 and -32 + 4 == -28 and 81 - 8 == 73)
check_true("think: -1 is not a square mod 3; (-1,3)_3 = -1", all((t*t + 1) % 3 for t in range(3)) and hilbert(-1, 3, 3) == -1)
check_true("Meyer example 4+1+1+1-7 = 0", 4 + 1 + 1 + 1 - 7 == 0)
# Legendre on the epigraph and on 3x^2+5y^2-7z^2
sq = lambda m: {x*x % m for x in range(m)}
check_true("Legendre epigraph: 6 not square mod 7, -14 = 1 mod 3", 6 not in sq(7) and (-14) % 3 == 1)
check_true("3x^2+5y^2=7z^2: 35=2 not square mod 3, 21=1 square mod 5, -15=6 not square mod 7",
           35 % 3 == 2 and 2 not in sq(3) and 21 % 5 == 1 and (-15) % 7 == 6 and 6 not in sq(7))
check_true("3x^2+5y^2=7z^2 fails exactly at 3 and 7", [v for v in places if hilbert(21, 35, v) == -1] == [3, 7])
# Aubry step
P = (Fr(1, 5), Fr(7, 5))
check_true("Aubry: (1/5,7/5) on x^2+y^2=2, distance^2 to (0,1) is 1/5, line y=1+2x hits (-1,-1)",
           P[0]**2 + P[1]**2 == 2 and P[0]**2 + (P[1]-1)**2 == Fr(1, 5) and 1 + 2*(-1) == -1 and 5*1 + 4*(-1) - 1 == 0)
y, t, m, z = (1, 7), 5, 2, (0, 1)
a = z[0]**2 + z[1]**2 - m; b = 2*(m*t - (y[0]*z[0] + y[1]*z[1]))
check_true("Aubry numbers a=-1, b=6, t'=1, y'=(-1,-1)", (a, b, a*t + b, (a*y[0] + b*z[0], a*y[1] + b*z[1])) == (-1, 6, 1, (-1, -1)))
# workshop: two squares and x^2+2y^2
s2 = {x*x + y*y for x in range(60) for y in range(60)}
check_true("workshop: non-sums of two squares up to 30", [n for n in range(1, 31) if n not in s2] == [3,6,7,11,12,14,15,19,21,22,23,24,27,28,30])
def crit(n, bad):
    return all(not (p % 8 in bad and e % 2) for p, e in sympy.factorint(n).items())
check_true("two squares iff primes 3 mod 4 to even power (n<=3000)", all((n in s2) == crit(n, (3, 7)) for n in range(1, 3001)))
s12 = {x*x + 2*y*y for x in range(80) for y in range(60)}
check_true("x^2+2y^2 iff primes 5,7 mod 8 to even power (n<=3000)", all((n in s12) == crit(n, (5, 7)) for n in range(1, 3001)))
check_true("x^2+2y^2: excluded up to 20 are 5,7,10,13,14,15,20", [n for n in range(1, 21) if n not in s12] == [5, 7, 10, 13, 14, 15, 20])
check_true("exercise twosq: 45=36+9, 63 no, 98=49+49, 2023=7*17^2 no",
           45 == 36 + 9 and 63 not in s2 and 98 == 49 + 49 and 2023 == 7 * 17**2 and 2023 not in s2)
# ---- second review pass ----
import re, os
FIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'volume13-arithmetic', 'figures')
src = open(os.path.join(FIG, 'ch07-hilbert2.tex')).read()
cells = re.findall(r'\\node\[font=\\small\] at \((\d),(-?\d)\) \{\$([+-])\$\}', src)
cls2 = [1, -1, 2, -2, 5, -5, 10, -10]
check_true("figure ch07-hilbert2: all 64 signs equal (a,b)_2",
           len(cells) == 64 and all(hilbert(cls2[-int(r)], cls2[int(c) - 1], 2) == (1 if sg == '+' else -1) for c, r, sg in cells))
check_true("hilbert2: every row but the first has four + and four -",
           all(sum(hilbert(a, b, 2) for b in cls2) == 0 for a in cls2[1:]))
check_true("Ramanujan form at 2: (2,3)(2,6)(3,6) = 1 and -n ~ 6 for n = 10", hilbert(2, 3, 2) * hilbert(2, 6, 2) * hilbert(3, 6, 2) == 1
           and hilbert(2, 2, 2) == 1 and hilbert(2, 3, 2) == -1 and hilbert(3, 3, 2) == -1 and (-10 - 6) % 16 == 0)
check_true("bridge: 1,2,3,4 are squares mod 23 and 5 is not", [pow(n, 11, 23) == 1 for n in range(1, 6)] == [True] * 4 + [False])
check_true("lines figure: t = 1/3,1/2,1,2 give (4/5,3/5),(3/5,4/5),(0,1),(-3/5,4/5)",
           [((1 - t*t) / (1 + t*t), 2*t / (1 + t*t)) for t in (Fr(1, 3), Fr(1, 2), Fr(1), Fr(2))]
           == [(Fr(4, 5), Fr(3, 5)), (Fr(3, 5), Fr(4, 5)), (0, 1), (Fr(-3, 5), Fr(4, 5))])
check_true("Legendre 13x^2+7y^2-z^2: (13,7)_2 = 1 since 13 = 1 mod 4", hilbert(13, 7, 2) == 1 and 13 % 4 == 1)
check_true("Selmer: cubing is a bijection on (Z/2^6)^x and (Z/5^3)^x",
           len({pow(x, 3, 64) for x in range(1, 64, 2)}) == 32 and len({pow(x, 3, 125) for x in range(125) if x % 5}) == 100)
check_true("rounding bounds: 3/4 (three squares), 3 (x^2+y^2+10z^2), 3/4 (x^2+2y^2)",
           Fr(3, 4) < 1 and Fr(1, 4) * 12 == 3 and Fr(1, 4) + 2 * Fr(1, 4) == Fr(3, 4))

finish()
