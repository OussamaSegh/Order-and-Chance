"""Volume 10, Chapter 5 (Localisation and Dimension): the examples and solutions that compute something."""
import sympy as sp
from sympy import groebner, symbols, sqrt, expand, Poly
from common import check_true, finish
x, y, t = symbols("x y t")

# (12) = (4) cap (3), and the primary example (x^2, xy) = (x) cap (x^2, y): intersection by elimination of t
def intersect(I, J, gens):
    G = groebner([t * f for f in I] + [(1 - t) * g for g in J], t, *gens, order="lex")
    return [g for g in G.exprs if not g.has(t)]
inter = intersect([x], [x**2, y], [x, y])
check_true("(x) cap (x^2,y) = (x^2, xy)", set(groebner(inter, x, y, order="lex").exprs) == set(groebner([x**2, x*y], x, y, order="lex").exprs))
check_true("lcm(4,3) = 12", sp.ilcm(4, 3) == 12)

# Theorem thm:speczx and the figure: x^2+1 mod p splits iff p = 1 mod 4, double root at 2
for p in sp.primerange(3, 200):
    nf = len(sp.factor_list(x**2 + 1, modulus=p)[1])
    if (nf == 2) != (p % 4 == 1): check_true(f"x^2+1 mod {p}", False)
check_true("x^2+1 splits mod p iff p = 1 (4), p < 200", True)
check_true("x^2+1 = (x+1)^2 mod 2", Poly(x**2 + 1 - (x + 1)**2, x, modulus=2).is_zero)
check_true("chain 0 < (x^2+1) < (5, x-2): 2^2+1 = 0 mod 5", (2**2 + 1) % 5 == 0)

# ex:golden
phi = (1 + sqrt(5)) / 2
check_true("phi^2 - phi - 1 = 0", sp.simplify(phi**2 - phi - 1) == 0)
s_ = sqrt(2) + sqrt(3)
check_true("(sqrt2+sqrt3)^4 - 10(...)^2 + 1 = 0", sp.simplify(expand(s_**4 - 10 * s_**2 + 1)) == 0)
# ex:hyperbola: y^2 - (x+y)y + 1 = 1 - xy
check_true("y^2-(x+y)y+1 = 1-xy", expand(y**2 - (x + y) * y + 1 - (1 - x * y)) == 0)
# Lemma lem:noethervar: base-r exponents distinct
import itertools
r, n = 4, 3
es = {a[2] + a[0] * r + a[1] * r * r for a in itertools.product(range(r), repeat=n)}
check_true("e(alpha) injective on exponents < r", len(es) == r**n)

# ---- New numbers printed in the rewrite (c5: examples, workshop, exercises) ----
from fractions import Fraction as Fr
from itertools import product as iprod

# Opening: fractions with denominators prime to 3
check_true("1/2+1/5 = 7/10", Fr(1,2)+Fr(1,5) == Fr(7,10))
check_true("2/7 * 5/4 = 5/14", Fr(2,7)*Fr(5,4) == Fr(5,14))
check_true("chain (0) < (x^2+1) < (5,x-2): x-2 | x^2+1 mod 5", Poly(x**2+1, x, modulus=5).rem(Poly(x-2, x, modulus=5)).is_zero)

# (Z/6)_2: pairs (r,s), s in {1,2,4}, relation t(rs'-r's)=0 mod 6 for some t in S
S6 = [1, 2, 4]
pairs = [(r, s) for r in range(6) for s in S6]
def rel(a, b):
    return any((tt * (a[0]*b[1] - b[0]*a[1])) % 6 == 0 for tt in S6)
classes = []
for p_ in pairs:
    for c in classes:
        if rel(p_, c[0]): c.append(p_); break
    else: classes.append([p_])
check_true("(Z/6)_2 has exactly 3 elements", len(classes) == 3)
check_true("3/1 = 0/1 in (Z/6)_2", rel((3,1),(0,1)))
check_true("1/1 = 4/1 and 1/2 = 2/1 in (Z/6)_2", rel((1,1),(4,1)) and rel((1,2),(2,1)))
check_true("r/1 depends only on r mod 3", all(rel((r,1),(r%3,1)) for r in range(6)))
check_true("3/1 != 0/1 without t (3*1-0*1 = 3 != 0 mod 6)", (3*1 - 0*1) % 6 != 0)

# Z[1/6]: 1/4 = 9/36; 2 * 3/6 = 1; Z[1/6]/(5) = F_5 since 6 = 1 mod 5
check_true("1/4 = 9/36", Fr(1,4) == Fr(9,36))
check_true("2 * (3/6) = 1", 2*Fr(3,6) == 1)
check_true("6 = 1 mod 5", 6 % 5 == 1)

# Z/8 local: nonunits {0,2,4,6} form an ideal; Z/6 has two maximal ideals
units8 = [a for a in range(8) if any(a*b % 8 == 1 for b in range(8))]
check_true("units of Z/8 are 1,3,5,7", units8 == [1,3,5,7])
non8 = [a for a in range(8) if a not in units8]
check_true("nonunits of Z/8 closed under + and Z/8-multiples", all((a+b)%8 in non8 and (a*c)%8 in non8 for a in non8 for b in non8 for c in range(8)))

# Z_(5): 10 and 15 in 5Z_(5)/25Z_(5) = F_5 are 2 and 3, proportional; 15 = 10 * 3/2
check_true("15 = 10 * (3/2), and 2,3 units at 5", Fr(15) == 10*Fr(3,2) and 2 % 5 and 3 % 5)
check_true("3 = 4*2 mod 5", (4*2) % 5 == 3)

# Example: 0 -> Z -2-> Z -> Z/2 -> 0 localised at (3): 2 kills Z/2 and 2 is not in (3)
check_true("2 * 1 = 0 in Z/2 and 3 does not divide 2", (2*1) % 2 == 0 and 2 % 3 != 0)

# Closed sets of Spec Z: V(12) = {2,3}, V(120) = {2,3,5}, V(gcd(12,10)) = V(2)
check_true("V(12) = {(2),(3)}", set(sp.primefactors(12)) == {2,3})
check_true("V(12) u V(10) = V(120) = {(2),(3),(5)}", set(sp.primefactors(120)) == {2,3,5} == set(sp.primefactors(12)) | set(sp.primefactors(10)))
check_true("V(12) n V(10) = V(2)", sp.gcd(12,10) == 2)

# Primes of Z[x]: (5, x^2+1) is not prime since x^2+1 = (x-2)(x+2) mod 5
check_true("x^2+1 = (x-2)(x+2) mod 5", Poly(x**2+1 - (x-2)*(x+2), x, modulus=5).is_zero)

# 1/2 is not integral over Z: 2^n (1/2)^n + ... is odd; Z[sqrt2] = Z + Z sqrt2
check_true("sqrt2^2 = 2", sqrt(2)**2 == 2)

# Z[i]: 5 = (2+i)(2-i), 13 = (3+2i)(3-2i), 2 = -i(1+i)^2, i-5 = (3+2i)(-1+i), 3+2i = 2(i-5)+13
I_ = sp.I
check_true("5 = (2+i)(2-i)", expand((2+I_)*(2-I_)) == 5)
check_true("13 = (3+2i)(3-2i)", expand((3+2*I_)*(3-2*I_)) == 13)
check_true("2 = -i(1+i)^2", expand(-I_*(1+I_)**2) == 2)
check_true("i-5 = (3+2i)(-1+i)", expand((3+2*I_)*(-1+I_)) == I_-5)
check_true("3+2i = 2(i-5)+13", expand(2*(I_-5)+13) == 3+2*I_)
check_true("i = -2 mod (2+i): (-2)^2+1 = 5", (-2)**2 + 1 == 5)
check_true("a+bi = (a-2b) + b(i+2): residues are integers", all(expand((a+b*I_) - (a-2*b) - b*(I_+2)) == 0 for a in range(-3,4) for b in range(-3,4)))
check_true("circle over x=2: y^2 = 1-4 = -3, roots 2 +- i sqrt3", 1 - 2**2 == -3)
check_true("x^2+1 irreducible mod 3", len(sp.factor_list(x**2+1, modulus=3)[1]) == 1)
check_true("x^2+1 = (x-5)(x+5) mod 13", Poly(x**2+1 - (x-5)*(x+5), x, modulus=13).is_zero)
check_true("x^2+1 = (x+1)^2 mod 2 and (1+i)^2 = 2i", expand((1+I_)**2) == 2*I_)

# Crossing lines K[x,y]/(xy): x^2 - (x+y) x = -xy; s^n = x^n + y^n mod xy
check_true("x^2 - (x+y)x = -xy", expand(x**2 - (x+y)*x + x*y) == 0)
for n_ in range(1, 6):
    rem = sp.reduced(expand((x+y)**n_), [x*y], x, y)[1]
    if expand(rem - x**n_ - y**n_) != 0: check_true(f"(x+y)^{n_} mod xy", False)
check_true("(x+y)^n = x^n + y^n mod xy, n <= 5", True)

# Noether substitution example: x = y + z^3 in x^2 + xz + 1, weights 6, 4, 0
z = symbols("z")
g = expand((y + z**3)**2 + (y + z**3)*z + 1)
check_true("x^2+xz+1 after x=y+z^3 has leading term z^6", Poly(g, z).degree() == 6 and Poly(g, z).LC() == 1)
check_true("weights 3a+b of x^2, xz, 1 are 6, 4, 0", [3*2+0, 3*1+1, 0] == [6, 4, 0])

# (x^2, xy) is not primary: x*y in I, x not in I, y^n not in I (I in (x))
G = groebner([x**2, x*y], x, y, order="lex")
check_true("xy in I", G.contains(x*y))
check_true("x not in I, y^5 not in I", (not G.contains(x)) and (not G.contains(y**5)))
check_true("(I:y) = (x) and (I:x) = (x,y): x*y, y*x, x*x in I", G.contains(x*y) and G.contains(x*x))

# Workshop: m/m^2 = (x,y)/((x,y)^2 + (f)); dimension 2 - rank of linear part
def mm2_dim(f, X=x, Y=y):
    f = expand(f)
    assert f.subs({X: 0, Y: 0}) == 0
    a, b = f.coeff(X, 1).subs(Y, 0), f.coeff(Y, 1).subs(X, 0)
    return 2 - (1 if (a, b) != (0, 0) else 0)
check_true("parabola y - x^2: one generator", mm2_dim(y - x**2) == 1)
check_true("cusp y^2 - x^3: two generators", mm2_dim(y**2 - x**3) == 2)
u = symbols("u")
circ = expand((u+1)**2 + y**2 - 1)
check_true("circle at (1,0): f = 2u + u^2 + y^2", expand(circ - (2*u + u**2 + y**2)) == 0)
check_true("circle at (1,0): one generator when 2 != 0", mm2_dim(circ, u, y) == 1)
check_true("char 2: x^2+y^2+1 = (x+y+1)^2", Poly(x**2 + y**2 + 1 - (x + y + 1)**2, x, y, modulus=2).is_zero)
# New exercise c5:ex:tangents
check_true("y - x^3: 1", mm2_dim(y - x**3) == 1)
check_true("xy: 2", mm2_dim(x*y) == 2)
check_true("y^2 - x^2 - x^3: 2", mm2_dim(y**2 - x**2 - x**3) == 2)
check_true("x - y^2 + xy: 1", mm2_dim(x - y**2 + x*y) == 1)
check_true("y^2 - x^2 - x^3 = (y-x)(y+x) - x^3", expand((y-x)*(y+x) - x**3 - (y**2 - x**2 - x**3)) == 0)
# The cusp is integral over K[x]: y^2 - x^3 monic in y
check_true("y^2 - x^3 monic in y", Poly(y**2 - x**3, y).LC() == 1)
# Bridge: (2, 1+sqrt-5)^2 = (2) in Z[sqrt-5]
w = sqrt(-5)
gens = [4, expand(2*(1+w)), expand((1+w)**2)]
check_true("(1+sqrt-5)^2 = -4 + 2 sqrt-5", gens[2] == -4 + 2*w)
check_true("2 = (2+2w) - (-4+2w) - 4", expand(gens[1] - gens[2] - 4) == 2)
check_true("6 = (1+sqrt-5)(1-sqrt-5)", expand((1+w)*(1-w)) == 6)
finish()
