#!/usr/bin/env python3
"""Volume 7, Chapter 6: the winding numbers of Exercise 6 (three winding numbers) and the crossings of the real axis."""
import cmath, math
from common import check, check_true, finish
def wind(g, a, N=20000):
    tot = 0.0; prev = g(0) - a
    for j in range(1, N + 1):
        cur = g(2 * math.pi * j / N) - a
        tot += cmath.phase(cur / prev); prev = cur
    return tot / (2 * math.pi)
g1 = lambda t: 2 * cmath.exp(2j * t) + cmath.exp(1j * t)
g2 = lambda t: cmath.exp(1j * t) + 2 * cmath.exp(-3j * t)
check("n(gamma_1, 0)", wind(g1, 0), 2, 1e-9)
check("n(gamma_2, 0)", wind(g2, 0), -3, 1e-9)
check("n(gamma_1, 5)", wind(g1, 5), 0, 1e-9)
check("gamma_1(0)", g1(0).real, 3, 1e-12)
check("gamma_1(pi)", g1(math.pi).real, 1, 1e-12)
t = math.acos(-0.25)
check("real part where cos t = -1/4", g1(t).real, -2, 1e-12)
check("imaginary part there", g1(t).imag, 0, 1e-12)
check("derivative of Im at 0", 4 * math.cos(0) + math.cos(0), 5, 0)
check("derivative of Im at pi", 4 * math.cos(2 * math.pi) + math.cos(math.pi), 3, 1e-12)
# --- numbers added in the rewrite ---
from fractions import Fraction as Fr
# opening triangle: rays to the right at height 1
check("edge (4,0)-(1,3) at height 1", 4 - 3 * (1 / 3), 3, 1e-12)
check("edge (0,0)-(1,3) at height 1", 1 / 3, 1 / 3, 0)
# Koch: sides, lengths, area
check_true("Koch sides 3,12,48,192", [3 * 4**n for n in range(4)] == [3, 12, 48, 192])
check_true("Koch lengths 3,4,16/3,64/9", [3 * Fr(4, 3)**n for n in range(4)] == [3, 4, Fr(16, 3), Fr(64, 9)])
check_true("3*4^10", 3 * 4**10 == 3145728)
check("length after 10 steps", 3 * (4 / 3)**10, 53.3, 0.05)
check("length after 10 steps (exercise)", 3 * (4 / 3)**10, 53.27, 0.005)
A = lambda n: 1 + Fr(1, 3) * sum(Fr(4, 9)**(k - 1) for k in range(1, n + 1))
check_true("A1=4/3, A2=40/27", A(1) == Fr(4, 3) and A(2) == Fr(40, 27))
check("area limit 8/5", float(A(200)), 1.6, 1e-12)
# U-shaped polygon: hits of rightward rays (vertical edges x=0,1.5,4.5,6 with y-ranges)
edges = [(0, 0, 4), (6, 0, 4), (4.5, 1.5, 4), (1.5, 1.5, 4)]
hits = lambda x, y: sum(1 for ex, y0, y1 in edges if ex > x and y0 < y < y1)
check_true("U counts A,B,C,D = 3,2,1,0", [hits(0.75, 3), hits(3, 2.4), hits(3, 0.75), hits(7, 4.6)] == [3, 2, 1, 0])
# square lift about 0 and about 3
pts = [1, 1+1j, 1j, -1+1j, -1, -1-1j, -1j, 1-1j, 1]
for a, printed, total in [(0, None, 1), (3, [3.1416, 2.6779, 2.8198, 2.8966, 3.1416, 3.3866, 3.4633, 3.6052, 3.1416], 0)]:
    th = cmath.phase(pts[0] - a); vals = [th]
    for z0, z1 in zip(pts, pts[1:]):
        q = (z1 - a) / (z0 - a); check_true(f"quotient Re>0 (a={a})", q.real > 0)
        if a == 0: check("step pi/4", cmath.phase(q), math.pi / 4, 1e-12)
        th += cmath.phase(q); vals.append(th)
    check(f"winding of square about {a}", (vals[-1] - vals[0]) / (2 * math.pi), total, 1e-12)
    if printed: check_true("argument table about 3", all(abs(u - v) < 5e-5 for u, v in zip(vals, printed)))
check("pi - arctan(1/2)", math.pi - math.atan(0.5), 2.68, 0.005)
check("pi + arctan(1/2)", math.pi + math.atan(0.5), 3.61, 0.005)
# leash
g = lambda t: cmath.exp(1j * t) + 0.9 * cmath.exp(7j * t)
check("dog winds once", wind(g, 0, 200000), 1, 1e-12)
check("closest approach 0.1", min(abs(g(2 * math.pi * j / 100000)) for j in range(100000)), 0.1, 1e-9)
# fixed points of conj(z)^2 and of iz/2+1/2
w = cmath.exp(2j * math.pi / 3)
check_true("fixed points of conj(z)^2", all(abs(z.conjugate()**2 - z) < 1e-12 for z in [0, 1, w, w.conjugate()]))
z = 0.5 / (1 - 0.5j); check("fixed point of iz/2+1/2", abs(z - (0.4 + 0.2j)), 0, 1e-12)
# ellipse x^2+4y^2=1: diameter 2 only at +-1, meets x=0 at +-i/2
check("ellipse at x=0", math.sqrt(1 / 4), 0.5, 0)
# workshop
f = lambda z: complex(0.9 * (1 - 2 * z.imag**2), 0.9 * z.real)
x = (-1 + math.sqrt(1 + 4 * 1.458 * 0.9)) / (2 * 1.458)
check("fixed x", x, 0.5143, 5e-5); check("fixed y", 0.9 * x, 0.4629, 5e-5)
check("two-step factor -3.24y", -3.24 * 0.9 * x, -1.5, 0.01)
orb = [0j]
for _ in range(8): orb.append(f(orb[-1]))
printed = [(0, 0), (0.9, 0), (0.9, 0.81), (-0.281, 0.81), (-0.281, -0.253), (0.785, -0.253), (0.785, 0.706), (0.002, 0.706), (0.002, 0.002)]
check_true("orbit of 0", all(abs(o.real - a) < 5e-4 and abs(o.imag - b) < 5e-4 for o, (a, b) in zip(orb, printed)))
gg = lambda z: z - f(z)
def wsq(x0, x1, y0, y1, N=3000):
    c = [complex(x0, y0), complex(x1, y0), complex(x1, y1), complex(x0, y1), complex(x0, y0)]
    tot = 0; prev = gg(c[0])
    for a, b in zip(c, c[1:]):
        for j in range(1, N + 1):
            cur = gg(a + (b - a) * j / N); tot += cmath.phase(cur / prev); prev = cur
    return tot / (2 * math.pi)
check("w(Q)", wsq(-1, 1, -1, 1), 1, 1e-9)
Q = (-1, 1, -1, 1); kept = []
for step in range(6):
    x0, x1, y0, y1 = Q; xm, ym = (x0 + x1) / 2, (y0 + y1) / 2
    quads = [(x0, xm, y0, ym), (xm, x1, y0, ym), (xm, x1, ym, y1), (x0, xm, ym, y1)]
    ws = [round(wsq(*q)) for q in quads]
    check_true(f"cut {step+1}: one quarter with w=1", sorted(ws) == [0, 0, 0, 1])
    Q = quads[ws.index(1)]; kept.append(Q)
check_true("kept squares", kept == [(0, 1, 0, 1), (0.5, 1, 0, 0.5), (0.5, 0.75, 0.25, 0.5), (0.5, 0.625, 0.375, 0.5), (0.5, 0.5625, 0.4375, 0.5), (0.5, 0.53125, 0.4375, 0.46875)])
check_true("fixed point in last square", 0.5 <= x <= 0.53125 and 0.4375 <= 0.9 * x <= 0.46875)
# mission: constant c = 0.3+0.6i
c = 0.3 + 0.6j
def wc(x0, x1, y0, y1, N=2000):
    cs = [complex(x0, y0), complex(x1, y0), complex(x1, y1), complex(x0, y1), complex(x0, y0)]
    tot = 0; prev = cs[0] - c
    for a, b in zip(cs, cs[1:]):
        for j in range(1, N + 1):
            cur = a + (b - a) * j / N - c; tot += cmath.phase(cur / prev); prev = cur
    return round(tot / (2 * math.pi))
check_true("mission quarters SW,SE,NE,NW = 0,0,1,0", [wc(-1,0,-1,0), wc(0,1,-1,0), wc(0,1,0,1), wc(-1,0,0,1)] == [0, 0, 1, 0])
finish()
