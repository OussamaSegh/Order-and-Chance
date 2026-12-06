"""Volume 13, Chapter 15 (elliptic curves): the triangles of area 6 and 5, the congruent points of E_5, E_7, doubling on
E_6, torsion of y^2=x^3+1 and of y^2=x^3-43x+166, Bachet's duplication, point counts for p = 2 mod 3, Mazur's list."""
from fractions import Fraction as F
import sympy
from common import check, check_true, finish

def add(P, Q, a):
    if P is None: return Q
    if Q is None: return P
    (x1, y1), (x2, y2) = P, Q
    if x1 == x2 and y1 == -y2: return None
    lam = (3 * x1 * x1 + a) / (2 * y1) if P == Q else (y2 - y1) / (x2 - x1)
    x3 = lam * lam - x1 - x2
    return (x3, lam * (x1 - x3) - y1)
def order(P, a, nmax=20):
    Q = P
    for k in range(1, nmax):
        if Q is None: return k
        Q = add(Q, P, a)
    return None
def tri_from_point(x, y, n):
    a = abs((x * x - n * n) / y); b = abs(2 * n * x / y); c = abs((x * x + n * n) / y)
    return a, b, c
def is_tri(a, b, c, n): return a * a + b * b == c * c and a * b / 2 == n
check_true("7/10, 120/7, 1201/70: right triangle of area 6", is_tri(F(7, 10), F(120, 7), F(1201, 70), 6))
check_true("3/2, 20/3, 41/6: right triangle of area 5", is_tri(F(3, 2), F(20, 3), F(41, 6), 5))
# point of 3,4,5 on E_6: x = n(a? ) use x = c^2/4 ; P=(12,36)? check (12)^3-36*12 = 1296 = 36^2
P = (F(12), F(36)); check_true("(12,36) on E_6", P[1]**2 == P[0]**3 - 36 * P[0])
P2 = add(P, P, -36)
t2 = tuple(sorted(tri_from_point(P2[0], P2[1], 6)))
check_true("doubling (12,36) gives the triangle 7/10, 120/7, 1201/70", t2 == tuple(sorted((F(7, 10), F(120, 7), F(1201, 70)))))
P4 = add(P2, P2, -36)
t4 = tri_from_point(P4[0], P4[1], 6)
check_true("doubling again gives a third triangle of area 6", is_tri(*sorted(t4)[:2], sorted(t4)[2], 6) and tuple(sorted(t4)) != t2)
check_true("E_5 at x=-4: y=6; E_7 at x=25: y=120", (-4)**3 + 100 == 36 and 25**3 - 49 * 25 == 120**2)
for n, x, y in [(5, F(-4), F(6)), (7, F(25), F(120))]:
    a, b, c = tri_from_point(x, y, n); check_true(f"triangle of area {n} from the point", is_tri(*sorted([a, b]), c, n))
check_true("(2,3) has order 6 on y^2=x^3+1", order((F(2), F(3)), 0) == 6)
check_true("(3,8) has order 7 on y^2=x^3-43x+166", order((F(3), F(8)), -43) == 7)
xx, yy = F(3), F(5)
check_true("Bachet: x(2P) = (x^4-8cx)/(4y^2) for (3,5) on y^2=x^3-2", add((xx, yy), (xx, yy), 0)[0] == (xx**4 + 16 * xx) / (4 * yy**2))
x2 = add((xx, yy), (xx, yy), 0); check_true("2(3,5) = (129/100, 383/1000)", x2 == (F(129, 100), F(-383, 1000)) or x2 == (F(129, 100), F(383, 1000)))
ok = all(sum(1 for x in range(p) for y in range(p) if (y * y - x**3 - c) % p == 0) + 1 == p + 1
         for p in sympy.primerange(5, 120) if p % 3 == 2 for c in range(1, p))
check_true("y^2=x^3+c has p+1 points for p = 2 mod 3", ok)
check_true("Mazur: 15 groups", len(list(range(1, 11)) + [12]) + 4 == 15)

# --- Numbers added in the Volume 1-style rewrite ---
import math
def mul(n, P, a):
    R = None
    for _ in range(n): R = add(R, P, a)
    return R
def H(q): return max(abs(q.numerator), q.denominator)
def sqf(q):
    q = F(q); sgn = 1 if q > 0 else -1; r = 1
    for p_, e in sympy.factorint(abs(q.numerator) * q.denominator).items():
        if e % 2: r *= p_
    return sgn * r
# opening: tangent at (12,36) on E_6
check_true("tangent slope at (12,36) is 11/2", F(3 * 144 - 36, 72) == F(11, 2))
check_true("tangent meets again at (25/4,35/8)", F(121, 4) - 24 == F(25, 4) and 36 + F(11, 2) * (F(25, 4) - 12) == F(35, 8))
x, y, n = F(25, 4), F(35, 8), 6
check_true("(25/4,35/8) gives 7/10,120/7,1201/70", ((x*x-n*n)/y, 2*n*x/y, (x*x+n*n)/y) == (F(7, 10), F(120, 7), F(1201, 70)))
# group law examples on y^2=x^3-x+1
a = -1; P = (F(-1), F(1)); Q = (F(1), F(1)); R = (F(3), F(5))
check_true("x^3-x+1=1 has roots -1,0,1", all(t**3 - t == 0 for t in (-1, 0, 1)))
check_true("P+Q=(0,-1), 2P=(3,-5) on y^2=x^3-x+1", add(P, Q, a) == (0, -1) and add(P, P, a) == (3, -5))
check_true("(P+Q)+R = P+(Q+R) = (1,-1), Q+R=(0,1)", add(add(P, Q, a), R, a) == (1, -1) == add(P, add(Q, R, a), a) and add(Q, R, a) == (0, 1))
check_true("3P=(1/4,7/8) on y^2=x^3-x+1, D=23", mul(3, P, a) == (F(1, 4), F(7, 8)) and 4 * (-1)**3 + 27 == 23)
# denominators on y^2=x^3+2
P = (F(-1), F(1))
m2, m3, m4 = mul(2, P, 0), mul(3, P, 0), mul(4, P, 0)
check_true("2P,3P,4P on y^2=x^3+2", m2 == (F(17, 4), F(-71, 8)) and m3 == (F(127, 441), F(13175, 9261)) and m4 == (F(66113, 80656), F(-36583777, 22906304)))
check_true("denominators 2^2,2^3; 21^2,21^3; 284^2,284^3", (441, 9261, 80656, 22906304) == (21**2, 21**3, 284**2, 284**3))
check_true("y^2=x^3+2: D=108, only x=-1 among candidates", 27 * 4 == 108 and [y for y in (1, 2, 3, 6) if round(abs(y*y-2) ** (1/3))**3 == abs(y*y-2)] == [1])
# reduction of y^2=x^3+1 mod 5
pts5 = sorted((x, y) for x in range(5) for y in range(5) if (y*y - x**3 - 1) % 5 == 0)
check_true("y^2=x^3+1 mod 5: (0,1),(0,4),(2,2),(2,3),(4,0)", pts5 == [(0, 1), (0, 4), (2, 2), (2, 3), (4, 0)])
# delta on E_6
def delta(x, es): return tuple(sqf(x - e) for e in es)
es = (0, 6, -6)
check_true("delta(12,36)=(3,6,2)", delta(12, es) == (3, 6, 2))
check_true("torsion images (-1,-6,6),(6,2,3),(-6,-3,2)", (sqf(-36), sqf(-6), sqf(6)) == (-1, -6, 6) and (sqf(6), sqf(72), sqf(12)) == (6, 2, 3) and (sqf(-6), sqf(-12), sqf(72)) == (-6, -3, 2))
check_true("2(0-6)(0+6)(6+6) = -2^5*3^3", 2 * (0 - 6) * (0 + 6) * (6 + 6) == -864 == -(2**5) * 3**3)
# heights on E_6
P = (F(12), F(36)); hs = []
Rn = None
for k in range(1, 11):
    Rn = add(Rn, P, -36); hs.append(math.log(H(Rn[0])))
check_true("x(3P)=16428/529, x(4P)=1442401/19600", mul(3, P, -36)[0] == F(16428, 529) and mul(4, P, -36)[0] == F(1442401, 19600))
check_true("h(nP) rounded: 2.48,3.22,9.71,14.18", [round(v, 2) for v in hs[:4]] == [2.48, 3.22, 9.71, 14.18])
check_true("x(10P) numerator has 39 digits", len(str(Rn[0].numerator)) == 39)
R16 = mul(16, P, -36)
check_true("canonical height of (12,36) about 0.889", abs(math.log(H(R16[0])) / 256 - 0.889) < 0.002 and abs(hs[9] / 100 - 0.889) < 0.003)
# triangle from 4P
x4, y4 = mul(4, P, -36)
t = sorted(tri_from_point(x4, y4, 6))
check_true("4P triangle legs and hypotenuse", t == [F(2017680, 1437599), F(1437599, 168140), F(2094350404801, 241717895860)])
# E_1 descent and counts
check_true("E_1 mod 5,7,11,13 has 8,8,12,8 points", [1 + sum(1 for x in range(p) for y in range(p) if (y*y - x**3 + x) % p == 0) for p in (5, 7, 11, 13)] == [8, 8, 12, 8])
check_true("Hasse bound for those counts", all(abs(N - p - 1) <= 2 * math.sqrt(p) for p, N in ((5, 8), (7, 8), (11, 12), (13, 8))))
# workshop n=13
check_true("no integer x<=100000 with x^3-169x a non-zero square", not any(x**3 - 169*x > 0 and math.isqrt(x**3 - 169*x)**2 == x**3 - 169*x for x in range(-12, 100001)))
uu = lambda t: -2*t*(3-2*t)/(1+t*t) - 2
check_true("slopes 0,1,-1,-1/2 give u=-2,-3,3,6/5", [uu(F(t)) for t in (0, 1, -1, F(-1, 2))] == [-2, -3, 3, F(6, 5)])
check_true("(6/5)^2+(17/5)^2=13 and (6/5)^2+13=(19/5)^2", F(36, 25) + F(289, 25) == 13 and F(36, 25) + 13 == F(19, 5)**2)
x, y = F(-36, 25), F(1938, 125)
check_true("(-36/25,1938/125) on E_13", y*y == x**3 - 169*x)
check_true("triangle 780/323,323/30,106921/9690 of area 13", sorted(tri_from_point(x, y, 13)) == sorted([F(780, 323), F(323, 30), F(106921, 9690)]) and is_tri(F(780, 323), F(323, 30), F(106921, 9690), 13))
check_true("E_13 torsion classes (-1,-13),(13,2),(-13,-26)", (sqf(-169), sqf(-13)) == (-1, -13) and (sqf(13), sqf(338)) == (13, 2) and (sqf(-13), sqf(-26)) == (-13, -26))
check_true("try it n=7: x=25, x-7=2*3^2, x+7=2*4^2, y=120", 25 - 7 == 2 * 9 and 25 + 7 == 2 * 16 and 25 * 18 * 32 == 120**2)
# exercise congruum
P2 = add((F(-4), F(6)), (F(-4), F(6)), -25)
check_true("x(2(-4,6)) on E_5 = (41/12)^2, minus 5 = (31/12)^2, plus 5 = (49/12)^2", P2[0] == F(41, 12)**2 and P2[0] - 5 == F(31, 12)**2 and P2[0] + 5 == F(49, 12)**2)
check_true("6-8-10 area 24, 9-12-15 area 54", is_tri(6, 8, 10, 24) and is_tri(9, 12, 15, 54))
cong = [5, 6, 7, 13, 14, 15, 20, 21, 22, 23, 24, 28, 29, 30, 31, 34, 37, 38, 39, 41, 45, 46, 47]
check_true("every n<=50 with n=5,6,7 mod 8 is in the congruent list", all(n in cong for n in range(1, 51) if n % 8 in (5, 6, 7)))
try:
    import cypari2
    pari = cypari2.Pari()
    lst = []
    for n in range(1, 51):
        r = pari.ellrank(pari.ellinit([-n*n, 0]))
        assert int(r[0]) == int(r[1]) or int(r[0]) > 0
        if int(r[0]) > 0: lst.append(n)
    check_true("congruent numbers up to 50 (PARI ellrank)", lst == cong)
except ImportError:
    pass
check_true("integer right triangles have area divisible by 6", all((m*m - k*k) * (2*m*k) // 2 % 6 == 0 for m in range(2, 40) for k in range(1, m)))

# ---- second review pass ----
xs, A_, B_, x0s, y0s, ys = sympy.symbols('x a b x0 y0 y')
fx = xs**3 + A_*xs + B_
check_true("Nagell-Lutz identity 4a^3+27b^2 = (3x^2+4a)f'^2 - 27(x^3+ax-b)f",
           sympy.expand((3*xs**2 + 4*A_)*sympy.diff(fx, xs)**2 - 27*(xs**3 + A_*xs - B_)*fx - (4*A_**3 + 27*B_**2)) == 0)
phi = xs**4 - 2*A_*xs**2 - 8*B_*xs + A_**2
check_true("doubling: f'^2 - 8x f = x^4-2ax^2-8bx+a^2 (so phi(e) = f'(e)^2)", sympy.expand(sympy.diff(fx, xs)**2 - 8*xs*fx - phi) == 0)
check_true("disc of x^3+ax+b is -(4a^3+27b^2)", sympy.expand(sympy.discriminant(fx, xs) + 4*A_**3 + 27*B_**2) == 0)
lhs = ((ys - y0s)/(xs - x0s))**2 - xs - x0s
rhs = ((xs*x0s + A_)*(xs + x0s) + 2*B_ - 2*ys*y0s)/(xs - x0s)**2
diff_ = sympy.expand(sympy.numer(sympy.together(lhs - rhs)))
diff_ = sympy.expand(diff_.subs(ys**2, fx).subs(y0s**2, fx.subs(xs, x0s)))
check_true("addition formula x(P+P0) = ((xx0+a)(x+x0)+2b-2yy0)/(x-x0)^2 on the curve", diff_ == 0)
check_true("x(2P) on y^2=x^3+c is (x^4-8cx)/(4y^2)", sympy.simplify((9*xs**4/(4*fx) - 2*xs).subs(A_, 0) - (xs**4 - 8*B_*xs)/(4*fx.subs(A_, 0))) == 0)
check_true("y^2=x^3-x+1: P+Q via chord y=1 gives P*Q=(0,1)", add((F(-1), F(1)), (F(1), F(1)), -1) == (0, -1))
check_true("x^3+1 torsion candidates: y in {0,+-1,+-3} give (-1,0),(0,+-1),(2,+-3)", sorted(x for x in range(-5, 6) for y in (0, 1, -1, 3, -3) if y*y == x**3 + 1) == [-1, 0, 0, 2, 2])
check_true("y^2=x^3+1 over F_11 has 12 points", 1 + sum(1 for x in range(11) for y in range(11) if (y*y - x**3 - 1) % 11 == 0) == 12)
check_true("D for x^3-43x+166 is 2^15*13", 4*(-43)**3 + 27*166**2 == 2**15 * 13 == 425984)
check_true("y^2=x^3-43x+166 mod 3 has 7 points", 1 + sum(1 for x in range(3) for y in range(3) if (y*y - x**3 + 43*x - 166) % 3 == 0) == 7)
check_true("E_n has p+1 points for p=3 mod 4, p not dividing 2n (n<=12, p<60)",
           all(1 + sum(1 for x in range(p) for y in range(p) if (y*y - x**3 + n*n*x) % p == 0) == p + 1
               for n in range(1, 13) for p in sympy.primerange(3, 60) if p % 4 == 3 and (2*n) % p))
check_true("E_1: 2(0-1)(0+1)(1+1) = -4, S={2}; E_13: -2^2*13^3", 2*(0-1)*(0+1)*(1+1) == -4 and 2*(0-13)*(0+13)*(13+13) == -(2**2)*13**3)
check_true("E_1 torsion images (-1,-1),(1,2),(-1,-2)", (sqf(-1), sqf(-1), sqf(1), sqf(2), sqf(-1), sqf(-2)) == (-1, -1, 1, 2, -1, -2))
check_true("E_2 torsion images (-1,-2),(2,2),(-2,-1)", (sqf(-4), sqf(-2), sqf(2), sqf(8), sqf(-2), sqf(-4)) == (-1, -2, 2, 2, -2, -1))
check_true("no two squares mod 8 differ by 2; 2(odd+even^2) = 2 mod 8 is not a square",
           all((a - b) % 8 != 2 for a in (0, 1, 4) for b in (0, 1, 4)) and all((2*(V*V + N*N)) % 8 == 2 for V in range(1, 40, 2) for N in range(0, 40, 2)) and 2 not in {k*k % 8 for k in range(8)})
x4_, y4_ = mul(4, (F(12), F(36)), -36)
legs = sorted(tri_from_point(x4_, y4_, 6))[:2]
check_true("4P legs about 1.40 and 8.55", (round(float(legs[0]), 2), round(float(legs[1]), 2)) == (1.40, 8.55))
check_true("Fibonacci: (41/12)^2 -+ 5 are squares; 3/2,20/3,41/6 area 5", F(41, 12)**2 - 5 == F(31, 12)**2 and F(41, 12)**2 + 5 == F(49, 12)**2)
check_true("E_13 circle: line through (2,3) of slope -1/2 meets u^2+w^2=13 at (6/5,17/5)", 3 + F(-1, 2)*(F(6, 5) - 2) == F(17, 5))
check_true("E_7 point (25,120) gives 24/5, 35/12, 337/60", sorted(tri_from_point(F(25), F(120), 7)) == sorted([F(24, 5), F(35, 12), F(337, 60)]))
try:
    import cypari2
    pari = cypari2.Pari()
    E13 = pari.ellinit([-169, 0]); G = pari('[-36/25,1938/125]')
    def Hx(Pt): return max(abs(int(pari.numerator(Pt[0]))), int(pari.denominator(Pt[0])))
    others = [pari.elladd(E13, pari.ellmul(E13, G, k), pari(T)) for k in (1, 2, 3) for T in ('[0]', '[0,0]', '[13,0]', '[-13,0]')]
    check_true("(-36/25,1938/125) has the smallest naive height among nG+T, n<=3", min(Hx(Pt) for Pt in others if len(Pt) == 2) == 36)
    check_true("E_13 has rank 1 (PARI)", int(pari.ellrank(E13)[0]) == 1)
    check_true("canonical height of (12,36) is 0.8886 (PARI)", abs(float(pari.ellheight(pari.ellinit([-36, 0]), [12, 36])) - 0.889) < 0.001)
except ImportError:
    pass

finish()
