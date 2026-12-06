"""Volume 13, Chapter 4 (ideals and splitting): the splitting data of Examples cubesplit and zetap, the figure of cycle
types of X^5-X-1 (17 982 primes, deviation 0.003), disc(Phi_l), and Exercise stickelbergerp on Q(cbrt2)."""
from collections import Counter
from sympy import symbols, Poly, factor_list, primerange, discriminant, cyclotomic_poly, legendre_symbol, n_order, primitive_root, GF, factorint, isprime
from sympy.combinatorics import Permutation
from itertools import permutations
from common import check, check_true, finish
X = symbols("X")
def degs(f, p):
    return sorted(Poly(g, X, modulus=p).degree() for g, e in Poly(f, X, modulus=p).factor_list()[1] for _ in range(e))
check_true("X^3-2 mod 5 = (X-3)(X^2+3X+4)", sorted(str(g.as_expr()) for g, e in Poly(X**3 - 2, X, modulus=5).factor_list()[1]) == sorted([str(Poly(X - 3, X, modulus=5).as_expr()), str(Poly(X**2 + 3*X + 4, X, modulus=5).as_expr())]))
check_true("X^3-2 mod 7 irreducible", degs(X**3 - 2, 7) == [3])
check_true("roots of X^3-2 mod 31 are 4,7,20", sorted(x for x in range(31) if (x**3 - 2) % 31 == 0) == [4, 7, 20])
check_true("2 generates F_29^*", primitive_root(29) == 2)
check_true("primitive 7th roots mod 29 = powers of 16: 16,24,7,25,23,20", [pow(16, k, 29) for k in range(1, 7)] == [16, 24, 7, 25, 23, 20])
check_true("order of 13 mod 7 is 2; of 2 and 11 is 3", n_order(13, 7) == 2 and n_order(2, 7) == 3 and n_order(11, 7) == 3)
check_true("Phi_7 mod 2 = two cubics", degs(cyclotomic_poly(7, X), 2) == [3, 3])
for l in [3, 5, 7, 11, 13]:
    check_true(f"disc Phi_{l} = +-{l}^{l-2}", abs(discriminant(cyclotomic_poly(l, X), X)) == l**(l - 2))
f = X**5 - X - 1
check_true("disc X^5-X-1 = 2869 = 19*151", discriminant(f, X) == 2869 and factorint(2869) == {19: 1, 151: 1})
check_true("X^5-X-1 mod 5 irreducible", degs(f, 5) == [5])
check_true("X^5-X-1 mod 2 = (2)(3)", degs(f, 2) == [2, 3])
cnt = Counter(); n = 0
for p in primerange(2, 200000):
    if 2869 % p == 0: continue
    cnt[tuple(degs(f, p))] += 1; n += 1
check_true(f"primes < 2e5 not dividing 2869: {n}", n == 17982)
s5 = Counter(tuple(sorted(Permutation(list(q)).cycle_structure_list if False else [len(c) for c in Permutation(list(q)).full_cyclic_form])) for q in permutations(range(5)))
exp = {(1,1,1,1,1): 1, (1,1,1,2): 10, (1,1,3): 20, (1,2,2): 15, (1,4): 30, (2,3): 20, (5,): 24}
check_true("S5 cycle type counts 1,10,20,15,30,20,24", dict(s5) == exp)
dev = max(abs(cnt[k] / n - v / 120) for k, v in exp.items())
check(f"largest deviation", dev, 0.003, 0.0005)
check_true("S5: proportion with a fixed point = 76/120", sum(v for k, v in exp.items() if 1 in k) == 76)
# Exercise stickelbergerp on Q(cbrt2), d_K=-108: (d_K/p) = (-1)^{n-g}
for p, g in [(5, 2), (7, 1), (31, 3)]:
    check_true(f"p={p}: (-108/p) = (-1)^(3-{g})", legendre_symbol(-108 % p, p) == (-1) ** (3 - g))
# Exercise sqrtm10: 2+-sqrt(-10) norm 14; P=(2,sqrt-10) not principal: a^2+10b^2 != 2
check_true("a^2+10b^2 never 2 or 7", all(a*a + 10*b*b not in (2, 7) for a in range(-5, 6) for b in range(-2, 3)))

# ---- New numbers of the Volume 1-style rewrite ----
from sympy import Matrix, sqrt, Rational, expand, simplify, cbrt, pi, nsimplify, minimal_polynomial
def nroots(f, p):
    return sorted(x for x in range(p) if Poly(f, X).eval(x) % p == 0)
# Opening: cube roots of 2 modulo p
check_true("cube roots of 2: p=5 -> [3], p=7 -> [], p=31 -> [4,7,20]", nroots(X**3-2,5)==[3] and nroots(X**3-2,7)==[] and nroots(X**3-2,31)==[4,7,20])
check_true("4^3=2+2*31, 7^3=2+11*31, 20^3=2+258*31", 4**3==2+2*31 and 7**3==2+11*31 and 20**3==2+258*31)
check_true("cubes mod 7 are 0,1,6", sorted(set(x**3 % 7 for x in range(7)))==[0,1,6])
cnt100 = Counter(len(nroots(X**3-2,p)) for p in primerange(2,100))
check_true("primes<100: 14 with one root, 2 with three, 9 with none", cnt100 == Counter({1:14,3:2,0:9}))
check_true("primes<100 with three roots are 31, 43", [p for p in primerange(2,100) if len(nroots(X**3-2,p))==3]==[31,43])
check_true("11 primes = 1 mod 3 below 100", len([p for p in primerange(2,100) if p%3==1])==11)
def ncube(p):
    if p in (2,3) or p%3==2: return 1
    return 3 if pow(2,(p-1)//3,p)==1 else 0
ps = list(primerange(2,10**6)); c6 = Counter(ncube(p) for p in ps)
check_true("78498 primes below 10^6", len(ps)==78498)
check(f"share with 3 roots", c6[3]/len(ps), 0.1660, 0.00005)
check(f"share with 1 root", c6[1]/len(ps), 0.5002, 0.00005)
check(f"share with 0 roots", c6[0]/len(ps), 0.3338, 0.00005)
check_true("average fixed points in S3 = 1", sum(len([i for i in range(3) if q[i]==i]) for q in permutations(range(3)))==6)
# Z[i]/(2+i): a+bi -> a-2b mod 5; classes of 0,i,1+i,2i,1+2i
check_true("i,1+i,2i,1+2i = 3,4,1,2 mod (2+i)", [(a-2*b)%5 for a,b in [(0,1),(1,1),(0,2),(1,2)]]==[3,4,1,2])
check_true("det [[2,-1],[1,2]] = 5", Matrix([[2,-1],[1,2]]).det()==5)
# Ideals of Z[sqrt-5] as Z-lattices (a,b) <-> a+b*sqrt(-5); HNF comparison
def mul(x,y): return (x[0]*y[0]-5*x[1]*y[1], x[0]*y[1]+x[1]*y[0])
def lattice(gens):
    vecs=[]
    for g in gens: vecs += [g, mul(g,(0,1))]
    from sympy.matrices.normalforms import hermite_normal_form
    M=Matrix(vecs).T
    H=hermite_normal_form(M)
    return H
def prod(I,J): return [mul(a,b) for a in I for b in J]
P=[(2,0),(1,1)]; Q=[(3,0),(1,1)]; Qb=[(3,0),(1,-1)]
check_true("p^2=(2)", lattice(prod(P,P))==lattice([(2,0)]))
check_true("q qbar=(3)", lattice(prod(Q,Qb))==lattice([(3,0)]))
check_true("p q=(1+sqrt-5)", lattice(prod(P,Q))==lattice([(1,1)]))
check_true("p qbar=(1-sqrt-5)", lattice(prod(P,Qb))==lattice([(1,-1)]))
check_true("norms 4,9,6,6 and a^2+5b^2 never 2,3", all(a*a+5*b*b not in (2,3,7) for a in range(-4,5) for b in range(-2,3)))
# (1-sqrt-5)/2 * p in O: 2x = 1-sqrt-5, (1+sqrt-5)x = 3
check_true("(1+sqrt-5)(1-sqrt-5)/2 = 3", mul((1,1),(1,-1))==(6,0))
# 21 = (1+2s)(1-2s) = (4+s)(4-s); ideal pairings
R=[(7,0),(-3,1)]; Rb=[(7,0),(3,1)]
check_true("21 = (1+2s)(1-2s) = (4+s)(4-s)", mul((1,2),(1,-2))==(21,0) and mul((4,1),(4,-1))==(21,0))
check_true("(7) = r rbar", lattice(prod(R,Rb))==lattice([(7,0)]))
check_true("(1+2s)=qbar r, (1-2s)=q rbar", lattice(prod(Qb,R))==lattice([(1,2)]) and lattice(prod(Q,Rb))==lattice([(1,-2)]))
check_true("(4+s)=q r, (4-s)=qbar rbar", lattice(prod(Q,R))==lattice([(4,1)]) and lattice(prod(Qb,Rb))==lattice([(4,-1)]))
check_true("X^2+5 mod 7 roots 3,4", nroots(X**2+5,7)==[3,4])
# trace form of Z[i]
check_true("trace form det = -4", Matrix([[2,0],[0,-2]]).det()==-4)
# cbrt 10 relations
t = cbrt(10); b = (1+t+t**2)/3
check_true("(theta-1)beta=3, beta^2=beta+theta+2", simplify(expand((t-1)*b)-3)==0 and simplify(expand(b**2-b-t-2))==0)
check_true("beta^3-beta^2-3beta-3=0", simplify(expand(b**3-b**2-3*b-3))==0)
check_true("Y^3-Y^2-3Y-3 = Y^2(Y-1) mod 3", Poly(X**3-X**2-3*X-3, X, modulus=3)==Poly(X**2*(X-1), X, modulus=3))
# Phi_7 mod 2
check_true("Phi_7 = (X^3+X+1)(X^3+X^2+1) mod 2", Poly(cyclotomic_poly(7,X),X,modulus=2)==Poly((X**3+X+1)*(X**3+X**2+1),X,modulus=2))
check_true("order of 3 mod 7 is 6", n_order(3,7)==6)
# S5 / A5 fixed-point shares
check_true("A5: 36 of 60 even permutations have a fixed point", sum(1 for q in permutations(range(5)) if Permutation(list(q)).is_even and any(q[i]==i for i in range(5)))==36)
# X^3-3X+1
g = X**3-3*X+1
check_true("disc X^3-3X+1 = 81", discriminant(g,X)==81)
check_true("roots of X^3-3X+1 for p<40: three for 17,19,37, none otherwise (p!=3)", [p for p in primerange(2,40) if len(nroots(g,p))==3]==[17,19,37] and all(len(nroots(g,p)) in (0,3) for p in primerange(2,40) if p!=3))
check_true("X^3-3X+1 = (X-2)^3 mod 3", Poly(g,X,modulus=3)==Poly((X-2)**3,X,modulus=3))
check_true("p<3000, p!=3: three roots iff p = +-1 mod 9", all((len(nroots(g,p))==3)==(p%9 in (1,8)) for p in primerange(5,3000)))
check_true("roots mod 17 are 7,13,14; 7^3-21+1=323=19*17", nroots(g,17)==[7,13,14] and 323==19*17)
check_true("2cos(2pi/9) has minimal polynomial X^3-3X+1", minimal_polynomial(2*__import__('sympy').cos(2*pi/9), X)==g)
# Minkowski bound for Q(cbrt2): (4/pi) 3!/27 sqrt(108)
import math
check("Minkowski bound Q(cbrt2)", (4/math.pi)*6/27*math.sqrt(108), 2.94, 0.005)
finish()
