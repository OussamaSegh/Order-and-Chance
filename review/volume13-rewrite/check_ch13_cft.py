"""Volume 13, Chapter 13 (class field theory): x^2+27y^2 and cubes, eta(6z)eta(18z), x^2+14y^2 and X^4+2X^2-7,
x^2+5y^2 modulo 20, h(-56)=4, density 1/6 for x^2+27y^2, and the Hilbert class field of Q(sqrt-5) (PARI)."""
import sympy, cypari2
from common import check, check_true, finish
pari = cypari2.Pari()
def rep(p, n):
    return any(((p - n * y * y) >= 0 and sympy.ntheory.primetest.is_square(p - n * y * y)) for y in range(0, int((p / n) ** .5) + 1))
ps1 = [p for p in sympy.primerange(5, 200) if p % 3 == 1 and rep(p, 27)]
check_true("first primes x^2+27y^2: 31, 43, 109, 127, 157", ps1[:5] == [31, 43, 109, 127, 157])
ok = all(rep(p, 27) == (pow(2, (p - 1) // 3, p) == 1) for p in sympy.primerange(5, 20000) if p % 3 == 1)
check_true("p = 1 mod 3: x^2+27y^2 iff 2 is a cube (p < 20000)", ok)
def nroots(p): return sum(1 for x in range(p) if (x**3 - 2) % p == 0)
ok = all((nroots(p) == 3) == rep(p, 27) and (nroots(p) == 1) == (p % 3 == 2) for p in sympy.primerange(5, 3000))
check_true("X^3-2: three roots iff x^2+27y^2, one iff p = 2 mod 3", ok)
ps = list(sympy.primerange(5, 200000))
check("density of x^2+27y^2 (1/6)", sum(1 for p in ps if p % 3 == 1 and pow(2, (p - 1) // 3, p) == 1) / len(ps), 1 / 6, 0.005)
# eta(6z) eta(18z) = q prod (1-q^6n)(1-q^18n)
N = 2000
c = [0] * (N + 1); c[0] = 1
for n in range(1, N // 6 + 1):
    for m in (6 * n, 18 * n):
        if m > N: continue
        for k in range(N, m - 1, -1): c[k] -= c[k - m]
a = lambda k: c[k - 1]
ok = all(a(p) == (0 if p % 3 == 2 else (2 if rep(p, 27) else -1)) for p in sympy.primerange(5, N))
check_true("a_p of eta(6z)eta(18z) = 2, -1, 0 as in the text (p < 2000)", ok)
# x^2 + 5y^2
ok = all(rep(p, 5) == (p % 20 in (1, 9)) for p in sympy.primerange(3, 20000) if p != 5)
check_true("p = x^2+5y^2 iff p = 1, 9 mod 20", ok)
check_true("h(-20) = 2, h(-56) = 4", int(pari("qfbclassno(-20)")) == 2 and int(pari("qfbclassno(-56)")) == 4)
# x^2+14y^2
p14 = [p for p in sympy.primerange(3, 200) if p != 7 and rep(p, 14)]
check_true("x^2+14y^2 below 200: 23, 127, 137, 151", p14 == [23, 127, 137, 151])
def crit(p):
    return sympy.legendre_symbol((-14) % p, p) == 1 and any(((x*x + 1)**2 - 8) % p == 0 for x in range(p))
check_true("criterion for x^2+14y^2 for p < 20000", all(rep(p, 14) == crit(p) for p in sympy.primerange(3, 20000) if p != 7))
check_true("(3^2+1)^2 = 100 = 4*23 + 8; 127, 137, 151 decompositions", 100 == 4 * 23 + 8 and 127 == 1 + 14 * 9 and 137 == 81 + 14 * 4 and 151 == 25 + 14 * 9)
check_true("alpha = sqrt(2 sqrt2 - 1) is a root of X^4+2X^2-7", abs((2 * 2**.5 - 1)**2 + 2 * (2 * 2**.5 - 1) - 7) < 1e-12)
rel = pari("rnfinit(nfinit(y^2+14), x^4+2*x^2-7)")
check_true("K(alpha)/K unramified for K = Q(sqrt-14): relative discriminant trivial",
           int(pari("(r)->idealnorm(r.nf, r.disc[1])")(rel)) == 1)
check_true("Q(i, sqrt5)/Q(sqrt-5) unramified", int(pari("idealnorm(nfinit(y^2+5), rnfdisc(nfinit(y^2+5), x^2+1)[1])")) == 1)
# ---- numbers added in the Volume 1-style rewrite ----
import cmath
check_true("opening: 2^((p-1)/3) mod 7, 13, 19, 31 = 4, 3, 7, 1", [pow(2, (p - 1) // 3, p) for p in (7, 13, 19, 31)] == [4, 3, 7, 1])
check_true("4^3 = 64 = 2*31 + 2; 31 = 2^2 + 27", 64 == 2 * 31 + 2 and 31 == 4 + 27)
z5 = cmath.exp(2j * cmath.pi / 5)
check("sqrt5 = 1 + 2(zeta5 + zeta5^-1)", (1 + 2 * (z5 + 1 / z5)).real, 5 ** .5, 1e-12)
check_true("primes < 50 split in Q(sqrt2): 7,17,23,31,41,47", [p for p in sympy.primerange(3, 50) if sympy.legendre_symbol(2, p) == 1] == [7, 17, 23, 31, 41, 47])
check_true("4^2 = 5 mod 11", 16 % 11 == 5)
spl = [p for p in sympy.primerange(3, 110) if p != 5 and sympy.legendre_symbol((-5) % p, p) == 1]
check_true("split primes in Q(sqrt-5) < 110: principal ones", [p for p in spl if rep(p, 5)] == [29, 41, 61, 89, 101, 109])
check_true("non-principal ones", [p for p in spl if not rep(p, 5)] == [3, 7, 23, 43, 47, 67, 83, 103, 107])
check_true("principal iff p = 1 mod 4 among them", all(rep(p, 5) == (p % 4 == 1) for p in spl))
check_true("(3/5) -> 3*5^-1 = 7 mod 8", 3 * pow(5, -1, 8) % 8 == 7)
check_true("disc(X^4+2X^2-7) = -2^14*7; -14 = 9 mod 23", int(pari("poldisc(x^4+2*x^2-7)")) == -2**14 * 7 and (-14) % 23 == 9)
check_true("h(-108) = 3", int(pari("qfbclassno(-108)")) == 3)
def repf(p, a, b, c):
    return any(a*x*x + b*x*y + c*y*y == p for x in range(-60, 61) for y in range(-60, 61))
P1 = [p for p in sympy.primerange(5, 110) if p % 3 == 1]
check_true("forms of disc -108: x^2+27y^2 gets 31,43,109, 4x^2+2xy+7y^2 the rest", [p for p in P1 if rep(p, 27)] == [31, 43, 109] and all(repf(p, 4, 2, 7) != rep(p, 27) for p in P1))
check_true("7, 13, 19 at (0,1), (1,1), (-2,1)", [4*x*x + 2*x*y + 7*y*y for x, y in ((0, 1), (1, 1), (-2, 1))] == [7, 13, 19])
def jacobi(p, a, b):
    # pi = a + b w primary; returns J as (u, v) meaning u + v w
    w = (-a * pow(b, -1, p)) % p
    assert (w*w + w + 1) % p == 0
    k = (p - 1) // 3
    pw = [pow(w, c, p) for c in range(3)]
    chi = lambda t: pw.index(pow(t % p, k, p))
    u = v = 0
    for t in range(2, p):
        c = (chi(t) + chi(1 - t)) % 3
        if c == 0: u += 1
        elif c == 1: v += 1
        else: u -= 1; v -= 1
    return (u, v), w
J7, w7 = jacobi(7, 2, 3)
check_true("p=7, pi=2+3w: w = 4 mod pi and J = 2+3w", w7 == 4 and J7 == (2, 3))
J13, w13 = jacobi(13, -1, 3)
check_true("p=13, pi=-1+3w: w = 9 mod pi and J = -1+3w", w13 == 9 and J13 == (-1, 3))
check_true("chi_{2+3w}(2) = w: 2^2 = 4 = w mod pi", pow(2, 2, 7) == w7)
nrm = lambda a, b: a*a - a*b + b*b
check_true("norms: 2+3w -> 7, 5+6w -> 31, -1+6w -> 43, -1+3w -> 13", [nrm(2, 3), nrm(5, 6), nrm(-1, 6), nrm(-1, 3)] == [7, 31, 43, 13])
N = 60
c2 = [0] * (N + 1); c2[0] = 1
for n in range(1, N // 6 + 1):
    for m in (6 * n, 18 * n):
        if m > N: continue
        for k in range(N, m - 1, -1): c2[k] -= c2[k - m]
check_true("prod (1-q^6n)(1-q^18n) up to q^42", [(k, c2[k]) for k in range(43) if c2[k]] == [(0, 1), (6, -1), (12, -1), (18, -1), (24, 1), (30, 2), (36, -1), (42, 2)])
check_true("workshop: 31,43,7 = 3 mod 4; 43 = 7 = 7 mod 9 and mod 36; 31 = 103 mod 36", all(p % 4 == 3 for p in (31, 43, 7)) and 43 % 9 == 7 % 9 == 7 and 43 % 36 == 7 and 31 % 36 == 103 % 36)
cube = lambda p: pow(2, (p - 1) // 3, p) == 1
check_true("1 mod 36: 37, 73 no, 109 yes; 1 mod 108: 109, 433 yes, 541 no", [p for p in sympy.primerange(2, 120) if p % 36 == 1] == [37, 73, 109] and not cube(37) and not cube(73) and cube(109)
           and [p for p in sympy.primerange(2, 600) if p % 108 == 1] == [109, 433, 541] and cube(433) and not cube(541) and 433 == 1 + 27 * 16)
l60 = [p for p in sympy.primerange(2, 602) if p % 60 == 1]
check_true("1 mod 60: 61,181,241,421,541 not, 601 = 13^2+27*4^2 is", l60 == [61, 181, 241, 421, 541, 601] and [cube(p) for p in l60] == [False] * 5 + [True] and 601 == 169 + 27 * 16)
check_true("2^20 = 47 mod 61; 54^3 = 2 mod 601", pow(2, 20, 61) == 47 and pow(54, 3, 601) == 2)
check_true("cube roots of 2 mod 43: 20, 32, 34; 2^7 = -1; 8000 = 186*43+2", [x for x in range(43) if (x**3 - 2) % 43 == 0] == [20, 32, 34] and pow(2, 7, 43) == 42 and 8000 == 186 * 43 + 2)
check_true("5^2 = -1 mod 13", 25 % 13 == 12)
ok = True
for p in sympy.primerange(7, 20000):
    if p % 3 != 1: continue
    a, b = next((a, b) for a in range(-200, 201) for b in range(-200, 201) if nrm(a, b) == p and a % 3 == 2 and b % 3 == 0)
    L, M = 2*a - b, b // 3
    ok &= 4*p == L*L + 27*M*M and ((M % 2 == 0) == cube(p)) and (M % 2 == 0 or repf(p, 4, 2, 7))
    if p > 2000: break
check_true("4p = L^2+27M^2, M even iff 2 cube, else 4x^2+2xy+7y^2 (p < 2000)", ok)
finish()
