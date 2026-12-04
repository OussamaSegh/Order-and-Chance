#!/usr/bin/env python3
"""Volume 9, Chapter 4: recompute curvatures, the Gauss triangle excess and the torus spectrum facts."""
import math, sympy as sp
from scipy.integrate import quad
from common import check, check_true, finish

x, y, s, ph, r = sp.symbols('x y s phi r', positive=True)
def K(a, b, u, v):
    return sp.simplify(-1/(a*b)*(sp.diff(sp.diff(b, u)/a, u) + sp.diff(sp.diff(a, v)/b, v)))
check_true("sphere K = 1", K(1, sp.sin(ph), ph, x) == 1)
check_true("half-plane K = -1", K(1/y, 1/y, x, y) == -1)
check_true("polar plane K = 0", K(1, r, r, x) == 0)
R, a = sp.symbols('R a', positive=True)
rr = R + a*sp.cos(s/a)
check_true("torus K", sp.simplify(-sp.diff(rr, s, 2)/rr - sp.cos(s/a)/(a*rr)) == 0)
check_true("torus total curvature 0", sp.simplify(sp.integrate(-sp.diff(rr, s, 2), (s, 0, 2*sp.pi*a))) == 0)
# Gauss's triangle: area by Heron, excess in arc seconds
A, B, C = 69, 85, 107
p = (A+B+C)/2
area = math.sqrt(p*(p-A)*(p-B)*(p-C))
check("Heron area (km^2)", area, 2.9e3, 50)
check("excess in arc seconds", area/6371**2*180/math.pi*3600, 15, 0.5)
# pseudosphere: area 2 pi, volume pi/3
check("pseudosphere area", quad(lambda t: 2*math.pi*math.exp(-t), 0, 50)[0], 2*math.pi, 1e-9)
check("pseudosphere volume", quad(lambda t: math.pi*math.exp(-2*t)*math.sqrt(1-math.exp(-2*t)), 0, 50)[0], math.pi/3, 1e-9)
# Weyl law on the flat torus: N(lambda) ~ lambda/(4 pi)
lam = 4*math.pi**2*10000
N = sum(1 for k1 in range(-101, 102) for k2 in range(-101, 102) if 4*math.pi**2*(k1*k1+k2*k2) <= lam)
check("N(lambda)/(lambda/4pi) close to 1", N/(lam/(4*math.pi)), 1, 0.01)
# index of z^2 is 2 (winding of t -> e^{2it})

# --- rewrite (Dec 2026): new printed numbers ---
check("octant area pi/2", 4*math.pi/8, math.pi/2, 1e-12)
check("radius 2, area pi: angle sum 225 deg", 180 + math.degrees(math.pi/4), 225, 1e-9)
check("latitude circle pi/3", 2*math.pi*math.sin(math.pi/3), 5.441, 5e-4)
check("flat circle radius pi/3", 2*math.pi**2/3, 6.580, 5e-4)
check_true("2 pi sin r = 2 pi r - pi r^3/3 + ...", sp.series(2*sp.pi*sp.sin(r), r, 0, 4).removeO() == 2*sp.pi*r - sp.pi*r**3/3)
p0 = sp.symbols('p0', positive=True)
check_true("cap: int K + int k_g = 2 pi", sp.simplify(2*sp.pi*(1 - sp.cos(p0)) + 2*sp.pi*sp.sin(p0)*sp.cot(p0) - 2*sp.pi) == 0)
check("Foucault, Pantheon 48.85N: deg per sidereal day", 360*math.sin(math.radians(48.85)), 271, 0.5)
check("Foucault per hour", 360*math.sin(math.radians(48.85))/23.93, 11.3, 0.1)
check("1 arcsec excess on Earth (km^2)", 6371**2*math.radians(1/3600), 197, 1)
check("cone sector angle at 30 deg", 2*math.pi*math.sin(math.pi/6), math.pi, 1e-12)
check("Foucault 180 deg/day at latitude 30", math.degrees(math.asin(0.5)), 30, 1e-9)
fxy = sp.cos(2*sp.pi*x)*sp.cos(2*sp.pi*y)
check_true("torus mode eigenvalue 8 pi^2", sp.simplify(sp.diff(fxy, x, 2) + sp.diff(fxy, y, 2) + 8*sp.pi**2*fxy) == 0)
check_true("3 is not a sum of two squares", all(a*a + b*b != 3 for a in range(3) for b in range(3)))
finish()
