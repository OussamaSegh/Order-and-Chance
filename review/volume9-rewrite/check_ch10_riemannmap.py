#!/usr/bin/env python3
"""Volume 9, Chapter 10: check the explicit maps of the Riemann mapping chapter."""
import numpy as np
from mpmath import mp, quad, sqrt, exp, pi, mpc
from common import check, check_true, finish

rng = np.random.default_rng(2)
z = rng.normal(size=2000)*3+1j*np.abs(rng.normal(size=2000))*3+1e-3j     # upper half-plane
w = np.sqrt(rng.uniform(0, 1, 2000))*0.999*np.exp(2j*np.pi*rng.uniform(size=2000))  # disc
cay = lambda z: (z-1j)/(z+1j); icay = lambda w: 1j*(1+w)/(1-w)
check_true("Cayley map sends H into D", (abs(cay(z)) < 1).all())
check_true("inverse sends D into H", (icay(w).imag > 0).all())
check_true("the two maps undo each other", np.allclose(icay(cay(z)), z) and np.allclose(cay(icay(w)), w))
check_true("Im(i(1+w)/(1-w)) = (1-|w|^2)/|1-w|^2", np.allclose(icay(w).imag, (1-abs(w)**2)/abs(1-w)**2))
# disc automorphisms: |1 - a* z|^2 - |z - a|^2 = (1-|a|^2)(1-|z|^2); phi_{-a} o phi_a = id
a = 0.3-0.5j; phi = lambda a, z: (z-a)/(1-np.conj(a)*z)
check_true("|1-a*z|^2-|z-a|^2 = (1-|a|^2)(1-|z|^2)", np.allclose(abs(1-np.conj(a)*w)**2-abs(w-a)**2, (1-abs(a)**2)*(1-abs(w)**2)))
check_true("phi_{-a}(phi_a(z)) = z", np.allclose(phi(-a, phi(a, w)), w))
# strip |Im z| < pi/2 -> D by tanh(z/2), and (e^z - 1)/(e^z + 1) = tanh(z/2)
s = rng.normal(size=2000)*4+1j*rng.uniform(-np.pi/2, np.pi/2, 2000)*0.999
check_true("tanh(z/2) maps the strip into D", (abs(np.tanh(s/2)) < 1).all())
check_true("(e^z-1)/(e^z+1) = tanh(z/2)", np.allclose((np.exp(s)-1)/(np.exp(s)+1), np.tanh(s/2)))
check_true("inverse 2 artanh maps D into the strip", (abs((2*np.arctanh(w)).imag) < np.pi/2).all())
# slit plane -> D by (sqrt z - 1)/(sqrt z + 1)
sp_ = rng.normal(size=2000)*5+1j*rng.normal(size=2000)*5
f = (np.sqrt(sp_)-1)/(np.sqrt(sp_)+1)
check_true("(sqrt z - 1)/(sqrt z + 1) maps the slit plane into D", (abs(f) < 1).all())
inv = ((1+w)/(1-w))**2
check_true("and it is onto: inverse ((1+w)/(1-w))^2 lands back", np.allclose((np.sqrt(inv)-1)/(np.sqrt(inv)+1), w))
# the square map f(z) = int_0^z (1+w^4)^{-1/2} dw: the four corners f(e^{i pi/4 + i k pi/2}) form a square,
# and the arc between two corners goes to a straight side
mp.dps = 30
F = lambda zz: quad(lambda t: zz/sqrt(1+(t*zz)**4), [0, 1])
corners = [F(exp(1j*pi*(2*k+1)/4)*(1-mp.mpf(10)**-12)) for k in range(4)]
side = abs(corners[1]-corners[0])
check_true("four corners: rotations of each other by i", all(abs(corners[(k+1) % 4]-1j*corners[k]) < 1e-5 for k in range(4)))
check("|corner| = side/sqrt 2", abs(corners[0]), side/np.sqrt(2), 1e-5)
pts = [F(exp(1j*t)) for t in np.linspace(-0.7, 0.7, 9)]
check_true("image of the arc |arg z| < pi/4 is a vertical segment", max(abs(p.real-pts[4].real) for p in pts) < 1e-12)
# power series sum binom(-1/2,k) z^{4k+1}/(4k+1) agrees with the integral at z = 0.6+0.3i
from scipy.special import binom
z0 = 0.6+0.3j
ser = sum(binom(-0.5, k)*z0**(4*k+1)/(4*k+1) for k in range(200))
check("power series of the square map", abs(ser-complex(F(mpc(z0)))), 0, 1e-12)

# --- December 2026 rewrite: new printed numbers ---
check("C(1+i) = 0.2 - 0.4i", abs(cay(1+1j)-(0.2-0.4j)), 0, 1e-12)
check("|C(1+i)| = 0.447", abs(cay(1+1j)), 0.447, 5e-4)
check_true("C(1) = -i, C(-1) = i", abs(cay(1)+1j) < 1e-12 and abs(cay(-1)-1j) < 1e-12)
xs = np.linspace(-50, 50, 1001)
check_true("line Im z = 1 goes to |w - 1/2| = 1/2", np.allclose(abs(cay(xs+1j)-0.5), 0.5))
K = quad(lambda t: 1/sqrt(1-t**4), [0, 1])
check("corner distance 1.311", float(K), 1.311, 5e-4)
check("side 1.854", float(K*sqrt(2)), 1.854, 5e-4)
check("half-side 0.927", float(K/sqrt(2)), 0.927, 5e-4)
check("easy map stretch 1/1.311 = 0.763", float(1/K), 0.763, 5e-4)
check("Schwarz bound 1/0.927 = 1.079", float(sqrt(2)/K), 1.079, 5e-4)
check("f(1/2) = 0.4970", float(F(mp.mpf(0.5)).real), 0.4970, 5e-5)
check("f(0.99) = 0.9199", float(F(mp.mpf(0.99)).real), 0.9199, 5e-5)
B = lambda z: z*(z+0.5)/(1+0.5*z)
check("|B(1/2)| = 0.4", abs(B(0.5)), 0.4, 1e-12)
check("B'(0) = 1/2", (B(1e-8)-B(-1e-8))/2e-8, 0.5, 1e-6)
import cmath, math
r = 0.25
g = lambda z: cmath.sqrt((z+r)/(1+r*z)); b = g(0)
h = lambda z: (g(z)-b)/(1-b.conjugate()*g(z))
check("slit disc, one step: h'(0) = 1.25", ((h(1e-6)-h(-1e-6))/2e-6).real, 1.25, 1e-6)
check("|Psi'(0)| = 2|b|/(1+|b|^2) = 0.8", 2*0.5/1.25, 0.8, 0)
k = lambda z: z/(1-z)**2
check_true("k(-1/4) = -r/(1+r)^2 = -4/25", abs(k(-0.25)+0.16) < 1e-12)
check("best stretch (1+r)^2/(4r) = 1.5625", (1+r)**2/(4*r), 1.5625, 0)
def kinv(w):
    d = cmath.sqrt((2*w+1)**2-4*w*w); z1 = ((2*w+1)+d)/(2*w); z2 = ((2*w+1)-d)/(2*w)
    return z1 if abs(z1) < 1 else z2
c = (1+r)**2/(4*r)
G = lambda z: kinv(c*k(z))
check("Koebe map G'(0) = c", ((G(1e-4)-G(-1e-4))/2e-4).real, 1.5625, 1e-3)
pts = [0.999*cmath.exp(1j*t) for t in np.linspace(-3.1, 3.1, 200)]+[-0.3+1e-9j, 0.5, 0.9j]
check_true("Koebe map sends the slit disc into D", all(abs(G(z)) < 1 for z in pts))
check("r = 1/2: one step 1.061", 1.5/(2*math.sqrt(0.5)), 1.061, 5e-4)
check("r = 1/2: best 9/8", 1.5**2/2, 1.125, 0)
check("r = 0.01: best 25.50", 1.01**2/0.04, 25.50, 5e-3)
check("r = 0.01: one step 5.05", 1.01/0.2, 5.05, 1e-9)
check("r = 0.99: best 1.00003", 1.99**2/3.96, 1.00003, 5e-6)
check("strip: tanh(z/2)' at 0 = 1/2", (np.tanh(1e-6/2)-np.tanh(-1e-6/2))/2e-6, 0.5, 1e-9)
check("square of side 1: conformal radius 0.539", float(1/(K*sqrt(2))), 0.539, 5e-4)
finish()
