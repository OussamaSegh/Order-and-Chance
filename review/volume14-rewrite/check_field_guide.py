#!/usr/bin/env python3
"""Volume 14, Field Guide to the Primes: the hand checks printed in each entry."""
import sys, pathlib, math, itertools, cmath
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from common import check, check_true, finish, primes_upto
from sympy import isprime, mobius, legendre_symbol, primepi
import mpmath as mp

P6 = primes_upto(10**6)
check("pi(10^6)", len(P6), 78498, 0)
check("gaps 2 below 10^6", int(((P6[1:] - P6[:-1]) == 2).sum()), 8169, 0)

# short intervals
h = 100 ** 0.76
check("100^0.76", h, 33.1, 0.05)
check("primes in ]100,133.1]", [p for p in range(101, 134) if isprime(p)].__len__(), 7, 0)
check_true("they are 101,...,131", [p for p in range(101, 134) if isprime(p)] == [101, 103, 107, 109, 113, 127, 131])
check("33.1/log 100", h / math.log(100), 7.19, 5e-3)

# progressions
P1k = [p for p in range(2, 1001) if isprime(p)]
check("pi(1000)", len(P1k), 168, 0)
check("primes = 1 mod 4 up to 1000", sum(p % 4 == 1 for p in P1k), 80, 0)
check("primes = 3 mod 4 up to 1000", sum(p % 4 == 3 for p in P1k), 87, 0)
check_true("mod 10 classes 1,3,7,9 hold 40,42,46,38",
           [sum(p % 10 == a for p in P1k) for a in (1, 3, 7, 9)] == [40, 42, 46, 38])
check("1000/(4 log 1000)", 1000 / (4 * math.log(1000)), 36.2, 5e-2)
check("pi/sqrt(163)", math.pi / math.sqrt(163), 0.246, 5e-4)
check_true("2,3,5 squares and 7 not, mod 71",
           [legendre_symbol(a, 71) for a in (2, 3, 5, 7)] == [1, 1, 1, -1])

# sieves
rough = [n for n in range(1, 101) if all(n % p for p in (2, 3, 5, 7))]
check("integers <=100 with no prime factor <=7", len(rough), 22, 0)
check("100*(1/2)(2/3)(4/5)(6/7)", 100 * 0.5 * 2 / 3 * 0.8 * 6 / 7, 22.9, 0.05)
lam = lambda n: (-1) ** sum(e for e in __import__("sympy").factorint(n).values())
check_true("lambda=+1 on {1,4,6,9,10}, -1 on {2,3,5,7,8}",
           [n for n in range(1, 11) if lam(n) == 1] == [1, 4, 6, 9, 10])
check_true("after removing multiples of 2 and 3: {1} and {5,7}",
           [n for n in (1, 4, 6, 9, 10) if n % 2 and n % 3] == [1]
           and [n for n in (2, 3, 5, 7, 8) if n % 2 and n % 3] == [5, 7])

# Vaughan's identity at n=6, U=V=2 (Lemma lem:vaughan)
def Lam(n):
    f = __import__("sympy").factorint(n)
    return math.log(next(iter(f))) if len(f) == 1 else 0.0
U = V = 2; n = 6
a1 = Lam(n) if n <= U else 0.0
a2 = sum(mobius(b) * math.log(n // b) for b in range(1, V + 1) if n % b == 0)
a3 = -sum(mobius(b) * Lam(c) for b in range(1, V + 1) for c in range(1, U + 1)
          if n % (b * c) == 0)
cm = lambda m: sum(mobius(b) for b in range(V + 1, m + 1) if m % b == 0)
a4 = sum(Lam(k) * cm(n // k) for k in range(U + 1, n + 1) if n % k == 0 and n // k > V)
check("Vaughan a1(6)", a1, 0, 1e-12); check("Vaughan a4(6)", a4, 0, 1e-12)
check("Vaughan a2(6) = log 2", a2, math.log(2), 1e-12)
check("Vaughan a3(6) = -log 2", a3, -math.log(2), 1e-12)

# exponential sums
P100 = [p for p in range(2, 101) if isprime(p)]
check("primes = 1 mod 3 up to 100", sum(p % 3 == 1 for p in P100), 11, 0)
check("primes = 2 mod 3 up to 100", sum(p % 3 == 2 for p in P100), 13, 0)
S = sum(cmath.exp(2j * math.pi * p / 3) for p in P100)
check("Re sum e(p/3)", S.real, -11, 1e-9)
check("Im sum e(p/3)", S.imag, -math.sqrt(3), 1e-9)
check("mu(3)/phi(3)*25", -25 / 2, -12.5, 0)
K = sum(cmath.exp(2j * math.pi * (x + pow(x, -1, 5)) / 5) for x in range(1, 5))
check("K(1,1;5)", K.real, 0.382, 5e-4)
check("2+2cos(4pi/5)", 2 + 2 * math.cos(4 * math.pi / 5), K.real, 1e-12)

# additive
best = {0: 0}
for m in range(1, 24):
    best[m] = min(best[m - c ** 3] + 1 for c in range(1, 3) if c ** 3 <= m)
check("cubes needed for 23", best[23], 9, 0)
r21 = sum(1 for t in itertools.product(P100, repeat=3) if sum(t) == 21)
check("ordered triples of primes summing to 21", r21, 19, 0)
A = set(range(1, 11))
AA = {a + b for a in A for b in A}
check("|A+A|, A={1..10}", len(AA), 19, 0)
check("|A+A-A|", len({s - a for s in AA for a in A}), 28, 0)
check("1.9^3*10", 1.9 ** 3 * 10, 68.6, 0.05)
A = {1, 2, 4, 8}
check("|A+A| for {1,2,4,8}", len({a + b for a in A for b in A}), 10, 0)
check("|A.A| for {1,2,4,8}", len({a * b for a in A for b in A}), 7, 0)

# bounded gaps
check_true("(0,2,6) misses 1 mod 3; (0,2,4) covers all of Z/3",
           {h % 3 for h in (0, 2, 6)} == {0, 2} and {h % 3 for h in (0, 2, 4)} == {0, 1, 2})
H = [p for p in range(583, 6000) if isprime(p)][:582]
check_true("582 smallest primes > 582 run from 587 to 5167", H[0] == 587 and H[-1] == 5167)
check("5167-587", H[-1] - H[0], 4580, 0)

# multiplicative functions
check("squarefree <= 100", sum(1 for n in range(1, 101) if mobius(n) != 0), 61, 0)
check("M(100)", sum(int(mobius(n)) for n in range(1, 101)), 1, 0)

# progressions
B = [1, 2, 4, 8, 9]
check_true("{1,2,4,8,9} has no 3-AP", not any(2 * y == x + z for x, y, z in itertools.combinations(B, 3)))
check_true("no 6-subset of [9] is 3-AP free",
           not any(not any(2 * y == x + z for x, y, z in itertools.combinations(C, 3))
                   for C in itertools.combinations(range(1, 10), 6)))
A = [1, 2, 4]
E = sum(1 for a, b, c, d in itertools.product(A, repeat=4) if (a + b - c - d) % 7 == 0)
check("additive quadruples of {1,2,4} mod 7", E, 15, 0)
check_true("7,37,67,97,127,157 prime; 187 = 11*17",
           all(isprime(7 + 30 * i) for i in range(6)) and 7 + 30 * 6 == 187 == 11 * 17)

# zeros on the line
check("theta(14)", float(mp.siegeltheta(14)), -1.78, 5e-3)
check("theta(15)", float(mp.siegeltheta(15)), -1.37, 5e-3)
check("first zero", float(mp.zetazero(1).imag), 14.1347, 5e-5)

# where to go next
check_true("next prime after 436273009 is 436273291",
           isprime(436273009) and isprime(436273291)
           and not any(isprime(n) for n in range(436273010, 436273291)))
check("(log 436273009)^2", math.log(436273009) ** 2, 396, 0.5)

# second review: Chen check, mod 71 non-residue, K(1,1;5) terms
check_true("13 prime, 15 = 3*5", isprime(13) and 15 == 3 * 5)
check("least quadratic non-residue mod 71", min(a for a in range(2, 71) if legendre_symbol(a, 71) == -1), 7, 0)
check_true("Carlson: 1-1/A -> 3/4 as A -> 4+", abs((1 - 1 / 4.0001) - 0.75) < 1e-4)

finish()
