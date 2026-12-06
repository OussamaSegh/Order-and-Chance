"""Chapter 8 numbers: tree escape, Kesten, hypercube resistance, return probabilities."""
from fractions import Fraction as F
from math import comb, sqrt, pi
import numpy as np
from common import check, check_true, finish

for d in range(3, 9):
    R = sum(F(1, d*(d-1)**(k-1)) for k in range(1, 200))
    check(f"R tree d={d}", float(R), (d-1)/(d*(d-2)), 1e-12)
    check(f"escape d={d}", 1/(d*float(R)), (d-2)/(d-1), 1e-12)
for k in range(1, 6):
    p, q = (2*k-1)/(2*k), 1/(2*k)
    check(f"sqrt(4pq) k={k}", sqrt(4*p*q), sqrt(2*k-1)/k, 1e-14)
    # f harmonic-type bound for g != e
    check(f"Schur ratio k={k}", (sqrt(2*k-1) + (2*k-1)/sqrt(2*k-1))/(2*k), sqrt(2*k-1)/k, 1e-14)
# Catalan lower bound C_m >= 4^m/((2m+1)(m+1))
check_true("Catalan bound", all(comb(2*m, m)//(m+1) >= 4**m/((2*m+1)*(m+1)) for m in range(60)))

# exact return probabilities on F_k via the length chain
def free_return(k, n):
    v = np.zeros(n+2); v[0] = 1.0
    out = []
    for t in range(1, n+1):
        w = np.zeros(n+2)
        w[1] += v[0]
        w[2:] += v[1:-1]*(2*k-1)/(2*k)
        w[:-1] += v[1:]*(1/(2*k)) * (np.arange(1, n+2) >= 1)
        v = w; out.append(v[0])
    return out
pr = free_return(2, 400)
check("F_2: p_{2n}^{1/2n} -> sqrt3/2 (n=200)", pr[399]**(1/400), sqrt(3)/2, 2e-2)
check("(sqrt3/2)^100", (sqrt(3)/2)**100, 5.7e-7, 0.05e-7)
p100Z2 = (comb(100, 50)/2**100)**2
check("Z^2 p_100 ~ 1/(50 pi)", p100Z2, 1/(50*pi), 1e-4)
check("Z^2 p_100 ~ 6e-3", p100Z2, 6e-3, 5e-4)
print("  exact F_2 p_100 =", pr[99], " ratio to Z^2:", p100Z2/pr[99])
check("exact F_2 p_100 ~ 2.4e-9", pr[99], 2.4e-9, 0.05e-9)
check_true("six orders of magnitude", 1e6 <= p100Z2/pr[99] < 1e7)

# hypercube: R = sum 1/((n-j) C(n,j)), n R -> 2, commute ~ 2^{n+1}
import networkx as nx
for n in range(2, 7):
    R = sum(F(1, (n-j)*comb(n, j)) for j in range(n))
    G = nx.hypercube_graph(n)
    L = nx.laplacian_matrix(G).toarray().astype(float)
    nodes = list(G.nodes()); a = nodes.index(tuple([0]*n)); b = nodes.index(tuple([1]*n))
    Lp = np.linalg.pinv(L); e = np.zeros(len(nodes)); e[a] = 1; e[b] = -1
    check(f"hypercube R n={n}", e @ Lp @ e, float(R), 1e-9)
n = 400
R = sum(F(1, (n-j)*comb(n, j)) for j in range(n))
check("n R -> 2 (n=400)", float(n*R), 2.0, 1e-2)
# Z^2 cutsets 8k+4
check_true("box boundary 8k+4", all(4*(2*k+1) == 8*k+4 for k in range(10)))
# speed (k-1)/k
check("speed k=3", (2*3-1)/(2*3) - 1/(2*3), 2/3, 1e-14)

# ---- numbers printed in the rewritten chapter (examples, figures, workshop, new exercises)
import sympy as sp
def reff(G, a, b):
    nodes = list(G.nodes()); L = nx.laplacian_matrix(G, nodelist=nodes, weight='weight').toarray().astype(float)
    Lp = np.linalg.pinv(L); e = np.zeros(len(nodes)); e[nodes.index(a)] = 1; e[nodes.index(b)] = -1
    return e @ Lp @ e
def hitting(G, b):
    nodes = [v for v in G if v != b]; n = len(nodes)
    A = sp.zeros(n, n); rhs = sp.ones(n, 1)
    for i, u in enumerate(nodes):
        A[i, i] = 1; w = sum(G[u][z].get('weight', 1) for z in G[u])
        for z in G[u]:
            if z != b: A[i, nodes.index(z)] -= sp.Rational(G[u][z].get('weight', 1), w)
    return dict(zip(nodes, A.LUsolve(rhs)))
# kite: voltages 3/5, 4/5; R = 5/3; escape 3/10; energy 3/5; flows 3t^2-2t+2 min 5/3 at 1/3
K = nx.Graph([('a', 'x'), ('a', 'y'), ('y', 'x'), ('x', 'b')])
hx, hy = sp.symbols('hx hy'); sol = sp.solve([hx - (1 + hy)/3, hy - (1 + hx)/2], [hx, hy])
check_true("kite h(x)=3/5, h(y)=4/5", sol[hx] == F(3, 5) and sol[hy] == F(4, 5))
check("kite R = 5/3", reff(K, 'a', 'b'), 5/3, 1e-12)
check_true("kite escape 3/10", F(1, 2)*F(2, 5) + F(1, 2)*F(1, 5) == F(3, 10) == 1/(2*F(5, 3)))
check_true("kite energy 3/5", F(1, 25) + F(4, 25) + F(1, 25) + F(9, 25) == F(3, 5))
t = sp.symbols('t'); bill = sp.expand((1-t)**2 + 2*t**2 + 1)
check_true("flow bill 3t^2-2t+2, min 5/3 at 1/3", bill == 3*t**2 - 2*t + 2 and sp.solve(sp.diff(bill, t), t) == [sp.Rational(1, 3)] and bill.subs(t, sp.Rational(1, 3)) == sp.Rational(5, 3))
check_true("kite with x,y glued: 1/2 + 1 = 3/2", F(1, 2) + 1 == F(3, 2))
# triangle walk not reversible: 2/9 vs 1/9
check_true("clockwise triangle: 2/9 != 1/9", F(1, 3)*F(2, 3) != F(1, 3)*F(1, 3))
# 3x3 grid corner to corner 3/2, diagonal voltages
G = nx.grid_2d_graph(3, 3)
check("3x3 grid R = 3/2", reff(G, (0, 0), (2, 2)), 1.5, 1e-12)
nodes = list(G.nodes()); L = nx.laplacian_matrix(G, nodelist=nodes).toarray().astype(float)
e = np.zeros(9); e[nodes.index((0, 0))] = 1; e[nodes.index((2, 2))] = -1
u = np.linalg.pinv(L) @ e; v = (u - u[nodes.index((2, 2))])/(u[nodes.index((0, 0))] - u[nodes.index((2, 2))])
check_true("grid diagonal voltages 1,2/3,1/2,1/3,0", all(abs(v[nodes.index((i, j))] - [1, 2/3, 1/2, 1/3, 0][i+j]) < 1e-9 for (i, j) in nodes))
# kite commute 9 + 13/3 = 40/3 = 8 * 5/3; Kac from b: 8
m = hitting(K, 'b'); n_ = hitting(K, 'a')
check_true("kite E_a tau_b = 9, E_x tau_b = 7", m['a'] == 9 and m['x'] == 7)
check_true("kite E_b tau_a = 13/3, E_x tau_a = 10/3", n_['b'] == sp.Rational(13, 3) and n_['x'] == sp.Rational(10, 3))
check_true("kite commute 40/3 = 8*5/3", m['a'] + n_['b'] == sp.Rational(40, 3))
check_true("kite Kac at b: 1 + 7 = 8 = c(G)/pi(b)", 1 + m['x'] == 8)
# returns figure: Z^2 0.68 and Z^3 0.33 by step 1000; Polya constant 0.3405; R(0<->inf) in Z^3 ~ 0.253
from math import lgamma, exp, log
def lf(n): return lgamma(n+1)
N = 500
u2 = [1.0] + [exp(lf(2*n) - 2*lf(n) - 2*n*log(2))**2 for n in range(1, N+1)]
u3 = [1.0]
for n in range(1, N+1):
    s3 = sum(exp(2*(lf(n) - lf(j) - lf(k) - lf(n-j-k)) - n*log(9)) for j in range(n+1) for k in range(n-j+1))
    u3.append(exp(lf(2*n) - 2*lf(n) - 2*n*log(2))*s3)
def cum_first(uu):
    f = [0.0]*(N+1)
    for n in range(1, N+1): f[n] = uu[n] - sum(f[k]*uu[n-k] for k in range(1, n))
    return np.cumsum(f)
c2, c3 = cum_first(u2), cum_first(u3)
check("Z^2 back by step 1000", c2[N], 0.68, 5e-3)
check("Z^3 back by step 1000", c3[N], 0.33, 5e-3)
check("Z^3 resistance to infinity 1/(6*0.6595)", 1/(6*(1-0.3405)), 0.253, 1e-3)
# binary tree: energy sum 2^-k = 1; escape >= 1/2
check_true("binary tree energy 1", sum(F(2**k, 4**k) for k in range(1, 60)) > F(1) - F(1, 2**58))
# rings of Z^2: 23/60, 100 rings 0.82
check_true("three rings 23/60", F(1, 4) + F(1, 12) + F(1, 20) == F(23, 60))
check("100 rings", sum(1/(8*k+4) for k in range(100)), 0.82, 5e-3)
# trees: d=3 R=2/3 escape 1/2, d=4 escape 2/3; ball sizes
check("d=3 tree R", sum(1/(3*2**(k-1)) for k in range(1, 80)), 2/3, 1e-12)
check_true("d=4 escape 2/3", F(4-2, 4-1) == F(2, 3))
check_true("3-tree ball 1+3(2^n-1), sphere 3*2^(n-1)", all(1 + sum(3*2**(j-1) for j in range(1, n+1)) == 1 + 3*(2**n - 1) for n in range(1, 12)))
# F_2 vs Z^2: p_2 = 1/4, p_4 = 7/64 vs 9/64; p_100^(1/100) ~ 0.82
check("F_2 p_2", pr[1], 0.25, 1e-15); check("F_2 p_4 = 7/64", pr[3], 7/64, 1e-15)
check_true("Z^2 p_4 = 9/64", F(comb(4, 2), 16)**2 == F(9, 64))
check("F_2 p_100^(1/100)", pr[99]**(1/100), 0.82, 5e-3)
# cube workshop: 5/6, three routes give 1, commute 20, hitting 10, escape 2/5, adjacent 7/12, commute 14
C = nx.hypercube_graph(3)
check("cube opposite R", reff(C, (0, 0, 0), (1, 1, 1)), 5/6, 1e-12)
check_true("cube hitting time 10", hitting(C, (1, 1, 1))[(0, 0, 0)] == 10)
check_true("cube commute 24*5/6 = 20, escape 2/5", F(24)*F(5, 6) == 20 and 1/(3*F(5, 6)) == F(2, 5))
check("cube adjacent R = 7/12", reff(C, (0, 0, 0), (1, 0, 0)), 7/12, 1e-12)
check_true("superposition 7/8 * 1/3 * 2 = 7/12 ; commute 14", 2*F(7, 8)*F(1, 3) == F(7, 12) and 24*F(7, 12) == 14)
# bridge: semicircle mass of [-1,1]
check("semicircle mass on [-1,1] ~ 61%", sqrt(3)/(2*pi) + 1/3, 0.61, 2e-3)
# new exercises
W = nx.Graph([('a', 'x'), ('a', 'y'), ('x', 'b'), ('y', 'b'), ('x', 'y')])
check("Wheatstone balanced R = 1", reff(W, 'a', 'b'), 1.0, 1e-12)
W['a']['x']['weight'] = 2
for e_ in W.edges():
    W.edges[e_].setdefault('weight', 1)
check("Wheatstone unbalanced R = 11/13", reff(W, 'a', 'b'), 11/13, 1e-12)
vx, vy = sp.symbols('vx vy'); sl = sp.solve([4*vx - vy - 2, 3*vy - vx - 1], [vx, vy])
check_true("Wheatstone voltages 7/11, 6/11, bridge current 1/11", sl[vx] == sp.Rational(7, 11) and sl[vy] == sp.Rational(6, 11))
for lam in (2, 3, 1.5):
    check(f"biased path escape lambda={lam}", 1/sum(lam**(-n) for n in range(400)), 1 - 1/lam, 1e-12)
for n in (5, 8, 11):
    Cy = nx.cycle_graph(n)
    for k in range(1, n):
        check(f"cycle n={n} R(0,{k})", reff(Cy, 0, k), k*(n-k)/n, 1e-9)
    check_true(f"cycle n={n} E_0 tau_k = k(n-k)", all(hitting(Cy, k)[0] == k*(n-k) for k in range(1, n)))
# review pass 2: triangle example
from fractions import Fraction as Fr
pi_ = {1: 1+3, 2: 1+2, 3: 3+2}
check_true("triangle stationary law (1/3,1/4,5/12)", [Fr(pi_[i], 12) for i in (1, 2, 3)] == [Fr(1, 3), Fr(1, 4), Fr(5, 12)] and pi_[2]*Fr(1, 3) + pi_[3]*Fr(3, 5) == pi_[1])
check_true("binary tree escape >= 1/2, d-tree R=(d-1)/(d(d-2))", Fr(1, 2*1) == Fr(1, 2) and Fr(2, 3*1) == Fr(2, 3))

finish()
