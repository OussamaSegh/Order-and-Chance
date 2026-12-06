"""Volume 13, Chapter 3 (number fields): discriminants of the polynomials and fields in the text and exercises,
the minimal polynomial of sqrt2 + cbrt2, the units of Z[cbrt2], Davenport-Heilbronn's constant."""
from sympy import symbols, discriminant, minimal_polynomial, sqrt, cbrt, Poly, isprime, factorint, Rational, zeta, N, cos, pi, expand, Matrix
from common import check, check_true, finish
X = symbols("X")
d = lambda f: discriminant(f, X)
check_true("disc X^3-2 = -108", d(X**3 - 2) == -108)
check_true("disc X^3-X-1 = -23", d(X**3 - X - 1) == -23)
check_true("disc X^3-3X+1 = 81", d(X**3 - 3*X + 1) == 81)
check_true("disc X^3+X+1 = -31", d(X**3 + X + 1) == -31)
check_true("disc X^3-10 = -2700", d(X**3 - 10) == -2700)
check_true("disc Dedekind cubic = -2012 = -4*503, 503 prime", d(X**3 - X**2 - 2*X - 8) == -2012 and isprime(503))
check_true("disc X^4-10X^2+1 = 147456 = 2304*64", d(X**4 - 10*X**2 + 1) == 147456 == 2304 * 64)
check_true("2304 = 2^8 3^2", factorint(2304) == {2: 8, 3: 2})
check_true("min poly sqrt2+cbrt2", minimal_polynomial(sqrt(2) + cbrt(2), X) == X**6 - 6*X**4 - 4*X**3 + 12*X**2 - 24*X - 4)
check_true("min poly of beta=(1+t+t^2)/3, t^3=10", minimal_polynomial((1 + cbrt(10) + cbrt(10)**2) / 3, X) == X**3 - X**2 - 3*X - 3)
check_true("min poly sqrt2+sqrt3", minimal_polynomial(sqrt(2) + sqrt(3), X) == X**4 - 10*X**2 + 1)
check_true("min poly 2cos(2pi/9)", minimal_polynomial(2 * cos(2 * pi / 9), X) == X**3 - 3*X + 1)
a, b, c = symbols("a b c")
M = Matrix([[a, 2*c, 2*b], [b, a, 2*c], [c, b, a]])
check_true("norm form of Q(cbrt2)", expand(M.det() - (a**3 + 2*b**3 + 4*c**3 - 6*a*b*c)) == 0)
nf = lambda a, b, c: a**3 + 2*b**3 + 4*c**3 - 6*a*b*c
check_true("(cbrt2-1)^3 = 1+3t-3t^2 has norm 1", nf(1, 3, -3) == 1 and nf(-1, 1, 0) == 1)
check("|cbrt2 - 1| = 0.26", float(2 ** (1 / 3) - 1), 0.26, 0.005)
q = [D for D in range(-15, 25) if D not in (0, 1) and (D % 4 == 1 and all(D % (p*p) for p in (3, 5, 7)) or D % 4 == 0 and (D // 4) % 4 in (2, 3) and all((D // 4) % (p*p) for p in (3, 5)))]
check_true(f"quadratic discriminants {q}", [x for x in q if x > 0][:7] == [5, 8, 12, 13, 17, 21, 24] and sorted([x for x in q if x < 0], reverse=True)[:6] == [-3, -4, -7, -8, -11, -15])
check("Davenport-Heilbronn 1/12+1/4 = 1/3", 1/12 + 1/4, 1/3, 1e-15)
# cbrt(m) index: squarefree m = +-1 mod 9 -> beta = (1 + m t + t^2)/3 type integral; check disc of field via sympy for a few
from sympy.polys.numberfields import round_two
from sympy import QQ
for m in [2, 3, 5, 6, 7, 10, 11, 17, 19, 26, 28]:
    if any(m % (p*p) == 0 for p in (2, 3, 5)): continue
    ZK, dK = round_two(Poly(X**3 - m, X, domain=QQ))
    idx2 = d(X**3 - m) // dK
    check_true(f"m={m}: index^2 = {idx2}, expected {'9' if m % 9 in (1, 8) else '1'}", idx2 == (9 if m % 9 in (1, 8) else 1))
ZK, dK = round_two(Poly(X**3 - X**2 - 2*X - 8, X, domain=QQ)); check_true("Dedekind field d_K = -503", dK == -503)
ZK, dK = round_two(Poly(X**4 - 10*X**2 + 1, X, domain=QQ)); check_true("Q(sqrt2,sqrt3) d_K = 2304", dK == 2304)

# ---- numbers added in the Volume 1-style rewrite ----
import math, itertools
t10 = 10 ** (1 / 3); b10 = (1 + t10 + t10 * t10) / 3
check("cbrt10 = 2.15443", t10, 2.15443, 5e-6)
check("beta = 2.59867", b10, 2.59867, 5e-6)
check("beta^3 = 17.549", b10 ** 3, 17.549, 5e-4)
check("beta^2 + 3 beta + 3 = 17.549", b10 ** 2 + 3 * b10 + 3, 17.549, 5e-4)
check("beta^2 = 6.753", b10 ** 2, 6.753, 5e-4)
check("3 beta = 7.796", 3 * b10, 7.796, 5e-4)
t2 = 2 ** (1 / 3)
check("(1+cbrt2+cbrt4)/3 = 1.2824", (1 + t2 + t2 * t2) / 3, 1.2824, 5e-5)
check_true("min poly (1+cbrt2+cbrt4)/3 has non-integer coefficients", minimal_polynomial((1 + cbrt(2) + cbrt(2)**2) / 3, X) == 27*X**3 - 27*X**2 - 9*X - 1)
Msq2 = Matrix([[0, 2, 0, 0], [1, 0, 0, 0], [0, 0, 0, 2], [0, 0, 1, 0]])
check_true("char poly of mult by sqrt2 on Q(sqrt2,sqrt3) = (X^2-2)^2", expand(Msq2.charpoly(X).as_expr() - (X**2 - 2)**2) == 0)
Mt = Matrix([[0, 0, 2], [1, 0, 0], [0, 1, 0]])
check_true("mult by cbrt2: char poly X^3-2, M^3 = 2I", expand(Mt.charpoly(X).as_expr() - (X**3 - 2)) == 0 and Mt**3 == 2 * Matrix.eye(3))
Mphi = Matrix([[0, 1], [1, 1]])
check_true("mult by phi: char poly X^2-X-1", expand(Mphi.charpoly(X).as_expr() - (X**2 - X - 1)) == 0)
M1t = Matrix([[1, 0, 2], [1, 1, 0], [0, 1, 1]])
check_true("N(1+cbrt2) = 3 = det, trace 3, -f(-1) = 3", M1t.det() == 3 and M1t.trace() == 3 and nf(1, 1, 0) == 3 and -((-1)**3 - 2) == 3)
check("epsilon = 1+cbrt2+cbrt4 = 3.85", 1 + t2 + t2 * t2, 3.85, 5e-3)
check_true("disc(1,sqrt2)=8, disc(1,phi)=5, disc(1,sqrt5)=20", Matrix([[2, 0], [0, 4]]).det() == 8 and Matrix([[2, 1], [1, 3]]).det() == 5 and (2 * sqrt(5))**2 == 20)
# units figure: log embedding of Q(cbrt2)
import cmath
w = cmath.exp(2j * math.pi / 3)
eps1 = 1 + t2 + t2 * t2; eps2 = abs(1 + t2 * w + (t2 * w) ** 2)
check("log eps = 1.347", math.log(eps1), 1.347, 1e-3)
check("log|sigma2 eps| = -0.674", math.log(eps2), -0.674, 1e-3)
check("1+theta: x+2y = log 3", math.log(1 + t2) + 2 * math.log(abs(1 + t2 * w)), math.log(3), 1e-9)
check("log(1+theta) = 0.815, log|1+theta w| = 0.142", math.log(1 + t2) + math.log(abs(1 + t2 * w)), 0.815 + 0.142, 2e-3)
# cubic field discriminants with |d| <= 200 (polynomials with small coefficients find them all), via PARI
import cypari2
pari = cypari2.Pari()
S = set()
for a_ in (-1, 0, 1):
    for b_ in range(-20, 21):
        for c_ in range(-30, 31):
            if c_ == 0: continue
            f = pari('x^3+(%d)*x^2+(%d)*x+(%d)' % (a_, b_, c_))
            if not pari.polisirreducible(f) or abs(int(pari.poldisc(f))) > 400000: continue
            dd = int(pari.nfdisc(f))
            if abs(dd) <= 200: S.add(dd)
cub = [-23, -31, -44, -59, -76, -83, -87, -104, -107, -108, -116, -135, -139, -140, -152, -172, -175, -199, -200, 49, 81, 148, 169]
check_true(f"cubic discriminants |d|<=200 ({len(cub)} of them)", sorted(S) == sorted(cub))
check_true("all are 0 or 1 mod 4", all(x % 4 in (0, 1) for x in cub))
fig_q0 = [-40, -24, -20, -8, -4, 8, 12, 24, 28, 40]; fig_q1 = [-39, -35, -31, -23, -19, -15, -11, -7, -3, 5, 13, 17, 21, 29, 33, 37]
qd = [D for D in range(-40, 41) if D not in (0, 1) and int(pari.isfundamental(D))]
check_true("quadratic discriminants |d|<=40 in the figure", sorted(fig_q0 + fig_q1) == qd)
fig_c0 = [-200, -172, -152, -140, -116, -108, -104, -76, -44, 148]; fig_c1 = [-199, -175, -139, -135, -107, -87, -83, -59, -31, -23, 49, 81, 169]
check_true("cubic discriminants in the figure, split by residue", sorted(fig_c0 + fig_c1) == sorted(cub) and all(x % 4 == 0 for x in fig_c0) and all(x % 4 == 1 for x in fig_c1))
# workshop: Q(cbrt12), and the mission Q(cbrt20)
N12 = lambda a, b, c: a**3 + 12*b**3 + 144*c**3 - 36*a*b*c
tab = {(1,0,0): 1, (0,1,0): 12, (0,0,1): 144, (1,1,0): 13, (1,0,1): 145, (0,1,1): 156, (1,1,1): 121}
check_true("workshop norm table", all(N12(*k) == v for k, v in tab.items()) and [k for k, v in tab.items() if v % 8 == 0] == [(0, 0, 1)])
check_true("disc X^3-12 = -3888 = -2^4 3^5", d(X**3 - 12) == -3888 and factorint(3888) == {2: 4, 3: 5})
check_true("disc X^3-18 = -8748 = -2^2 3^7", d(X**3 - 18) == -8748 and factorint(8748) == {2: 2, 3: 7})
check_true("no translate of cbrt12 is 2-Eisenstein", all(not (((-3*c_) % 2 == 0) and ((3*c_*c_) % 2 == 0) and ((c_**3 + 12) % 2 == 0) and ((c_**3 + 12) % 4 != 0)) for c_ in range(-50, 51)))
check_true("Q(cbrt12): d_K = -972, basis 1, t, t^2/2", int(pari.nfdisc('x^3-12')) == -972 and str(pari.nfbasis('x^3-12')) == '[1, x, 1/2*x^2]')
check_true("-3888/4 = -972 = -2^2 3^5, intersection disc -972*36 = -34992", -3888 // 4 == -972 and factorint(972) == {2: 2, 3: 5} and -972 * 36 == -34992)
check_true("Q(cbrt20): d_K = -2700, basis 1, t, t^2/2; 20^3-20 = 7980 = 3*2660, 9 does not divide", int(pari.nfdisc('x^3-20')) == -2700 and str(pari.nfbasis('x^3-20')) == '[1, x, 1/2*x^2]' and 7980 % 3 == 0 and 7980 % 9 != 0 and d(X**3 - 20) == -10800)
check_true("(X+20)^3-20 = X^3+60X^2+1200X+7980", expand((X + 20)**3 - 20) == X**3 + 60*X**2 + 1200*X + 7980)
# new exercises
check_true("N((1+t+t^2)/3) = 1/27 in Q(cbrt2), = 3 in Q(cbrt10)", nf(Rational(1, 3), Rational(1, 3), Rational(1, 3)) == Rational(1, 27) and (lambda a, b, c: a**3 + 10*b**3 + 100*c**3 - 30*a*b*c)(Rational(1, 3), Rational(1, 3), Rational(1, 3)) == 3)
check_true("disc(X^3+aX+b) = b^2 mod 4", all((-4*a_**3 - 27*b_**2) % 4 == (b_*b_) % 4 for a_ in range(-20, 21) for b_ in range(-20, 21)))
check_true("disc X^3-4X-2 = 148", d(X**3 - 4*X - 2) == 148)
check_true("cubes mod 7 are 0,1,1,6,1,6,6", [pow(k, 3, 7) for k in range(7)] == [0, 1, 1, 6, 1, 6, 6])
check_true("no a+b t+c t^2 (|a|,|b|,|c|<=12) has norm +-7; N(1+t^2) = 5", all(abs(nf(a_, b_, c_)) != 7 for a_ in range(-12, 13) for b_ in range(-12, 13) for c_ in range(-12, 13)) and nf(1, 0, 1) == 5)
check_true("X^3-2 has root 3 mod 5", (27 - 2) % 5 == 0)
# ---- second review: identities in proofs, examples and solutions ----
from sympy import symbols as _sy, rem, simplify, together, factor, I as _I
T, bb, cc, aa, ss_, tt_ = _sy("T b c a s t")
check_true("disc(X^3+aX+b) = -4a^3-27b^2", expand(discriminant(X**3 + aa*X + bb, X) - (-4*aa**3 - 27*bb**2)) == 0)
check_true("disc(X^n - a) = (-1)^((n-1)(n-2)/2) n^n a^(n-1), n=2..6", all(expand(discriminant(X**n - aa, X) - (-1)**((n-1)*(n-2)//2) * n**n * aa**(n-1)) == 0 for n in range(2, 7)))
check_true("general cubic disc formula and 4+32-32-1728-288 = -2012", 4 + 32 - 32 - 1728 - 288 == -2012 and expand(discriminant(X**3 + bb*X**2 + cc*X + aa, X) - (bb**2*cc**2 - 4*cc**3 - 4*bb**3*aa - 27*aa**2 + 18*bb*cc*aa)) == 0)
check_true("N(-2a theta - 3b) = -27b^3 - 4a^3 b", expand(8*aa**3*((-3*bb/(2*aa))**3 + aa*(-3*bb/(2*aa)) + bb) - (-27*bb**3 - 4*aa**3*bb)) == 0)
# pure cubic proposition: beta = (1+s t+t^2)/3 satisfies beta^3 - beta^2 - 3 s t beta - 3 t^2 = 0 when theta^3 = 9t+s
ok = True
for s_ in (1, -1):
    for t_ in range(-6, 7):
        if t_ == 0: continue
        m_ = 9*t_ + s_
        f_ = X**3 - m_
        beta = (1 + s_*X + X**2) / 3
        ok &= rem(expand(beta**3 - beta**2 - 3*s_*t_*beta - 3*t_**2), f_, X) == 0
check_true("pure cubic: beta^3 - beta^2 - 3st beta - 3t^2 = 0", ok)
check_true("(X+m)^3 - m expansion", expand((X + aa)**3 - aa - (X**3 + 3*aa*X**2 + 3*aa**2*X + aa**3 - aa)) == 0)
check_true("squares mod 9 of 1,2,4,5,7,8 are 1,4,7,7,4,1", [k*k % 9 for k in (1, 2, 4, 5, 7, 8)] == [1, 4, 7, 7, 4, 1])
check_true("Q(cbrt10): theta beta = beta + 3, beta^2 = beta + 2 + theta, (1+t+t^2)^2 = 21+12t+3t^2", rem(expand(X*(1 + X + X**2)/3 - ((1 + X + X**2)/3 + 3)), X**3 - 10, X) == 0 and rem(expand(((1 + X + X**2)/3)**2 - ((1 + X + X**2)/3 + 2 + X)), X**3 - 10, X) == 0 and rem(expand((1 + X + X**2)**2 - (21 + 12*X + 3*X**2)), X**3 - 10, X) == 0)
fD = X**3 - X**2 - 2*X - 8
bD = (X**2 + X) / 2
check_true("Dedekind: theta beta = 2 beta + 4, beta^2 = 3 beta + 2 theta + 6, theta^4 = 3t^2+10t+8", rem(expand(X*bD - (2*bD + 4)), fD, X) == 0 and rem(expand(bD**2 - (3*bD + 2*X + 6)), fD, X) == 0 and rem(X**4 - (3*X**2 + 10*X + 8), fD, X) == 0)
check_true("Dedekind cubic has no root in +-1,+-2,+-4,+-8", all(fD.subs(X, r) != 0 for r in (1, -1, 2, -2, 4, -4, 8, -8)))
r2, r3, r6 = sqrt(2), sqrt(3), sqrt(6)
al = r2 + r3
check_true("alpha^2 = 5+2sqrt6, alpha^3 = 11sqrt2+9sqrt3, sqrt2 = (a^3-9a)/2, sqrt3 = (11a-a^3)/2", expand(al**2 - (5 + 2*r6)) == 0 and expand(al**3 - (11*r2 + 9*r3)) == 0 and expand((al**3 - 9*al)/2 - r2) == 0 and expand((11*al - al**3)/2 - r3) == 0)
check_true("((sqrt2+sqrt6)/2)^2 = 2+sqrt3", expand(((r2 + r6)/2)**2 - (2 + r3)) == 0)
check_true("biquadratic: det diag(4,8,12,24) = 9216, /4 = 2304", 4*8*12*24 == 9216 and 9216 // 4 == 2304)
check_true("translate of 2cos(2pi/9): (X-1)^3 - 3(X-1) + 1 = X^3 - 3X^2 + 3", expand((X - 1)**3 - 3*(X - 1) + 1) == X**3 - 3*X**2 + 3)
th9 = 2*math.cos(2*math.pi/9)
check_true("roots theta, theta^2-2, 2-theta-theta^2 of X^3-3X+1", all(abs(r**3 - 3*r + 1) < 1e-12 for r in (th9, th9**2 - 2, 2 - th9 - th9**2)))
check_true("(1+theta)(1+theta w)(1+theta w^2) = 3 for theta = cbrt2", abs((1 + 2**(1/3)) * abs(1 + 2**(1/3) * cmath.exp(2j*math.pi/3))**2 - 3) < 1e-12)
check_true("Kronecker counterexample (3+4i)/5 has modulus 1", abs(abs((3 + 4j)/5) - 1) < 1e-15)
check_true("cbrt12 workshop: theta eta = 6, eta^2 = 3 theta, eta^3 = 18", rem(expand(X*X**2/2 - 6), X**3 - 12, X) == 0 and rem(expand((X**2/2)**2 - 3*X), X**3 - 12, X) == 0 and rem(expand((X**2/2)**3 - 18), X**3 - 12, X) == 0)
check_true("cbrt20 mission: theta eta = 10, eta^2 = 5 theta, eta^3 = 50, disc(1,t,eta) = -2700", rem(expand(X*X**2/2 - 10), X**3 - 20, X) == 0 and rem(expand((X**2/2)**2 - 5*X), X**3 - 20, X) == 0 and rem(expand((X**2/2)**3 - 50), X**3 - 20, X) == 0 and -10800 // 4 == -2700)
check_true("Dedekind's field: 2 splits completely, d_K = -503", int(pari.nfdisc("x^3-x^2-2*x-8")) == -503 and len(pari.idealprimedec(pari.nfinit("x^3-x^2-2*x-8"), 2)) == 3)
check_true("golden figure: phi*(a+b phi) = b + (a+b) phi on the corners", all((b_, a_ + b_) == v for (a_, b_), v in [((1, 0), (0, 1)), ((0, 1), (1, 1)), ((1, 1), (1, 2))]))
check_true("Euler: 4 = 2*2 = (1+sqrt-3)(1-sqrt-3)", expand((1 + sqrt(-3))*(1 - sqrt(-3))) == 4)

finish()
