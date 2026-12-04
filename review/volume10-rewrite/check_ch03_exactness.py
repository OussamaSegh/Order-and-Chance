"""Volume 10, Chapter 3 (Tensors and Exactness): the finite computations of the examples and solutions."""
import math, sympy as sp
from common import check_true, finish

# ex:zmzncomp: Hom(Z/m, Z/n) has gcd(m, n) elements; Z/m (x) Z/n = (Z/n)/m(Z/n) has gcd(m, n) elements
ok_hom = all(sum(1 for x in range(n) if m * x % n == 0) == math.gcd(m, n) for m in range(1, 25) for n in range(1, 25))
ok_ten = all(n // len({m * x % n for x in range(n)}) == math.gcd(m, n) for m in range(1, 25) for n in range(1, 25))
check_true("|Hom(Z/m,Z/n)| = gcd(m,n)", ok_hom); check_true("|Z/m (x) Z/n| = gcd(m,n)", ok_ten)

# ex:whichsplit: section 1 -> 4 in Z/6 has order 3 and maps to 1 mod 3
check_true("4 in Z/6 has order 3 and is 1 mod 3", (3 * 4) % 6 == 0 and 4 % 6 != 0 and 4 % 3 == 1)
check_true("Z/9 has an element of order 9", any(all(k * x % 9 for k in range(1, 9)) for x in range(9)))

# ex:tensoralgebra: X^2 - 3 irreducible over Q(sqrt 2); X^2 + 1 splits over C
x = sp.symbols("x")
check_true("x^2-3 irreducible over Q(sqrt2)", len(sp.factor_list(x**2 - 3, extension=sp.sqrt(2))[1]) == 1)
check_true("x^2+1 = (x-i)(x+i)", sp.expand((x - sp.I) * (x + sp.I)) == x**2 + 1)
a, b = sp.symbols("a b", rational=True)
check_true("no rational a+b sqrt2 with square 3", sp.solve([a**2 + 2*b**2 - 3, 2*a*b], [a, b]) == [] or all(not (s[0].is_rational and s[1].is_rational) for s in sp.solve([a**2 + 2*b**2 - 3, 2*a*b], [a, b])))

# --- numbers printed in the rewritten chapter (examples, figures, workshop, new exercises) ---
# c3:ex:fourelements / Figure c3:fig:z4chase: im(f) = ker(g) = {0,2} for Z/2 -> Z/4 -> Z/2
im_f = {(2 * a) % 4 for a in range(2)}; ker_g = {y for y in range(4) if y % 2 == 0}
check_true("Z/2 -> Z/4 -> Z/2: im f = ker g = {0,2}", im_f == ker_g == {0, 2})
# cokernel paragraph: x -> 4x on Z/6 has values 0,4,2,0,4,2, kernel {0,3}, image {0,2,4}
vals = [(4 * x) % 6 for x in range(6)]
check_true("4x on Z/6: values 0,4,2,0,4,2", vals == [0, 4, 2, 0, 4, 2])
check_true("4x on Z/6: kernel {0,3}, image {0,2,4}", {x for x in range(6) if vals[x] == 0} == {0, 3} and set(vals) == {0, 2, 4})
# think box: Z/4 has an element of order 4, Z/2+Z/2 does not
check_true("Z/4 has 1+1 != 0; Z/2+Z/2 is killed by 2", (1 + 1) % 4 != 0 and all(((2 * a) % 2, (2 * b) % 2) == (0, 0) for a in range(2) for b in range(2)))
# c3:ex:splitplane: phi(x,y) = (y, x-y), inverse (a,c) -> (a+c, a); (3,1) = s(2) + f(1)
phi = lambda x, y: (y, x - y); psi = lambda a, c: (a + c, a)
check_true("phi and phi^{-1} are inverse on a box", all(psi(*phi(x, y)) == (x, y) and phi(*psi(x, y)) == (x, y) for x in range(-5, 6) for y in range(-5, 6)))
check_true("phi(3,1) = (1,2) and (3,1) = (2,0)+(1,1)", phi(3, 1) == (1, 2) and (2 + 1, 0 + 1) == (3, 1))
f_ = lambda a: (a, a); g_ = lambda x, y: x - y; s_ = lambda c: (c, 0); r_ = lambda x, y: y
check_true("r f = id, g s = id, g f = 0", all(r_(*f_(a)) == a and g_(*s_(a)) == a and g_(*f_(a)) == 0 for a in range(-5, 6)))
# c3:ex:snaketrip and think box: lifts 1, 3, -5 of 1 mod 2 give pull-backs 1, 3, -5, all odd: class [1] in Z/2Z
check_true("snake chase: lifts y in {1,3,-5} give x' = (2y)/2 = y, all of class 1 mod 2", all(((2 * y) // 2) % 2 == 1 for y in (1, 3, -5)))
# c3:ex:homrows: Hom(Z/2, Z) = 0 (only 0 is killed by 2 among integers), Hom(Z/2, Z/2) has 2 elements
check_true("Hom(Z/2,Z/2) has two elements", sum(1 for x in range(2) if (2 * x) % 2 == 0) == 2)
# c3:ex:fourtensorsix: 2 = 6 - 4 and |Z/4 (x) Z/6| = gcd(4,6) = 2; (a,b) -> ab mod 2 is well defined on Z/4 x Z/6
check_true("|Z/4 (x) Z/6| = 2 and 6-4 = 2", math.gcd(4, 6) == 2 and 6 - 4 == 2)
check_true("ab mod 2 well defined on Z/4 x Z/6", all(((a + 4 * i) * (b + 6 * j)) % 2 == (a * b) % 2 for a in range(4) for b in range(6) for i in range(-2, 3) for j in range(-2, 3)))
# think box / c3:ex:puretensor: [[1,2],[3,6]] = (1,3)^T (1,2); determinant of identity grid is 1; second decomposition
M = sp.Matrix([[1, 2], [3, 6]])
check_true("[[1,2],[3,6]] = (1,3)^T (1,2)", M == sp.Matrix([1, 3]) * sp.Matrix([[1, 2]]) and M.det() == 0)
check_true("det [[1,0],[0,1]] = 1 and det [[0,1],[-1,0]] = 1", sp.eye(2).det() == 1 and sp.Matrix([[0, 1], [-1, 0]]).det() == 1)
check_true("(e1+e2)(x)f2 - e2(x)(f1+f2) = e1(x)f2 - e2(x)f1", sp.Matrix([1, 1]) * sp.Matrix([[0, 1]]) - sp.Matrix([0, 1]) * sp.Matrix([[1, 1]]) == sp.Matrix([[0, 1], [-1, 0]]))
# c3:ex:tensortwice: doubling on Z/3 sends 0,1,2 to 0,2,1
check_true("doubling on Z/3: 0,2,1", [(2 * x) % 3 for x in range(3)] == [0, 2, 1])
# fractions step 1: 1/1 = 0 in S^{-1}(Z/5) since 5 kills 1
check_true("5 kills 1 in Z/5", 5 % 5 == 0)
# workshop and Figure c3:fig:gcdgrid: |ker(m on Z/n)| = gcd(m,n) = |ker(n on Z/m)| for 1 <= m,n <= 12, and the listed small cases
K = lambda m, n: [x for x in range(n) if (m * x) % n == 0]
check_true("|K(m,n)| = gcd(m,n) = |K(n,m)| for m,n <= 12", all(len(K(m, n)) == math.gcd(m, n) == len(K(n, m)) for m in range(1, 13) for n in range(1, 13)))
check_true("workshop small cases", K(2, 3) == [0] and K(2, 4) == [0, 2] and K(4, 6) == [0, 3] and K(6, 4) == [0, 2]
           and [(4 * x) % 6 for x in range(6)] == [0, 4, 2, 0, 4, 2] and [(6 * x) % 4 for x in range(4)] == [0, 2, 0, 2])
# ex:v10new-ch03-snake: m=6, n=4: kernel {0,3}, image {0,2}, 3 -> 4*3/6 = 2
check_true("snake exercise m=6,n=4", K(4, 6) == [0, 3] and (4 * 3 // 6) % 4 == 2)
# ex:zmzncomp example: Hom(Z/4,Z/6) values {0,3}; ex:whichsplit: 1/6 = 1/2 - 1/3
check_true("Hom(Z/4,Z/6) values {0,3}", [x for x in range(6) if (4 * x) % 6 == 0] == [0, 3])
check_true("1/6 = 1/2 - 1/3", sp.Rational(1, 6) == sp.Rational(1, 2) - sp.Rational(1, 3))
# c3:ex:homz4: elements of Z/4 killed by 2 are {0,2}; Hom(Z/4, Z/4) = Z/4; reduction of {0,2} mod 2 is {0}
check_true("2-torsion of Z/4 is {0,2}, reduces to 0", [x for x in range(4) if (2 * x) % 4 == 0] == [0, 2] and {x % 2 for x in (0, 2)} == {0})
# c3:ex:zfour: maps (2) -> Z/4 have u(2) in {0,2}; each extends (w = 0 or identity); 2y = 1 has no solution in Z/4
check_true("Z/4 self-injective by Baer on the ideal (2)", all(any((w * 2) % 4 == x for w in range(4)) for x in [0, 2]))
check_true("2y = 1 unsolvable in Z/4", all((2 * y) % 4 != 1 for y in range(4)))
check_true("2 x 1 = 1 x 2 = 0 in Z/2 (x) over Z/4: 2*1 mod 2 = 0", (2 * 1) % 2 == 0)
# idempotent exercise: 3^2 = 3 mod 6, 1-3 = 4 mod 6, 3R = {0,3}, 4R = {0,2,4}
check_true("e=3 idempotent mod 6; eR, (1-e)R", (9 % 6 == 3) and (1 - 3) % 6 == 4 and {3 * r % 6 for r in range(6)} == {0, 3} and {4 * r % 6 for r in range(6)} == {0, 2, 4})
finish()
