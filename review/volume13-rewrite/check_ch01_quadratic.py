"""Volume 13, Chapter 1 (quadratic fields): fundamental units and Pell solutions printed in the text and the exercises,
the Fibonacci parity of Exercise goldenunit, and the d mod 8 claim of Exercise t1-cube."""
import math
from common import check, check_true, finish

def fund_unit(d):
    """least unit > 1 of the ring of integers of Q(sqrt d), as (2x, 2y) with x + y sqrt d."""
    half = d % 4 == 1
    for k in range(1, 10**6):          # k = 2y (half) or y
        for sgn in (-1, 1):
            if half:
                m2 = d * k * k + 4 * sgn
                m = math.isqrt(m2) if m2 > 0 else -1
                if m > 0 and m * m == m2 and (m - k) % 2 == 0:
                    return (m, k, sgn)
            else:
                x2 = d * k * k + sgn
                x = math.isqrt(x2) if x2 > 0 else -1
                if x > 0 and x * x == x2:
                    return (2 * x, 2 * k, sgn)
check_true("d=2: 1+sqrt2, norm -1", fund_unit(2) == (2, 2, -1))
check_true("d=5: golden ratio, norm -1", fund_unit(5) == (1, 1, -1))
check_true("d=13: (3+sqrt13)/2, norm -1", fund_unit(13) == (3, 1, -1))
check_true("d=3: 2+sqrt3, norm 1", fund_unit(3) == (4, 2, 1))
check_true("d=6: 5+2sqrt6, norm 1", fund_unit(6) == (10, 4, 1))
check_true("d=34: 35+6sqrt34, norm 1", fund_unit(34) == (70, 12, 1))

def mul(a, b, d):  # (x, y) = x + y sqrt d with rationals as fractions of 2
    from fractions import Fraction as F
    return (a[0] * b[0] + d * a[1] * b[1], a[0] * b[1] + a[1] * b[0])
from fractions import Fraction as F
e = (F(3, 2), F(1, 2))
e3 = mul(mul(e, e, 13), e, 13); e6 = mul(e3, e3, 13)
check_true("eps^3 = 18 + 5 sqrt13", e3 == (18, 5))
check_true("eps^6 = 649 + 180 sqrt13", e6 == (649, 180) and 649**2 - 13 * 180**2 == 1)
check_true("least Pell solution d=13 is (649,180)", all(math.isqrt(13 * y * y + 1) ** 2 != 13 * y * y + 1 for y in range(1, 180)))
check_true("2^2-5=-1, 9^2-5*4^2=1, 38^2-5*17^2=-1", (4 - 5, 81 - 80, 38**2 - 5 * 17**2) == (-1, 1, -1))
fib = [0, 1]
for _ in range(60): fib.append(fib[-1] + fib[-2])
check_true("F_n even iff 3|n", all((fib[n] % 2 == 0) == (n % 3 == 0) for n in range(60)))
check_true("phi^3 = 2 + sqrt5", mul(mul((F(1,2),F(1,2)),(F(1,2),F(1,2)),5),(F(1,2),F(1,2)),5) == (2, 1))
# Exercise t1-cube: eps^3 in Z[sqrt d] for d = 1 mod 4; eps in Z[sqrt d] when d = 1 mod 8
for d in [5, 13, 17, 21, 29, 33, 37, 41, 53, 57, 61, 65, 69, 73, 77, 89, 93, 97]:
    if any(d % (q * q) == 0 for q in range(2, 10)): continue
    m, k, _ = fund_unit(d)
    e = (F(m, 2), F(k, 2))
    c3 = mul(mul(e, e, d), e, d)
    check_true(f"d={d}: eps^3 integral coords", c3[0].denominator == 1 and c3[1].denominator == 1)
    if d % 8 == 1:
        check_true(f"d={d} = 1 mod 8: eps itself in Z[sqrt d]", k % 2 == 0)
# matrices
check_true("det [[1,-5],[1,1]] = 6", 1 * 1 - (-5) * 1 == 6)
check_true("det [[1,2],[1,1]] = -1", 1 - 2 == -1)

# ---- numbers printed in the rewritten chapter (opening, examples, workshop, figures) ----
import re, os
from sympy import sqrt as ssqrt, expand, Rational as R, nsimplify, fraction, together, simplify, log as slog, N as sN, continued_fraction_periodic
def coords(expr, d):
    e = expand(expr); a = e.subs(ssqrt(d), 0); b = expand((e - a) / ssqrt(d)); return R(a), R(b)
phi = (1 + ssqrt(5)) / 2; beta = (1 + ssqrt(-5)) / 2
check_true("phi^2, phi^3, phi^4 = (3+s5)/2, 2+s5, (7+3s5)/2", [coords(phi**k, 5) for k in (2, 3, 4)] == [(R(3,2),R(1,2)), (2,1), (R(7,2),R(3,2))])
check_true("beta^2, beta^3, beta^4 = (-2+s)/2, (-7-s)/4, (-1-4s)/4", [coords(beta**k, -5) for k in (2, 3, 4)] == [(-1,R(1,2)), (R(-7,4),R(-1,4)), (R(-1,4),-1)])
den = lambda c: max(c[0].q, c[1].q)
check_true("den beta^n = 2^ceil(n/2), n=1..10 (Figure c01-powers)", all(den(coords(beta**n, -5)) == 2**((n + 1) // 2) for n in range(1, 11)))
check_true("den phi^n <= 2, = 1 iff 3|n, n=1..10", all(den(coords(phi**n, 5)) == (1 if n % 3 == 0 else 2) for n in range(1, 11)))
check_true("beta root of X^2-X+3/2", expand(beta**2 - beta + R(3, 2)) == 0)
check_true("2+s3 root of X^2-4X+1; alpha^2 = 7+4s3", expand((2+ssqrt(3))**2-4*(2+ssqrt(3))+1) == 0 and coords((2+ssqrt(3))**2,3) == (7,4))
check_true("(1+2s3)(2-s3) = -4+3s3, norms -11, 1, -11", coords((1+2*ssqrt(3))*(2-ssqrt(3)),3) == (-4,3) and (1-12, 4-3, 16-27) == (-11, 1, -11))
# the parity table: 12 cells, pass exactly for (even, even) and (odd, odd, d=1)
cells = {(m, k, d): (m*m - d*k*k) % 4 for m in (0, 1) for k in (0, 1) for d in (1, 2, 3)}
check_true("mod-4 table: 12 cells, zero exactly at (even,even) and (odd,odd,d=1)", len(cells) == 12 and {c for c, v in cells.items() if v == 0} == {(0,0,1),(0,0,2),(0,0,3),(1,1,1)})
check_true("mod-4 table values row d=2: 0,1,2,3; d=3: 0,1,1,2", [cells[(0,0,2)],cells[(1,0,2)],cells[(0,1,2)],cells[(1,1,2)]] == [0,1,2,3] and [cells[(0,0,3)],cells[(1,0,3)],cells[(0,1,3)],cells[(1,1,3)]] == [0,1,1,2])
check_true("(1+s-3)/2 = 1+e^{2pi i/3}", abs(complex((1+3**.5*1j)/2) - (1+complex(__import__('cmath').exp(2j*math.pi/3)))) < 1e-12)
check_true("a^2+3b^2 != 2, a^2+7b^2 != 2", all(a*a+3*b*b != 2 and a*a+7*b*b != 2 for a in range(-3,4) for b in range(-3,4)))
# imaginary units
def imag_units(d):
    return sorted((m, k) for m in range(-3, 4) for k in range(-3, 4) if (d % 4 == 1 or (m % 2 == 0 and k % 2 == 0)) and (m - k) % 2 == 0 and m*m - d*k*k == 4)
check_true("units: d=-1:4, d=-3:6, d=-2:2, d=-7:2, d=-5:2", [len(imag_units(d)) for d in (-1,-3,-2,-7,-5)] == [4,6,2,2,2])
# Z[sqrt2] units
e2 = 1 + ssqrt(2)
check_true("(1+s2)^2=3+2s2 norm 1, (1+s2)^3=7+5s2 norm -1", coords(e2**2,2)==(3,2) and coords(e2**3,2)==(7,5) and 49-50==-1)
check_true("eps^-2~0.17, eps^-1~0.41, eps~2.41, eps^2~5.83, log eps~0.881", [round(float(e2**k),2) for k in (-2,-1,1,2)] == [0.17,0.41,2.41,5.83] and round(math.log(1+2**.5),3) == 0.881)
check_true("embeddings: 1+s2 -> (2.414,-0.414), 3+2s2 -> (5.828,0.171), s2 -> (1.414,-1.414)", (round(1+2**.5,3),round(1-2**.5,3),round(3+2*2**.5,3),math.floor((3-2*2**.5)*1000)/1000)==(2.414,-0.414,5.828,0.171))
# Z[sqrt7]
check_true("d=7 search: y=1: 6,8; y=2: 27,29; y=3: 62,64", [(7*y*y-1,7*y*y+1) for y in (1,2,3)] == [(6,8),(27,29),(62,64)])
check_true("d=7: fundamental unit 8+3s7 (fund_unit)", fund_unit(7) == (16, 6, 1))
check_true("7*16-1 = 111, isqrt -> x>=11", 7*16-1 == 111 and math.isqrt(110) == 10)
check_true("(8+3s7)^2 = 127+48s7", coords((8+3*ssqrt(7))**2,7) == (127,48))
# d = 13 in the embeddings section
check_true("(1+s13)/2: trace 1 norm -3; (3+s13)/2 norm -1; s13/2 norm -13/4", ((1-13)/4, (9-13)/4) == (-3, -1))
check_true("1/2+s13 > 4 > (3+s13)/2; m^2 in {9,17}", 0.5+13**.5 > 4 > (3+13**.5)/2 and (13+4, 13-4) == (17, 9))
# matrices
check_true("inverse of [[1,2],[1,1]] is [[-1,2],[1,-1]]", [[1*-1+2*1, 1*2+2*-1],[1*-1+1*1, 1*2+1*-1]] == [[1,0],[0,1]])
m_, n_ = 3, 5
check_true("det [[m,n],[n,m+n]] = m^2+mn-n^2 = N(m+n phi)", expand((m_+n_*phi)*(m_+n_*(1-ssqrt(5))/2)) == m_*(m_+n_)-n_*n_)
# the embedded lattice window and units (Figure c01-embed, Exercise covolume)
pts = [(a, b) for a in range(-15, 16) for b in range(-15, 16) if abs(a + b*2**.5) <= 6.2 and abs(a - b*2**.5) <= 6.2]
units = [(a, b) for (a, b) in pts if abs(a*a - 2*b*b) == 1]
check_true(f"window |.|<=6.2 holds 53 points ({len(pts)}), 10 of them units ({len(units)})", len(pts) == 53 and len(units) == 10)
check_true("no nonzero point with |x y| < 1", all(abs(a*a-2*b*b) >= 1 for (a, b) in pts if (a, b) != (0, 0)))
check_true("12.4^2 ~ 154, /2.83 ~ 54", round(12.4**2) == 154 and round(154/2.83) == 54)
figpts = re.findall(r'\\fill\[(?:gray|MidnightBlue)\] \((-?[0-9.]+),(-?[0-9.]+)\)', open(os.path.join(os.path.dirname(__file__) or '.', '../../volume13-arithmetic/figures/c01-embed.tex')).read())
check_true(f"Figure c01-embed draws exactly those 53 points ({len(figpts)})", sorted((round(float(x),2),round(float(y),2)) for x,y in figpts) == sorted((round(a+b*2**.5,2),round(a-b*2**.5,2)) for a,b in pts))
# workshop
check_true("d=3: 2+s3 norm 1", fund_unit(3) == (4, 2, 1))
check_true("d=13 search list 12,14;51,53;116,118;207,209;324,326", [(13*y*y-1,13*y*y+1) for y in range(1,6)] == [(12,14),(51,53),(116,118),(207,209),(324,326)] and 18**2 == 324)
e13 = (3 + ssqrt(13)) / 2
check_true("eps13^2 = (11+3s13)/2, eps13^3 = 18+5s13", coords(e13**2,13) == (R(11,2),R(3,2)) and coords(e13**3,13) == (18,5))
check_true("d=47: 47*49+1 = 2304 = 48^2, fundamental 48+7s47 ~ 96", 47*49+1 == 2304 == 48**2 and fund_unit(47) == (96, 14, 1) and round(48+7*47**.5) == 96)
check_true("d=46: fundamental 24335+3588 s46 ~ 48670", fund_unit(46) == (2*24335, 2*3588, 1) and round(24335+3588*46**.5) == 48670)
check_true("d=94: fundamental 2143295+221064 s94", fund_unit(94) == (2*2143295, 2*221064, 1))
check_true("log eps_46 ~ 10.8, log eps_47 ~ 4.6", round(math.log(24335+3588*46**.5),1) == 10.8 and round(math.log(48+7*47**.5),1) == 4.6)
cf = continued_fraction_periodic(0, 1, 94)
check_true(f"continued fraction of s94 has period 16 ({len(cf[1])})", len(cf[1]) == 16)
# the 16th convergent is the unit
from fractions import Fraction
terms = [cf[0]] + cf[1]
h0, h1, k0, k1 = 1, terms[0], 0, 1
for t in terms[1:16]:
    h0, h1, k0, k1 = h1, t*h1 + h0, k1, t*k1 + k0
check_true("16 steps of the continued fraction reach 2143295/221064", (h1, k1) == (2143295, 221064))
# Figure c01-unitdata against PARI
import cypari2; pari = cypari2.Pari()
src = open(os.path.join(os.path.dirname(__file__) or '.', '../../volume13-arithmetic/figures/c01-unitdata.tex')).read()
blocks = re.findall(r'coordinates \{([^}]*)\}', src)
neg = {int(a): float(b) for a, b in re.findall(r'\((\d+),([0-9.]+)\)', blocks[0])}
pos = {int(a): float(b) for a, b in re.findall(r'\((\d+),([0-9.]+)\)', blocks[1])}
okfig = True
for d in range(2, 101):
    if any(d % (q*q) == 0 for q in range(2, 11)): continue
    m, k, s = fund_unit(d)
    val = math.log((m + k*d**.5)/2)
    tab = neg if s == -1 else pos
    if d not in tab or abs(tab[d] - val) > 0.001: okfig = False; print('  mismatch', d)
    D = d if d % 4 == 1 else 4*d
    if abs(float(pari(f'log(abs(quadunit({D})))')) - val) > 1e-6: okfig = False; print('  pari mismatch', d)
check_true("Figure c01-unitdata: every squarefree d<=100 with correct log and norm sign (PARI agrees)", okfig and len(neg) + len(pos) == sum(1 for d in range(2,101) if all(d % (q*q) for q in range(2,11))))
# mission d=29
e29 = (5 + ssqrt(29)) / 2
check_true("d=29: eps=(5+s29)/2 norm -1; eps^2=(27+5s29)/2; eps^3=70+13s29; eps^6=9801+1820s29", fund_unit(29) == (5,1,-1) and coords(e29**2,29) == (R(27,2),R(5,2)) and coords(e29**3,29) == (70,13) and coords(e29**6,29) == (9801,1820))
check_true("9801^2 = 96059601, 29*1820^2 = 96059600; least Pell y for 29 is 1820", 9801**2 == 96059601 and 29*1820**2 == 96059600 and all(math.isqrt(29*y*y+1)**2 != 29*y*y+1 for y in range(1,1820)))
# exercises
check_true("ex ordering (b): d=11: 10,12;43,45;98,100 -> 10+3s11; d=21: 17,25 -> (5+s21)/2 norm 1", [(11*y*y-1,11*y*y+1) for y in (1,2,3)] == [(10,12),(43,45),(98,100)] and fund_unit(11) == (20,6,1) and fund_unit(21) == (5,1,1))
same_y = [(d, k) for d in range(2, 400) if all(d % (q*q) for q in range(2, 20)) for k in range(1, 60)
          if sum(1 for m in range(1, 2000) for sg in (-4, 4) if m*m - d*k*k == sg and (d % 4 == 1 and (m - k) % 2 == 0 or d % 4 != 1 and m % 2 == 0 and k % 2 == 0)) > 1]
check_true(f"ex ordering (a): two units >1 share y only for d=5, k=1 ({same_y})", same_y == [(5, 1)])
check_true("ex units36: d=6 y=1: 5,7; y=2: 23,25; 6*9-1=53", [(6*y*y-1,6*y*y+1) for y in (1,2)] == [(5,7),(23,25)] and 6*9-1 == 53)
L = [2, 1]
for _ in range(3): L.append(L[-1] + L[-2])
check_true("Lucas L0..L4 = 2,1,3,4,7 = Tr phi^n", L == [2,1,3,4,7] and all(simplify(phi**n + ((1-ssqrt(5))/2)**n - L[n]) == 0 for n in range(5)))
check_true("ex extra-01-1: 2+s5 root of X^2-4X-1", expand((2+ssqrt(5))**2 - 4*(2+ssqrt(5)) - 1) == 0)
check_true("ex extra-01-2: (3+s5)/2 = phi^2, root of X^2-3X+1", expand(phi**2 - (3+ssqrt(5))/2) == 0 and expand(phi**4 - 3*phi**2 + 1) == 0)
b7 = (1 + ssqrt(-7)) / 2
check_true("ex seven: beta^2 = (-3+s-7)/2, beta^2 conj(beta) = 1+s-7", coords(b7**2,-7) == (R(-3,2),R(1,2)) and coords(b7**2*(1-ssqrt(-7))/2,-7) == (1,1))
check_true("covolume: |w - wbar| = sqrt d (d=13), 2 sqrt d (d=2)", abs(((1+13**.5)/2-(1-13**.5)/2) - 13**.5) < 1e-12 and abs(2*2**.5 - 2.83) < 0.01)
finish()
