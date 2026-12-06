"""Volume 13, Chapter 6 (units): Pell for 61, regulators of Q(sqrt2), Q(sqrt61), Q(cbrt2) and the cyclic cubic of
conductor 7 (PARI), Artin's bound for Q(cbrt2), the powers of 1+cbrt2+cbrt4 in Exercise thue."""
import math
import cypari2
from fractions import Fraction as F
from common import check, check_true, finish
pari = cypari2.Pari()
check_true("1766319049^2 - 61*226153980^2 = 1", 1766319049**2 - 61 * 226153980**2 == 1)
e = (F(39, 2), F(5, 2))
mul = lambda a, b: (a[0]*b[0] + 61*a[1]*b[1], a[0]*b[1] + a[1]*b[0])
e3 = mul(mul(e, e), e); e6 = mul(e3, e3)
check_true("eps^3 = 29718 + 3805 sqrt61", e3 == (29718, 3805))
check_true("eps^6 = 1766319049 + 226153980 sqrt61", e6 == (1766319049, 226153980))
check_true("N(eps) = -1", e[0]**2 - 61*e[1]**2 == -1)
check("fundamental unit of Q(sqrt61): PARI regulator = log eps", float(pari("quadregulator(61)")), math.log((39 + 5 * 61**0.5) / 2), 1e-12)
check("R(Q(sqrt2))", math.log(1 + 2**0.5), 0.881, 0.0005)
check("R(Q(sqrt61))", math.log((39 + 5 * 61**0.5) / 2), 3.664, 0.0005)
check("R(Q(cbrt2)) = log(1+cbrt2+cbrt4)", math.log(1 + 2**(1/3) + 4**(1/3)), 1.3474, 0.00006)
check("PARI regulator Q(cbrt2)", float(pari("bnfinit(x^3-2).reg")), 1.3474, 0.0001)
check("eps(cbrt2) = 3.847", 1 + 2**(1/3) + 4**(1/3), 3.847, 0.0005)
check("Artin: eta > 2.63", ((108 - 35) / 4) ** (1/3), 2.63, 0.005)
check_true("eta^2 > 6.9 > eps", 2.633**2 > 6.9 > 3.847)
R7 = float(pari("bnfinit(x^3+x^2-2*x-1).reg"))
check("regulator cyclic cubic conductor 7", R7, 0.5255, 0.00006)
check("sqrt3 * R = 0.910", 3**0.5 * R7, 0.910, 0.0005)
t = 2 * math.cos(2 * math.pi / 7); t2 = 2 * math.cos(4 * math.pi / 7)
det = math.log(abs(t)) * math.log(abs(1 + t2)) - math.log(abs(t2)) * math.log(abs(1 + t))
check("determinant in Exercise cyclic7", abs(det), 0.5255, 0.00006)
check("theta, theta2, theta3", t, 1.2470, 0.00005); check("theta2", t2, -0.4450, 0.00005); check("theta3", 2*math.cos(6*math.pi/7), -1.8019, 0.00005)
# Thue powers in Z[cbrt2]
def m3(a, b):  # (a0,a1,a2)*(b0,b1,b2), t^3 = 2
    c = [0]*5
    for i in range(3):
        for j in range(3): c[i+j] += a[i]*b[j]
    return (c[0] + 2*c[3], c[1] + 2*c[4], c[2])
E = (1, 1, 1); Ei = (-1, 1, 0)
check_true("eps * eps^-1 = 1", m3(E, Ei) == (1, 0, 0))
check_true("eps^2 = 5+4t+3t^2", m3(E, E) == (5, 4, 3))
check_true("eps^3 = 19+15t+12t^2", m3(m3(E, E), E) == (19, 15, 12))
check_true("eps^-2 = 1-2t+t^2", m3(Ei, Ei) == (1, -2, 1))
check_true("eps^-3 = 1+3t-3t^2", m3(m3(Ei, Ei), Ei) == (1, 3, -3))
check_true("x^3-2y^3=1: only (1,0),(-1,-1) for |x|,|y|<=1000", sorted((x, y) for x in range(-1000, 1001) for y in [round(((x**3 - 1) / 2) ** (1/3)) if x**3 >= 1 else -round(((1 - x**3) / 2) ** (1/3))] if x**3 - 2*y**3 == 1) == [(-1, -1), (1, 0)])
# Exercise unitbound: d = a^2+4, a odd -> equality; R >= 1/2 log d - 10/(3d)
for d in [5, 8, 12, 13, 17, 21, 24, 28, 29, 33, 37, 40, 41, 44, 53, 56, 57, 60, 61, 65, 69, 73, 76, 77, 85, 88, 89, 92, 93, 97]:
    R = float(pari(f"quadregulator({d})"))
    check_true(f"d={d}: R={R:.4f} >= bound", R >= 0.5 * math.log(d) - 10 / (3 * d) - 1e-12)
# ---- numbers printed in the Volume 1-style rewrite (second review) ----
import cmath
from sympy import symbols, Poly, discriminant, expand, sqrt as ssqrt, cbrt as scbrt, nsimplify
X = symbols("X")
c2 = 2 ** (1 / 3); w = cmath.exp(2j * math.pi / 3)
check("cbrt2 = 1.260", c2, 1.260, 5e-4)
hep = [2 * math.cos(2 * math.pi * k / 7) for k in (1, 2, 3)]
check_true("heptagon roots 1.247, -0.445, -1.802", all(abs(a - b) < 5e-4 for a, b in zip(hep, [1.247, -0.445, -1.802])))
check_true("signatures: X^3-2 (1,1), heptagon (3,0), Phi_5 (0,2)", [int(pari(f"polsturm({g})")) for g in ("x^3-2", "x^3+x^2-2*x-1", "x^4+x^3+x^2+x+1")] == [1, 3, 0])
u1 = c2 - 1; ut = abs(w * c2 - 1)
check("sigma1(cbrt2-1) = 0.2599", u1, 0.2599, 5e-5)
check("|tau(u)|^2 = 3.8473", ut ** 2, 3.8473, 5e-5)
check("|tau(u)|^2 = cbrt4+cbrt2+1", ut ** 2, c2 * c2 + c2 + 1, 1e-12)
check("log sigma1(u) = -1.3474", math.log(u1), -1.3474, 5e-5)
check("log|tau(u)| = 0.6737", math.log(ut), 0.6737, 5e-5)
check("log sigma1 + 2 log|tau| = 0", math.log(u1) + 2 * math.log(ut), 0, 1e-12)
check("log(1+sqrt2) = 0.881; 1-sqrt2 = -0.414", math.log(1 + 2 ** 0.5) + abs(1 - 2 ** 0.5), 0.881 + 0.414, 1e-3)
check_true("(3+4i)/5 has min poly X^2 - 6/5 X + 1", abs(((3 + 4j) / 5) ** 2 - 1.2 * (3 + 4j) / 5 + 1) < 1e-12)
s2 = 2 ** 0.5
check_true("(sqrt2-1)^k = 0.414, 0.172, 0.071; (sqrt2-1)^2 = 3-2sqrt2, ^3 = 5sqrt2-7", all(abs(a - b) < 5e-4 for a, b in zip([(s2 - 1), (s2 - 1) ** 2, (s2 - 1) ** 3], [0.414, 0.172, 0.071])) and abs((s2 - 1) ** 3 - (5 * s2 - 7)) < 1e-12 and abs((s2 - 1) ** 2 - (3 - 2 * s2)) < 1e-12)
# the Z[sqrt3] staircase
s3 = 3 ** 0.5; B = 12 ** 0.5
check("B = 2 sqrt3 = 3.464", B, 3.464, 5e-4)
check("sqrt B = 1.861", B ** 0.5, 1.861, 5e-4)
check_true("(-12+7sqrt3)/sqrt3 = 7-4sqrt3 = (2-sqrt3)^2, norm 1", abs((-12 + 7 * s3) / s3 - (7 - 4 * s3)) < 1e-12 and abs((2 - s3) ** 2 - (7 - 4 * s3)) < 1e-12 and 49 - 48 == 1)
walk = [(0, 1), (-1, 1), (2, -1), (-12, 7), (-19, 11), (26, -15)]  # a + b sqrt3
conj = [(a + b * s3, a - b * s3) for a, b in walk]
norms = [a * a - 3 * b * b for a, b in walk]
check_true("walk norms -3,-2,1,-3,-2,1", norms == [-3, -2, 1, -3, -2, 1])
c1s = [B ** 0.5] + [abs(conj[m][0]) / 2 for m in range(5)]
check_true("box widths 1.861, 0.866, 0.366, 0.134", all(abs(a - b) < 5e-4 for a, b in zip(c1s, [1.861, 0.866, 0.366, 0.134])))
check_true("box heights 4, 9.46, 25.9", all(abs(B / c1s[i] - h) < 0.05 for i, h in [(1, 4), (2, 9.46), (3, 25.9)]))
check_true("each alpha_m lies in box m", all(abs(conj[m][0]) <= c1s[m] + 1e-12 and abs(conj[m][1]) <= B / c1s[m] + 1e-12 for m in range(6)))
check_true("conjugates 1.732; 0.732, -2.732; 0.268, 3.732; 0.124, -24.12", all(abs(a - b) < 6e-3 for a, b in zip([conj[0][0], conj[1][0], conj[1][1], conj[2][0], conj[2][1], conj[3][0], conj[3][1]], [1.732, 0.732, -2.732, 0.268, 3.732, 0.124, -24.12])))
check("7-4sqrt3 = 0.072", 7 - 4 * s3, 0.072, 5e-4)
fig = [(0.549, 0.549), (-0.312, 1.005), (-1.317, 1.317), (-2.084, 3.183), (-2.945, 3.639), (-3.951, 3.951)]
check_true("staircase figure coordinates", all(abs(math.log(abs(x)) - fx) < 2e-3 and abs(math.log(abs(y)) - fy) < 2e-3 for (x, y), (fx, fy) in zip(conj, fig)))
# heptagon field
l = lambda vals: [math.log(abs(v)) for v in vals]
lu1 = l([1 + t for t in hep]); lu2 = l([1 / t for t in hep]); lth = l(hep)
check_true("l(1+theta) = (0.810,-0.589,-0.221), l(theta^-1) = (-0.221,0.810,-0.589)", all(abs(a - b) < 5e-4 for a, b in zip(lu1 + lu2, [0.810, -0.589, -0.221, -0.221, 0.810, -0.589])))
check("det A = 0.810^2 - 0.589*0.221 = 0.526 (rounded entries)", 0.810 ** 2 - 0.589 * 0.221, 0.526, 5e-4)
check("det A = 0.5255 (full precision)", lu1[0] * lu2[1] - lu1[1] * lu2[0], 0.5255, 5e-5)
check_true("l(theta) = (0.2207,-0.8096,0.5889)", all(abs(a - b) < 5e-5 for a, b in zip(lth, [0.2207, -0.8096, 0.5889])))
m3s = [lth[0] * lu1[1] - lth[1] * lu1[0], lth[1] * lu1[2] - lth[2] * lu1[1], lth[0] * lu1[2] - lth[2] * lu1[0]]
check_true("three minors 0.5255, 0.5255, -0.5255", all(abs(a - b) < 5e-5 for a, b in zip(m3s, [0.5255, 0.5255, -0.5255])))
L2 = sum(x * x for x in lth)
check_true("hexagonal: equal lengths 1.0253, dot 0.5255 = L^2/2", abs(L2 - sum(x * x for x in lu1)) < 1e-12 and abs(L2 ** 0.5 - 1.0253) < 5e-4 and abs(sum(a * b for a, b in zip(lth, lu1)) - L2 / 2) < 1e-9)
check("hexagonal cell area 0.910", 3 ** 0.5 / 2 * L2, 0.910, 5e-4)
check_true("third root of heptagon poly is 1-theta-theta^2; N(theta)=1, N(1+theta)=-1", abs(1 - hep[0] - hep[0] ** 2 - hep[2]) < 1e-12 and abs(hep[0] * hep[1] * hep[2] - 1) < 1e-12 and abs((1 + hep[0]) * (1 + hep[1]) * (1 + hep[2]) + 1) < 1e-12)
check_true("cyclic shift: sigma_k(theta)^2-2 = sigma_{k+1}(theta)", all(abs(hep[k] ** 2 - 2 - hep[(k + 1) % 3]) < 1e-12 for k in range(3)))
# Artin-type bound: E < x^2 + 8.6 (sampled), 7 + 8/(3 sqrt3) < 8.6
check_true("7 + 8/(3 sqrt3) = 8.54 < 8.6", 7 + 8 / (3 * 3 ** 0.5) < 8.6)
import random
random.seed(1)
ok = True
for _ in range(20000):
    x = 1 + random.random() * 50; ph = random.random() * math.pi
    E = math.sin(ph) ** 2 * (x + 1 / x - 2 * math.cos(ph)) ** 2
    ok &= E < x * x + 8.6
check_true("E < x^2 + 8.6 on 20000 samples", ok)
check_true("cbrt2: 4 eta^3 > 73, eta > 2.63, sqrt(eps) < 1.97", (73 / 4) ** (1 / 3) > 2.63 and (1 + c2 + c2 * c2) ** 0.5 < 1.97)
# workshop: Z[cbrt3]
t3 = 3 ** (1 / 3)
N3 = lambda a, b, c: a**3 + 3*b**3 + 9*c**3 - 9*a*b*c
check_true("d_K(Q(cbrt3)) = -243, O_K = Z[t]", int(pari.nfdisc("x^3-3")) == -243 and str(pari.nfbasis("x^3-3")) == "[1, x, x^2]")
check_true("N(t-1) = 2, N(2+t+t^2) = 2, N(4+3t+2t^2) = 1", N3(-1, 1, 0) == 2 and N3(2, 1, 1) == 2 and N3(4, 3, 2) == 1)
check_true("no a^3+3b^3 = +-1 with b = +-1, +-2", all(round(abs(v) ** (1 / 3)) ** 3 != abs(v) for b in (1, -1, 2, -2) for e in (1, -1) for v in [e - 3 * b ** 3]))
check_true("(t-1)(4+3t+2t^2) = 2+t+t^2", abs((t3 - 1) * (4 + 3 * t3 + 2 * t3 ** 2) - (2 + t3 + t3 ** 2)) < 1e-12)
e3 = 4 + 3 * t3 + 2 * t3 * t3
check("eps(cbrt3) = 12.487", e3, 12.487, 5e-4)
check("inverse t^2-2 = 0.080", t3 * t3 - 2, 0.080, 5e-4)
check_true("(t^2-2) eps = 1", abs((t3 * t3 - 2) * e3 - 1) < 1e-12)
check_true("eta^3 > 52, eta > 3.73, eta^2 > 13.9", (243 - 35) / 4 == 52 and 52 ** (1 / 3) > 3.73 and 3.73 ** 2 > 13.9)
check("R(Q(cbrt3)) = 2.5247", math.log(e3), 2.5247, 5e-5)
check("PARI regulator Q(cbrt3)", float(pari("bnfinit(x^3-3).reg")), 2.5247, 5e-5)
check_true("eps^(1/2) = 3.53, eps^(1/3) = 2.32, eps^2 = 155.9", abs(e3 ** 0.5 - 3.53) < 5e-3 and abs(e3 ** (1 / 3) - 2.32) < 5e-3 and abs(e3 ** 2 - 155.9) < 0.05)
check_true("X^3-3 = (X+1)(X^2+X+1) mod 2", str(pari("lift(factormod(x^3-3,2))")) == "[x + 1, 1; x^2 + x + 1, 1]")
# mission: Z[cbrt7]
s7 = 7 ** (1 / 3); e7 = 4 + 2 * s7 + s7 * s7
check_true("d_K(Q(cbrt7)) = -1323, O_K = Z[s], disc X^3-7 = -1323", int(pari.nfdisc("x^3-7")) == -1323 and str(pari.nfbasis("x^3-7")) == "[1, x, x^2]" and discriminant(X**3 - 7, X) == -1323)
check_true("(X+1)^3-7 = X^3+3X^2+3X-6", expand((X + 1)**3 - 7) == X**3 + 3*X**2 + 3*X - 6)
check("eps(cbrt7) = 11.485", e7, 11.485, 5e-4)
check_true("(2-s)(4+2s+s^2) = 1", abs((2 - s7) * e7 - 1) < 1e-12)
check_true("1288/4 = 322, cbrt322 > 6.85, 6.85^2 > 46.9", (1323 - 35) / 4 == 322 and 322 ** (1 / 3) > 6.85 and 6.85 ** 2 > 46.9)
check("R(Q(cbrt7)) = 2.4411", math.log(e7), 2.4411, 5e-5)
check("PARI regulator Q(cbrt7)", float(pari("bnfinit(x^3-7).reg")), 2.4411, 5e-5)
# bridge: Z[zeta5]
z5 = cmath.exp(2j * math.pi / 5)
check("1 + zeta5 + zeta5^4 = golden ratio", abs(1 + z5 + z5 ** 4 - (1 + 5 ** 0.5) / 2), 0, 1e-12)
check_true("unit rank of Q(zeta_p) is (p-3)/2", all(int(pari(f"polsturm(polcyclo({p}))")) == 0 for p in (5, 7, 11, 13)))
# exercises
lg = math.log(1 + 2 ** 0.5)
check_true("countbox: 5 log(1+sqrt2) = 4.41 <= 5 < 5.29; 22 units", 5 * lg < 5 < 6 * lg and abs(5 * lg - 4.41) < 5e-3 and abs(6 * lg - 5.29) < 5e-3 and 2 * 11 == 22)
sig = {"x^3-5": (1, 1), "x^4-2": (2, 1), "x^4-10*x^2+1": (4, 0), "polcyclo(7)": (0, 3), "x^3-x-1": (1, 1)}
mu = {"x^3-5": 2, "x^4-2": 2, "x^4-10*x^2+1": 2, "polcyclo(7)": 14, "x^3-x-1": 2}
for f_, (r1_, r2_) in sig.items():
    check_true(f"signature of {f_}", [int(v) for v in pari(f"nfinit({f_}).sign")] == [r1_, r2_])
    check_true(f"roots of unity in {f_}: {mu[f_]}", int(pari(f"nfrootsof1(nfinit({f_}))[1]")) == mu[f_])
check_true("phi(28) = phi(42) = 12", int(pari("eulerphi(28)")) == 12 and int(pari("eulerphi(42)")) == 12)
check_true("N((39+5sqrt61)/2) = (1521-1525)/4 = -1", (39 ** 2 - 61 * 25) == -4)

finish()
