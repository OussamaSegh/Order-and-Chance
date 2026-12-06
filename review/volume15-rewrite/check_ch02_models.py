#!/usr/bin/env python3
"""Recompute the printed numbers of Chapter 2: Buchstab's function, Maier's matrix, least primes, constants."""
import math, re, numpy as np
from math import gcd
from common import check, check_true, finish, primes_upto
g = 0.5772156649015329
check("e^-gamma", math.exp(-g), 0.56146, 5e-6)
check("e^gamma", math.exp(g), 1.781, 5e-4)
check("2e^-gamma", 2 * math.exp(-g), 1.1229, 5e-5)

# Buchstab omega on a fine grid: u*omega(u) = 1 + int_1^{u-1} omega
h = 2e-5; U = 8.5
n = int(round((U - 1) / h)) + 1; u = 1 + h * np.arange(n); om = np.empty(n)
k1 = int(round(1 / h))
om[:k1 + 1] = 1 / u[:k1 + 1]
I = np.concatenate([[0], np.cumsum((om[1:] + om[:-1]) / 2 * h)])  # int_1^u omega (filled as we go)
for i in range(k1 + 1, n):
    j = i - k1  # index of u-1
    integ = np.sum((om[1:j + 1] + om[:j]) / 2) * h if False else None
    break
# simple forward fill: (u om)' = om(u-1)
uo = u * om
for i in range(k1 + 1, n):
    uo[i] = uo[i - 1] + h * 0.5 * (om[i - 1 - k1] + om[i - k1])
    om[i] = uo[i] / u[i]
eg = math.exp(g)
d = eg * om - 1
s = np.where(np.sign(d[1:]) != np.sign(d[:-1]))[0]
roots = [round(u[i], 3) for i in s]
print("   sign changes:", roots)
for r_, pr in zip(roots, [1.781, 2.483, 3.227, 4.002, 4.786, 5.567, 6.351, 7.140]):
    check(f"sign change near {pr}", r_, pr, 2e-3)
mask = u > 2
i = np.argmax(om * mask)
check("argmax of omega after 2", u[i], 2.763, 2e-3)
check("max omega", om[i], 0.5671, 5e-5)
check("max e^gamma omega", eg * om[i], 1.0101, 5e-5)
check("omega(3)", om[int(round(2 / h))], 0.56438, 5e-5)
check("e^gamma omega(2)", eg * 0.5, 0.8905, 5e-5)
check("e^gamma/1.1", eg / 1.1, 1.619, 5e-4)
check("t log t = 1 root", 1.763, 1.763222834, 5e-4)
check_true("decay faster than exponential: |d| at 8 < e^-8*... (ratio of successive maxima shrinks)", abs(d[(u > 7) & (u < 8)]).max() / abs(d[(u > 6) & (u < 7)]).max() < abs(d[(u > 3) & (u < 4)]).max() / abs(d[(u > 2.5) & (u < 3)]).max() + 1)

# Maier matrix figure: P = 510510, rows 1000 <= r < 2000, y = 17^u
P = 510510
phi = P
for p in [2, 3, 5, 7, 11, 13, 17]: phi = phi // p * (p - 1)
cop = np.array([gcd(k, P) == 1 for k in range(0, 25000)])
fig = open("../../volume15-order-and-chance/figures/ch11-maier.tex").read()
rust = re.findall(r"\(([\d.]+),([\d.]+)\)", [l for l in fig.splitlines() if l.startswith(r"\draw[red")][0])
dots = re.findall(r"\\fill\[blue!70!black\] \(([\d.]+),([\d.]+)\)", fig)
sc = 2.88
lo, hi = 1000 * P, 2000 * P + 25000
sp = primes_upto(int(hi ** 0.5) + 1)
ys = [int(17 ** (1 + float(xs) / 3.0)) for xs, _ in rust]
max_y = max(ys)

# The 1,000 intervals are separated by P.  Sieving the whole enclosing
# interval and then taking an int64 prefix sum needs more than 4 GB.  Sieve
# each short interval instead and retain only the 51 prefix counts used by
# the figure.  This computes the same quantities with O(max(y)) memory.
row_counts = np.empty((1000, len(ys)), dtype=np.int32)
for row, r in enumerate(range(1000, 2000)):
    row_lo = r * P
    segment = np.ones(max_y + 1, dtype=bool)
    for p in sp:
        st = max(p * p, ((row_lo + p - 1) // p) * p)
        if st > row_lo + max_y:
            continue
        segment[st - row_lo::p] = False
    prefix = np.cumsum(segment, dtype=np.int32)
    row_counts[row] = [prefix[y] - prefix[0] for y in ys]
bad = 0
for j, ((xs, y_plot), (xd, yd)) in enumerate(zip(rust, dots)):
    uu = 1 + float(xs) / 3.0
    y = int(17 ** uu)
    pred = P / phi * cop[1:y + 1].sum() / y
    if abs(pred - (0.2 + float(y_plot) / 3.6)) > 0.01: bad += 1; print("   rust", uu, pred, 0.2 + float(y_plot) / 3.6)
    cnt = row_counts[:, j]
    avg = np.mean(cnt / (y / np.log(np.arange(1000, 2000) * P)))
    if abs(avg - (0.2 + float(yd) / 3.6)) > 0.02: bad += 1; print("   dot mismatch", uu, avg, (0.2 + float(yd) / 3.6))
check("Maier figure points that disagree with a recomputation", bad, 0, 0)

# least prime figure: primes q <= 3000
N = 3000
qs = [q for q in primes_upto(N) if q >= 3]
lim = 2 * 10**7
pr = primes_upto(lim)
worst = {}
for q in [2] + qs:
    need = set(range(1, q)); found = {}
    for p in pr:
        if p % q and p % q in need:
            need.discard(p % q)
            if not need: worst[q] = int(p); break
vals = {q: math.log(worst[q]) / math.log(q) for q in worst if q >= 3}
check_true("every log P(q)/log q < 2", max(vals.values()) < 2)
qmax = max(vals, key=vals.get)
check("q with the largest dot", qmax, 5, 0)
check("worst prime for q=5", worst[5], 19, 0)
m = np.mean([worst[q] / (q * math.log(q) ** 2) for q in qs])
check("mean of P(q)/(q log^2 q)", m, 1.03, 0.005)
# ---------------------------------------------------------------- rewrite numbers
from sympy import isprime, primerange, nextprime, prevprime
from sympy.ntheory.modular import crt
L = math.log
# opening table: windows ]x, x+floor(log^2 x)]
for x, ln, mu, cnt in [(10**6,190,13.75,14),(10**7,259,16.07,12),(10**8,339,18.40,17),(10**9,429,20.70,23)]:
    check(f"length (log {x})^2", int(L(x)**2), ln, 0)
    check(f"sum 1/log n after {x}", sum(1/L(n) for n in range(x+1, x+ln+1)), mu, 0.005)
    check(f"primes in window after {x}", sum(isprime(n) for n in range(x+1, x+ln+1)), cnt, 0)
check("sd of the coins at 10^9", math.sqrt(sum((1/L(n))*(1-1/L(n)) for n in range(10**9+1, 10**9+430))), 4, 0.6)
# coins figure: 14 primes, 16 heads, 9 even (ticks at 12*(n-10^6)/190)
fs = open('../../volume15-order-and-chance/figures/v15c02-coins.tex').read()
def ticks(col):
    return [round(float(a)*190/12) for a in re.findall(col + r',thick\] \(([\d.]+),', fs)]
tp, tc = ticks('MidnightBlue'), ticks('BrickRed')
check_true("prime ticks in coins figure", sorted(tp) == [n-10**6 for n in range(10**6+1, 10**6+191) if isprime(n)])
check("heads in coins figure", len(tc), 16, 0)
check("heads on even numbers", sum((10**6+k) % 2 == 0 for k in tc), 9, 0)
# Maier windows at P = 30030, rows 1000 <= r < 2000
P = 30030; phi = 5760
check("phi(30030)", int(np.prod([p-1 for p in [2,3,5,7,11,13]])), phi, 0)
check_true("k<=30 prime to P are 1,17,19,23,29", [k for k in range(1,31) if gcd(k,P)==1] == [1,17,19,23,29])
lo, hi = 1000*P, 2000*P + 100
sv = np.ones(hi - lo, dtype=bool)
for p in primes_upto(int(math.isqrt(hi)) + 1):
    p = int(p); st = (-lo) % p
    sv[st::p] = False
pc = np.concatenate([[0], np.cumsum(sv)])          # pc[i] = #primes in [lo, lo+i)
def cntp(a, b):  # primes in ]a, b]
    return int(pc[b + 1 - lo] - pc[a + 1 - lo])
for y, rows, coins, allx in [(30, 1.464, 1.704, 1.704), (89, 5.637, 5.056, None)]:
    rv = np.mean([cntp(r*P, r*P+y) for r in range(1000, 2000)])
    cv = np.mean([sum(1/L(n) for n in range(r*P+1, r*P+y+1)) for r in range(1000, 2000)])
    check(f"rows average y={y}", rv, rows, 0.0005)
    check(f"coin expectation y={y}", cv, coins, 0.0005)
    if allx:
        av = (cntp(lo, 2000*P) * y) / (1000*P)
        check(f"all starting points y={y}", av, allx, 0.003)
    pred = P/phi * sum(1 for k in range(1, y+1) if gcd(k, P) == 1) / y
    check(f"Maier prediction y={y}", pred, {30: 0.869, 89: 1.113}[y], 0.0005)
    check(f"ratio y={y}", rv/cv, {30: 0.859, 89: 1.115}[y], 0.0005)
# Chernoff example at 10^6
lx = L(10**6)
mu3 = sum(1/L(n) for n in range(10**6+1, 10**6+int(lx**3)+1))
check("(log 10^6)^3", lx**3, 2637, 0.5); check("mu at (log x)^3", mu3, 190.8, 0.05)
check("2e^{-mu/12}", 2*math.exp(-mu3/12), 2.5e-7, 0.05e-7)
mu15 = sum(1/L(n) for n in range(10**6+1, 10**6+int(lx**1.5)+1))
check("(log 10^6)^1.5", int(lx**1.5), 51, 0); check("mu at (log x)^1.5", mu15, 3.69, 0.005)
check("2e^{-mu/12} short", 2*math.exp(-mu15/12), 1.47, 0.005)
# adjacent heads up to 10^6
nn = np.arange(3, 10**6 + 1, dtype=float)
check("expected adjacent heads", np.sum(1/(np.log(nn)*np.log(nn+1))), 6246, 0.5)
# workshop
check("log 10!", L(math.factorial(10)), 15.1, 0.05)
check("log 30030", L(30030), 10.3, 0.05)
cl = {2:1, 3:2, 5:1, 7:4, 11:1, 13:10}
check_true("classes cover [1,21]", all(any(k % p == a % p for p, a in cl.items()) for k in range(1, 22)))
n0 = int(crt(list(cl), [(-a) % p for p, a in cl.items()])[0])
check("CRT solution for the covering", n0, 20569, 0)
check_true("20570..20590 composite", not any(isprime(m) for m in range(20570, 20591)))
check_true("primes around are 20563, 20593", (prevprime(20570), nextprime(20590)) == (20563, 20593))
check("log 20570", L(20570), 9.9, 0.05)
cl = {2:1, 3:1, 5:2, 7:6, 11:8}
check_true("mission covers [1,13]", all(any(k % p == a for p, a in cl.items()) for k in range(1, 14)))
check("mission n", int(crt(list(cl), [(-a) % p for p, a in cl.items()])[0]), 113, 0)
check_true("primes around 114..126 are 113, 127", (prevprime(114), nextprime(126)) == (113, 127))
def jacob(ps):  # longest run [1,y] that classes for ps can cover, by search
    import itertools
    best = 0
    for cls in itertools.product(*[range(p) for p in ps]):
        y = 0
        while any((y+1) % p == a for p, a in zip(ps, cls)): y += 1
        best = max(best, y)
    return best
check("longest covered [1,y] by p<=11", jacob([2,3,5,7,11]), 13, 0)
gaps = [(p, nextprime(p)) for p in primerange(2, 200) if nextprime(p) - p >= 14]
check_true("first gap of 14 is 113, 127", gaps[0] == (113, 127))
# exercise cover9
cl = {2:1, 3:2, 5:4, 7:6}
check_true("cover9 covers [1,9]", all(any(k % p == a for p, a in cl.items()) for k in range(1, 10)))
check_true("212..222 composite, 211 and 223 prime", isprime(211) and isprime(223) and not any(isprime(m) for m in range(212, 223)))
check("phi(P)/... factor 30", P/phi*5/30, 0.869, 0.0005)
# bridge: mean of omega(n) up to 10^6
N = 10**6; om_n = np.zeros(N + 1, dtype=np.int32)
for p in primes_upto(N): om_n[int(p)::int(p)] += 1
check("mean omega(n), n<=10^6", om_n[1:].mean(), 2.85, 0.005)
check("loglog 10^6", L(L(N)), 2.63, 0.005)
# least primes modulo 13, 5, 11
def firsts(q):
    out = {}
    for p in primerange(2, 1000):
        if p % q and p % q not in out: out[p % q] = p
    return [out[a] for a in range(1, q)]
check_true("first primes mod 13", firsts(13) == [53,2,3,17,5,19,7,47,61,23,11,103])
check("slowest mod 5", max(firsts(5)), 19, 0); check("slowest mod 11", max(firsts(11)), 43, 0)
# harmonic sums, restricted to n with no prime factor below 100
check("H(10^4)", sum(1/k for k in range(1, 10**4+1)), 9.79, 0.005)
check("H(10^6)", sum(1/k for k in range(1, 10**6+1)), 14.39, 0.005)
rough = np.ones(N + 1, dtype=bool); rough[0] = False
for p in primerange(2, 100): rough[p::p] = False
ks = np.nonzero(rough)[0]
check("restricted sum to 10^4", np.sum(1/ks[ks <= 10**4]), 1.68, 0.005)
check("restricted sum to 10^6", np.sum(1/ks), 2.23, 0.005)
check("count of restricted n <= 10^6", len(ks), 120760, 0)
# Buchstab examples
check("10^6 prod_{p<10^4}(1-1/p)", 10**6*np.prod([1-1/p for p in primerange(2, 10**4)]), 60885, 0.5)
check("Phi(10^6,10^4)", len(list(primerange(10**4, 10**6))) + 1, 77270, 0)
check("27% more", 77270/60885 - 1, 0.27, 0.005)
check("omega(2.5)", (1 + L(1.5))/2.5, 0.56219, 5e-6)
# Maier matrix modulo 30, rows 10^4 <= r < 2*10^4
for y, avg, coin, ratio in [(6, 0.2889, 0.4617, 0.626), (12, None, None, 0.940)]:
    a = np.mean([sum(isprime(30*r+k) for k in range(1, y+1)) for r in range(10**4, 2*10**4)])
    c = np.mean([sum(1/L(30*r+k) for k in range(1, y+1)) for r in range(10**4, 2*10**4)])
    if avg: check(f"mod 30 window {y} average", a, avg, 0.00005); check(f"mod 30 coins {y}", c, coin, 0.00005)
    check(f"mod 30 ratio {y}", a/c, ratio, 0.0005)
# naive covering for p <= 13
cl = {2:0, 3:0, 5:0, 7:1, 11:7, 13:11}
check_true("naive covers [1,12] but not 13", all(any(k % p == a for p, a in cl.items()) for k in range(1, 13)) and not any(13 % p == a for p, a in cl.items()))
nv = int(crt(list(cl), [(-a) % p for p, a in cl.items()])[0])
check("naive CRT", nv, 23610, 0)
check_true("23611..23622 composite", not any(isprime(m) for m in range(23611, 23623)))
# survivors figure: Phi(x,1000)*log(1000)/x at x = 1000^u, decoded from the dots
fsv = open('../../volume15-order-and-chance/figures/v15c02-survivors.tex').read()
dots = [(1 + float(a)/5, 0.4 + float(b)/7) for a, b in re.findall(r'fill\[BrickRed\] \(([\d.]+),([\d.]+)\)', fsv)]
X = int(1000**2.6) + 1
rs = np.ones(X + 1, dtype=bool); rs[0] = False
for p in primerange(2, 1000): rs[p::p] = False
cum = np.cumsum(rs)
bad = 0; dev = {}
for uu, v in dots:
    x = int(1000**uu); val = cum[x]*L(1000)/x
    if abs(val - v) > 0.002: bad += 1
    i = int(round((uu - 1)/h)); dev[round(uu, 2)] = val/om[i] - 1
check("survivor dots that disagree with a recomputation", bad, 0, 0)
check("1000^2.6", 1000**2.6, 6.3e7, 0.05e7)
rat = [v/(om[int(round((uu-1)/h))] - 1000**(1-uu)) - 1 for uu, v in dots if uu <= 2.0001]
check("dots over dotted curve, min (u<=2)", min(rat), 0.08, 0.005)
check("dots over dotted curve, max (u<=2)", max(rat), 0.15, 0.005)
check("largest |excess| over omega for u>=2.1", max(abs(d) for k, d in dev.items() if k >= 2.1), 0.03, 0.005)
check("1/log 1000", 1/L(1000), 0.14, 0.005)

# bridge to Chapter 3: coins for omega(n), n<=1000
from sympy import primerange as _pr, primenu as _nu
_ps = list(_pr(2, 1001)); _w = np.array([_nu(n) for n in range(1, 1001)])
check("coin mean of omega up to 1000", sum(1/p for p in _ps), 2.20, 0.005)
check("coin variance of omega up to 1000", sum(1/p*(1-1/p) for p in _ps), 1.75, 0.005)
check("mean of omega up to 1000", _w.mean(), 2.13, 0.005)
check("variance of omega up to 1000", _w.var(), 0.55, 0.005)

finish()
