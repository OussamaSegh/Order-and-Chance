"""Number checks for Volume 6, Chapter 6 (the zeros of zeta)."""
import math
import mpmath as mp
from common import GAMMA, check, check_true, finish

mp.mp.dps = 20
zeros = [float(mp.zetazero(n).imag) for n in range(1, 81)]
check("first ordinate", zeros[0], 14.13, 5e-3)
check("number of zeros up to 100", sum(g <= 100 for g in zeros), 29, 0)
check("last ordinate below 100", max(g for g in zeros if g <= 100), 98.83, 5e-3)
check("N(200)", sum(g <= 200 for g in zeros), 79, 0)
check_true("80th zero is above 200", zeros[79] > 200)
# first gaps
for k, printed in enumerate((6.9, 4.0, 5.4)):
    check("gap %d" % (k + 1), zeros[k + 1] - zeros[k], printed, 0.05)

# S(T) = N(T) - alpha(T)/pi - 1, alpha the Riemann-Siegel phase
alpha = lambda T: float(mp.siegeltheta(T))
worst = 0.0
T = 1.0
while T <= 100:
    N = sum(g <= T for g in zeros)
    worst = max(worst, abs(N - alpha(T) / math.pi - 1))
    T += 0.001
# also just before and at each zero (the jumps)
for g in zeros:
    if g <= 100:
        for T in (g - 1e-9, g):
            N = sum(z <= T for z in zeros)
            worst = max(worst, abs(N - alpha(T) / math.pi - 1))
check("max |S(T)| on [1,100] is below 0.83", worst, 0.83, 0.83 - 0.0 if worst < 0.83 else -1)
print("   (max |S(T)| = %.4f)" % worst)
# main term asymptotic of alpha
for T in (50.0, 1000.0):
    approx = T / 2 * math.log(T / (2 * math.pi)) - T / 2 - math.pi / 8
    check("alpha(T) against its expansion at T = %g" % T, alpha(T), approx, 2 / T)

# B and the sum over zeros
B = 0.5 * math.log(4 * math.pi) - 1 - GAMMA / 2
check("B", B, -0.0230957, 5e-8)
check("1/2 log 4 pi", 0.5 * math.log(4 * math.pi), 1.2655121, 5e-8)
check("1 + gamma/2", 1 + GAMMA / 2, 1.288608, 5e-7)
check("-2B", -2 * B, 0.0461914, 5e-8)
part = sum(2 / (0.25 + g * g) for g in zeros)           # 1/|rho|^2 over the first 80 conjugate pairs
check_true("partial sum over 80 pairs stays below -2B, within the tail (about log(T/2pi)/(pi T) = 0.006)", 0 < -2 * B - part < 8e-3)
psi_half = float(mp.digamma(0.5))
check("psi_Gamma(1/2) = -gamma - 2 log 2", psi_half, -GAMMA - 2 * math.log(2), 1e-12)

# constants used in the proofs
check_true("2 - zeta(2) > 0.35", 2 - math.pi ** 2 / 6 > 0.35)
check_true("Gamma(1/4) < 4", math.gamma(0.25) < 4)
check_true("1/0.35 < 3", 1 / 0.35 < 3)
check_true("4/(7 log 2) < 1 and 16/(49 log 2) < 1", 4 / (7 * math.log(2)) < 1 and 16 / (49 * math.log(2)) < 1)

# exercise ex:nthzero
check("log(10^6/2pi)", math.log(1e6 / (2 * math.pi)), 11.98, 5e-3)
check("average gap at 10^6", 2 * math.pi / math.log(1e6 / (2 * math.pi)), 0.525, 5e-4)
check("log(14/2pi)", math.log(14 / (2 * math.pi)), 0.80, 5e-3)
check("formula near the first zero", 2 * math.pi / math.log(14 / (2 * math.pi)), 7.8, 0.05)
# --- rewrite: opening, worked examples, figures, workshop, new exercises
for n, printed in ((2, 21.0220), (3, 25.0109)):
    check("ordinate %d" % n, float(mp.zetazero(n).imag), printed, 5e-5)
check("first ordinate, 4 decimals", zeros[0], 14.1347, 5e-5)
g5 = math.exp(4.5 * math.log(5) - 5 + 0.5 * math.log(2 * math.pi))
check("Stirling at 5", g5, 23.604, 5e-4)
check("short by", 24 - g5, 0.396, 5e-4)
check("relative error percent", 100 * (24 - g5) / 24, 1.65, 5e-3)
check("J(5) about 1/60", math.log(24 / g5), 1 / 60, 2e-4)
s = mp.mpf(1) / 4 + 50j
gm = abs(mp.gamma(s)); main = mp.sqrt(2 * mp.pi) * mp.mpf(50) ** (-0.25) * mp.exp(-25 * mp.pi)
check("|Gamma(1/4+50i)| / 1e-35", float(gm * 1e35), 7.327, 5e-4)
check("relative error 3e-6", float(gm / main - 1), 3e-6, 5e-7)
check("phase at 50", 50 * math.log(50) - 50 - math.pi / 8, 145.2, 0.05)
check_true("more than 23 turns", 23 < (50 * math.log(50) - 50 - math.pi / 8) / (2 * math.pi) < 24)
xi = lambda s: s * (s - 1) / 2 * mp.pi ** (-s / 2) * mp.gamma(s / 2) * mp.zeta(s)
check("pi^(-1/4)", float(mp.pi ** -0.25), 0.75113, 5e-6)
check("Gamma(1/4)", float(mp.gamma(0.25)), 3.62561, 5e-6)
check("zeta(1/2)", float(mp.zeta(0.5)), -1.46035, 5e-6)
check("xi(1/2)", float(xi(mp.mpf(0.5))), 0.49712, 5e-6)
check_true("xi(1/2+20i) < 0 (exercise)", float(mp.re(xi(0.5 + 20j))) < 0 and abs(float(mp.im(xi(0.5 + 20j)))) < 1e-12)
# gamma ratio figure
r = lambda sig, t: float(abs(mp.gamma(sig + 1j * t)) / (mp.sqrt(2 * mp.pi) * t ** (sig - 0.5) * mp.exp(-mp.pi * t / 2)))
check("ratio sigma=2 at t=1", r(2, 1), 1.42, 5e-3)
check_true("sigma=1/4 and 1 within 0.01 of 1 on [1,20]", all(abs(r(sg, 1 + k / 10) - 1) < 0.01 for sg in (0.25, 1) for k in range(191)))
# spiral figure
check("zeta(1/2)", float(mp.zeta(0.5)), -1.460, 5e-4)
for n, printed in zip(range(4, 6), (30.42, 32.94)):
    check("ordinate %d" % n, zeros[n - 1], printed, 5e-3)
# Jensen example and think box
avg = mp.quad(lambda th: mp.log(abs((mp.expj(th) - 0.5) * (mp.expj(th) - 2))), [0, 2 * mp.pi]) / (2 * mp.pi)
check("Jensen example average", float(avg), math.log(2), 1e-10)
check("log 10 / log 2", math.log(10) / math.log(2), 3.32, 5e-3)
check("3^5", 3 ** 5, 243, 0)
# Jensen bound figure: zeros with |rho-1/2|<=60 and bound
cnt = 2 * sum(1 for g in zeros if g <= 60)
check("zeros with |rho-1/2| <= 60", cnt, 26, 0)
bound = float(mp.log(xi(0.5 + 120) / xi(mp.mpf(0.5))) / mp.log(2))
check("Jensen bound at r=60", bound, 182, 0.5)
check_true("max of |xi| on |s-1/2|=120 is at the real point", max(abs(xi(0.5 + 120 * mp.expj(th))) for th in [k * math.pi / 40 for k in range(41)]) <= xi(0.5 + 120) * (1 + 1e-12))
# sine product
z = mp.mpf(1) / 4
for N_, printed in ((10, 3.18918), (100, 3.14657), (1000, 3.14209)):
    S = 1 / z + mp.fsum(1 / (z - n) + mp.mpf(1) / n for n in range(-N_, N_ + 1) if n != 0)
    check("cot partial sum N=%d" % N_, float(S), printed, 5e-6)
# counting examples
M = lambda T: T / (2 * mp.pi) * mp.log(T / (2 * mp.pi * mp.e)) + mp.mpf(7) / 8
check("100/(2 pi)", 100 / (2 * math.pi), 15.915, 5e-4)
check("log(100/(2 pi e))", math.log(100 / (2 * math.pi * math.e)), 1.7673, 5e-5)
check("main term 100", float(M(100)), 29.002, 5e-4)
check("main term 1000", float(M(1000)), 648.62, 5e-3)
check("N(1000)", int(mp.nzeros(1000)), 649, 0)
# near the first zero
s = mp.mpf(0.6) + 14.1j
rho1 = mp.zetazero(1)
a = 1 / (s - rho1); b = mp.zeta(s, derivative=1) / mp.zeta(s)
check("Re 1/(s-rho1)", float(a.real), 8.924, 5e-4); check("Im 1/(s-rho1)", float(a.imag), 3.099, 5e-4)
check("Re zeta'/zeta", float(b.real), 8.526, 5e-4); check("Im zeta'/zeta", float(b.imag), 3.018, 5e-4)
check("Re difference", float((b - a).real), -0.398, 5e-4); check("Im difference", float((b - a).imag), -0.081, 5e-4)
check_true("difference below 0.41", abs(b - a) < 0.41)
check("log 14.1", math.log(14.1), 2.65, 5e-3)
# workshop
for n, g, asym, T, err in ((1, 14.13, None, 14.52, -0.39), (10, 49.77, 27.3, 50.23, -0.46),
                           (100, 236.52, 136.4, 235.99, 0.54), (1000, 1419.42, 909.6, 1419.52, -0.10)):
    gn = float(mp.zetazero(n).imag)
    Tn = float(mp.findroot(lambda x: M(x) - (n - 0.5), gn))
    check("gamma_%d" % n, gn, g, 5e-3)
    if asym: check("2 pi n/log n, n=%d" % n, 2 * math.pi * n / math.log(n), asym, 0.05)
    check("T_%d" % n, Tn, T, 5e-3)
    check("error n=%d" % n, gn - Tn, err, 5e-3)
check("ratio at 1000", 909.6 / 1419.42, 0.64, 5e-3)
devs = []
for n in range(1, 1001):
    gn = float(mp.zetazero(n).imag)
    devs.append(gn - float(mp.findroot(lambda x: M(x) - (n - 0.5), gn)))
check("min error n <= 1000", min(devs), -0.948, 5e-4)
check("max error n <= 1000", max(devs), 0.994, 5e-4)
check("average gap near 1419", 2 * math.pi / math.log(1419.42 / (2 * math.pi)), 1.2, 0.05)
g10k = float(mp.zetazero(10000).imag)
check("gamma_10000", g10k, 9877.78, 5e-3)
check("M(10000)", float(M(10000)), 10143.0, 0.05)
check("M'(10000)", math.log(10000 / (2 * math.pi)) / (2 * math.pi), 1.1734, 5e-5)
T1 = 10000 - float(M(10000) - 9999.5) / (math.log(10000 / (2 * math.pi)) / (2 * math.pi))
check("first Newton step", T1, 9877.73, 5e-3)
T10k = float(mp.findroot(lambda x: M(x) - 9999.5, 9877.0))
check("prediction", T10k, 9877.63, 5e-3)
check("below by", g10k - T10k, 0.15, 5e-3)
check("asymptotic for 10000", 2 * math.pi * 1e4 / math.log(1e4), 6821.9, 0.05)
check("10000/(2 pi)", 1e4 / (2 * math.pi), 1591.55, 5e-3)
# bridge
from sympy import primerange
psi100 = sum(math.log(p) * int(math.log(100) / math.log(p) + 1e-12) for p in primerange(2, 101))
check("psi(100)", psi100, 94.045, 5e-4)
# new exercises
check("psi_Gamma(1/4)", float(mp.digamma(0.25)), -GAMMA - math.pi / 2 - 3 * math.log(2), 1e-12)
check("psi_Gamma(1/4) printed", float(mp.digamma(0.25)), -4.2275, 5e-5)
check("pi e / 2", math.pi * math.e / 2, 4.27, 5e-3)
gaps = [b_ - a_ for a_, b_ in zip(zeros, zeros[1:])]
Z1000 = [float(mp.zetazero(n).imag) for n in range(1, 1001)]
g1000 = [b_ - a_ for a_, b_ in zip(Z1000, Z1000[1:])]
check("largest gap among first 1000", max(g1000), 6.89, 5e-3)
check_true("it is the first gap", g1000.index(max(g1000)) == 0)

finish()
