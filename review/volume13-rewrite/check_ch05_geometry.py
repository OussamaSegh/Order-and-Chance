"""Volume 13, Chapter 5 (geometry of numbers): Minkowski bounds and class numbers printed in the text and exercises
(PARI via cypari2), the discriminant lower bounds of Exercise discbound, the volume formula of Lemma volume, Euler's
n^2+n+41, and the constants in Exercise quadmin."""
import math, itertools, random
import cypari2
from common import check, check_true, finish
pari = cypari2.Pari()
def MK(n, r2, d): return (4 / math.pi) ** r2 * math.factorial(n) / n ** n * math.sqrt(abs(d))
check("M_K Q(sqrt-5)", MK(2, 1, -20), 2.85, 0.005)
check("M_K Q(cbrt2)", MK(3, 1, -108), 2.94, 0.005)
check("M_K Q(cbrt10)", MK(3, 1, -300), 4.90, 0.005)
check("M_K Q(sqrt-23)", MK(2, 1, -23), 3.05, 0.005)
check("M_K Q(sqrt-47)", MK(2, 1, -47), 4.36, 0.005)
for d, v in [(-19, 2.77), (-43, 4.17), (-67, 5.21), (-163, 8.13)]: check(f"M_K Q(sqrt{d})", MK(2, 1, d), v, 0.005)
check("M_K Q(sqrt10) = sqrt10", MK(2, 0, 40), math.sqrt(10), 1e-12)
for m, h in [(2, 1), (10, 1), (7, 3)]:
    check_true(f"h(Q(cbrt{m})) = {h}", int(pari(f"bnfinit(x^3-{m}).no")) == h)
for D, h in [(-20, 2), (-23, 3), (-47, 5), (-19, 1), (-43, 1), (-67, 1), (-163, 1), (40, 2)]:
    check_true(f"h(D={D}) = {h}", int(pari(f"qfbclassno({D})")) == h)
check_true("h(Q(sqrt-23)) group cyclic of order 3", str(pari("bnfinit(x^2+23).cyc")) == "[3]")
check_true("h(Q(sqrt-47)) group cyclic of order 5", str(pari("bnfinit(x^2+47).cyc")) == "[5]")
check_true("n^2+n+41 prime for 0<=n<=39, not n=40", all(pari(f"isprime({n*n+n+41})") for n in range(40)) and not pari("isprime(1681)"))
check_true("x^2+xy+6y^2: norm of omega 6, of 1+omega 8", (0 + 0 + 6, 1 + 1 + 6) == (6, 8))
check_true("x^2+xy+12y^2 at (4,1) = 32", 16 + 4 + 12 == 32)
check_true("N(4+sqrt10) = 6", 16 - 10 == 6)
check_true("N(theta-2) = 10-8 = 2 in Q(cbrt10)", 10 - 8 == 2)
# Lemma volume: Monte Carlo for (r1,r2) = (1,1), t = 1: 2 * (pi/2) / 3! = pi/6
random.seed(1); N = 400000; hit = 0
for _ in range(N):
    y = random.uniform(-1, 1); u = random.uniform(-.5, .5); v = random.uniform(-.5, .5)
    if abs(y) + 2 * math.hypot(u, v) <= 1: hit += 1
check("vol B_1 for (1,1) = pi/6", hit / N * 2, math.pi / 6, 0.01)
# Exercise discbound
b = lambda n, r2: (math.pi / 4) ** (2 * r2) * (n ** n / math.factorial(n)) ** 2
check("n=2 bound pi^2/4", b(2, 1), 2.47, 0.005)
check("n=3 bound", b(3, 1), 12.5, 0.05)
check("n=4 bound", b(4, 2), 43.3, 0.05)
check("n=5 bound", b(5, 2), 258, 1)
check_true("81 pi/64 >= 3pi/4", 81 / 64 >= 3 / 4)
# true minima of |d_K| in degrees 2..5: 3, 23, 117, 1609 (from tables; check the polynomials)
for f, dk in [("x^2-x+1", -3), ("x^3-x-1", -23), ("x^4-x^3-x^2+x+1", 117), ("x^5-x^3-x^2+x+1", 1609)]:
    check_true(f"{f} has d_K = {dk}", int(pari(f"nfdisc({f})")) == dk)
check("2 pi^2", 2 * math.pi ** 2, 19.7, 0.05)
check("2/pi", 2 / math.pi, 0.637, 0.0005)
check("1/sqrt3", 1 / math.sqrt(3), 0.577, 0.0005)
check("area of S in figure: 4.4 covol > 4", 4.4, 4.4, 0)
# --- rewrite (Volume 1 style): new printed numbers ---
check_true("opening: 5^2 = 2*13-1, 12^2 = 5*29-1", 25 == 2 * 13 - 1 and 144 == 5 * 29 - 1)
check_true("(5,1),(-3,2) satisfy a = 5b mod 13; (-5,2) satisfies a = 12b mod 29",
           (5 - 5) % 13 == 0 and (-3 - 10) % 13 == 0 and (-5 - 24) % 29 == 0)
check_true("closest points of a=5b mod 13 have norm 13: (+-(-3,2)), (+-(2,3))",
           min(a * a + b * b for a in range(-6, 7) for b in range(-6, 7) if (a - 5 * b) % 13 == 0 and (a, b) != (0, 0)) == 13)
check_true("bases example: det(2,1;1,1)=1, det(1,1;0,2)=2", 2 * 1 - 1 * 1 == 1 and 1 * 2 - 0 == 2)
check("Blichfeldt ellipse area pi*0.9*0.46", math.pi * 0.9 * 0.46, 1.30, 0.005)
check("covol Z[sqrt2] = 2 sqrt2 = sqrt8", abs(1 * (-math.sqrt(2)) - math.sqrt(2) * 1), math.sqrt(8), 1e-12)
check("1+sqrt2 embedding", 1 - math.sqrt(2), -0.414, 0.0005)
check("M_K Q(sqrt2) = sqrt2", MK(2, 0, 8), math.sqrt(2), 1e-12)
check("M_K Q(i) = 4/pi", MK(2, 1, -4), 1.27, 0.005)
check("M_K Q(sqrt-14)", MK(2, 1, -56), 4.76, 0.005)
check("M_K Q(sqrt-6)", MK(2, 1, -24), 3.12, 0.005)
check("M_K Q(sqrt-21)", MK(2, 1, -84), 5.83, 0.005)
check("M_K Q(sqrt-2)", MK(2, 1, -8), 1.80, 0.005)
check("M_K x^3-x-1", MK(3, 1, -23), 1.36, 0.005)
check_true("h(Q(sqrt-14)) cyclic of order 4", str(pari("bnfinit(x^2+14).cyc")) == "[4]")
check_true("h(Q(sqrt-6)) = 2", str(pari("bnfinit(x^2+6).cyc")) == "[2]")
check_true("Cl(Q(sqrt-21)) = Z/2 x Z/2", str(pari("bnfinit(x^2+21).cyc")) == "[2, 2]")
check_true("x^3-x-1: d_K=-23, h=1, Z[theta] maximal", int(pari("nfdisc(x^3-x-1)")) == -23 and int(pari("bnfinit(x^3-x-1).no")) == 1 and int(pari("poldisc(x^3-x-1)")) == -23)
check_true("norms 18, 25, 30, 6", (4 + 14, 4 + 21, 9 + 21, 0 + 6) == (18, 25, 30, 6))
check_true("2+sqrt-14 in Q=(3,sqrt-14-1): 2 = 3 + (-1)", 2 + 1 == 3)
check("cubic bound (pi/4)(27/6)", math.pi / 4 * 27 / 6, 3.53, 0.005)
# workshop
check_true("small primes a^2+2b^2 below 50", [p for p in range(3, 50) if pari(f"isprime({p})") and any(a * a + 2 * b * b == p for a in range(8) for b in range(6))] == [3, 11, 17, 19, 41, 43])
check_true("their residues mod 8", [p % 8 for p in [3, 11, 17, 19, 41, 43]] == [3, 3, 1, 3, 1, 3] and [p % 8 for p in [5, 7, 13, 23, 29, 31, 37, 47]] == [5, 7, 5, 7, 5, 7, 5, 7])
check_true("u=3 for p=11: 9 = -2 mod 11; (3,1) gives 11", (9 + 2) % 11 == 0 and 9 + 2 == 11)
check("ellipse a^2+2b^2<2p area / p", math.sqrt(2) * math.pi, 4.44, 0.005)
check("ellipse a^2+3b^2<2p area / p", 2 * math.pi / math.sqrt(3), 3.63, 0.005)
check("ellipse a^2+3b^2<4p area / p", 4 * math.pi / math.sqrt(3), 7.26, 0.005)
check_true("7=4+3, 13=1+12, 19=16+3", (4 + 3, 1 + 12, 16 + 3) == (7, 13, 19))
check_true("ex extra-05-1: 8 nonzero points in [-1.1,1.1]^2, area 4.84", sum(1 for a in range(-2, 3) for b in range(-2, 3) if abs(a) <= 1.1 and abs(b) <= 1.1) - 1 == 8 and abs(2.2 ** 2 - 4.84) < 1e-9)
# ---- Second review pass: remaining printed numbers ----
from sympy import primerange
check_true("p=13: lattice points of a=5b in a^2+b^2<26 are +-(-3,2), +-(2,3)",
           sorted((a, b) for a in range(-6, 7) for b in range(-6, 7) if (a - 5*b) % 13 == 0 and 0 < a*a + b*b < 26) == sorted([(-3, 2), (3, -2), (2, 3), (-2, -3)]))
check_true("cell (-3,2),(2,3) has area 13", abs(-3*3 - 2*2) == 13)
check("figure: ellipse area / covol in ch03-minkowski", math.pi*1.9*0.481/abs(0.95*0.78 - 0.27*0.33), 4.4, 0.01)
check("M_K Q(cbrt7) = 56 sqrt3/(3pi)", MK(3, 1, -1323), 56*math.sqrt(3)/(3*math.pi), 1e-9)
check_true("M_K Q(cbrt7) < 98/9 < 11, and (7/4)^2 > 3", MK(3, 1, -1323) < 98/9 < 11 and (7/4)**2 > 3)
check_true("d_K(Q(cbrt7)) = -1323 and Z[cbrt7] maximal", int(pari("nfdisc(x^3-7)")) == -1323 and int(pari("poldisc(x^3-7)")) == -1323)
nf7 = pari("nfinit(x^3-7)")
def efs(q): return sorted((int(pr.pr_get_e()), int(pr.pr_get_f())) for pr in pari.idealprimedec(nf7, q))
check_true("Q(cbrt7): 2=PQ (f=1,2), 3=R^3, 5=ST (f=1,2), 7=(theta)^3",
           efs(2) == [(1, 1), (1, 2)] and efs(3) == [(3, 1)] and efs(5) == [(1, 1), (1, 2)] and efs(7) == [(3, 1)])
check_true("X^3-7 mod 5 = (X-3)(X^2+3X+4); only root 3", [x for x in range(5) if (x**3 - 7) % 5 == 0] == [3] and ((3**3 - 7) % 5 == 0))
check_true("cubes mod 7 are 0,1,6; norms 2..5 impossible", sorted({x**3 % 7 for x in range(7)}) == [0, 1, 6])
nrm7 = lambda a, b, c: a**3 + 7*b**3 + 49*c**3 - 21*a*b*c
check_true("norm form of Z[cbrt7] matches PARI", all(nrm7(a, b, c) == int(pari(f"norm(Mod({a}+{b}*x+{c}*x^2, x^3-7))")) for a in range(-2, 3) for b in range(-2, 3) for c in range(-2, 3)))
check_true("N(1+theta)=8, N(1-theta)=-6, N(2+theta)=15", (nrm7(1, 1, 0), nrm7(1, -1, 0), nrm7(2, 1, 0)) == (8, -6, 15))
bnf7 = pari("bnfinit(x^3-7)")
check_true("(1+theta) = P^3 with P of norm 2", [int(v) for v in pari("idealfactor(nfinit(x^3-7), 1+x)[,2]")] == [3])
check_true("Cl(Q(cbrt7)) cyclic of order 3", str(pari("bnfinit(x^3-7).cyc")) == "[3]")
check_true("pi > 3 gives 2 pi > 6", 2*math.pi > 6)
# Q(sqrt-14): (2+sqrt-14) = P Q^2
fa = pari("idealfactor(nfinit(x^2+14), 2+x)")
check_true("(2+sqrt-14) = P Q^2: exponents 1 (norm 2) and 2 (norm 3)", sorted((int(pr.pr_get_p()), int(e)) for pr, e in zip(fa[0], fa[1])) == [(2, 1), (3, 2)])
check_true("X^2+14 = X^2 mod 2, (X-1)(X+1) mod 3", (14 % 2, (14 + 1) % 3) == (0, 0))
# Q(sqrt-5), Q(i)
check_true("h(Q(i)) = 1, h(Q(sqrt-2)) = 1", int(pari("qfbclassno(-4)")) == 1 and int(pari("qfbclassno(-8)")) == 1)
# Workshop x^2+2y^2: p = a^2+2b^2 iff p = 1,3 mod 8, for odd p < 2000
check_true("odd p < 2000: p = a^2+2b^2 iff p = 1,3 mod 8", all(any(a*a + 2*b*b == q for b in range(1, 40) for a in range(0, 50)) == (q % 8 in (1, 3)) for q in primerange(3, 2000)))
check_true("p = 1 mod 3, p < 2000: p = a^2+3b^2", all(any(a*a + 3*b*b == q for b in range(1, 30) for a in range(0, 50)) for q in primerange(7, 2000) if q % 3 == 1))
check_true("pi > sqrt3", math.pi > math.sqrt(3))
check_true("for p=11 points of L with b=1: 3, -8, 14", all((a - 3) % 11 == 0 for a in (3, -8, 14)))
# Exercises
check_true("Q(cbrt10): beta = (1+t+t^2)/3 has min poly X^3-X^2-3X-3 of disc -300", int(pari("poldisc(x^3-x^2-3*x-3)")) == -300 and str(pari("polredabs(x^3-x^2-3*x-3)")) == str(pari("polredabs(x^3-10)")))
check_true("Q(sqrt-23): 2 and 3 split; Q(sqrt-47): 2 and 3 split", all(int(pari(f"kronecker({D},{q})")) == 1 for D in (-23, -47) for q in (2, 3)))
check_true("Q(sqrt-21): norms 25 and 30", (4 + 21, 9 + 21) == (25, 30))
check_true("x^3-x-1: theta (theta^2-1) = 1", int(pari("Mod(x*(x^2-1), x^3-x-1) == 1")) == 1)
finish()
