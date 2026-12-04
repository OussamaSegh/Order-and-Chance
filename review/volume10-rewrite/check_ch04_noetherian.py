"""Volume 10, Chapter 4 (Noetherian rings): the Groebner basis of ex:groebnerhand and the other computed examples."""
import sympy as sp, itertools, cmath
from common import check, check_true, finish
X, Y, Z = sp.symbols("X Y Z")
G = sp.groebner([X**2 - Y, X**3 - X], X, Y, order="lex")
check_true("reduced lex basis {X^2-Y, XY-X, Y^2-Y}", set(G.exprs) == {X**2 - Y, X*Y - X, Y**2 - Y})
sols = sp.solve(list(G.exprs), [X, Y], dict=True)
check_true("V(I) = {(0,0),(1,1),(-1,1)}", {(s_[X], s_[Y]) for s_ in sols} == {(0, 0), (1, 1), (-1, 1)})
# Each S-polynomial printed in the solution
g1, g2, g3, g4 = X**2 - Y, X**3 - X, X*Y - X, Y**2 - Y
check_true("S(g2,g1) = XY - X", sp.expand(g2 - X*g1) == X*Y - X)
check_true("S(g1,g3) = X^2 - Y^2", sp.expand(Y*g1 - X*g3) == X**2 - Y**2)
check_true("S(g1,g4) = X^2 Y - Y^3", sp.expand(Y**2*g1 - X**2*g4) == X**2*Y - Y**3)
check_true("g2 = X g1 + g3", sp.expand(X*g1 + g3 - g2) == 0)
# ex:radicals: radical of (X^2 Y, X Y^2) is (XY)
check_true("(XY)^2 = X * XY^2", sp.expand((X*Y)**2 - X*(X*Y**2)) == 0)
# ex:colouring: the triangle is 3-colourable; K4 is not (ideal is the unit ideal)
def ideal(edges, n):
    xs = sp.symbols(f"x0:{n}")
    return [x**3 - 1 for x in xs] + [xs[u]**2 + xs[u]*xs[v] + xs[v]**2 for u, v in edges], xs
I3, xs3 = ideal([(0, 1), (1, 2), (0, 2)], 3)
I4, xs4 = ideal([(i, j) for i in range(4) for j in range(i + 1, 4)], 4)
check_true("triangle: ideal proper", sp.groebner(I3, *xs3).exprs != [1])
check_true("K4: ideal is (1)", sp.groebner(I4, *xs4).exprs == [1])
w = cmath.exp(2j * cmath.pi / 3)
check_true("x^2+xy+y^2 = 0 for distinct cube roots", all(abs(a*a + a*b + b*b) < 1e-12 for a, b in itertools.permutations([1, w, w*w], 2)))

# ---- numbers added in the Volume 1 style rewrite ----
from sympy.polys.orderings import lex as LEX, grevlex as GREVLEX
# discriminant invariant under x -> x + t y
a, b, c, t = sp.symbols("a b c t")
check_true("discriminant unchanged by x->x+ty", sp.expand((2*a*t + b)**2 - 4*a*(a*t**2 + b*t + c) - (b**2 - 4*a*c)) == 0)
# opening game: 15 legal squares above the bottom row after X^2Y^3, X^5Y, Y^7, XY^4
moves = [(2, 3), (5, 1), (0, 7), (1, 4)]
legal = [(i, j) for i in range(20) for j in range(1, 20) if not any(i >= p and j >= q for p, q in moves)]
check_true("15 legal squares above bottom row", len(legal) == 15)
check_true("XY^4 legal after first three moves", not any(1 >= p and 4 >= q for p, q in moves[:3]))
# chains from (12): longest has 3 steps (Omega(12) = 3)
check_true("12 has 3 prime factors with multiplicity", sum(sp.factorint(12).values()) == 3)
# leading coefficients example: f = 3X^3+6X+8 = 3X*X^2 + 3*2X + 2*4
check_true("3X^3+6X+8 decomposition", sp.expand(3*X*X**2 + 3*2*X + 2*4 - (3*X**3 + 6*X + 8)) == 0)
# Y^k - X^{2k} divisible by Y - X^2
check_true("Y^k-X^2k divisible by Y-X^2", all(sp.rem(Y**k - X**(2*k), Y - X**2, Y) == 0 for k in range(1, 8)))
# circle and diagonal
check_true("V(X^2+Y^2-1, X-Y)", set(map(tuple, sp.solve([X**2 + Y**2 - 1, X - Y], [X, Y]))) == {(sp.sqrt(2)/2, sp.sqrt(2)/2), (-sp.sqrt(2)/2, -sp.sqrt(2)/2)})
# certificates
check_true("1 = Y*X - (XY-1)", sp.expand(Y*X - (X*Y - 1)) == 1)
sols = sp.solve([X**2 + Y**2 - 1, X + Y - 2], [X, Y])
check_true("circle/line meet at 1 +- i/sqrt2", set(sols) == {(1 - sp.I/sp.sqrt(2), 1 + sp.I/sp.sqrt(2)), (1 + sp.I/sp.sqrt(2), 1 - sp.I/sp.sqrt(2))})
check_true("discriminant of 2x^2-4x+3 is -8", sp.discriminant(2*X**2 - 4*X + 3, X) == -8)
check_true("X^a (X-1)^b nonzero at X=-1", all(((-1)**aa*(-2)**bb) != 0 for aa in range(5) for bb in range(5)))
check_true("X^2Y-2 = (X-1)(X+1)Y + (Y-2)", sp.expand((X - 1)*(X + 1)*Y + (Y - 2) - (X**2*Y - 2)) == 0)
check_true("Rabinowitsch: 1 = Y^2 X^2 + (1+XY)(1-XY)", sp.expand(Y**2*X**2 + (1 + X*Y)*(1 - X*Y)) == 1)
# monomial orders
mons = [X**2*Z, X*Y**2, X*Y*Z, Y**3, Z**3]
key = lambda m, o: o(sp.Poly(m, X, Y, Z).monoms()[0])
check_true("lex order", sorted(mons, key=lambda m: key(m, LEX), reverse=True) == [X**2*Z, X*Y**2, X*Y*Z, Y**3, Z**3])
check_true("grevlex order", sorted(mons, key=lambda m: key(m, GREVLEX), reverse=True) == [X*Y**2, Y**3, X**2*Z, X*Y*Z, Z**3])
# division example (Cox-Little-O'Shea)
f = X**2*Y + X*Y**2 + Y**2
check_true("division, g1 first", sp.expand((X + Y)*(X*Y - 1) + (Y**2 - 1) + (X + Y + 1) - f) == 0)
check_true("division, g2 first", sp.expand((X + 1)*(Y**2 - 1) + X*(X*Y - 1) + (2*X + 1) - f) == 0)
check_true("X-Y = Y(XY-1) - X(Y^2-1)", sp.expand(Y*(X*Y - 1) - X*(Y**2 - 1) - (X - Y)) == 0)
check_true("f(1,1) = 3", f.subs({X: 1, Y: 1}) == 3)
check_true("f(-1,-1) = -1", f.subs({X: -1, Y: -1}) == -1)
check_true("V(XY-1,Y^2-1) = {(1,1),(-1,-1)}", set(map(tuple, sp.solve([X*Y - 1, Y**2 - 1], [X, Y]))) == {(1, 1), (-1, -1)})
check_true("X^5-X = (X^2-1)(X^3+X)", sp.expand((X**2 - 1)*(X**3 + X) - (X**5 - X)) == 0)
# elimination: circle and parabola
G = sp.groebner([X**2 + Y**2 - 1, X**2 - Y], X, Y, order="lex")
check_true("circle/parabola basis {X^2-Y, Y^2+Y-1}", set(G.exprs) == {X**2 - Y, Y**2 + Y - 1})
g1_, g2_ = X**2 - Y, Y**2 + Y - 1
s = sp.expand(Y**2*g1_ - X**2*g2_)
check_true("S = -X^2Y + X^2 - Y^3", s == -X**2*Y + X**2 - Y**3)
check_true("S reduces to 0", sp.expand(s + Y*g1_ - g1_ + Y*g2_) == 0)
r1 = (-1 + sp.sqrt(5))/2
check("y root 0.618", float(r1), 0.618, 5e-4)
check("y root -1.618", float((-1 - sp.sqrt(5))/2), -1.618, 5e-4)
check("x = 0.786", float(sp.sqrt(r1)), 0.786, 5e-4)
# workshop mission
Gm = sp.groebner([X**2 - Y, Y**2 - X], X, Y, order="lex")
check_true("mission basis {X-Y^2, Y^4-Y}", set(Gm.exprs) == {X - Y**2, Y**4 - Y})
check_true("X^2-Y = (X-Y^2)(X+Y^2) + Y^4-Y", sp.expand((X - Y**2)*(X + Y**2) + Y**4 - Y - (X**2 - Y)) == 0)
check_true("mission S reduces", sp.expand(Y**4*(X - Y**2) - X*(Y**4 - Y) - Y*(X - Y**2) + Y**2*(Y**4 - Y)) == 0)
check_true("mission has 4 solutions", len(sp.solve(Gm.exprs, [X, Y], dict=True)) == 4)
check_true("(X^2,Y): 1 solution", len(sp.solve([X**2, Y], [X, Y], dict=True)) == 1)
# new exercises
x_, y_ = X, Y
f1, f2, f3 = x_ + y_ - 1, x_**2 + y_**2 - 1, x_*y_ - 1
check_true("c4:ex:certificate identity", sp.expand(sp.Rational(1, 2)*(f1*(x_ + y_ + 1) - f2 - 2*f3)) == 1)
check_true("pairs 1,3 roots of t^2-t+1", sp.expand(((1 + sp.sqrt(3)*sp.I)/2)**2 - (1 + sp.sqrt(3)*sp.I)/2 + 1) == 0)
u, v = (sp.sqrt(3) + sp.I)/2, (sp.sqrt(3) - sp.I)/2
check_true("pairs 2,3 solution", sp.simplify(u**2 + v**2 - 1) == 0 and sp.simplify(u*v - 1) == 0)
Gf = sp.groebner([Y - X**2, X*Y], X, Y, order="lex")
check_true("fat point basis {X^2-Y, XY, Y^2}", set(Gf.exprs) == {X**2 - Y, X*Y, Y**2})
check_true("X^3 = X(X^2-Y) + XY", sp.expand(X*(X**2 - Y) + X*Y - X**3) == 0)
check_true("fat point solutions", sp.solve(Gf.exprs, [X, Y], dict=True) == [{X: 0, Y: 0}])
finish()
