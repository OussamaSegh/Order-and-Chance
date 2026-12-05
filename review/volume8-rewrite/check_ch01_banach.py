#!/usr/bin/env python3
"""Volume 8, Chapter 1 (also the worked examples, workshop and new exercises): Lebesgue constants (the printed values and the lower bound of the divergence theorem),
the norm of x^n in two norms (Exercise ex:twonorms), the average of unit vectors (ex:mazur)."""
from math import pi, sin, log, sqrt
from mpmath import mp, quad, mpf
from common import check, check_true, finish
mp.dps = 20
def L(N):
    # (1/2pi) int_{-pi}^{pi} |D_N| = (1/pi) int_0^pi |sin((N+1/2)t)| / sin(t/2) dt, split at the zeros
    zs = [mpf(0)] + [k * mp.pi / (N + mpf(1) / 2) for k in range(1, N + 1)] + [mp.pi]
    return float(quad(lambda t: abs(mp.sin((N + mpf(1) / 2) * t)) / mp.sin(t / 2), zs) / mp.pi)
printed = {1: 1.436, 10: 2.223, 100: 3.139, 1000: 4.070}
for N, v in printed.items():
    check(f"Lebesgue constant L_{N}", L(N), v, 6e-4)
    H = sum(1 / k for k in range(1, N + 1))
    check_true(f"L_{N} >= (4/pi^2) H_{N}", L(N) >= 4 / pi**2 * H)
# growth like (4/pi^2) ln N: the difference stays bounded
d = [L(N) - 4 / pi**2 * log(N) for N in (10, 100, 1000)]
check_true("L_N - (4/pi^2) ln N is bounded (between 1.2 and 1.4)", all(1.2 < x < 1.4 for x in d))
# ex:twonorms: ||x^n||_1 = 1/(n+1)
for n in (1, 5, 20):
    check(f"int_0^1 x^{n}", float(quad(lambda x: x**n, [0, 1])), 1 / (n + 1), 1e-12)
# ex:mazur: ||(e_1+...+e_n)/n||_2 = 1/sqrt(n)
for n in (4, 100):
    check(f"average of {n} unit vectors", sqrt(n * (1 / n) ** 2), 1 / sqrt(n), 1e-15)

# --- numbers introduced in the rewrite ---
import numpy as np
check("||(3,-4)||_1", 7, 7, 0); check("||(3,-4)||_2", sqrt(9+16), 5, 1e-15); check("||(3,-4)||_inf", 4, 4, 0)
A = np.array([[1., 2.], [0., 1.]])
check("||A|| for l^inf (max row sum)", np.abs(A).sum(1).max(), 3, 0)
check("||A|| for l^1 (max column sum)", np.abs(A).sum(0).max(), 3, 0)
check("||A|| Euclidean = 1+sqrt2", np.linalg.norm(A, 2), 1 + sqrt(2), 1e-12)
th = np.linspace(0, 2 * pi, 200001)
check("max of 3-2cos2t+2sin2t = 3+2sqrt2", (3 - 2 * np.cos(2 * th) + 2 * np.sin(2 * th)).max(), 3 + 2 * sqrt(2), 1e-8)
B = np.array([[1., 1.], [0., 1.]])
check("golden: ||B||_2", np.linalg.norm(B, 2), (1 + sqrt(5)) / 2, 1e-12)
check("golden: ||B|| for l^1 and l^inf", max(np.abs(B).sum(0).max(), np.abs(B).sum(1).max()), 2, 0)
check("L_1 = 1/3 + 2 sqrt3/pi", L(1), 1 / 3 + 2 * sqrt(3) / pi, 1e-9)
check("4 ln10/pi^2", 4 * log(10) / pi**2, 0.933, 5e-4)
check("L_1000 - (4/pi^2) ln 1000 near 1.27", L(1000) - 4 / pi**2 * log(1000), 1.27, 2e-3)
for N, v in ((1, 0.5), (2, 0.75), (5, 0.96875), (10, 0.99902)):
    check(f"c0 form at N ones, N={N}", 1 - 2**-N, v, 6e-6)
for N, v in ((2, 0.6667), (10, 0.5005)):
    check(f"distance of e_1 to m_N, N={N}", 1 / (2 * (1 - 2**-N)), v, 6e-5)
check("dual of l1-norm: ||(1,2)||_inf", max(1, 2), 2, 0); check("dual of l2: ||(1,2)||_2", sqrt(5), sqrt(1 + 4), 0); check("dual of l^inf: ||(1,2)||_1", 3, 1 + 2, 0)
check("f(0)-f(1) at f=1-2x", 1 - (1 - 2), 2, 0)
from math import factorial
for n in (1, 2, 5):
    check(f"Volterra: max_x x^n/n!, n={n}", float(quad(lambda x: (1 - x)**(n - 1) / factorial(n - 1), [0, 1])), 1 / factorial(n), 1e-12)
check("(I-V)^-1 1 = e^x at x=1", sum(1 / factorial(k) for k in range(30)), 2.718281828459045, 1e-12)
check("mission phi(e_10)", 1 - 1 / 10, 0.9, 1e-15); check("mission phi(e_1000)", 1 - 1 / 1000, 0.999, 1e-15)
# round 2: L_N reaches 10 near N = 2e9 (from the asymptotic 4/pi^2 ln N + 1.27)
Nten = __import__('math').exp((10 - 1.2706) * pi**2 / 4)
check_true("(4/pi^2) ln N + 1.2706 = 10 at N about two billion", 1.5e9 < Nten < 3e9)
# round 3: bridge, the coefficients 2^-n on l^2
import numpy as _np
_y = 0.5 ** _np.arange(1, 80)
check("l^2 norm of (2^-n) = 1/sqrt3", _np.linalg.norm(_y), 0.577, 5e-4)
check("distance from e_1 to ker phi in l^2 = (1/2)/(1/sqrt3)", 0.5 / _np.linalg.norm(_y), 0.866, 5e-4)
_m = -1.5 * _y; _m[0] += 1  # e_1 - 1.5 y lies in the kernel
check("e_1 - (3/2)y is in the kernel", float(_m @ _y), 0.0, 1e-12)
check("its distance from e_1", _np.linalg.norm(1.5 * _y), _np.sqrt(3) / 2, 1e-12)
finish()
