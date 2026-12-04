"""Volume 10, Chapter 8 (Group cohomology): the carry, H^2 of cyclic groups, the extensions of order 100, Q_8, order 20."""
import itertools, math
from fractions import Fraction
from common import check_true, finish

b = 10
c = lambda x, y: 1 if x + y >= b else 0
# carry is a cocycle (trivial action): c(y,z) + c(x,y+z) = c(x+y,z) + c(x,y)
check_true("carry is a 2-cocycle", all(c(y, z) + c(x, (y + z) % b) == c((x + y) % b, z) + c(x, y) for x in range(b) for y in range(b) for z in range(b)))
# (a,x) <-> 10a + x is an isomorphism Z/10 x_c Z/10 -> Z/100
add = lambda P, Q: ((P[0] + Q[0] + c(P[1], Q[1])) % b, (P[1] + Q[1]) % b)
check_true("carry group is Z/100", all((lambda S: (10 * S[0] + S[1]) % 100 == (10 * P[0] + P[1] + 10 * Q[0] + Q[1]) % 100)(add(P, Q)) for P in itertools.product(range(b), repeat=2) for Q in itertools.product(range(b), repeat=2)))
# ex:carry10: isomorphism type of E_a from element orders
def invariants(a):
    def op(P, Q): return ((P[0] + Q[0] + a * c(P[1], Q[1])) % b, (P[1] + Q[1]) % b)
    def order(P):
        Q, k = P, 1
        while Q != (0, 0): Q, k = op(Q, P), k + 1
        return k
    return sorted(order(P) for P in itertools.product(range(b), repeat=2))
def orders_of(ns):   # element orders of Z/n1 x Z/n2
    return sorted(math.lcm(ns[0] // math.gcd(ns[0], x), ns[1] // math.gcd(ns[1], y)) for x in range(ns[0]) for y in range(ns[1]))
expected = {0: (10, 10), 5: (20, 5)}
for a in range(10):
    target = (100, 1) if math.gcd(a, 10) == 1 else (50, 2) if a in (2, 4, 6, 8) else expected[a]
    if invariants(a) != orders_of(target): check_true(f"E_{a}", False)
check_true("E_a types: Z/100 (a unit), Z/50xZ/2 (a even), Z/20xZ/5 (a=5), (Z/10)^2 (a=0)", True)
check_true("phi(10) = 4 extensions with middle group Z/100", sum(1 for a in range(10) if math.gcd(a, 10) == 1) == 4)

# Example ex:pythagoras: (m+ni)^2/(m^2+n^2) lies on the circle
check_true("rational points on the circle", all(Fraction(m*m - n*n, m*m + n*n)**2 + Fraction(2*m*n, m*m + n*n)**2 == 1 for m in range(1, 8) for n in range(1, 8)))

# ex:quaternion: cocycle values f(i,i) = f(j,j) = f(k,k) = -1, f(i,j) = 1, f(j,i) = -1
# quaternion units as (sign, letter); multiplication table
tab = {("1", x): (1, x) for x in "1ijk"}
tab.update({(x, "1"): (1, x) for x in "1ijk"})
tab.update({("i", "i"): (-1, "1"), ("j", "j"): (-1, "1"), ("k", "k"): (-1, "1"), ("i", "j"): (1, "k"), ("j", "i"): (-1, "k"),
            ("j", "k"): (1, "i"), ("k", "j"): (-1, "i"), ("k", "i"): (1, "j"), ("i", "k"): (-1, "j")})
check_true("Q8 cocycle diagonal is -1", all(tab[(x, x)][0] == -1 for x in "ijk"))
check_true("Q8 cocycle f(i,j)=1, f(j,i)=-1", tab[("i", "j")][0] == 1 and tab[("j", "i")][0] == -1)

# ex:order20: homomorphisms Q -> Z/4 up to Aut(Q): Z/4 gives 3 classes, (Z/2)^2 gives 2 -> five groups
z4 = [k for k in range(4)]                     # hom Z/4 -> Z/4 determined by image of 1
classes_z4 = {frozenset({k, (-k) % 4}) for k in z4}
check_true("Z/4 -> Aut(Z/5): 3 classes up to Aut(Z/4)", len(classes_z4) == 3)

# ---- numbers added in the Volume 1 style rewrite ----
from fractions import Fraction as Fr
# opening and workshop: balanced digits -4..5 carry for 25 of 100 pairs, ordinary for 45; balanced = f_1 + db
rep = {d % 10: d for d in range(-4, 6)}
bal = lambda x, y: (rep[x] + rep[y] - rep[(x + y) % 10]) // 10
check_true("ordinary carry nonzero for 45 pairs", sum(c(x, y) != 0 for x in range(10) for y in range(10)) == 45)
check_true("balanced carry nonzero for 25 pairs", sum(bal(x, y) != 0 for x in range(10) for y in range(10)) == 25)
check_true("balanced: 3+3 carries 1, (-3)+(-3) carries -1", bal(3, 3) == 1 and bal(7, 7) == -1)
bb = lambda x: -1 if x >= 6 else 0
check_true("balanced carry = f_1 + db, b = -1 on 6..9", all(bal(x, y) == c(x, y) + bb(y) - bb((x + y) % 10) + bb(x) for x in range(10) for y in range(10)))
check_true("every digit system: ten copies of 1+10k give 10 mod 100", all((10 * (1 + 10 * k)) % 100 == 10 for k in range(10)))
# base-two carry is a normalised cocycle
c2 = lambda x, y: 1 if x + y >= 2 else 0
check_true("binary carry cocycle", all(c2(y, z) + c2(x, (y + z) % 2) == c2((x + y) % 2, z) + c2(x, y) for x in range(2) for y in range(2) for z in range(2)))
# half-angle example: b = 1 + x, x = 3/5 + 4/5 i
def cdiv(p, q):  # exact complex division with Fractions, p=(a,b)
    a, b = p; c_, d = q; n = c_ * c_ + d * d
    return ((a * c_ + b * d) / n, (b * c_ - a * d) / n)
x = (Fr(3, 5), Fr(4, 5)); bh = (1 + x[0], x[1])
check_true("b = 8/5 + 4/5 i and b/conj(b) = x", bh == (Fr(8, 5), Fr(4, 5)) and cdiv(bh, (bh[0], -bh[1])) == x)
check_true("(8+4i)^2/80 = (48+64i)/80", (64 - 16, 2 * 8 * 4) == (48, 64))
check_true("x=-1: b=i gives i/(-i) = -1; recipe with c=i gives 2i", cdiv((0, 1), (0, -1)) == (-1, 0) and (0 + 0, 1 + 1) == (0, 2))
check_true("m=2,n=1 gives 3/5 + 4/5 i", (Fr(4 - 1, 5), Fr(4, 5)) == x)
# additive recipe on Q(sqrt2): c = 1/2, x = sqrt2, b = x*sigma(c) = sqrt2/2, b - sigma(b) = sqrt2 (coefficient of sqrt2)
check_true("additive recipe on Q(sqrt2)", Fr(1, 2) - (-Fr(1, 2)) == 1 and Fr(1, 2) * 2 == 1)
# odometer: order of t in E_a is 10 * ord(a); rows visited are multiples of a
def t_orbit(a):
    P, seen = (0, 0), set()
    while True:
        P = ((P[0] + a * c(P[1], 1)) % 10, (P[1] + 1) % 10); seen.add(P)
        if P == (0, 0): return seen
check_true("orders 20, 50, 100 for a = 5, 2, 3", [len(t_orbit(a)) for a in (5, 2, 3)] == [20, 50, 100])
# E_3: kernel generator (1,0) is t^70
pw, P = {}, (0, 0)
for k in range(1, 101):
    P = ((P[0] + 3 * c(P[1], 1)) % 10, (P[1] + 1) % 10); pw[k] = P
check_true("in E_3, t^10 = (3,0) and (1,0) = t^70", pw[10] == (3, 0) and [k for k in pw if pw[k] == (1, 0)] == [70])
# order six: H^2(Z/2, Z/3) = A^G/N(A) = 0 for both actions
for name, act in (("trivial", lambda a: a), ("inversion", lambda a: (-a) % 3)):
    fixed = {a for a in range(3) if act(a) == a}; norm = {(a + act(a)) % 3 for a in range(3)}
    check_true(f"H^2(Z/2,Z/3) = 0, {name} action", fixed <= norm)
# averaging example on Z/3 with inversion: f(sigma)=1, a = 1 gives da(sigma) = 1
check_true("averaging example", (1 - (-1)) % 3 == 2 and ((-1) - 1) % 3 == 1)
# S_3: (12)(123)(12) = (132); H^1(Z/2,Z/3) inversion = 0
comp = lambda p, q: tuple(p[q[i]] for i in range(3))
s12, r = (1, 0, 2), (1, 2, 0)
check_true("(12)(123)(12) = (123)^-1", comp(comp(s12, r), s12) == tuple(sorted(range(3), key=lambda i: r[i])))
check_true("principal values -2a cover Z/3", {(-2 * a) % 3 for a in range(3)} == {0, 1, 2})
# Z/4 sections: both choices double to 2
check_true("Z/4 defects", [(s1 + s1) % 4 for s1 in (1, 3)] == [2, 2])
# workshop mission: balanced ternary
s3 = {0: 0, 1: 1, 2: -1}
bt = lambda x, y: (s3[x] + s3[y] - s3[(x + y) % 3]) // 3
f13 = lambda x, y: 1 if x + y >= 3 else 0
b3 = lambda x: -1 if x == 2 else 0
check_true("balanced ternary table", bt(1, 1) == 1 and bt(2, 2) == -1 and all(bt(x, y) == 0 for x in range(3) for y in range(3) if (x, y) not in ((1, 1), (2, 2))))
check_true("balanced ternary = f_1 + db", all(bt(x, y) == f13(x, y) + b3(y) - b3((x + y) % 3) + b3(x) for x in range(3) for y in range(3)))
# c8:ex:ninths: in E_2 (base 3), (1,0) = t^6; no unit u with u = 1 mod 3 and 3u = 6 mod 9
P, pw3 = (0, 0), {}
for k in range(1, 10):
    P = ((P[0] + 2 * f13(P[1], 1)) % 3, (P[1] + 1) % 3); pw3[k] = P
check_true("E_2 base three: t^3=(2,0), t^6=(1,0), order 9", pw3[3] == (2, 0) and pw3[6] == (1, 0) and pw3[9] == (0, 0) and all(pw3[k] != (0, 0) for k in range(1, 9)))
check_true("no equivalence between inclusions 3 and 6", not any(u % 3 == 1 and (3 * u) % 9 == 6 for u in range(9) if math.gcd(u, 9) == 1))
# c8:ex:squaremirrors: conjugation x -> x + 2a in Z/4 gives classes {0,2},{1,3}
check_true("D4 mirror classes", {frozenset((x + 2 * a) % 4 for a in range(4)) for x in range(4)} == {frozenset({0, 2}), frozenset({1, 3})})
# c8:ex:eight: F_8 with a^3 = a + 1
def mul8(x, y):
    r = 0
    for i in range(3):
        if y >> i & 1: r ^= x << i
    for d in (4, 3):
        if r >> d & 1: r ^= 0b1011 << (d - 3)
    return r
sq8 = lambda y: mul8(y, y)
tr8 = lambda y: y ^ sq8(y) ^ sq8(sq8(y))
check_true("F_8: every nonzero norm is 1", all(mul8(y, mul8(sq8(y), sq8(sq8(y)))) == 1 for y in range(1, 8)))
check_true("F_8: alpha^4 = alpha^2 + alpha", sq8(sq8(2)) == 0b110)
check_true("F_8: trace zero set {0, a, a^2, a^2+a}", {y for y in range(8) if tr8(y) == 0} == {0, 0b010, 0b100, 0b110})
check_true("F_8: b = x^2 solves b + b^2 = x for trace-zero x", all(sq8(y) ^ sq8(sq8(y)) == y for y in range(8) if tr8(y) == 0))
check_true("F_8: solutions for x = alpha are a^2 and a^2+1", [b for b in range(8) if b ^ sq8(b) == 0b010] == [0b100, 0b101])
finish()
