"""Number checks for Volume 15, Chapter 14 (The meeting)."""
import math, re, itertools, random
from common import check, check_true, finish, primes_upto

tex = open("../../volume15-order-and-chance/chapters/ch14-meeting.tex").read()
gamma = 0.5772156649015329

# Ledger 2: at u=2 the Buchstab omega(2)=1/2, ratio e^gamma*omega(2); the model is 1/ratio - 1 too large.
ratio = math.exp(gamma) * 0.5
check("sieve ledger: model excess at u=2 (percent)", 100 * (1 / ratio - 1), 12, 0.5)

# Ledger 6: the gap bound 4580 = 5167 - 587 (Volume 14, Theorem 9.8), 582 primes from 587 to 5167.
P = [p for p in primes_upto(6000) if 587 <= p <= 5167]
check_true("582 primes from 587 to 5167", len(P) == 582 and P[0] == 587 and P[-1] == 5167)
check("gap bound", 5167 - 587, 4580, 0)
check_true("4580 cited as proved, 600 and 246 as quoted records",
           "4580" in tex and "quoted records" in tex)

# Ledger 13 / project 2: last-digit transition 1 -> 1 among the first 1e8 primes.
out = open("lastdigit_1e8.out").read()
pr = float(re.search(r"=\s*([0-9.]+)", out).group(1))
check("P(next ends in 1 | ends in 1), percent", 100 * pr, 18.5, 0.05)

# Proposition tkshort: sum over ]x,x+h] of (omega_y(n)-mu_y)^2 <= h mu_y + 5 pi(y)^2, tested exactly.
small = list(primes_upto(200))
random.seed(1)
worst = -1e9
for _ in range(300):
    y = random.choice([2, 3, 5, 10, 20, 50, 100, 200])
    h = random.randint(1, 3000); x = random.randint(0, 10**7)
    ps = [p for p in small if p <= y]
    mu = sum(1 / p for p in ps)
    lhs = sum((sum(1 for p in ps if n % p == 0) - mu) ** 2 for n in range(x + 1, x + h + 1))
    rhs = h * mu + 5 * len(ps) ** 2
    worst = max(worst, lhs - rhs)
    if y * y <= h:
        check_true(f"tkshort, small-y form x={x} h={h} y={y}", lhs <= h * (mu + 5))
check_true(f"tkshort holds on 300 random (x,h,y) (max lhs-rhs = {worst:.1f})", worst <= 0)
# mu_y <= pi(y)/2 used in the proof
check_true("mu_y <= pi(y)/2 for y up to 200",
           all(sum(1 / p for p in small[:k]) <= k / 2 for k in range(1, len(small) + 1)))

# ---- Worked examples, figures and workshop (numpy sieve up to 3e6) ----
import numpy as np
N = 3 * 10**6 + 100
isp = np.ones(N + 1, bool); isp[:2] = False
for p in range(2, int(N**0.5) + 1):
    if isp[p]:
        isp[p * p::p] = False
pr_all = np.nonzero(isp)[0]
om = np.zeros(N + 1, dtype=np.int16)
for p in pr_all:
    om[p::p] += 1
# Opening
check("Cramer expectation in ]1e6,1e6+1000]", sum(1 / math.log(n) for n in range(10**6 + 1, 10**6 + 1001)), 72.4, 0.05)
check("primes in ]1e6,1e6+1000]", int(isp[10**6 + 1:10**6 + 1001].sum()), 75, 0)
check("sum 1/p, p<=1e6", sum(1 / p for p in pr_all if p <= 10**6), 2.887, 0.0005)
check("mean omega on ]1e6,1e6+1000]", float(om[10**6 + 1:10**6 + 1001].mean()), 2.932, 0.0005)
# Ledger 1 example: 2^omega
x = 10**6
S2 = int((2 ** om[1:x + 1].astype(np.int64)).sum())
coin = x * math.prod(1 + 1 / p for p in pr_all if p <= x)
main = 6 / math.pi**2 * x * math.log(x)
check("sum 2^omega(n), n<=10", sum(2 ** int(om[n]) for n in range(1, 11)), 23, 0)
check("sum 2^omega(n), n<=1e6", S2, 9185685, 0)
check("coin value 1e6 prod(1+1/p)", coin, 14959496, 1)
check("coins too large by", coin / S2, 1.63, 0.005)
check("6/pi^2 x log x", main, 8398823, 1)
check("integers / main", S2 / main, 1.094, 0.0005)
check("coins / main", coin / main, 1.781, 0.0005)
check("e^gamma", math.exp(gamma), 1.7811, 0.00005)
check("ratio truth/coins at 1e6 (solution)", S2 / coin, 0.614, 0.0005)
check("ratio at x=10 (solution)", 23 * 7 / 192, 0.839, 0.0005)
# Ledger 2 example: the sieve at u=2
Phi = int(isp[1001:x + 1].sum()) + 1
W = math.prod(1 - 1 / p for p in pr_all if p < 1000)
check("Phi(1e6,1000)", Phi, 78331, 0)
check("x W(1000)", x * W, 80965, 0.5)
check("Phi / xW", Phi / (x * W), 0.967, 0.0005)
check("pi(x) log x / x at 1e6", int(isp[:x + 1].sum()) * math.log(x) / x, 1.084, 0.0005)
# Ledger 14 example: race to 100 and the first lead change
a4 = b4 = 0; first = None
for p in pr_all[1:]:
    if p % 4 == 1: a4 += 1
    else: b4 += 1
    if a4 > b4:
        first = (int(p), a4, b4); break
check_true("race below 100: 13 primes 4n+3, 11 primes 4n+1",
           sum(1 for p in pr_all if p < 100 and p % 4 == 3) == 13 and sum(1 for p in pr_all if p < 100 and p % 4 == 1) == 11)
check_true("first lead of 4n+1 at 26861 with 1473 to 1472", first == (26861, 1473, 1472))
# Aligned intervals example
al = np.mean([isp[210 * m + 1:210 * m + 21].sum() for m in range(10**4, 10**4 + 1000)])
cs = np.cumsum(isp.astype(np.int32))
allst = np.mean(cs[2100001 + 20:2310000 + 20] - cs[2100001:2310000])
coin20 = np.mean([20 / math.log(n) for n in np.linspace(2.1e6, 2.31e6, 2001)])
check("aligned intervals: mean primes", al, 1.489, 0.0005)
check("all starting points: mean primes", allst, 1.371, 0.0005)
check("coin mean per interval of 20", coin20, 1.369, 0.0005)
check("20*48/210", 20 * 48 / 210, 4.57, 0.005)
check("1.369*5/4.57", 1.369 * 5 / (20 * 48 / 210), 1.50, 0.005)
check_true("residues prime to 210 up to 20 are 1,11,13,17,19",
           [r for r in range(1, 21) if math.gcd(r, 210) == 1] == [1, 11, 13, 17, 19])
# Window ]1000,1030], y=5
w = [sum(1 for p in (2, 3, 5) if n % p == 0) for n in range(1001, 1031)]
check_true("omega_5 counts 8,14,7,1", [w.count(k) for k in range(4)] == [8, 14, 7, 1])
check("window variance", sum((v - 31 / 30) ** 2 for v in w), 18.97, 0.005)
# Workshop
check_true("omega on 1e6+1..1e6+20", list(map(int, om[10**6 + 1:10**6 + 21])) ==
           [2,3,1,3,4,3,2,5,2,4,2,3,3,3,2,2,3,2,2,5])
mu = sum(1 / p for p in pr_all if p <= 3 * 10**6)
check("mu = sum 1/p up to 3e6", mu, 2.964, 0.0005)
dd = (om[10**6 + 1:2 * 10**6 + 1] - mu) ** 2
check("mean (omega-mu)^2 on ]1e6,2e6]", float(dd.mean()), 1.052, 0.0005)
cd = np.concatenate([[0], np.cumsum(dd)]); V = (cd[20:] - cd[:-20]) / 20
check("largest window value", float(V.max()), 2.26, 0.005)
check("percent of windows above 2", 100 * float((V > 2).mean()), 0.03, 0.005)
def nf(n):
    return int(om[n])
run4 = next(n for n in range(2, 5000) if all(nf(n + i) >= 3 for i in range(4)))
run3 = next(n for n in range(2, 5000) if all(nf(n + i) >= 3 for i in range(3)))
check_true("first run of four with >=3 prime factors starts at 1308", run4 == 1308)
check_true("first run of three starts at 644", run3 == 644)
# Consecutive primes: last digits
P5 = pr_all[pr_all > 5]
def share11(lim):
    q = P5[P5 < lim]; d = q % 10
    m = d[:-1] == 1
    return float((d[1:][m] == 1).mean())
check("1->1 share below 1e6, percent", 100 * share11(10**6), 16.4, 0.05)
check_true("no repeated last digit among consecutive primes 7..97",
           all(int(a) % 10 != int(b) % 10 for a, b in zip(pr_all[3:25], pr_all[4:25])) and int(pr_all[24]) == 97)
# Exercises
check("e^gamma/2", math.exp(gamma) / 2, 0.8905, 0.00005)
check("2e^-gamma - 1", 2 * math.exp(-gamma) - 1, 0.1229, 0.00005)
check("mu_10 + 5", 0.5 + 1/3 + 0.2 + 1/7 + 5, 6.18, 0.005)
# pass 2: rows of the status figure with a proved dot and an open dot
_fig = open(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "../../volume15-order-and-chance/figures/v15c14-status.tex")).read()
_sets = [set(map(int, s.split(","))) for s in re.findall(r"foreach \\i in \{([\d,]+)\}", _fig)]
_proved, _fail, _hyp, _open = _sets
check("rows proved and open", len(_proved & _open), 11, 0)  # ch14 text: "Eleven of the fourteen rows"
check("rows with proved failure", len(_fail), 5, 0)
finish()
