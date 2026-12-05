#!/usr/bin/env python3
"""Volume 8, Appendix F (Linear Dynamics): the transient corner of [[0.9,10],[0,0.9]], the adapted norm, the hump of
exp(tA_c), the Lyapunov energy, step counts at kappa=100, Chebyshev at kappa=10, the heavy-ball rate, control costs,
Maxwell's cubic test, the workshop bounds, and the numbers in the exercises."""
from math import sqrt, exp, log, e, pi
import numpy as np
from scipy.linalg import expm, solve_continuous_lyapunov, solve_discrete_lyapunov
from scipy.optimize import minimize_scalar
from common import check, check_true, finish

# opening and Section 1
A = np.array([[0.9, 10], [0, 0.9]])
check_true("A^2, A^3 corners 18 and 24.3", np.allclose(np.linalg.matrix_power(A, 2), [[0.81, 18], [0, 0.81]]) and np.allclose(np.linalg.matrix_power(A, 3), [[0.729, 24.3], [0, 0.729]]))
corner = [10*k*0.9**(k-1) for k in range(1, 40)]
check_true("corner 10k 0.9^(k-1) peaks at k = 9 and 10", sorted(range(1, 40), key=lambda k: -corner[k-1])[:2] == [9, 10] or sorted(range(1, 40), key=lambda k: -corner[k-1])[:2] == [10, 9])
check("corner peak", max(corner), 38.74, 0.005)
norms = [np.linalg.norm(np.linalg.matrix_power(A, k), 2) for k in range(60)]
check("exact norm peak", max(norms), 38.75, 0.005); check_true("exact norm peak at k = 9", int(np.argmax(norms)) == 9)
check("||[[1/2,1],[0,1/2]]||_2 = (1+sqrt2)/2", np.linalg.norm([[0.5, 1], [0, 0.5]], 2), (1 + sqrt(2))/2, 1e-12)
check("(1+sqrt2)/2", (1 + sqrt(2))/2, 1.207, 5e-4)
check("delta = 0.1", np.linalg.norm([[0.5, 0.1], [0, 0.5]], 2), 0.552, 5e-4)
check("delta = 0.01", np.linalg.norm([[0.5, 0.01], [0, 0.5]], 2), 0.505, 5e-4)
# Section 2: the hump example, c = 4
nrm = lambda c, t: np.linalg.norm(expm(t*np.array([[-1., c], [0, -1]])), 2)
check("||x(1/2)|| from (0,1), c = 4", np.linalg.norm(expm(0.5*np.array([[-1., 4], [0, -1]])) @ [0, 1]), 1.36, 0.005)
r = minimize_scalar(lambda t: -nrm(4, t), bounds=(0, 3), method="bounded")
check("c = 4 peak value", -r.fun, 1.57, 0.005); check("c = 4 peak time", r.x, 0.87, 0.01)
check("formula e^-t(sqrt(1+4t^2)+2t) at t = 0.7", exp(-0.7)*(sqrt(1 + 4*0.49) + 1.4), nrm(4, 0.7), 1e-12)
# Section 3: Lyapunov example
A2 = np.array([[-1., 2], [0, -1]])
P = solve_continuous_lyapunov(A2.T, -np.eye(2))
check("Lyapunov P = [[1/2,1/2],[1/2,3/2]]", np.abs(P - [[0.5, 0.5], [0.5, 1.5]]).max(), 0, 1e-12)
check("det P = 1/2", np.linalg.det(P), 0.5, 1e-12)
# Section 4: step counts and Chebyshev
check("gradient descent steps at kappa = 100", log(1e6)/log(101/99), 691, 0.5)
check("step 1/L steps", log(1e6)/-log(0.99), 1375, 0.5)
check("Chebyshev steps", log(2e6)/log(11/9), 73, 0.8)
T3 = lambda x: 4*x**3 - 3*x
check("1/T_3(11/9) at kappa = 10", 1/T3(11/9), 0.275, 5e-4)
check("(9/11)^3", (9/11)**3, 0.548, 5e-4)
q = (sqrt(10) - 1)/(sqrt(10) + 1); check("2 q^3 at kappa = 10", 2*q**3, 0.280, 5e-4)
ell = lambda l: (11 - 2*l)/9
lam = np.linspace(1, 10, 20001); p3 = T3(ell(lam))/T3(11/9)
check("Chebyshev cubic: max on [1,10]", np.abs(p3).max(), 1/T3(11/9), 1e-9)
check("best polynomial for spectrum {1,100}", abs((1 - 1)*(1 - 1/100)) + abs((1 - 100)*(1 - 100/100)), 0, 0)
L, m = 100., 1.; al = 4/(sqrt(L) + sqrt(m))**2; be = ((10 - 1)/(10 + 1))**2
rad = max(max(abs(np.linalg.eigvals(np.array([[1 + be - al*l, -be], [1, 0]])))) for l in np.linspace(m, L, 201))
check("heavy-ball spectral radius 9/11", rad, 9/11, 1e-6)
# Section 5: control costs
check("x'=-x+u cost at T = 1", 2/(1 - exp(-2)), 2.31, 0.005)
check("cost at T = 2", 2/(1 - exp(-4)), 2.04, 0.005); check("cost at T = 5", 2/(1 - exp(-10)), 2.0001, 5e-5)
Ts = 1.7; W = (1 - exp(-2*Ts))/2
check("Gramian by quadrature", np.trapezoid([exp(-2*t) for t in np.linspace(0, Ts, 20001)], np.linspace(0, Ts, 20001)), W, 1e-8)
WT = lambda T: np.array([[T**3/3, T**2/2], [T**2/2, T]])
check("double integrator: (W_T^-1)_11 = 12/T^3 at T = 2", np.linalg.inv(WT(2.))[0, 0], 12/8, 1e-12)
# Section 6: Maxwell
r1 = np.roots([1, 2, 3, 1])
check_true("s^3+2s^2+3s+1 roots -0.430, -0.785 +- 1.307i", np.allclose(sorted(r1, key=lambda z: z.imag), [-0.78492015 - 1.30714128j, -0.43015971, -0.78492015 + 1.30714128j], atol=1e-6))
check_true("s^3+s^2+s+1 has roots -1, +-i", np.allclose(sorted(np.roots([1, 1, 1, 1]), key=lambda z: z.imag), [-1j, -1, 1j]))
# workshop
for c, peak in [(10, 3.72), (100, 36.79)]:
    r = minimize_scalar(lambda t: -nrm(c, t), bounds=(0, 5), method="bounded")
    check(f"peak for c = {c}", -r.fun, peak, 0.005)
    check_true(f"c/e <= peak <= 1 + c/e for c = {c}", c/e <= -r.fun <= 1 + c/e)
check("c/e at c = 10", 10/e, 3.68, 0.005); check("1+c/e at c = 10", 1 + 10/e, 4.68, 0.005)
check_true("c = 2: norm never above 1", max(nrm(2, t) for t in np.linspace(0, 6, 301)) <= 1 + 1e-12)
check_true("symmetric part of A_c has top eigenvalue -1+|c|/2", all(abs(np.linalg.eigvalsh([[-1, c/2], [c/2, -1]]).max() - (-1 + abs(c)/2)) < 1e-12 for c in (0, 2, 4, 10)))
check("9 * 0.9^8", 9*0.9**8, 3.874, 5e-4)
# exercises
check("x'=x+u cost at T = 1", 2/(e**2 - 1), 0.313, 5e-4)
p = lambda l: 1 - 7/4*l + 7/8*l**2 - l**3/8
check("p(1), p(2), p(4) for diag(1,2,4)", abs(p(1)) + abs(p(2)) + abs(p(4)), 0, 1e-12)
As = np.array([[0.5, 1], [0, 0.5]])
Ps = solve_discrete_lyapunov(As.T, np.eye(2))
check("Stein P = [[4/3, 8/9],[8/9,116/27]]", np.abs(Ps - [[4/3, 8/9], [8/9, 116/27]]).max(), 0, 1e-12)
check("det = 400/81", np.linalg.det(Ps), 400/81, 1e-12)
check("1 - 1/lambda_max", 1 - 1/np.linalg.eigvalsh(Ps).max(), 0.78, 0.005)
check("A^k norm formula 2^-k(sqrt(1+k^2)+k) at k = 5", np.linalg.norm(np.linalg.matrix_power(As, 5), 2), 2**-5*(sqrt(26) + 5), 1e-12)
Pc = solve_continuous_lyapunov(np.array([[-1., 3], [0, -1]]).T, -np.eye(2))
check("ex v8cFb: P for c = 3", np.abs(Pc - [[0.5, 0.75], [0.75, 0.5 + 9/4]]).max(), 0, 1e-12)
# round 2
check("adapted norm at delta = 0.1 is 0.552", np.linalg.norm(np.array([[0.5, 0.1], [0, 0.5]]), 2), 0.552, 5e-4)
for r in [0.5, 0.6, 0.75, 0.8, 0.9, 0.95, 0.97]:
    vals = [k*r**(k - 1) for k in range(1, 200)]; kmax = int(np.argmax(vals)) + 1
    check_true(f"k r^(k-1) maximised at floor(1/(1-r)) for r = {r}", abs(vals[kmax - 1] - vals[int(np.floor(1/(1 - r) + 1e-9)) - 1]) < 1e-12)

finish()
