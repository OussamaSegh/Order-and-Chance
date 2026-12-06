"""Volume 13, Chapter 11 (zeta functions): the opening series L(1,(./23)) = 3pi/sqrt23, sum of a(a/23) = -69, B_32,
h(Q(sqrt-p)) for p = 7, 23, 47, L(1,chi_8) and h(Q(sqrt2)) = 1, r_2(n), split densities, X^3-3X+1, the polynomial with
roots modulo every prime, the class number formula for small fields (PARI)."""
import math
import mpmath, sympy, cypari2
from common import check, check_true, finish
pari = cypari2.Pari()
leg = lambda a, p: sympy.legendre_symbol(a % p, p) if a % p else 0
signs = [leg(n, 23) for n in range(1, 11)]
check_true("signs of the opening series", signs == [1, 1, 1, 1, -1, 1, -1, 1, 1, -1])
L = float(pari("lfun(lfuncreate(-23),1)"))
check("L(1, chi_-23) = 3 pi / sqrt 23", L, 3 * math.pi / math.sqrt(23), 1e-12)
check_true("sum a (a/23) = -69", sum(a * leg(a, 23) for a in range(1, 23)) == -69)
check_true("B_32 = -7709321041217/510, 37 | numerator", sympy.bernoulli(32) == sympy.Rational(-7709321041217, 510) and 7709321041217 % 37 == 0)
for p, h in [(7, 1), (23, 3), (47, 5)]:
    check_true(f"h(Q(sqrt-{p})) = {h} = -(1/p) sum a(a/p)", -sum(a * leg(a, p) for a in range(1, p)) == p * h == p * int(pari(f"qfbclassno(-{p})")))
    small = sum(leg(a, p) for a in range(1, (p + 1) // 2))
    check_true(f"more residues than non-residues below {p}/2", small > 0)
L8 = float(pari("lfun(lfuncreate(8),1)"))
check("L(1,chi_8) = log(1+sqrt2)/sqrt2", L8, math.log(1 + math.sqrt(2)) / math.sqrt(2), 1e-12)
check("class number formula Q(sqrt2): 2^2 h R / (2 sqrt8) = L(1,chi_8) with h=1", 4 * math.log(1 + math.sqrt(2)) / (2 * math.sqrt(8)), L8, 1e-12)
r2 = lambda n: sum(1 for a in range(-int(n**.5) - 1, int(n**.5) + 2) for b in range(-int(n**.5) - 1, int(n**.5) + 2) if a*a + b*b == n)
chi4 = lambda d: 0 if d % 2 == 0 else (1 if d % 4 == 1 else -1)
check_true("r_2(n) = 4 sum chi_-4(d), n <= 300", all(r2(n) == 4 * sum(chi4(d) for d in sympy.divisors(n)) for n in range(1, 301)))
X = 200000
S = sum(1 for a in range(-448, 449) for b in range(-448, 449) if a*a + b*b <= X)
check("sum r_2(n), n<=x, over pi x (x=2e5)", (S - 1) / (math.pi * X), 1.0, 0.002)
# Q(cbrt2): primes splitting completely, density 1/6
ps = list(sympy.primerange(5, 200000))
spl = [p for p in ps if p % 3 == 1 and pow(2, (p - 1) // 3, p) == 1]
check("density of primes where X^3-2 has 3 roots (1/6)", len(spl) / len(ps), 1 / 6, 0.005)
# X^3-3X+1
def nroots(p): return sum(1 for x in range(p) if (x**3 - 3*x + 1) % p == 0)
ok = all((nroots(p) == 3) == (p % 9 in (1, 8)) and nroots(p) in (0, 3) for p in sympy.primerange(5, 3000))
check_true("X^3-3X+1: 3 roots iff p = +-1 mod 9, else 0", ok)
check_true("roots 2cos(2pi k/9)", all(abs((2*math.cos(2*math.pi*k/9))**3 - 3*2*math.cos(2*math.pi*k/9) + 1) < 1e-12 for k in (1, 2, 4)))
check_true("(X^2-2)(X^2-3)(X^2-6) has a root mod every prime < 5000",
           all(any(((x*x - 2) * (x*x - 3) * (x*x - 6)) % p == 0 for x in range(p)) for p in sympy.primerange(2, 5000)))
# residues at s=1 via PARI for Q(cbrt2), Q(zeta_5)
for pol in ["x^3-2", "polcyclo(5)", "x^2+23"]:
    bnf = pari(f"bnfinit({pol},1)")
    r1, r2_ = [int(t) for t in bnf.nf_get_sign()] if hasattr(bnf, 'nf_get_sign') else [int(t) for t in pari("(b)->b.sign")(bnf)]
    h = int(pari("(b)->b.no")(bnf)); R = float(pari("(b)->b.reg")(bnf)); w = int(pari("(b)->b.tu[1]")(bnf)); d = abs(int(pari("(b)->b.disc")(bnf)))
    res = 2**r1 * (2 * math.pi)**r2_ * h * R / (w * math.sqrt(d))
    lres = float(pari(f"(b)->lfun(lfuncreate(b), 1+1e-12)*1e-12")(bnf))
    check(f"class number formula residue for {pol}", res, lres, 1e-6)

# ---- numbers added in the Volume 1-style rewrite ----
Sp = [sum(leg(n, 23) / n for n in range(1, N + 1)) for N in (1, 2, 3, 4, 5, 100, 1000)]
check_true("opening partial sums 1, 1.5, 1.8333, 2.0833, 1.8833, 1.9748, 1.9652",
           [round(float(x), 4) for x in Sp] == [1.0, 1.5, 1.8333, 2.0833, 1.8833, 1.9748, 1.9652])
check_true("squares mod 23", sorted({x*x % 23 for x in range(1, 23)}) == [1, 2, 3, 4, 6, 8, 9, 12, 13, 16, 18])
check_true("reduced forms of disc -23: x2+xy+6y2, 2x2+-xy+3y2", int(pari("qfbclassno(-23)")) == 3 and 1 - 24 == -23)
check_true("ideals of Z[i] of norm 1..10: 1,1,0,1,2,0,0,1,1,2",
           [sum(chi4(d) for d in sympy.divisors(n)) for n in range(1, 11)] == [1, 1, 0, 1, 2, 0, 0, 1, 1, 2])
def disc_counts(r, R=10):
    inside = sum(1 for a in range(-R, R) for b in range(-R, R) if all((a+i)**2 + (b+j)**2 <= r*r for i in (0, 1) for j in (0, 1)))
    cut = sum(1 for a in range(-R, R) for b in range(-R, R)
              if max(a, min(0, a+1))**2 + max(b, min(0, b+1))**2 < r*r) - inside
    pts = sum(1 for a in range(-R, R+1) for b in range(-R, R+1) if a*a + b*b <= r*r)
    return inside, cut, pts
check_true("disc r=3.6: 24 tiles inside, 28 cut, 37 points", disc_counts(3.6) == (24, 28, 37))
check_true("disc r=7.2: 161 points, 60 cut tiles", disc_counts(7.2)[1:] == (60, 161))
check("area pi 3.6^2 = 40.7", math.pi * 3.6**2, 40.7, 0.02)
s2 = math.sqrt(2); eps = 1 + s2
cone = [(a, b) for a in range(-12, 13) for b in range(-9, 10) if (a, b) != (0, 0)
        and abs((a+b*s2)*(a-b*s2)) <= 10 + 1e-9 and abs(a-b*s2) > 1e-9
        and abs(a-b*s2) <= abs(a+b*s2) + 1e-9 and abs(a+b*s2)/abs(a-b*s2) < eps**2 - 1e-9]
check_true("cone of Z[sqrt2]: 14 points, norms 1,2,4,7,7,8,9",
           len(cone) == 14 and sorted({abs(a*a-2*b*b) for a, b in cone if a+b*s2 > 0}) == [1, 2, 4, 7, 8, 9])
chi8 = lambda d: 0 if d % 2 == 0 else (1 if d % 8 in (1, 7) else -1)
check_true("Z[sqrt2] has 7 ideals of norm <= 10", sum(sum(chi8(d) for d in sympy.divisors(n)) for n in range(1, 11)) == 7)
check("kappa Q(sqrt2) = 0.6232", 4 * math.log(eps) / (2 * math.sqrt(8)), 0.6232, 1e-4)
check("area of the cone 4 log(1+sqrt2) = 3.525", 4 * math.log(eps), 3.525, 1e-3)
check("residue Q(sqrt-47) 5 pi/sqrt47 = 2.29", 5 * math.pi / math.sqrt(47), 2.29, 0.005)
L5 = float(pari("lfun(lfuncreate(5),1)"))
check("L(1,(./5)) = 2 log golden / sqrt5 = 0.43041", L5, 2 * math.log((1 + math.sqrt(5)) / 2) / math.sqrt(5), 1e-12)
check("L(1,(./5)) = 0.43041", L5, 0.43041, 1e-5)
check_true("11 splits in Q(sqrt5): 4^2-4-1 = 11", 4*4 - 4 - 1 == 11)
def hminus(p):
    import cmath
    g = sympy.primitive_root(p); ind = {pow(g, k, p): k for k in range(p - 1)}; prod = 1
    for j in range(p - 1):
        z = cmath.exp(2j * math.pi * j / (p - 1))
        if abs(z**ind[p - 1] + 1) < 1e-9:
            prod *= abs(sum(z**ind[a] * a for a in range(1, p)) / p / 2)
    return 2 * p * prod
check_true("h^- table: 1 (5..19), 3, 8, 9, 37, 121", all(round(hminus(p)) == h for p, h in
           [(5, 1), (7, 1), (11, 1), (13, 1), (17, 1), (19, 1), (23, 3), (29, 8), (31, 9), (37, 37), (41, 121)]))
check_true("B_{1,chi} for p=5, chi(2)=i: (-3-i)/5", sum((1j)**k * pow(2, k, 5) for k in range(4)) == -3 - 1j)
import cmath
w6 = cmath.exp(1j * math.pi / 3); ind7 = {pow(3, k, 7): k for k in range(6)}
S7 = sum(w6**ind7[a] * a for a in range(1, 7))
check("p=7: sum chi(a) a = -2-4 omega, |.|^2 = 28", abs(S7 - (-2 - 4*w6)) + abs(abs(S7)**2 - 28), 0, 1e-9)
irr = [p for p in sympy.primerange(5, 301) if any(sympy.bernoulli(k).p % p == 0 for k in range(2, p - 2, 2))]
check_true("irregular primes below 300 (14 of 60)", irr == [37, 59, 67, 101, 103, 131, 149, 157, 233, 257, 263, 271, 283, 293]
           and len(list(sympy.primerange(5, 301))) == 60)
check("heuristic e^{-1/2} = 0.607", math.exp(-0.5), 0.607, 1e-3)
def nideals(x, p):
    return sum(sum(leg(d, p) for d in sympy.divisors(n)) for n in range(1, x + 1))
for x, c, r in [(100, 225, 4.910), (1000, 2289, 4.995), (3000, 6869, 4.9966)]:
    n = nideals(x, 47)
    check_true(f"Q(sqrt-47): {c} ideals of norm <= {x}", n == c)
    check(f"Q(sqrt-47): ratio at {x}", n / (math.pi / math.sqrt(47) * x), r, 6e-4)
check("kappa Q(sqrt-47) = 0.4582", math.pi / math.sqrt(47), 0.4582, 1e-4)
check_true("h(Q(sqrt-47)) = 5, h(Q(sqrt-31)) = 3", int(pari("qfbclassno(-47)")) == 5 and int(pari("qfbclassno(-31)")) == 3)
check_true("N(4+omega) = 32 in Q(sqrt-47); 16 only from (+-4,0)", 16 + 4 + 12 == 32 and
           [(x, y) for x in range(-20, 21) for y in range(-5, 6) if x*x + x*y + 12*y*y == 16] == [(-4, 0), (4, 0)])
check_true("no norms 2, 8 in Q(sqrt-47); 2 splits", not [(x, y) for x in range(-20, 21) for y in range(-5, 6) if x*x + x*y + 12*y*y in (2, 8)]
           and (-47) % 8 == 1)
sq31 = sorted({x*x % 31 for x in range(1, 31)})
check_true("squares mod 31 sum to 186; sum a(a/31) = -93", sq31 == [1, 2, 4, 5, 7, 8, 9, 10, 14, 16, 18, 19, 20, 25, 28]
           and sum(sq31) == 186 and sum(a * leg(a, 31) for a in range(1, 31)) == -93)
check_true("Q(sqrt-31): no norm 2, 4 off (+-2,0); 3 inert; Minkowski 3.5",
           not [(x, y) for x in range(-20, 21) for y in range(-5, 6) if x*x + x*y + 8*y*y in (2, 4) and y != 0]
           and leg(-31, 3) == -1 and abs(2 / math.pi * math.sqrt(31) - 3.54) < 0.01)
check("L(0, (./23)) = 3", float(pari("lfun(lfuncreate(-23),0)")), 3.0, 1e-10)
from collections import Counter
x = sympy.symbols('x'); cnt = Counter()
for p in sympy.primerange(3, 3000):
    cnt[tuple(sorted(sympy.degree(g, x) for g, e in sympy.factor_list(x**4 + 1, modulus=p)[1]))] += 1
check_true("X^4+1 mod odd p < 3000: 101 split, 328 two quadratics", cnt == Counter({(1, 1, 1, 1): 101, (2, 2): 328}))
# ---- second review pass: figure and caption numbers ----
def zm5_counts(X):
    B = int(X**.5) + 3
    cp = sum(1 for a in range(-B, B+1) for b in range(-B, B+1) if 0 < a*a + 5*b*b <= X) // 2
    cq = sum(1 for a in range(-B, B+1) for b in range(-B, B+1) if 0 < 2*a*a + 2*a*b + 3*b*b <= X) // 2
    return cp, cq
check_true("Z[sqrt-5] figure: 208 principal, 211 non-principal ideals of norm <= 300", zm5_counts(300) == (208, 211))
check("kappa Z[sqrt-5] = pi/sqrt20 = 0.70248, kappa*300 = 210.7", math.pi / math.sqrt(20) * 300, 210.7, 0.05)
c20 = zm5_counts(20000)
check("Z[sqrt-5]: principal count / x at x = 20000", c20[0] / 20000, 0.7023, 5e-5)
check("Z[sqrt-5]: other class count / x at x = 20000", c20[1] / 20000, 0.7024, 5e-5)
pcf = list(sympy.primerange(5, 200000))
def nr3(p): return 1 if p % 3 == 2 else (3 if pow(2, (p - 1) // 3, p) == 1 else 0)
cf = Counter(nr3(p) for p in pcf)
check_true("X^3-2 figure: 17982 primes 3 < p < 2e5", len(pcf) == 17982)
check("X^3-2: proportion with three roots 0.1661", cf[3] / len(pcf), 0.1661, 5e-5)
check("X^3-2: proportion with one root 0.5002", cf[1] / len(pcf), 0.5002, 5e-5)
check("X^3-2: proportion with no root 0.3337", cf[0] / len(pcf), 0.3337, 5e-5)
check_true("7709321041217 = 37 * 683 * 305065927", 37 * 683 * 305065927 == 7709321041217 and sympy.isprime(305065927) and sympy.isprime(683))
check("regular primes 46 of 60 = 77 per cent", 46 / 60, 0.77, 0.005)
finish()
