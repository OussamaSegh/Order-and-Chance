"""Number checks for Volume 6, Chapter 3 (Dirichlet characters and L-functions)."""
import math
from common import check, check_true, finish

def legendre(a, p):
    a %= p
    if a == 0:
        return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1

# L(1, chi) for chi_{-3}, chi_{-4}, chi_5: closed forms against the series.
def L1(chi, q, periods=200000):
    s = 0.0
    for k in range(periods):          # sum whole periods, so the tail is O(1/N^2)-small after pairing
        base = k * q
        s += sum(chi[a] / (base + a) for a in range(1, q))
    return s

chi3 = {1: 1, 2: -1}
chi4 = {1: 1, 2: 0, 3: -1}
chi5 = {1: 1, 2: -1, 3: -1, 4: 1}
phi = (1 + math.sqrt(5)) / 2
check("L(1,chi_-3) = pi/(3 sqrt 3)", math.pi / (3 * math.sqrt(3)), 0.6046, 5e-5)
check("L(1,chi_-4) = pi/4", math.pi / 4, 0.7854, 5e-5)
check("L(1,chi_5) = (2/sqrt5) log phi", 2 / math.sqrt(5) * math.log(phi), 0.4304, 5e-5)
check("series for chi_-3", L1(chi3, 3), math.pi / (3 * math.sqrt(3)), 1e-5)
check("series for chi_-4", L1(chi4, 4), math.pi / 4, 1e-5)
check("series for chi_5", L1(chi5, 5), 2 / math.sqrt(5) * math.log(phi), 1e-5)
check("sin(2pi/5)/sin(pi/5) = golden ratio", math.sin(2 * math.pi / 5) / math.sin(math.pi / 5), phi, 1e-12)

# Figure: the walk of the Legendre symbol modulo 1019.
p = 1019
S, walk = 0, [0]
for n in range(1, p):
    S += legendre(n, p)
    walk.append(S)
check_true("1019 = 3 mod 4", p % 4 == 3)
check_true("walk symmetric: S(p-1-N) = S(N)", all(walk[p - 1 - N] == walk[N] for N in range(p)))
check("maximum of the walk", max(walk), 39, 0)
check("value at N = 509", walk[509], 39, 0)
h = -sum(legendre(a, p) * a for a in range(1, p)) / p
check("class number h(-1019) from the formula", h, 13, 1e-12)
check("(2 - (2/p)) h", (2 - legendre(2, p)) * h, 39, 1e-12)
check("L(1,chi) = pi h / sqrt p against the series",
      sum(legendre(n, p) / n for n in range(1, 400 * p + 1)), math.pi * 13 / math.sqrt(p), 1e-4)

# Exercise on primitive roots modulo 7 (solution, part (c)).
import cmath
w = cmath.exp(2j * math.pi / 6)
idx = {pow(3, k, 7): k for k in range(6)}
def indicator(n):
    tot = 0
    for e, mu in ((1, 1), (2, -1), (3, -1), (6, 1)):
        inner = sum(w ** (j * idx[n]) for j in range(6) if j % (6 // e) == 0)
        tot += mu / e * inner
    return tot.real
prim = {n for n in range(1, 7) if len({pow(n, k, 7) for k in range(6)}) == 6}
check_true("primitive roots mod 7 are 3 and 5", prim == {3, 5})
for n in range(1, 7):
    check("indicator at n=%d" % n, indicator(n), 1 if n in prim else 0, 1e-12)

# --- Numbers added in the rewrite (examples, workshop, new exercises).
import mpmath as mp
e = lambda x: cmath.exp(2j * math.pi * x)
psi = {1: 1, 2: 1j, 3: -1j, 4: -1}
t = sum(psi[a] * e(a / 5) for a in range(1, 5))
check("tau(psi) real part", t.real, -1.176, 5e-4)
check("tau(psi) imaginary part", t.imag, 1.902, 5e-4)
check("|tau(psi)|^2", abs(t) ** 2, 5, 1e-12)
check("tau(chi_5) = sqrt 5", sum(legendre(a, 5) * e(a / 5) for a in range(1, 5)).real, math.sqrt(5), 1e-12)
check("L(2,chi_0 mod 4)", math.pi ** 2 / 8, 1.2337, 5e-5)
check("L(2,chi_-4) (Catalan)", float(mp.catalan), 0.9160, 5e-5)
check("product at s=2", math.pi ** 2 / 8 * float(mp.catalan), 1.1300, 5e-5)
c4 = lambda n: 0 if n % 2 == 0 else (1 if n % 4 == 1 else -1)
r = [sum(c4(d) for d in range(1, n + 1) if n % d == 0) for n in range(1, 51)]
check_true("r(n), n <= 25", r[:25] == [1,1,0,1,2,0,0,1,1,2,0,0,2,0,0,1,2,1,0,2,0,0,0,0,3])
check_true("zeros of r up to 25", [n for n in range(1, 26) if r[n-1] == 0] == [3,6,7,11,12,14,15,19,21,22,23,24])
check_true("r >= 0 and r(m^2) >= 1", min(r) >= 0 and all(r[m*m-1] >= 1 for m in range(1, 8)))
check("c(9), c(15), c(25)", (r[8], r[14], r[24]) == (1, 0, 3), True, 0)
s = sum((1j) ** n / n for n in range(1, 400001))
check("Re sum i^n/n = -log(2)/2", s.real, -math.log(2) / 2, 1e-5)
check("Im sum i^n/n = pi/4", s.imag, math.pi / 4, 1e-5)
check("L(1,(./7)) = pi/sqrt 7", -math.pi / 7 ** 1.5 * sum(legendre(a, 7) * a for a in range(1, 7)), 1.1874, 5e-5)
for q, S1, T, h in ((7, 1, -7, 1), (11, 3, -11, 1), (19, 3, -19, 1), (23, 3, -69, 3), (31, 3, -93, 3), (1019, 39, -13 * 1019, 13)):
    TT = sum(legendre(a, q) * a for a in range(1, q))
    SS = sum(legendre(a, q) for a in range(1, (q + 1) // 2))
    check_true("workshop p=%d: T, S1, h, S1=(2-(2/p))h" % q, TT == T and SS == S1 and -TT // q == h and SS == (2 - legendre(2, q)) * h)
res31 = [a for a in range(1, 16) if legendre(a, 31) == 1]
check_true("residues of 31 in first half", res31 == [1, 2, 4, 5, 7, 8, 9, 10, 14])
check_true("squares mod 31 of 1..15", [k * k % 31 for k in range(1, 16)] == [1,4,9,16,25,5,18,2,19,7,28,20,14,10,8])
check("sum of residues mod 31", sum(a for a in range(1, 31) if legendre(a, 31) == 1), 186, 0)
check("sum of residues mod 23", sum(a for a in range(1, 23) if legendre(a, 23) == 1), 92, 0)
chi8 = {1: 1, 3: -1, 5: -1, 7: 1}
check("tau(chi_8) = sqrt 8", sum(chi8[a] * e(a / 8) for a in chi8).real, math.sqrt(8), 1e-12)
check("L(1,chi_8) closed form", math.log(1 + math.sqrt(2)) / math.sqrt(2), 0.6232, 5e-5)
check("L(1,chi_8) series", L1({**chi8, 2: 0, 4: 0, 6: 0}, 8, 100000), math.log(1 + math.sqrt(2)) / math.sqrt(2), 1e-5)
check("tan(pi/8) = sqrt2 - 1", math.tan(math.pi / 8), math.sqrt(2) - 1, 1e-12)
check("ex:l2mod4 partial sum", 1 + 1/9 + 1/25 + 1/49 + 1/81, 1.1839, 5e-5)

finish()
