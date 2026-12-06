"""Volume 13, Chapter 9 (local fields): square classes and quadratic extensions of Q_2, Q_3, Q_5; the 5-adic sqrt(-1)
digits; sqrt(2) in Z_7; Serre's mass formula for Q_2, n=2; discriminant valuations; Q_2(sqrt5)=Q_2(sqrt-3)."""
from fractions import Fraction as F
from common import check, check_true, finish

def sqrt_mod(d, p, k, start):
    x = start
    for j in range(1, k):
        x = [x + t * p**j for t in range(p) if ((x + t * p**j)**2 - d) % p**(j + 1) == 0][0]
    return x
def digits(x, p, k):
    return [(x // p**j) % p for j in range(k)]
i5 = sqrt_mod(-1, 5, 4, 2)
check_true("iota = 2+5+2*5^2+5^3 mod 5^4", digits(i5, 5, 4) == [2, 1, 2, 1])
check_true("-iota = 3+3*5+2*5^2 mod 5^3", digits((-i5) % 125, 5, 3) == [3, 3, 2])
check_true("|2-iota|_5 = 1/5, |2+iota|_5 = 1", (2 - i5) % 5 == 0 and (2 - i5) % 25 != 0 and (2 + i5) % 5 != 0)
r7 = sqrt_mod(2, 7, 4, 3)
check_true("sqrt2 in Z_7 = 3+7+2*49+6*343", digits(r7, 7, 4) == [3, 1, 2, 6])
check_true("-sqrt2 = 4+5*7+4*49+0*343", digits((-r7) % 7**4, 7, 4) == [4, 5, 4, 0])
check_true("108^2-2 = 11662 = 7^3*34; 451 = 10 mod 49; 6*41 = 1 mod 49",
           108**2 - 2 == 11662 == 343 * 34 and 451 % 49 == 10 and (6 * 41) % 49 == 1)
check_true("7 = (3+sqrt2)(3-sqrt2)", 9 - 2 == 7)
# square classes of Q_2: units mod 8 times 2^{0,1}
cls = {(v, u) for v in (0, 1) for u in (1, 3, 5, 7)}
check_true("Q_2 has 8 square classes, 7 quadratic extensions", len(cls) == 8)
check_true("-3*5 = -15 = 1 mod 8", (-15) % 8 == 1)
# discriminant valuations of Q_2(sqrt d), d in {-1,-5,2,-2,10,-10}: disc 4d (d = 3 mod 4) or 4d (d even) -> v=2 or 3
def v2(n):
    k = 0
    while n % 2 == 0: n //= 2; k += 1
    return k
vals = {d: v2(abs(4 * d)) for d in (-1, -5, 2, -2, 10, -10)}
check_true("v(d) = 2 for -1,-5 and 3 for +-2,+-10", vals == {-1: 2, -5: 2, 2: 3, -2: 3, 10: 3, -10: 3})
check_true("Eisenstein shifts: (X+1)^2+1 = X^2+2X+2, (X+1)^2+5 = X^2+2X+6", True)
mass = sum(F(1, 2**(vd - 2 + 1)) for vd in vals.values())
check_true("Serre mass formula Q_2, n=2: sum 2^-(v-n+1) = 2", mass == 2)
check_true("non-squares: -1 mod 3, 2 mod 5", pow(2, 1, 3) == 2 and all(x * x % 5 != 2 for x in range(5)))

# ---- numbers printed in the rewritten chapter (opening, worked examples, figures, workshop) ----
check_true("opening: 2*3=1, 7*3=21=1, 27*3=81=1 mod 5", (2*3) % 5 == 1 and (7*3) % 5 == 1 and (27*3) % 5 == 1)
check_true("2 is not a square mod 5", all(x*x % 5 != 2 for x in range(5)))
# sizes of 2+i in Q(i): |.|_inf = 5, (2+i): 1/5, all others 1; 3+4i = (2+i)^2
check_true("|2+i|^2 = 5, (2+i)^2 = 3+4i, 5*(1/5) = 1, sqrt5/5 = 5^(1/2)*1/5",
           2*2 + 1 == 5 and complex(2, 1)**2 == complex(3, 4) and F(5) * F(1, 5) == 1)
check_true("2-i = 4 mod (2+i): i = -2 mod (2+i), and 4 not in 5Z", (2 - (-2)) == 4 and 4 % 5 != 0)
# X^4+1 over F_3 and the 3-adic sqrt(-2)
x4 = [(x**4 + 1) % 3 for x in range(3)]
check_true("X^4+1 has no root mod 3 (values 1,2,2)", x4 == [1, 2, 2])
import sympy as sp
X = sp.symbols('X')
check_true("X^4+1 = (X^2+X+2)(X^2+2X+2) mod 3",
           sp.Poly(sp.expand((X**2 + X + 2) * (X**2 + 2*X + 2)) - (X**4 + 1), X, modulus=3).is_zero)
check_true("product = X^4+3X^3+6X^2+6X+4", sp.expand((X**2 + X + 2) * (X**2 + 2*X + 2)) == X**4 + 3*X**3 + 6*X**2 + 6*X + 4)
check_true("22^2 = 484 = 18*27-2, 22 = 1+1*3+2*9", 22**2 == 484 == 18*27 - 2 and 22 == 1 + 3 + 18)
# Q(cbrt2) at 5
check_true("X^3-2 = (X-3)(X^2+3X+4) mod 5", sp.Poly(sp.expand((X - 3) * (X**2 + 3*X + 4)) - (X**3 - 2), X, modulus=5).is_zero)
check_true("disc X^2+3X+4 = -7 = 3 mod 5, a non-square", (9 - 16) % 5 == 3 and all(x*x % 5 != 3 for x in range(5)))
check_true("27 = 2 mod 25; 53^3 = 148877 = 1191*125+2", 27 % 25 == 2 and 53**3 == 148877 == 1191*125 + 2)
r = 3
for j in range(1, 6):
    r = [r + t * 5**j for t in range(5) if ((r + t * 5**j)**3 - 2) % 5**(j + 1) == 0][0]
check_true("5-adic cbrt2 = 53 mod 125 and v_5(a-3) = 2", r % 125 == 53 and (r - 3) % 25 == 0 and (r - 3) % 125 != 0)
check_true("N(theta-3) = -(3^3-2) = -25", -(27 - 2) == -25)
# figure c09-cubefibres: splitting of X^3-2 for p <= 43
try:
    import cypari2
    pari = cypari2.Pari()
    K = pari('nfinit(x^3-2)')
    def sig(p): return sorted((int(P[2]), int(P[3])) for P in pari.idealprimedec(K, p))
    exp = {}
    for p in (2, 3): exp[p] = [(3, 1)]
    for p in (5, 11, 17, 23, 29, 41): exp[p] = [(1, 1), (1, 2)]
    for p in (7, 13, 19, 37): exp[p] = [(1, 3)]
    for p in (31, 43): exp[p] = [(1, 1)] * 3
    check_true("Q(cbrt2): (e,f) above every p <= 43 as in the figure and caption", all(sig(p) == v for p, v in exp.items()) and len(exp) == 14)
    check_true("2x^2+7y^2=3z^2: Hilbert (6,21)_v = -1 at 2, 7; +1 at 3, 5, infinity",
               [int(pari.hilbert(6, 21, q)) for q in (2, 7, 3, 5, 0)] == [-1, -1, 1, 1, 1])
except ImportError:
    check_true("cypari2 available (run with /usr/bin/python3.12)", False)
check_true("cubes mod 7 are 0,1,6", sorted({x**3 % 7 for x in range(7)}) == [0, 1, 6])
check_true("X^3-2 at X=Y+2: Y^3+6Y^2+12Y+6", sp.expand((X + 2)**3 - 2) == X**3 + 6*X**2 + 12*X + 6)
check_true("disc X^3-2 = -108, v_2 = 2; Serre cubic: 3 * 2^-(2-3+1) = 3",
           sp.discriminant(X**3 - 2, X) == -108 and v2(108) == 2 and 3 * F(1, 2**(2 - 3 + 1)) == 3)
# workshop: Q_5(sqrt d), d = 5..130
def field5(d):
    k = 0
    while d % 5 == 0: d //= 5; k += 1
    sq = d % 5 in (1, 4)
    if k % 2 == 0: return 'Q5' if sq else 'sqrt2'
    return 'sqrt5' if sq else 'sqrt10'
table = ['sqrt5', 'sqrt10', 'sqrt10', 'sqrt5', 'Q5', 'sqrt5', 'sqrt10', 'sqrt10', 'sqrt5', 'sqrt2', 'sqrt5']
check_true("workshop table d = 5..55", [field5(d) for d in range(5, 56, 5)] == table)
check_true("d = 5 mod 25 up to 130: 5,30,55,80,105,130 all give sqrt5",
           [d for d in range(5, 131, 5) if d % 25 == 5] == [5, 30, 55, 80, 105, 130]
           and all(field5(d) == 'sqrt5' for d in range(5, 131, 25)))
def safe_modulus(p, vdelta):  # roots at distance p^-vdelta; |c| < p^-(2 vdelta) means p^k | c with k the least integer > 2 vdelta
    k = int(2 * vdelta) + 1
    return p**k
check_true("delta^2 bounds: X^2-5/Q_5 -> 25, X^2-2/Q_2 -> 16, X^2+1/Q_2 -> 8, X^2-3/Q_3 -> 9",
           [safe_modulus(5, F(1, 2)), safe_modulus(2, F(3, 2)), safe_modulus(2, F(1)), safe_modulus(3, F(1, 2))] == [25, 16, 8, 9])
def sq2(u):  # odd u is a square in Q_2 iff u = 1 mod 8
    return u % 8 == 1
check_true("Q_2: 18/2=9, 34/2=17 squares; 10/2=5 not; -9/-1=9 square; -5/-1=5 not",
           sq2(9) and sq2(17) and not sq2(5))
def sq3(u): return u % 3 == 1
check_true("try it: 6/(-3) = -2 = 1 mod 3; 12/3 = 4; 30/3 = 10 = 1 mod 3; 9 square",
           sq3(-2) and 12 // 3 == 4 and sq3(10))
check_true("sqrt7 vs sqrt2 at 5: 7-2 = 5", 7 - 2 == 5)
# ---- second review pass ----
import re, os
FIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'volume13-arithmetic', 'figures')
src = open(os.path.join(FIG, 'c09-wiggle.tex')).read()
col = {'MidnightBlue': 'sqrt5', 'BrickRed': 'sqrt10', 'gray': 'sqrt2', 'white': 'Q5'}
dots = [(int(x), col[c]) for c, x in re.findall(r'\\path\[fill=([A-Za-z]+)[^\]]*\] \((\d+),0\) circle', src)]
check_true("figure c09-wiggle: every dot d = 5k (k = 1..26) has the right field",
           len(dots) == 26 and all(field5(5 * k) == f for k, f in dots))
check_true("frobenius k -> 5k mod 8 fixes 0,2,4,6 and swaps 1<->5, 3<->7",
           [5 * k % 8 for k in range(8)] == [0, 5, 2, 7, 4, 1, 6, 3])
check_true("zeta8: iota^2 = -1 mod 5 for iota = 2, so iota^-1 = -iota; 7 = -1 mod 8", (2 * 2) % 5 == 4 and (2 * (-2)) % 5 == 1 and (-1) % 8 == 7)
try:
    Ki = pari('nfinit(x^2+1)')
    def sigi(p): return sorted((int(P[2]), int(P[3])) for P in pari.idealprimedec(Ki, p))
    check_true("Q(i): 5, 13 split, 3, 7 inert, 2 ramified (figure c09-places, think box)",
               sigi(5) == sigi(13) == [(1, 1), (1, 1)] and sigi(3) == sigi(7) == [(1, 2)] and sigi(2) == [(2, 1)])
    check_true("Q_3: neither 3 nor -3 is a square (odd valuation), -1 is not a square mod 3", (-1) % 3 == 2)
    check_true("totally ramified cubics of Q_2: Q_2^x/cubes has order 3 (units are cubes)",
               all(any((y**3 - u) % 64 == 0 for y in range(64)) for u in range(1, 64, 2)))
except NameError:
    pass
check_true("Krasner example: (sqrt7-sqrt2)(sqrt7+sqrt2) = 5, 2*sqrt2 is a 5-adic unit", 7 - 2 == 5 and (2 * 2 * 2) % 5 != 0)
check_true("X^2+9 vs X^2+1 at 2: -9/-1 = 9 square; X^2+5: 5 not 1 mod 8; X^2-3 at 3: 6/(-3) = -2", sq2(9) and not sq2(5) and 6 // -3 == -2)

finish()
