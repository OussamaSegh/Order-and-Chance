"""Volume 13, Chapter 14 (algebraic curves): Hermitian curves over F_{q^2} for q = 2, 3, 4 (point counts q^3 + 1,
maximality), the code parameters of Exercise hermitian, genera of smooth plane curves, the intersection examples."""
import itertools
import sympy
from common import check, check_true, finish

class GF:
    """GF(p^k) as polynomials modulo an irreducible of degree k."""
    def __init__(self, p, k):
        self.p, self.k = p, k
        x = sympy.symbols('x')
        for coeffs in itertools.product(range(p), repeat=k):
            f = sympy.Poly([1] + list(coeffs), x, modulus=p)
            if f.is_irreducible: self.mod = [int(c) % p for c in f.all_coeffs()]; break
        self.elems = list(itertools.product(range(p), repeat=k))
    def mul(self, a, b):
        p, k = self.p, self.k
        prod = [0] * (2 * k - 1)
        for i, ai in enumerate(a):
            for j, bj in enumerate(b): prod[i + j] = (prod[i + j] + ai * bj) % p
        # reduce: elements are coefficient tuples high->low of length k
        for i in range(len(prod) - k):
            c = prod[i]
            if c:
                for j, m in enumerate(self.mod): prod[i + j] = (prod[i + j] - c * m) % p
        return tuple(prod[-k:])
    def add(self, a, b): return tuple((x + y) % self.p for x, y in zip(a, b))
    def pow(self, a, n):
        r = tuple([0] * (self.k - 1) + [1])
        for _ in range(n): r = self.mul(r, a)
        return r
for q, p, k in [(2, 2, 2), (3, 3, 2), (4, 2, 4)]:
    F = GF(p, k)
    pw = {a: (F.pow(a, q), F.pow(a, q + 1)) for a in F.elems}
    count = sum(1 for xx in F.elems for yy in F.elems if F.add(pw[yy][0], yy) == pw[xx][1])
    g = q * (q - 1) // 2
    check_true(f"Hermitian q={q}: {count} affine points = q^3, total q^3+1 = q^2+1+2gq", count == q**3 and q**3 + 1 == q*q + 1 + 2 * g * q)
n, g, N = 5, 6, 64
check_true("q=4 codes: dim 5d-5, distance >= 64-5d for 3<=d<=12; [64,25,>=34], [64,45,>=14]",
           all(5 * d < N for d in range(3, 13)) and 5 * 13 >= N and (5 * 6 - 5, 64 - 30) == (25, 34) and (5 * 10 - 5, 64 - 50) == (45, 14))
check_true("smooth plane curve genera 0,1,3,6,10 never 2", [(d - 1) * (d - 2) // 2 for d in range(1, 6)] == [0, 0, 1, 3, 6] and
           2 not in {(d - 1) * (d - 2) // 2 for d in range(1, 50)})
x, y = sympy.symbols('x y')
sols = sympy.solve([x**2 + y**2 - 1, (x - 1)**2 + y**2 - 1], [x, y])
check_true("circles meet at (1/2, +-sqrt3/2)", sorted(sols) == sorted([(sympy.Rational(1, 2), -sympy.sqrt(3) / 2), (sympy.Rational(1, 2), sympy.sqrt(3) / 2)]))
X, Y, Z = sympy.symbols('X Y Z')
inf = sympy.solve([X**2 + Y**2, (X - Z)**2 + Y**2 - Z**2 - (X**2 + Y**2 - Z**2)], [X, Y], dict=True)
check_true("the other two at (1 : +-i : 0)", all(sympy.simplify((X**2 + Y**2).subs({X: 1, Y: s_, Z: 0})) == 0 for s_ in (sympy.I, -sympy.I)))
check_true("y=x^2, y=2x^2-1 meet at x=+-1 in the affine plane", sympy.solve(x**2 - (2 * x**2 - 1), x) == [-1, 1])

# ---- numbers added in the Volume 1-style rewrite ----
def eq(name, value, printed):
    check_true(f"{name}: computed {value!r}", value == printed)
def _std_count(gens, N=None):
    """Dimension of k[x,y]/(gens) (global), or of the local ring at 0 if N is given (add m^N)."""
    if N is not None:
        gens = list(gens) + [x**i * y**(N - i) for i in range(N + 1)]
    Gb = sympy.groebner(gens, x, y, order='grevlex')
    lead = [sympy.Poly(g, x, y).monoms(order='grevlex')[0] for g in Gb.exprs]
    return sum(1 for i in range(40) for j in range(40) if not any(i >= a and j >= b for a, b in lead))
eq("tangent: dim O/(y-x^2, y) = 2", _std_count([y - x**2, y], 12), 2)
eq("cusp and y=0: 3", _std_count([y**2 - x**3, y], 12), 3)
eq("cusp and y=x: 2", _std_count([y**2 - x**3, y - x], 12), 2)
eq("cusp and y=2x: 2", _std_count([y**2 - x**3, y - 2 * x], 12), 2)
eq("cusp and x=0: 2", _std_count([y**2 - x**3, x], 12), 2)
eq("four points: dim k[x,y]/(y-x^2, x^2+y^2-2) = 4", _std_count([y - x**2, x**2 + y**2 - 2]), 4)
check_true("four points: eliminants (y-1)(y+2) and (x^2-1)(x^2+2)",
           sympy.expand((y - 1) * (y + 2) - (y + y**2 - 2)) == 0 and sympy.expand((x**2 - 1) * (x**2 + 2) - (x**2 + x**4 - 2)) == 0)
eq("parabola and cubic: affine total 3", _std_count([y - x**2, y - x**3]), 3)
eq("parabola and cubic: 2 at the origin", _std_count([y - x**2, y - x**3], 12), 2)
eq("parabola and cubic at (0:1:0): chart z=x^2, z^2=x^3 gives 3", _std_count([y - x**2, y**2 - x**3], 12), 3)
eq("two parabolas at infinity: 2", _std_count([y - x**2, x**2 - y**2], 12), 2)
d_, m_, n_ = 5, 2, 3
eq("Bezout count d=5: 21-10-6+1 = 6", sympy.binomial(d_ + 2, 2) - sympy.binomial(d_ - m_ + 2, 2) - sympy.binomial(d_ - n_ + 2, 2) + sympy.binomial(d_ - m_ - n_ + 2, 2), 6)
eq("div x at P0 on y^2=x^3-x: 2", _std_count([y**2 - x**3 + x, x], 12), 2)
eq("div y at P0: 1", _std_count([y**2 - x**3 + x, y], 12), 1)
check_true("cubic V_2 = 6, V_3 = 9", (sympy.binomial(4, 2), sympy.binomial(5, 2) - 1) == (6, 9) and 2 * 3 + 1 - 1 == 6 and 3 * 3 + 1 - 1 == 9)
# quartic l(mP): non-flex 1,1,1,1,2,3,...; flex (not hyperflex) 1,1,1,2,2,3,4
lines_nonflex = {0: 3, 1: 2, 2: 1, 3: 0, 4: 0}
lines_flex = {0: 3, 1: 2, 2: 1, 3: 1, 4: 0}
eq("quartic non-flex l(mP), m=0..9", [m - 2 + lines_nonflex.get(m, 0) for m in range(10)], [1, 1, 1, 1, 2, 3, 4, 5, 6, 7])
eq("quartic flex l(mP), m=0..6", [m - 2 + lines_flex.get(m, 0) for m in range(7)], [1, 1, 1, 2, 2, 3, 4])
# nine points: cubics through the eight points of {-1,0,1}^2 minus the origin
mons = [x**i * y**j for i in range(4) for j in range(4) if i + j <= 3]
eight = [(a, b) for a in (-1, 0, 1) for b in (-1, 0, 1) if (a, b) != (0, 0)]
M = sympy.Matrix([[mm.subs({x: a, y: b}) for mm in mons] for a, b in eight])
ns = M.nullspace()
eq("eight grid points impose 8 conditions on the 10 cubic monomials", M.rank(), 8)
check_true("every cubic through the eight vanishes at the origin", all(sum(c * mm for c, mm in zip(v, mons)).subs({x: 0, y: 0}) == 0 for v in ns))
check_true("x^3-x+y^3-y = (x+y)(x^2-xy+y^2-1)", sympy.expand((x + y) * (x**2 - x * y + y**2 - 1) - (x**3 - x + y**3 - y)) == 0)
# tangent at (12,36) on y^2 = x^3 - 36x
X0, Y0 = sympy.Integer(12), sympy.Integer(36)
lam = (3 * X0**2 - 36) / (2 * Y0); x3 = lam**2 - 2 * X0; y3 = -(Y0 + lam * (x3 - X0))
eq("tangent at (12,36) meets again at (25/4, 35/8)", (x3, -y3), (sympy.Rational(25, 4), sympy.Rational(35, 8)))
check_true("(25/4,35/8) is on the tangent line y=36+11/2(x-12)", Y0 + lam * (x3 - X0) == sympy.Rational(35, 8) and lam == sympy.Rational(11, 2))
check_true("(25/4,-35/8) gives sides 7/10, 120/7", abs((x3**2 - 36) / y3) == sympy.Rational(7, 10) and abs(12 * x3 / y3) == sympy.Rational(120, 7))
# F_16 Hermitian picture: 4 points per column, column x=0 is F_4
def _m16(a, b):
    r = 0
    while b:
        if b & 1: r ^= a
        b >>= 1; a <<= 1
        if a & 16: a ^= 0b10011
    return r
def _p16(a, n):
    r = 1
    for _ in range(n): r = _m16(r, a)
    return r
_pts = [(X_, Y_) for X_ in range(16) for Y_ in range(16) if _p16(Y_, 4) ^ Y_ == _p16(X_, 5)]
_order = [0] + [_p16(2, i) for i in range(15)]
check_true("Hermitian F16: 64 points, 4 per column", len(_pts) == 64 and all(sum(1 for p_ in _pts if p_[0] == c) == 4 for c in range(16)))
eq("column x=0 is {0,1,a^5,a^10}", sorted(_order.index(Y_) for X_, Y_ in _pts if X_ == 0), [0, 1, 6, 11])
check_true("at most 16*5=80 affine points for degree 5", 16 * 5 == 80)
# F_4 Hermitian y^2+y=x^3: 8 points; codes [8,3,5] and [8,6,>=2]
def _m4(a, b):
    r = 0
    while b:
        if b & 1: r ^= a
        b >>= 1; a <<= 1
        if a & 4: a ^= 0b111
    return r
_p4 = [(X_, Y_) for X_ in range(4) for Y_ in range(4) if _m4(Y_, Y_) ^ Y_ == _m4(_m4(X_, X_), X_)]
eq("F4 Hermitian points (w=2, w^2=3)", _p4, [(0, 0), (0, 1), (1, 2), (1, 3), (2, 2), (2, 3), (3, 2), (3, 3)])
# minimum weight of C_1 over F_4: evaluate aX+bY+c
_w = min(sum(1 for (px, py) in _p4 if (_m4(a, px) ^ _m4(b, py) ^ c) != 0)
         for a in range(4) for b in range(4) for c in range(4) if (a, b, c) != (0, 0, 0))
eq("C_1 over F_4 has minimum distance 5", _w, 5)
eq("line y=w meets the F4 curve in 3 points", sum(1 for p_ in _p4 if p_[1] == 2), 3)

# ---- second review pass ----
t = sympy.symbols('t')
check_true("nodal cubic: (t^2-1, t(t^2-1)) lies on y^2=x^2(x+1)", sympy.expand((t*(t**2-1))**2 - (t**2-1)**2*(t**2-1+1)) == 0)
check_true("cuspidal cubic: (t^2,t^3) lies on y^2=x^3", sympy.expand((t**3)**2 - (t**2)**3) == 0)
check_true("y^2=x^3-x: F_x=1-3x^2 is 1 or -2 at x in {0,1,-1}", [1 - 3*v**2 for v in (0, 1, -1)] == [1, -2, -2])
check_true("Y^2Z-X^3+XZ^2: F_Z = 1 at (0:1:0)", sympy.diff(Y**2*Z - X**3 + X*Z**2, Z).subs({X: 0, Y: 1, Z: 0}) == 1)
s_ = sympy.symbols('s_')
check_true("conic XZ=Y^2: (s^2:st:t^2), (u^2:u:1) and (1:t:t^2) lie on it", all(sympy.expand((X*Z - Y**2).subs({X: a_, Y: b_, Z: c_}, simultaneous=True)) == 0
           for a_, b_, c_ in ((s_**2, s_*t, t**2), (t**2, t, 1), (1, t, t**2))))
check_true("Euler identity on X^2 Y Z^3", sympy.expand(X*sympy.diff(X**2*Y*Z**3, X) + Y*sympy.diff(X**2*Y*Z**3, Y) + Z*sympy.diff(X**2*Y*Z**3, Z) - 6*X**2*Y*Z**3) == 0)
eq("x=0 meets y^2=x^3-x at P0 with I=2", _std_count([y**2 - x**3 + x, x], 12), 2)
eq("cusp, chart Y=1: z=x^3 and x=0 meet with I=1", _std_count([y - x**3, x], 12), 1)
eq("conic x=y^2 and y=0: I=1", _std_count([x - y**2, y], 12), 1)
eq("conic x=y^2 and x=0: I=2", _std_count([x - y**2, x], 12), 2)
check_true("Weierstrass basis: m functions x^i y^j (j<=1, 2i+3j<=m) for m=1..30",
           all(sum(1 for i in range(m + 1) for j in (0, 1) if 2*i + 3*j <= m) == m for m in range(1, 31)))
u_, v_ = sympy.symbols('u v')
xx_ = (1 - t**2)/(1 + t**2); yy_ = 2*t/(1 + t**2)
check_true("circle parametrisation by the slope through (-1,0)", sympy.simplify(xx_**2 + yy_**2 - 1) == 0 and sympy.simplify(yy_ - t*(xx_ + 1)) == 0)
check_true("(v^2-u^2)^2+(2uv)^2=(v^2+u^2)^2", sympy.expand((v_**2-u_**2)**2 + (2*u_*v_)**2 - (v_**2+u_**2)**2) == 0)
check_true("cusp y=mx: m^2x^2-x^3 = x^2(m^2-x)", sympy.expand(sympy.Symbol('m')**2*x**2 - x**3 - x**2*(sympy.Symbol('m')**2 - x)) == 0)
check_true("dim V_d = dn+1-g identity", sympy.expand(((sympy.Symbol('d')+2)*(sympy.Symbol('d')+1) - (sympy.Symbol('d')-sympy.Symbol('n')+2)*(sympy.Symbol('d')-sympy.Symbol('n')+1))/2
           - (sympy.Symbol('d')*sympy.Symbol('n') + 1 - (sympy.Symbol('n')-1)*(sympy.Symbol('n')-2)/2)) == 0)
check_true("Bezout count is mn for d>=m+n (m,n<=6, d<=20)", all(sympy.binomial(d+2,2)-sympy.binomial(d-m+2,2)-sympy.binomial(d-n+2,2)+sympy.binomial(d-m-n+2,2) == m*n
           for m in range(1,7) for n in range(1,7) for d in range(m+n, 21)))
check_true("F_16 RS length 16, Hermitian 64: four times longer", 64 == 4*16)
check_true("Hermitian q=4: 65 = 16+1+2*6*4", 4**3 + 1 == 16 + 1 + 2*6*4)
check_true("F_4 codes: C_1 [8,3,>=5], C_2 [8,6,>=2], kappa+delta>=8 vs Singleton 9", (3*1+1-1, 8-3, 3*2+1-1, 8-6) == (3, 5, 6, 2) and 3+5 == 8 == 6+2)
finish()
