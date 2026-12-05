#!/usr/bin/env python3
"""Volume 9, Chapter 3: recompute the numbers and formulas printed without proof."""
import math, numpy as np, sympy as sp
from common import check, check_true, finish

x, y, t = sp.symbols('x y t', real=True)
rho = x**2 + y**2
check_true("d(theta) closed", sp.simplify(sp.diff(x/rho, x) + sp.diff(y/rho, y)) == 0)
# winding number of (cos2t + cos t/2, sin2t + sin t/2) around 0
T = np.linspace(0, 2*np.pi, 200001)
z = np.exp(2j*T) + 0.5*np.exp(1j*T)
check("winding number of the second curve", np.sum(np.diff(np.unwrap(np.angle(z))))/(2*np.pi), 2, 1e-9)
# shoelace on a segment: x dy - y dx pulls back to det(p,q)
p1, p2, q1, q2 = sp.symbols('p1 p2 q1 q2', real=True)
X = p1 + t*(q1-p1); Y = p2 + t*(q2-p2)
check_true("segment: x dy - y dx = det(p,q) dt", sp.expand(X*sp.diff(Y, t) - Y*sp.diff(X, t) - (p1*q2 - p2*q1)) == 0)
# volumes of balls
om = lambda n: math.pi**(n/2)/math.gamma(n/2+1)
for n, v in [(1, 2), (2, math.pi), (3, 4*math.pi/3), (4, math.pi**2/2), (5, 8*math.pi**2/15)]:
    check(f"omega_{n}", om(n), v, 1e-12)
check_true("omega_n is largest at n=5", max(range(1, 40), key=om) == 5)
check("omega_5", om(5), 5.26, 0.005)
check("omega_10 / 2^10", om(10)/2**10, 0.0025, 0.00005)
check("area of S^2 = 3 * 4pi/3", 3*om(3), 4*math.pi, 1e-12)
# sigma on R^n: d sigma = n dx  (coefficient check: sum of d/dx_i of x_i)

# --- rewrite (Dec 2026): new printed numbers ---
Pq = [(0, 0), (4, 0), (3, 3), (0, 2)]
contrib = [(Pq[i][0]*Pq[(i+1) % 4][1] - Pq[(i+1) % 4][0]*Pq[i][1])/2 for i in range(4)]
check_true("opening shoelace contributions 0,6,3,0", contrib == [0, 6, 3, 0])
check("opening shoelace area", sum(contrib), 9, 1e-12)
check("signed area det(u,v)", 3*2 - 1*1, 5, 0)
check_true("cross product (1,0,2)x(0,1,1)", list(np.cross([1, 0, 2], [0, 1, 1])) == [-2, -1, 1])
check_true("d(xy dx + x^2 dy) = x dx^dy", sp.simplify(sp.diff(x**2, x) - sp.diff(x*y, y) - x) == 0)
check_true("x dy along segment = 1/2", sp.integrate(1 - t, (t, 0, 1)) == sp.Rational(1, 2))
check_true("x dy along arc = pi/4", sp.integrate(sp.cos(t)**2, (t, 0, sp.pi/2)) == sp.pi/4)
check_true("Stokes on square: 1/2", sp.integrate(2*x*y, (x, 0, 1), (y, 0, 1)) == sp.Rational(1, 2))
prim = sp.integrate(t**2*(2*x*y*x + (x**2 + 3*y**2)*y), (t, 0, 1))
check_true("ray potential x^2 y + y^3", sp.expand(prim - (x**2*y + y**3)) == 0)
r_ = sp.symbols('r', positive=True)
check_true("disk check 3pi/2 (area side)", sp.integrate(3*r_**3, (r_, 0, 1), (t, 0, 2*sp.pi)) == 3*sp.pi/2)
check_true("disk check 3pi/2 (boundary side)", sp.simplify(sp.integrate(sp.sin(t)**4 + sp.cos(t)**4, (t, 0, 2*sp.pi)) - 3*sp.pi/2) == 0)
def wind(pts, a):
    s = 0
    for i in range(len(pts)):
        p = np.array(pts[i]) - a; q = np.array(pts[(i+1) % len(pts)]) - a
        s += math.atan2(p[0]*q[1] - p[1]*q[0], p @ q)
    return s/(2*math.pi)
star5 = [(math.cos(math.pi/2 + k*4*math.pi/5), math.sin(math.pi/2 + k*4*math.pi/5)) for k in range(5)]
star7 = [(math.cos(math.pi/2 + k*6*math.pi/7), math.sin(math.pi/2 + k*6*math.pi/7)) for k in range(7)]
check("pentagram winding at centre", wind(star5, np.zeros(2)), 2, 1e-9)
check("pentagram winding in top tip", wind(star5, np.array([0, 0.75])), 1, 1e-9)
check("{7/3} star winding", wind(star7, np.zeros(2)), 3, 1e-9)
sh = sum(0.5*(star5[i][0]*star5[(i+1) % 5][1] - star5[(i+1) % 5][0]*star5[i][1]) for i in range(5))
ri = math.cos(2*math.pi/5)/math.cos(math.pi/5)
pent = 2.5*ri**2*math.sin(2*math.pi/5)
check("pentagram shoelace", sh, 1.4695, 5e-5)
check("central pentagon area", pent, 0.3469, 5e-5)
check("pentagram total area", sh - pent, 1.1226, 5e-5)
check("omega_6/omega_5 = 5pi/16 < 1", om(6)/om(5), 5*math.pi/16, 1e-12)
finish()
