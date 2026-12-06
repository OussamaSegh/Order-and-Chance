"""Volume 13, Chapter 16 (curves over finite fields): Gauss's counts on x^3+y^3=1, the Hasse figure for y^2=x^3-x+1
(667 primes, max ratio 0.977), the 78 496 primes below 10^6, the F_5 zeta example, the Klein quartic, the moment identity."""
import cypari2, sympy
from common import check, check_true, finish
pari = cypari2.Pari(); pari.allocatemem(2 * 10**8, silent=True)

def fermat3(p):  # projective points of X^3+Y^3=Z^3... text uses x^3+y^3=1 with three points at infinity
    cubes = [pow(x, 3, p) for x in range(p)]
    from collections import Counter
    c = Counter(cubes)
    aff = sum(c[a] * c[(1 - a) % p] for a in range(p))
    inf = sum(1 for t in range(p) if (t ** 3 + 1) % p == 0)
    return aff + inf
for p, L, N in [(7, 1, 9), (13, -5, 9), (31, 4, 36)]:
    M2 = (4 * p - L * L) // 27
    check_true(f"4*{p} = L^2+27M^2 with L={L}, L=1 mod 3", 4 * p - L * L == 27 * M2 and sympy.sqrt(M2).is_integer and L % 3 == 1)
    check(f"x^3+y^3=1 over F_{p}: N", fermat3(p), N, 0)
    check(f"N = p+1+L for p={p}", p + 1 + L, N, 0)

E = pari.ellinit([-1, 1])
check_true("only odd bad prime of y^2=x^3-x+1 is 23 (conductor 92)", int(pari.ellglobalred(E)[0]) == 92)
ps = [p for p in sympy.primerange(3, 5000) if p != 23]
check("primes 3<=p<5000, p!=23", len(ps), 667, 0)
ratios = [abs(int(pari.ellap(E, p))) / (2 * p ** 0.5) for p in ps]
check_true("Hasse holds for all 667", max(ratios) < 1)
check("max |a_p|/2sqrt p", round(max(ratios), 3), 0.977, 0)
check("odd primes below 10^6 other than 23", int(sympy.primepi(10**6)) - 2, 78496, 0)

# Exercise ellNr: F_5
a = int(pari.ellap(E, 5)); check("a_5", a, -2, 0)
E5 = pari.ellinit([-1, 1], pari.ffgen(5 ** 2))
check("N_2 over F_25", int(pari.ellcard(E5)), 32, 0)
E125 = pari.ellinit([-1, 1], pari.ffgen(5 ** 3))
check("N_3 over F_125", int(pari.ellcard(E125)), 104, 0)

# Klein quartic over F_2, F_4, F_8
def klein(r):
    g = pari.ffgen(2 ** r) if r > 1 else None
    if r == 1: F = [pari.Mod(0, 2), pari.Mod(1, 2)]
    else: F = [pari(0) * g] + [g ** k for k in range(2 ** r - 1)]
    pts = 0
    for X in F:
        for Y in F:
            if X ** 3 * Y + Y ** 3 + X == 0: pts += 1   # Z = 1
    for X in F:   # Z = 0: X^3 Y = 0 -> (1:0:0),(0:1:0)
        pass
    return pts + 2
for r, N in [(1, 3), (2, 5), (3, 24)]:
    check(f"Klein quartic N_{r}", klein(r), N, 0)
check_true("N_3 = 8+1+3*5 (Serre bound, floor(2 sqrt 8)=5)", 8 + 1 + 3 * 5 == 24 and int(2 * 8 ** 0.5) == 5)

# moment identity sum s(a,b)^2 = p^2(p-1)
for p in [5, 7, 11, 13]:
    tot = 0
    for A in range(p):
        for B in range(p):
            s = sum(int(sympy.legendre_symbol((x ** 3 + A * x + B) % p, p)) if (x ** 3 + A * x + B) % p else 0 for x in range(p))
            tot += s * s
    check(f"moment identity p={p}", tot, p * p * (p - 1), 0)

# maximal Fermat curve X^{q+1}+Y^{q+1}=Z^{q+1} over F_{q^2}, q=2,3: q^3+1 points
def fermat_max(q):
    g = pari.ffgen(q ** 2); F = [pari(0) * g] + [g ** k for k in range(q * q - 1)]
    e = q + 1
    aff = sum(1 for X in F for Y in F if X ** e + Y ** e == 1)
    inf = sum(1 for t in F if t ** e + 1 == 0)
    return aff + inf
for q in [2, 3]:
    check(f"Fermat curve degree {q+1} over F_{q*q}", fermat_max(q), q ** 3 + 1, 0)

# ---- new numbers in the Volume 1 style rewrite ----
import math, cmath
from collections import Counter as _C
def _fermat_aff(p):
    c = _C(pow(x, 3, p) for x in range(p)); return sum(c[a] * c[(1 - a) % p] for a in range(p))
check("cubes mod 7", len({pow(x, 3, 7) for x in range(7)}), 3, 0)
check("x^3+y^3=1 over F_7: affine", _fermat_aff(7), 6, 0)
for p, N in [(19, 27), (31, 36)]:
    check(f"x^3+y^3=1 over F_{p}", fermat3(p), N, 0)
check("affine points over F_31", _fermat_aff(31), 33, 0)
check_true("5 is a cube root of 1 mod 31", pow(5, 3, 31) == 1 and pow(25, 3, 31) == 1)
gl = [(p, fermat3(p) - p - 1) for p in sympy.primerange(5, 1000) if p % 3 == 1]
check("primes p=1 mod 3 below 1000", len(gl), 80, 0)
check_true("all inside 2 sqrt p", all(abs(L) < 2 * math.sqrt(p) for p, L in gl))
check_true("five within 1% of the edge, closest at p=937 with L=61",
           len([1 for p, L in gl if abs(L) / (2 * math.sqrt(p)) > 0.99]) == 5 and max(gl, key=lambda t: abs(t[1]) / math.sqrt(t[0])) == (937, 61))
check("2 sqrt 937", round(2 * math.sqrt(937), 1), 61.2, 0)
# P^1 over F_2: closed points
def _irr(q, d): return sum(sympy.mobius(d // e) * q ** e for e in sympy.divisors(d)) // d
check("irreducible quadratics over F_2", _irr(2, 2), 1, 0)
check("irreducible cubics over F_2", _irr(2, 3), 2, 0)
check("irreducible quartics over F_2 (B_4)", _irr(2, 4), 3, 0)
check("irreducible quintics over F_2", _irr(2, 5), 6, 0)
check("A_2 on P^1/F_2", (2 ** 3 - 1), 7, 0)
# y^2=x^3+x+1 over F_5
E2 = pari.ellinit([1, 1])
check("y^2=x^3+x+1: N_1 over F_5", int(pari.ellcard(pari.ellinit([1, 1], 5))), 9, 0)
check("N_2 over F_25", int(pari.ellcard(pari.ellinit([1, 1], pari.ffgen(25)))), 27, 0)
check("N_3 over F_125", int(pari.ellcard(pari.ellinit([1, 1], pari.ffgen(125)))), 108, 0)
check("|root of x^2+3x+5|^2", abs(complex(-1.5, math.sqrt(11) / 2)) ** 2, 5, 1e-12)
# Jacobi sum at p=7
w = cmath.exp(2j * math.pi / 3)
chi = {3 ** k % 7: w ** k for k in range(6)}
J = sum(chi[a] * chi[(1 - a) % 7] for a in range(2, 7))
check("J(chi,chi) = -1-3w at p=7", abs(J - (-1 - 3 * w)), 0, 1e-12)
check("2 Re J", round(2 * J.real, 9), 1, 0)
# twists
def _cnt(f, p): return 1 + sum(1 for x in range(p) for y in range(p) if (y * y - f(x)) % p == 0)
check("y^2=x^3+x+1 over F_5", _cnt(lambda x: x**3 + x + 1, 5), 9, 0)
check("y^2=2(x^3+x+1) over F_5", _cnt(lambda x: 2 * (x**3 + x + 1), 5), 3, 0)
check("y^2=x^3-x+1 over F_13", _cnt(lambda x: x**3 - x + 1, 13), 19, 0)
check("y^2=2(x^3-x+1) over F_13", _cnt(lambda x: 2 * (x**3 - x + 1), 13), 9, 0)
# workshop
dist = _C()
for A in range(5):
    for B in range(5):
        if (4 * A**3 + 27 * B**2) % 5: dist[_cnt(lambda x: x**3 + A * x + B, 5)] += 1
check("nonsingular curves over F_5", sum(dist.values()), 20, 0)
check_true("every N in 2..10 occurs, symmetric about 6", sorted(dist) == list(range(2, 11)) and all(dist[n] == dist[12 - n] for n in dist))
check("y^2=x^3+3x over F_5", _cnt(lambda x: x**3 + 3 * x, 5), 10, 0)
check("y^2=x^3+2x over F_5", _cnt(lambda x: x**3 + 2 * x, 5), 2, 0)
check_true("y^2=x^3+b over F_5 has 6 points", all(_cnt(lambda x: x**3 + b, 5) == 6 for b in range(1, 5)))
check("y^2=x^3+3 over F_7", _cnt(lambda x: x**3 + 3, 7), 13, 0)
check("y^2=x^3+4 over F_7", _cnt(lambda x: x**3 + 4, 7), 3, 0)
check("y^2=x^3+x+1 over F_7", _cnt(lambda x: x**3 + x + 1, 7), 5, 0)
check("y^2=x^3+2x+6 over F_7", _cnt(lambda x: x**3 + 2 * x + 6, 7), 11, 0)
check("y^2=3(x^3+x+1) over F_7", _cnt(lambda x: 3 * (x**3 + x + 1), 7), 11, 0)
# Bombieri at q=25
q0, g = 5, 1; q = q0 * q0; m = q0 - 1; n = q0 + 2 * g
check("pole bound q0 m + q n", q0 * m + q * n, 195, 0)
check("unknowns 4*7 vs 27", (q0 - g) * (n + 1 - g) - (q + g + 1), 1, 0)
check("Bombieri bound", q + (2 * g + 1) * q0, 40, 0)
# fake pair
s_ = [2, 7]
for r in range(2, 30): s_.append(7 * s_[-1] - 9 * s_[-2])
check("M_1", 9 + 1 - s_[1], 3, 0); check("M_2", 81 + 1 - s_[2], 51, 0)
check_true("s_r > 0 for r<30", all(x > 0 for x in s_))
check("(7+sqrt13)/2", round((7 + math.sqrt(13)) / 2, 2), 5.30, 0)
# coin-toss heuristic: P(|N(0,1)|>2) ~ 4.6%, times 667 ~ 30
check("expected crossings", round(667 * math.erfc(2 / math.sqrt(2))), 30, 0)
# bridge: 11a
E11 = pari.ellinit([0, -1, 1, 0, 0])
check_true("a_2,a_3,a_5 of y^2+y=x^3-x^2 are -2,-1,1", [int(pari.ellap(E11, p)) for p in (2, 3, 5)] == [-2, -1, 1])
eta = pari("Vec(q*prod(n=1,12,(1-q^n)^2*(1-q^(11*n))^2)+O(q^7))")
check_true("q prod (1-q^n)^2(1-q^11n)^2 = q-2q^2-q^3+...+q^5", [int(eta[i]) for i in range(5)] == [1, -2, -1, 2, 1])

# second review pass: extra exercises, root pictures, Sato-Tate moment
Ex = pari.ellinit([-1, 0])
check("y^2=x^3-x over F_5", 5 + 1 - int(pari.ellap(Ex, 5)), 8, 0)
check("y^2=x^3-x over F_7", 7 + 1 - int(pari.ellap(Ex, 7)), 8, 0)
check("y^2=x^3-x over F_25", int(pari.ellcard(pari.ellinit([-1, 0], pari.ffgen(25)))), 32, 0)
check("|1+2sqrt2 i| (genuine pair for q=9)", abs(complex(1, 2 * math.sqrt(2))), 3, 1e-12)
check("(7-sqrt13)/2 inside the circle", round((7 - math.sqrt(13)) / 2, 2), 1.70, 0)
import mpmath
check("Sato-Tate mean of 4cos^2*(2/pi)sin^2", float(mpmath.quad(lambda t: 4 * mpmath.cos(t)**2 * 2 / mpmath.pi * mpmath.sin(t)**2, [0, mpmath.pi])), 1, 1e-12)

finish()
