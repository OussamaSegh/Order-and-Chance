"""Volume 10, Chapter 6 (Dedekind domains): Z[sqrt-5], the cubic of the figure, the circle and the cubic exercises."""
import itertools, sympy as sp
from common import check_true, finish
x, y, w = sp.symbols("x y w")  # w = sqrt(-5), w^2 = -5

# Ideals of Z[sqrt-5] as Z-lattices: Hermite normal form of the Z-span of generators times {1, w}
def lattice(gens):
    vecs = []
    for g in gens:
        a, b = g
        vecs += [(a, b), (-5 * b, a)]          # g*1 and g*w
    M = sp.Matrix(vecs)
    from sympy.matrices.normalforms import hermite_normal_form
    H = hermite_normal_form(M.T).T
    return sorted(tuple(r) for r in H.tolist() if any(r))
def mul(g, h): return (g[0] * h[0] - 5 * g[1] * h[1], g[0] * h[1] + g[1] * h[0])
def prod(I, J): return [mul(g, h) for g in I for h in J]
p, q, qb = [(2, 0), (1, 1)], [(3, 0), (1, 1)], [(3, 0), (1, -1)]
check_true("p^2 = (2)", lattice(prod(p, p)) == lattice([(2, 0)]))
check_true("q qbar = (3)", lattice(prod(q, qb)) == lattice([(3, 0)]))
check_true("p q = (1+w)", lattice(prod(p, q)) == lattice([(1, 1)]))
check_true("p qbar = (1-w)", lattice(prod(p, qb)) == lattice([(1, -1)]))
check_true("a^2+5b^2 = 2 has no solution", not any(a * a + 5 * b * b == 2 for a in range(-2, 3) for b in range(-2, 3)))
# integral closure: A^2 + B^2 = 0 mod 4 forces A, B even
check_true("A^2+5B^2 = 0 mod 4 => A, B even", all((A % 2 == 0 and B % 2 == 0) for A in range(8) for B in range(8) if (A * A + 5 * B * B) % 4 == 0))

# Figure fig:cubicclass: y^2 = x^3 - x + 1, line y = 1 - 2x
E = lambda X, Y: Y**2 - (X**3 - X + 1)
for P in [(0, 1), (1, -1), (3, -5), (3, 5)]: check_true(f"{P} on E", E(*P) == 0)
check_true("line meets E at x = 0, 1, 3", sp.factor(sp.expand((1 - 2 * x)**2 - (x**3 - x + 1))) == -x * (x - 3) * (x - 1))

# ex:circle: (x-1)^2 + y^2 = -2(x-1) on the circle
check_true("circle identity", sp.expand(((x - 1)**2 + (1 - x**2)) + 2 * (x - 1)) == 0)
# ex:cubicnotprincipal: x = x^3 - y^2 on y^2 = x^3 - x; omega for Z[sqrt-3]
check_true("x = x*x^2 - y^2", sp.expand(x * x**2 - (x**3 - x) - x) == 0)
om = (1 + sp.sqrt(-3)) / 2
check_true("omega^2 - omega + 1 = 0", sp.simplify(om**2 - om + 1) == 0)
check_true("(1+sqrt-3)^2 = 2(-1+sqrt-3)", sp.expand((1 + sp.sqrt(-3))**2 - 2 * (-1 + sp.sqrt(-3))) == 0)
# ---- New numbers in the rewritten chapter ----
from fractions import Fraction as Fr
def lat(g): return lattice(g)
# p = {a+bw : a = b mod 2}: index 2, membership <-> even norm
check_true("p is the parity lattice", all(((a - b) % 2 == 0) == ((a*a + 5*b*b) % 2 == 0) for a in range(-6, 7) for b in range(-6, 7)))
check_true("p as Z-lattice has index 2", lat(p) == sorted([(1, 1), (2, 0)]) or abs(sp.Matrix(lat(p)).det()) == 2)
check_true("q = {a = b mod 3}", lat(q) == lat([(3, 0), (1, 1)]) and all(((a - b) % 3 == 0) for (a, b) in [(3, 0), (1, 1), (-2, 1)]))
# uniformiser at p: 2 = (1+w)^2 * (-(2+w)/9);  z(1+w) = -2+w
W = sp.sqrt(-5)
check_true("2 = (1+w)^2 * (-(2+w))/9", sp.expand((1 + W)**2 * (-(2 + W)) / 9 - 2) == 0)
check_true("(1+w)^2/2 = -2+w", sp.expand((1 + W)**2 / 2 - (-2 + W)) == 0)
check_true("2/(1+w) = (1-w)/3", sp.simplify(2 / (1 + W) - (1 - W) / 3) == 0)
# 2-adic valuations
def v2(x):
    x = Fr(x); n, d = x.numerator, x.denominator; k = 0
    while n % 2 == 0: n //= 2; k += 1
    while d % 2 == 0: d //= 2; k -= 1
    return k
check_true("v2 examples", (v2(12), v2(Fr(40, 3)), v2(Fr(3, 8)), v2(1), v2(3), v2(Fr(5, 7))) == (2, 3, -3, 0, 0, 0))
check_true("12*40/3 = 160, v = 5", 12 * Fr(40, 3) == 160 and v2(160) == 5)
check_true("12+40/3 = 76/3, v = 2", 12 + Fr(40, 3) == Fr(76, 3) and v2(Fr(76, 3)) == 2 and v2(4) == 2)
check_true("ex twoadic: 40+3/8 = 323/8, 323 = 17*19, product 15", 40 + Fr(3, 8) == Fr(323, 8) and 323 == 17 * 19 and 40 * Fr(3, 8) == 15 and v2(32) == 5)
# gcd/lcm
check_true("gcd(12,18)=6, lcm=36", sp.gcd(12, 18) == 6 and sp.lcm(12, 18) == 36)
# q = ((1+w)/2) p, qbar = ((1-w)/2) p, (6, 3+w) = p
check_true("(1+w)p = 2q", lat(prod([(1, 1)], p)) == lat(prod([(2, 0)], q)))
check_true("(1-w)p = 2qbar", lat(prod([(1, -1)], p)) == lat(prod([(2, 0)], qb)))
check_true("(6, 3+w) = p", lat([(6, 0), (3, 1)]) == lat(p))
# successive-minima ratios of R, p, q
import math
def ratio(test):
    pts = sorted((a*a + 5*b*b, a, b) for a in range(-9, 10) for b in range(-5, 6) if (a, b) != (0, 0) and test(a, b))
    n1, a1, b1 = pts[0]
    for n2, a2, b2 in pts:
        if a1 * b2 - a2 * b1 != 0: return math.sqrt(n2 / n1)
check_true("shape ratios sqrt5, sqrt6/2, 3/sqrt6", abs(ratio(lambda a, b: True) - math.sqrt(5)) < 1e-12 and abs(ratio(lambda a, b: (a - b) % 2 == 0) - math.sqrt(6) / 2) < 1e-12 and abs(ratio(lambda a, b: (a - b) % 3 == 0) - 3 / math.sqrt(6)) < 1e-12)
# Q(sqrt5) trace matrix
check_true("trace matrix of Q(sqrt5) has det 20", sp.Matrix([[2, 0], [0, 10]]).det() == 20)
check_true("trace matrix of Q(sqrt-5) has det -20", sp.Matrix([[2, 0], [0, -10]]).det() == -20)
# splitting of small primes
def kind(pp):
    r = [t for t in range(pp) if (t*t + 5) % pp == 0]
    return "ram" if len(r) == 1 or pp == 2 else ("split" if r else "inert")
check_true("2,5 ramified; 3,7,23,29,41 split; 11,13 inert",
           [kind(x) for x in (2, 5, 3, 7, 23, 29, 41, 11, 13)] == ["ram"]*2 + ["split"]*5 + ["inert"]*2)
P7, P7b = [(7, 0), (3, 1)], [(7, 0), (3, -1)]
check_true("7 = P7 P7bar", lat(prod(P7, P7b)) == lat([(7, 0)]))
check_true("p P7 = (3+w)", lat(prod(p, P7)) == lat([(3, 1)]))
check_true("q P7 = (-1+2w)", lat(prod(q, P7)) == lat([(-1, 2)]))
check_true("(1+w)(3+w) = -2+4w", mul((1, 1), (3, 1)) == (-2, 4))
rep = lambda n: [(a, b) for a in range(0, 40) for b in range(0, 20) if a*a + 5*b*b == n]
check_true("inert 11: no a,b with a^2+5b^2 = 11", not any(a*a+5*b*b == 11 for a in range(4) for b in range(2)))
check_true("primes <50 of form x^2+5y^2 are 5, 29, 41", [x for x in sp.primerange(2, 50) if rep(x)] == [5, 29, 41])
check_true("6, 21, 161 represented as in the workshop", (1, 1) in rep(6) and (1, 2) in rep(21) and (9, 4) in rep(161))
check_true("87 not represented; 87-5b^2 list", rep(87) == [] and [87 - 5*b*b for b in range(5)] == [87, 82, 67, 42, 7])
check_true("29 = 3^2+5*2^2, 3+2w generates a prime above 29", rep(29) == [(3, 2)] and lat(prod([(3, 2)], [(3, -2)])) == lat([(29, 0)]))
A_, B_, C_, D_ = sp.symbols("A B C D")
check_true("product formula", sp.expand((A_**2 + 5*B_**2) * (C_**2 + 5*D_**2) - ((A_*C_ - 5*B_*D_)**2 + 5*(A_*D_ + B_*C_)**2)) == 0)
# figure c06-tangent and ex:cuspvaluation on y^2 = x^3 - x
check_true("(2, sqrt6) on y^2=x^3-x", 2**3 - 2 == 6)
check_true("x = y^2/(x^2-1) on the curve", sp.simplify(x * (x**2 - 1) - (x**3 - x)) == 0)
# ex:inseparable: matrix of a+bs has trace 2a
a_, b_, t_ = sp.symbols("a b t")
check_true("trace of a+bs is 2a", sp.Matrix([[a_, b_*t_], [b_, a_]]).trace() == 2*a_)
finish()
