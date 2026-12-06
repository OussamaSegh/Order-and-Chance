"""Volume 13, Chapter 7 (cyclotomic fields, Fermat, polynomial Fermat and three cubes): irregular primes below 160 and
their Bernoulli indices, the regular primes below 2000, Sophie Germain primes, cyclotomic discriminants, class
numbers h_p for p <= 23 (PARI), the norm-47 search, the cubic identities, sigma_infinity, local densities, the record
representations of 3, 33 and 42."""
import math
from fractions import Fraction
import sympy
import cypari2
import mpmath
from common import check, check_true, finish
pari = cypari2.Pari()
pari.allocatemem(2 * 10**9)

def irregular_indices(p):
    return [k for k in range(2, p - 2, 2) if sympy.bernoulli(k).p % p == 0]

irr = {p: irregular_indices(p) for p in sympy.primerange(3, 160)}
irr = {p: v for p, v in irr.items() if v}
check_true("irregular primes < 160 and indices",
           irr == {37: [32], 59: [44], 67: [58], 101: [68], 103: [24], 131: [22], 149: [130], 157: [62, 110]})
check_true("irregular primes < 100 are 37, 59, 67", [p for p in irr if p < 100] == [37, 59, 67])
# regular primes among the odd primes below 2000 (Bernoulli numerators, in PARI)
cnt = pari('(N)->my(c=0,t=0);forprime(p=3,N,t++;my(r=1);forstep(k=2,p-3,2,if(numerator(bernfrac(k))%p==0,r=0;break));c+=r);[c,t]')(2000)
check_true("181 of the 302 odd primes below 2000 are regular", [int(cnt[0]), int(cnt[1])] == [181, 302])
check("e^{-1/2}", math.exp(-0.5), 0.61, 0.005)
check_true("Sophie Germain list 3,5,11,23,29,41", all(sympy.isprime(2 * p + 1) for p in [3, 5, 11, 23, 29, 41])
           and [p for p in sympy.primerange(3, 42) if sympy.isprime(2 * p + 1)] == [3, 5, 11, 23, 29, 41])
check_true("disc Q(zeta_8) = disc(X^4+1) = 256", int(pari("nfdisc(polcyclo(8))")) == 256 == int(pari("poldisc(x^4+1)")))
check_true("disc Q(zeta_12) = 144 = d(Q(i))^2 d(Q(sqrt-3))^2", int(pari("nfdisc(polcyclo(12))")) == 144 == (-4)**2 * (-3)**2)
for p in [3, 5, 7, 11, 13, 17, 19]:
    check_true(f"h(Q(zeta_{p})) = 1", int(pari(f"bnfinit(polcyclo({p}),1).no")) == 1)
check_true("h(Q(zeta_23)) = 3", int(pari("bnfinit(polcyclo(23),1).no")) == 3)
check_true("47 splits completely in Q(zeta_23): 47 = 1 mod 23", 47 % 23 == 1)
check_true("no a^2+23b^2 = 188", not any(a * a + 23 * b * b == 188 for a in range(0, 14) for b in range(0, 3)))
# Mason, polynomial Fermat
t = sympy.symbols('t')
check_true("(2t)^2+(t^2-1)^2=(t^2+1)^2", sympy.expand((2*t)**2 + (t**2 - 1)**2 - (t**2 + 1)**2) == 0)
check_true("(t+1)^p = t^p+1 mod p, p=5,7", all(sympy.Poly((t + 1)**p - t**p - 1, t, modulus=p).is_zero for p in [5, 7]))
# three cubes
for tt in range(-20, 21):
    assert (1 + 6*tt**3)**3 + (1 - 6*tt**3)**3 + (-6*tt**2)**3 == 2
    assert (9*tt**4)**3 + (3*tt - 9*tt**4)**3 + (1 - 9*tt**3)**3 == 1
check_true("Verebrusov and Mahler identities (t in [-20,20], symbolic)",
           sympy.expand((1 + 6*t**3)**3 + (1 - 6*t**3)**3 + (-6*t**2)**3) == 2
           and sympy.expand((9*t**4)**3 + (3*t - 9*t**4)**3 + (1 - 9*t**3)**3) == 1)
check_true("cubes mod 9 are 0, +-1", sorted({x**3 % 9 for x in range(9)}) == [0, 1, 8])
check_true("4^3+4^3-5^3 = 3; 7^3-5^3-6^3 = 2; 7^3+10^3-11^3 = 12", 64 + 64 - 125 == 3 and 343 - 125 - 216 == 2 and 343 + 1000 - 1331 == 12)
R = range(-3, 4)
small = {n for n in range(1, 21) if any(x**3 + y**3 + z**3 == n for x in R for y in R for z in R)}
check_true("n<=20 not +-4 mod 9 and not reachable with |x|<=3: only 12",
           [n for n in range(1, 21) if n % 9 not in (4, 5) and n not in small] == [12])
check_true("excluded n<=20: 4,5,13,14", [n for n in range(1, 21) if n % 9 in (4, 5)] == [4, 5, 13, 14])
check_true("x^3+y^3+z^3=1 mod 5 has 25 solutions",
           sum(1 for x in range(5) for y in range(5) for z in range(5) if (x**3 + y**3 + z**3 - 1) % 5 == 0) == 25)
for p in [2, 5, 11]:
    for k in [1, 2]:
        q = p**k
        cubes = [x**3 % q for x in range(q)]
        from collections import Counter
        c = Counter(cubes)
        cnt = sum(c[a] * c[b] * c[(7 - a - b) % q] for a in c for b in c)
        check_true(f"sigma_{p}(7) ratio at k={k} equals 1", cnt == q**2)
s_int = 4 * mpmath.quad(lambda x: (x**3 + 1)**(-mpmath.mpf(2) / 3), [1, mpmath.inf])
s_gam = 2 * mpmath.gamma(mpmath.mpf(1) / 3)**2 / (3 * mpmath.gamma(mpmath.mpf(2) / 3))
check("4 int_1^inf (t^3+1)^(-2/3) = 2Gamma(1/3)^2/(3Gamma(2/3))", float(s_int), float(s_gam), 1e-9)
check("sigma_infinity", float(s_gam), 3.533, 0.0005)
a, b, c = 569936821221962380720, -569936821113563493509, -472715493453327032
check_true("Booker-Sutherland third representation of 3 (21-digit coordinates)", a**3 + b**3 + c**3 == 3 and len(str(a)) == 21)
a, b, c = 8866128975287528, -8778405442862239, -2736111468807040
check_true("Booker's 33 (16-digit cubes)", a**3 + b**3 + c**3 == 33 and len(str(a)) == 16 and len(str(-b)) == 16 and len(str(-c)) == 16)
a, b, c = -80538738812075974, 80435758145817515, 12602123297335631
check_true("Booker-Sutherland 42", a**3 + b**3 + c**3 == 42)

# ---- numbers added in the Volume 1-style rewrite ----
import cmath
z7 = cmath.exp(2j * math.pi / 7); z5 = cmath.exp(2j * math.pi / 5)
check_true("phi(20)=phi(15)=8 > 4: Q(zeta_5) has 10 roots of unity", sympy.totient(20) == 8 and sympy.totient(15) == 8)
check("(1+z+z^2)(1+z^2+z^3+z^5+z^6)=1 in Q(zeta_7)", abs((1 + z7 + z7**2) * (1 + z7**2 + z7**3 + z7**5 + z7**6)), 1.0, 1e-12)
X = sympy.symbols('X')
check_true("Phi_5(X+1) = X^4+5X^3+10X^2+10X+5, disc Phi_5 = 125",
           sympy.expand(sympy.cyclotomic_poly(5, X + 1)) == X**4 + 5*X**3 + 10*X**2 + 10*X + 5
           and sympy.discriminant(sympy.cyclotomic_poly(5, X), X) == 125)
check_true("Phi_7(X+1) coefficients binom(7,k); disc Q(zeta_7) = -16807 = -7^5",
           sympy.Poly(sympy.cyclotomic_poly(7, X + 1), X).all_coeffs() == [1, 7, 21, 35, 35, 21, 7]
           and int(pari("nfdisc(polcyclo(7))")) == -16807 == -7**5)
check_true("disc Q(zeta_9) = -3^9 from the prime-power formula", int(pari("nfdisc(polcyclo(9))")) == -3**9)
g5 = z5 - z5**2 - z5**3 + z5**4
check("Gauss sum p=5 equals sqrt 5", g5.real, math.sqrt(5), 1e-12)
check("1+2z5+2z5^4 = sqrt5", (1 + 2*z5 + 2*z5**4).real, math.sqrt(5), 1e-12)
g7 = sum(sympy.legendre_symbol(a, 7) * z7**a for a in range(1, 7))
check("Gauss sum p=7 ends at i sqrt7", abs(g7 - 1j * math.sqrt(7)), 0.0, 1e-12)
check_true("QR p=7: -7 square mod 11, (11/7)=1; -7 nonsquare mod 5, (5/7)=-1",
           sympy.legendre_symbol(-7 % 11, 11) == 1 and sympy.legendre_symbol(11, 7) == 1
           and sympy.legendre_symbol(-7 % 5, 5) == -1 and sympy.legendre_symbol(5, 7) == -1)
check("1+zeta_5 = zeta^3 * (-phi)", abs((1 + z5) - z5**3 * (-(1 + math.sqrt(5)) / 2)), 0.0, 1e-12)
check("1+zeta_7 = zeta^4 (zeta^3+zeta^4), and zeta^3+zeta^4 = -2cos(pi/7)",
      abs((1 + z7) - z7**4 * (z7**3 + z7**4)) + abs((z7**3 + z7**4).real + 2 * math.cos(math.pi / 7)), 0.0, 1e-12)
check("chords 2sin(pi a/7)", 2 * math.sin(math.pi / 7), 0.868, 0.0005)
check("xi_2 = 1.802, xi_3 = 2.247", math.sin(2*math.pi/7) / math.sin(math.pi/7) + math.sin(3*math.pi/7) / math.sin(math.pi/7), 1.802 + 2.247, 0.001)
exp100 = sum(1 - (1 - 1/p)**((p - 3) / 2) for p in sympy.primerange(3, 100))
exp2000 = sum(1 - (1 - 1/p)**((p - 3) / 2) for p in sympy.primerange(3, 2000))
check("Siegel: expected irregular primes below 100 about 8", exp100, 8.2, 0.1)
check("Siegel: expected irregular primes below 2000 about 117", exp2000, 117.2, 0.1)
check_true("24 odd primes below 100, 21 regular", len(list(sympy.primerange(3, 100))) == 24)
check_true("(1+z)^5 = 2 mod 5 in Z[zeta_5]: binomials 5,10,10,5", all(sympy.binomial(5, k) % 5 == 0 for k in range(1, 5)))
check_true("Mason example: t^2+(2t+1)=(t+1)^2, W=-2t(t+1)",
           sympy.expand(t**2 + 2*t + 1 - (t + 1)**2) == 0 and sympy.expand(t**2 * 2 - 2*t*(2*t + 1) + 2*t*(t + 1)) == 0)
check_true("cube table mod 9", [x**3 % 9 for x in range(9)] == [0, 1, 8, 0, 1, 8, 0, 1, 8])
for n_, want in [(1, 90), (2, 27)]:
    cnt7 = sum(1 for x in range(7) for y in range(7) for w in range(7) if (x**3 + y**3 + w**3 - n_) % 7 == 0)
    check_true(f"x^3+y^3+z^3={n_} mod 7 has {want} solutions", cnt7 == want)
check_true("7(90/49-1)=41/7 and 7(27/49-1)=-22/7", Fraction(7) * (Fraction(90, 49) - 1) == Fraction(41, 7) and Fraction(7) * (Fraction(27, 49) - 1) == Fraction(-22, 7))
def useful(m, q):
    P = {pow(a, m, q) for a in range(1, q)}
    return not any((a + b) % q in P for a in P for b in P)
check_true("useful primes for cubes below 2000: 2, 7, 13", [q for q in sympy.primerange(2, 2000) if useful(3, q)] == [2, 7, 13])
check_true("useful primes for fifth powers below 2000: 11, 41, 71, 101", [q for q in sympy.primerange(3, 2000) if useful(5, q)] == [11, 41, 71, 101])
check_true("cubic classes mod 13", sorted({pow(a, 3, 13) for a in range(1, 13)}) == [1, 5, 8, 12]
           and sorted(2 * c % 13 for c in [1, 5, 8, 12]) == [2, 3, 10, 11] and sorted(4 * c % 13 for c in [1, 5, 8, 12]) == [4, 6, 7, 9])
check_true("1+4^3 = 2^3 mod 19; 1+5^5 = 3^5 mod 31; 5^5 = 31*100+25; 3^5 = 31*7+26",
           (1 + 64 - 8) % 19 == 0 and (1 + 5**5 - 3**5) % 31 == 0 and 5**5 == 31*100 + 25 and 3**5 == 31*7 + 26)
# R(3,3,3) <= 17: the pigeonhole steps of the workshop
check_true("pigeonhole: 16 edges, 3 colours -> 6; 5 edges, 2 colours -> 3", -(-16 // 3) == 6 and -(-5 // 2) == 3)
# ---- second review pass ----
th = 2 * math.cos(2 * math.pi / 7)
xi2 = math.sin(2 * math.pi / 7) / math.sin(math.pi / 7); xi3 = math.sin(3 * math.pi / 7) / math.sin(math.pi / 7)
check("xi_3 = 1 + theta (theta = 2cos(2pi/7))", xi3, 1 + th, 1e-12)
check("xi_2 = (1 + theta)/theta", xi2, (1 + th) / th, 1e-12)
check_true("zeta^5+3zeta^2 = 4 mod lambda", 1 + 3 == 4)
# regular share: near e^{-1/2} around N = 900, then wanders
irr2000 = pari('(N)->my(v=List());forprime(p=3,N,forstep(k=2,p-3,2,if(numerator(bernfrac(k))%p==0,listput(v,p);break)));Vec(v)')(2000)
irr2000 = set(int(q) for q in irr2000)
odd = list(sympy.primerange(3, 2001))
share = lambda N: sum(1 for q in odd if q <= N and q not in irr2000) / sum(1 for q in odd if q <= N)
check("regular share at N=900 (near e^{-1/2})", share(900), 0.601, 0.001)
check_true("regular share stays within 0.04 of e^{-1/2} for 800 <= N <= 2000",
           all(abs(share(N) - math.exp(-0.5)) < 0.04 for N in range(800, 2001, 10)))
# p(sigma_p(n)-1) close to 6 (n a cube) or -3 (not) for small p = 1 mod 3
from collections import Counter
for q in [7, 13, 19, 31]:
    cq = Counter(pow(x, 3, q) for x in range(q))
    devs = {round((sum(cq[a] * cq[b] * cq[(n - a - b) % q] for a in cq for b in cq) - q * q) / q, 6) for n in range(1, q)}
    check_true(f"p={q}: p(sigma_p(n)-1) takes two values, near 6 and near -3", len(devs) == 2
               and abs(max(devs) - 6) < 0.5 and abs(min(devs) + 3) < 0.5)
# exercise: A^k+B^l=C^m
check_true("1/k+1/l+1/m for (3,3,3),(2,4,4),(2,3,6),(2,3,7),(2,3,5): 1,1,1,41/42,31/30",
           [Fraction(1, a) + Fraction(1, b) + Fraction(1, c) for a, b, c in [(3, 3, 3), (2, 4, 4), (2, 3, 6), (2, 3, 7), (2, 3, 5)]]
           == [1, 1, 1, Fraction(41, 42), Fraction(31, 30)])
kf = t * (t**10 + 11 * t**5 - 1)
kH = -(t**20 + 1) + 228 * (t**15 - t**5) - 494 * t**10
kT = t**30 + 1 + 522 * (t**25 - t**5) - 10005 * (t**20 + t**10)
check_true("Klein: T^2 + H^3 = 1728 f^5, pairwise coprime",
           sympy.expand(kT**2 + kH**3 - 1728 * kf**5) == 0
           and sympy.gcd(kf, kH) == 1 and sympy.gcd(kH, kT) == 1 and sympy.gcd(kf, kT) == 1)
check_true("Booker-Sutherland 3: coordinates of 21, 21 and 18 digits",
           [len(str(abs(v))) for v in (569936821221962380720, -569936821113563493509, -472715493453327032)] == [21, 21, 18])
finish()
