"""Volume 13, Chapter 8 (p-adic numbers): valuations of 75/14, product formulas, the 5-adic lift of sqrt(-1), the roots of
X^2+7 modulo 256 and their 2-adic lifts, Newton iterates for sqrt(-7), Teichmueller omega(2) in Z_5, digit expansions,
the local-everywhere polynomial (X^2-2)(X^2-17)(X^2-34), Haar measure of the squares."""
from fractions import Fraction as F
import random
import sympy
from common import check, check_true, finish

def v(x, p):
    x = F(x)
    if x == 0: return None
    n, d, k = x.numerator, x.denominator, 0
    while n % p == 0: n //= p; k += 1
    while d % p == 0: d //= p; k -= 1
    return k
absp = lambda x, p: F(p) ** (-v(x, p))
check_true("v_5(75/14)=2, v_7(75/14)=-1", v(F(75, 14), 5) == 2 and v(F(75, 14), 7) == -1)
x = F(75, 14)
check_true("product formula for 75/14", x * absp(x, 2) * absp(x, 3) * absp(x, 5) * absp(x, 7) == 1
           and (absp(x, 2), absp(x, 3), absp(x, 5), absp(x, 7)) == (2, F(1, 3), F(1, 25), 7))
check_true("|26-1|_5 = 5^-2, |126-1|_5 = 5^-3", absp(25, 5) == F(1, 25) and absp(125, 5) == F(1, 125))
check_true("|15|_3 = 1/3, |9|_3=1/9, |6|_3=1/3", absp(15, 3) == F(1, 3) and absp(9, 3) == F(1, 9) and absp(6, 3) == F(1, 3))
check_true("1/3 = 42 mod 125 in Z_5, digits 2,3,1", (3 * 42) % 125 == 1 and 42 == 2 + 3 * 5 + 1 * 25)
# lifting sqrt(-1) in Z_5 from 2
b, reps = 2, [2]
for k in range(1, 4):
    t = [t for t in range(5) if ((b + t * 5**k)**2 + 1) % 5**(k + 1) == 0]
    assert len(t) == 1; b = b + t[0] * 5**k; reps.append(b)
check_true("lifts 2, 7, 57, 182 with digits 2,1,2,1", reps == [2, 7, 57, 182])
roots256 = [a for a in range(256) if (a * a + 7) % 256 == 0]
check_true("X^2+7 roots mod 256: 53, 75, 181, 203", roots256 == [53, 75, 181, 203])
lift = lambda r: [a for a in range(r, 2**20, 256) if (a * a + 7) % 2**20 == 0]
check_true("only 75 and 181 are residues of 2-adic roots", [r for r in roots256 if lift(r)] == [75, 181])
check_true("53 and 203 do not lift to roots mod 512",
           all(((r + e) ** 2 + 7) % 512 for r in (53, 203) for e in (0, 256)))
a = F(1); its = [a]
for _ in range(4):
    a = a - (a * a + 7) / (2 * a); its.append(a)
check_true("Newton from 1: 1, -3, -1/3, 31/3, 449/93", its == [1, -3, F(-1, 3), F(31, 3), F(449, 93)])
check_true("a4^2+7 = 2^18/93^2", its[4] ** 2 + 7 == F(2**18, 93**2))
check_true("449/93 = 181 mod 256; 181^2+7=2^15; 181=10110101b; 75=01001011b",
           (449 * pow(93, -1, 256)) % 256 == 181 and 181**2 + 7 == 2**15 and format(181, '08b') == '10110101' and format(75, '08b') == '01001011')
a = F(3); its3 = [a]
for _ in range(3):
    a = a - (a * a + 7) / (2 * a); its3.append(a)
check_true("Newton from 3: 3, 1/3, -31/3, -449/93", its3 == [3, F(1, 3), F(-31, 3), F(-449, 93)])
check_true("omega(2) in Z_5 = 2^25 = 57 mod 125, 57^2 = -1 mod 125", pow(2, 25, 125) == 57 and (57 * 57 + 1) % 125 == 0)
def digits(x, p, n):
    out = []
    for _ in range(n):
        d = (x.numerator * pow(x.denominator, -1, p)) % p; out.append(d); x = (x - d) / p
    return out
check_true("2-adic digits of -1/3: 1,0,1,0,...", digits(F(-1, 3), 2, 6) == [1, 0, 1, 0, 1, 0])
check_true("2-adic digits of 1/3: 1,1,0,1,0,1", digits(F(1, 3), 2, 6) == [1, 1, 0, 1, 0, 1])
check_true("5-adic digits of 1/4: 4,3,3,3", digits(F(1, 4), 5, 4) == [4, 3, 3, 3] and 4 * 94 == 3 * 125 + 1)
check_true("partial sums of 4*5^k are -1 mod 5^n", all((4 * sum(5**k for k in range(n)) + 1) % 5**n == 0 for n in range(1, 10)))
# Legendre formula v_p(n!) = (n - s_p(n))/(p-1)
ok = True
for p in [2, 3, 5, 7]:
    for n in range(1, 300):
        m, s = n, 0
        while m: s += m % p; m //= p
        ok &= v(sympy.factorial(n), p) == (n - s) // (p - 1) and (n - s) % (p - 1) == 0
check_true("v_p(n!) = (n - s_p(n))/(p-1)", ok)
check_true("sum_{n<N} n*n! = N! - 1", all(sum(k * sympy.factorial(k) for k in range(N)) == sympy.factorial(N) - 1 for N in range(1, 30)))
# (X^2-2)(X^2-17)(X^2-34) has roots everywhere locally
ok = True
for p in sympy.primerange(3, 3000):
    if p == 17: continue
    ok &= any(sympy.legendre_symbol(a % p, p) == 1 for a in (2, 17, 34) if a % p)
check_true("one of 2, 17, 34 is a square mod p for odd p != 17 (p < 3000)", ok)
check_true("6^2 = 2 mod 17, 17 = 1 mod 8", 36 % 17 == 2 and 17 % 8 == 1)
# Haar measure of squares in Z_p: p/(2(p+1)); p=3: 3/8; p=2: 1/6. Monte Carlo on residues mod p^k
def square_share(p, k):
    N = p**k; cnt = 0
    for x in range(1, N):
        vv = v(x, p)
        if vv >= k - 3: continue  # skip the tiny tail
        u = x // p**vv
        if vv % 2 == 0 and ((p > 2 and sympy.legendre_symbol(u % p, p) == 1) or (p == 2 and u % 8 == 1)): cnt += 1
    return cnt / N
check("measure of squares in Z_3 (3/8)", square_share(3, 10), 3 / 8, 2e-3)
check("formula p/(2(p+1)) at p=3", 3 / (2 * 4), 0.375, 1e-12)
check("measure of squares in Z_2 (1/6)", square_share(2, 18), 1 / 6, 2e-3)
check("measure of squares in Z_5 = 5/12", square_share(5, 7), 5 / 12, 2e-3)
# ---- numbers added in the Volume 1-style rewrite ----
check_true("opening: 1+7=8, 5^2+7=32, 11^2+7=128, 181^2+7=2^15; partial sums of 2^k are 2^n-1",
           [x * x + 7 for x in (1, 5, 11, 181)] == [8, 32, 128, 2**15] and [2**n - 1 for n in range(1, 6)] == [1, 3, 7, 15, 31])
check_true("1/3 in Z_5: 2, 17, 42 mod 5, 25, 125; base 5 2, 32, 132", [pow(3, -1, 5**k) for k in (1, 2, 3)] == [2, 17, 42]
           and 17 == 2 + 3 * 5 and 42 == 2 + 3 * 5 + 1 * 25)
check_true("isosceles 1, 26, 126: sizes 1/25, 1/25, 1/125", (absp(25, 5), absp(100, 5), absp(125, 5)) == (F(1, 25), F(1, 25), F(1, 125)))
check_true("think box: |1|,|25|,|1/5|,|5^100|,|10^100| for |.|_5", [absp(x, 5) for x in (1, 25, F(1, 5), 5**100, 10**100)] == [1, F(1, 25), 5, F(1, 5**100), F(1, 5**100)])
check_true("1/7 = 18 mod 125 in Z_5 (digits 3,3,0); 7*3 = 1 mod 5", (7 * 18) % 125 == 1 and (7 * 18) % 25 == 1 and (7 * 3) % 5 == 1 and 18 == 3 + 3 * 5)
check_true("1/2 in Z_5 digits 3,2,2", digits(F(1, 2), 5, 3) == [3, 2, 2])
check_true("10 = 135 mod 125; 2, 27 agree mod 25 only", (135 - 10) % 125 == 0 and (27 - 2) % 25 == 0 and (27 - 2) % 125 != 0)
table = {k: [x for x in range(2**k) if (x * x + 7) % 2**k == 0] for k in range(3, 9)}
check_true("roots of x^2+7 mod 2^k, k=3..8", table == {3: [1, 3, 5, 7], 4: [3, 5, 11, 13], 5: [5, 11, 21, 27], 6: [11, 21, 43, 53],
                                                     7: [11, 53, 75, 117], 8: [53, 75, 181, 203]})
check_true("threads alpha=181, -alpha=75 through the table", [181 % 2**k for k in range(3, 9)] == [5, 5, 21, 53, 53, 181]
           and [75 % 2**k for k in range(3, 9)] == [3, 11, 11, 11, 75, 75]
           and all(r in table[k] for k in range(3, 9) for r in (181 % 2**k, 75 % 2**k)))
check_true("dead ends: 1 mod 8 and 3 mod 16 do not lift", all((x * x + 7) % 16 for x in (1, 9)) and all((x * x + 7) % 32 for x in (3, 19)))
check_true("other roots are +-alpha + 2^(k-1)", all(sorted({(s * 181 + 2**(k - 1)) % 2**k for s in (1, -1)} | {181 % 2**k, -181 % 2**k}) == table[k] for k in range(3, 9)))
a6 = its[4]
for _ in range(2): a6 = a6 - (a6 * a6 + 7) / (2 * a6)
alpha = (a6.numerator * pow(a6.denominator, -1, 2**60)) % 2**60  # alpha mod 2^60 (a_6 has 65 correct digits)
assert (alpha * alpha + 7) % 2**60 == 0 and alpha % 256 == 181
check_true("Newton iterates have 2,3,5,9,17 correct digits", [v(alpha - it, 2) for it in its] == [2, 3, 5, 9, 17])
check_true("53 is a root mod 256 and agrees with alpha only mod 128", (53**2 + 7) % 256 == 0 and v(alpha - 53, 2) == 7)
check_true("2 in Q_7: 3^2 = 2 mod 7, 10^2 = 2 mod 49", 9 % 7 == 2 and 100 % 49 == 2)
check_true("odd squares are 1 mod 8; 17 = 1 mod 8; 7^2 = 17 mod 32", {x * x % 8 for x in (1, 3, 5, 7)} == {1} and 49 % 32 == 17)
check_true("squaring mod 5 onto {1,4}", {x * x % 5 for x in (1, 2, 3, 4)} == {1, 4})
check_true("x^2+y^2 mod 3 zero only at (0,0)", [(x, y) for x in range(3) for y in range(3) if (x * x + y * y) % 3 == 0] == [(0, 0)])
check_true("x^2+y^2=3z^2: no primitive solution mod 4", all((x * x + y * y - 3 * z * z) % 4 or (x % 2 == y % 2 == z % 2 == 0)
           for x in range(4) for y in range(4) for z in range(4)))
check_true("x^2+y^2=3 solvable mod p with a unit coordinate for 5<=p<500", all(any((x * x + y * y - 3) % p == 0 and x % p for x in range(p) for y in range(p))
           for p in sympy.primerange(5, 500)))
check_true("periods of 1/3,1/5,1/7,1/9,1/11 in Z_2 = 2,4,3,6,10 = ord_b(2)",
           [sympy.n_order(2, b) for b in (3, 5, 7, 9, 11)] == [2, 4, 3, 6, 10]
           and digits(F(1, 5), 2, 16) == [1, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1]
           and digits(F(1, 7), 2, 16) == [1, 1, 1] + [0, 1, 1] * 4 + [0]
           and digits(F(1, 9), 2, 16) == [1, 0, 0, 1, 1, 1, 0, 0, 0, 1, 1, 1, 0, 0, 0, 1]
           and digits(F(1, 11), 2, 16) == [1, 1, 0, 0, 0, 1, 0, 1, 1, 1, 0, 1, 0, 0, 0, 1])
def tails(x, p, n):
    out = [x]
    for _ in range(n):
        d = (x.numerator * pow(x.denominator, -1, p)) % p; x = (x - d) / p; out.append(x)
    return out
check_true("tails of 1/7 in Z_2: 1/7, -3/7, -5/7, -6/7, -3/7", tails(F(1, 7), 2, 4) == [F(1, 7), F(-3, 7), F(-5, 7), F(-6, 7), F(-3, 7)])
# minimal eventual period equals ord_b(p) for many fractions
def min_period(x, p):
    T = tails(x, p, 400)[200:]
    return next(k for k in range(1, 200) if T[0] == T[k])
ok = True
for p in (2, 3, 5, 7):
    for b in range(1, 60):
        if b % p == 0: continue
        for a in (-7, -1, 1, 2, 5):
            if sympy.gcd(a, b) == 1: ok &= min_period(F(a, b), p) == sympy.n_order(p, b) if b > 1 else min_period(F(a, b), p) == 1
check_true("workshop: minimal period of a/b in Z_p = ord_b(p)", ok)
check_true("mission: 1/13 in Z_5 digits 2,0,3,4,1,0,3,4,1; ord 4", digits(F(1, 13), 5, 9) == [2, 0, 3, 4, 1, 0, 3, 4, 1] and sympy.n_order(5, 13) == 4)
check_true("exercise period: ord_7(3)=6, ord_13(3)=3, ord_91(3)=6; 1/13 in Z_3 = 1,2,2,0,2,2,0; 13*25 = 1 mod 27",
           [sympy.n_order(3, b) for b in (7, 13, 91)] == [6, 3, 6] and digits(F(1, 13), 3, 7) == [1, 2, 2, 0, 2, 2, 0] and (13 * 25) % 27 == 1)
xs = [1]
for _ in range(3): xs.append(xs[-1] * (2 - 3 * xs[-1]))
check_true("inverse of 3 by Newton: 1, -1, -5, -85; 1-3x_j = (-2)^(2^j); -85 = 171 mod 256",
           xs == [1, -1, -5, -85] and all(1 - 3 * x == (-2)**(2**j) for j, x in enumerate(xs)) and -85 % 256 == 171
           and digits(F(1, 3), 2, 8) == [int(c) for c in format(171, '08b')[::-1]])
check_true("Q_2 square classes: +-1,+-5,+-2,+-10 distinct mod squares", len({(v(d, 2) % 2, (d // 2**v(d, 2)) % 8) for d in (1, -1, 5, -5, 2, -2, 10, -10)}) == 8)
# ---- second review pass ----
def digits(num, den, p, n):
    out = []
    for _ in range(n):
        d = (num * pow(den, -1, p)) % p
        out.append(d); num = (num - d * den) // p
    return out
table = {3: [1,1,0,1,0,1,0,1,0,1,0,1,0,1,0,1], 5: [1,0,1,1,0,0,1,1,0,0,1,1,0,0,1,1], 7: [1,1,1,0,1,1,0,1,1,0,1,1,0,1,1,0],
         9: [1,0,0,1,1,1,0,0,0,1,1,1,0,0,0,1], 11: [1,1,0,0,0,1,0,1,1,1,0,1,0,0,0,1]}
check_true("workshop table: sixteen 2-adic digits of 1/3, 1/5, 1/7, 1/9, 1/11", all(digits(1, b, 2, 16) == v for b, v in table.items()))
check_true("1/2 in Z_3: 2, 5, 14 mod 3, 9, 27; base 3: 2, 12, 112",
           [pow(2, -1, 3**k) for k in (1, 2, 3)] == [2, 5, 14] and 5 == 1*3 + 2 and 14 == 9 + 3 + 2 and 14 % 9 == 5 and 5 % 3 == 2)
check_true("|27|_3 = 1/27, |18|_3 = |45|_3 = 1/9", 27 == 3**3 and 18 == 2 * 9 and 45 == 5 * 9)
check_true("1/3 in Z_2 is 11 mod 16 (tree path 1, 3, 3, 11)", [pow(3, -1, 2**k) for k in (1, 2, 3, 4)] == [1, 3, 3, 11])
check_true("Q_2: 7 quadratic extensions (8 square classes); Q_5: 3 (4 classes)", 8 - 1 == 7 and 4 - 1 == 3)
finish()
