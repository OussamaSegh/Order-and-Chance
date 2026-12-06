"""Volume 13, Chapter 17 (modular forms): j expansion, e^{pi sqrt 163}, T_2 on S_24, Delta*E_4 coefficients, the level-11 form
against y^2+y=x^3-x^2 (table and all p<10^5), L(E,1), torsion, first zeros, Chudnovsky digits."""
import cypari2, mpmath
from common import check, check_true, finish
pari = cypari2.Pari(); pari.allocatemem(4 * 10**8, silent=True)
pari.default("seriesprecision", 12)

j = [int(x) for x in pari("Vec((1+240*sum(n=1,6,sigma(n,3)*x^n)+O(x^6))^3/(eta(x+O(x^6))^24))")]
check_true("j = 1/q+744+196884q+21493760q^2", j[:4] == [1, 744, 196884, 21493760])
mpmath.mp.dps = 60
d = mpmath.e ** (mpmath.pi * mpmath.sqrt(163)) - (640320 ** 3 + 744)
check_true("e^{pi sqrt163} within 1e-12 of 640320^3+744", abs(d) < 1e-12)
check("j((1+sqrt-163)/2) = -640320^3 (Hilbert class polynomial x - j)", -int(pari("polcoef(polclass(-163),0)")), -640320 ** 3, 0)

# T_2 on S_24
mf = pari("mfinit([1,24],1)")
P = pari(f"charpoly(mfheckemat({mf},2))")
check_true("charpoly T_2 on S_24 = x^2-1080x-20468736", P == pari("x^2-1080*x-20468736"))
check("disc", int(pari.poldisc(P)), 2 ** 6 * 3 ** 2 * 144169, 0)
check_true("144169 squarefree, not square", pari.issquarefree(144169) and not pari.issquare(144169))

# Delta*E_4
DE4 = [int(x) for x in pari("Vec(x*eta(x+O(x^8))^24*(1+240*sum(n=1,7,sigma(n,3)*x^n)+O(x^8)))")]
check_true("Delta E_4 = q+216q^2-3348q^3+13888q^4+52110q^5-723168q^6", DE4[:6] == [1, 216, -3348, 13888, 52110, -723168])
check_true("c6=c2c3, c4=c2^2-2^15", DE4[5] == DE4[1] * DE4[2] and DE4[3] == DE4[1] ** 2 - 2 ** 15)

# level 11
E = pari.ellinit([0, -1, 1, 0, 0])
check("disc E", int(pari("ellinit([0,-1,1,0,0]).disc")), -11, 0)
tab = {2: 5, 3: 5, 5: 5, 7: 10, 13: 10, 17: 20, 19: 20, 23: 25, 29: 30, 31: 25}
for p, N in tab.items():
    check(f"N_{p}", p + 1 - int(pari.ellap(E, p)), N, 0)
B = 10 ** 5
pari.default("seriesprecision", B + 5)
f = pari(f"Vec(x*eta(x+O(x^{B}))^2*eta(x^11+O(x^{B}))^2)")
bad = [p for p in pari.primes(pari.primepi(B - 1)) if int(p) != 11 and int(f[int(p) - 1]) != int(pari.ellap(E, p))]
check("primes p<10^5, p!=11, with a_p != c_p", len(bad), 0, 0)
check("L(E,1)", round(float(pari.lfun(E, 1)), 4), 0.2538, 0)
check("torsion order", int(pari.elltors(E)[0]), 5, 0)
check_true("(0,0) has order 5", int(pari.ellorder(E, [0, 0])) == 5)
z1 = float(pari("lfunzeros(lfuncreate(ellinit([0,-1,1,0,0])),[0,7])")[0])
check("first zero of L(f,s)", round(z1, 4), 6.3626, 0)
zD = float(pari("lfunzeros(lfunmf(mfinit([1,12],1),mfDelta()),[0,10])")[0])
check("first zero of L(Delta,s) (centre 6)", round(zD, 4), 9.2224, 0)
# Chudnovsky: 10^5 digits of pi from the series built on j((1+sqrt-163)/2) = -640320^3
def bs(a, b):
    if b - a == 1:
        P = Q = 1 if a == 0 else None
        if a: P, Q = (6 * a - 5) * (2 * a - 1) * (6 * a - 1), a ** 3 * (640320 ** 3 // 24)
        T = P * (13591409 + 545140134 * a)
        return P, Q, (-T if a & 1 else T)
    m = (a + b) // 2
    P1, Q1, T1 = bs(a, m); P2, Q2, T2 = bs(m, b)
    return P1 * P2, Q1 * Q2, Q2 * T1 + P1 * T2
D = 10 ** 5
_, Q, T = bs(0, D // 14 + 2)
mpmath.mp.dps = D + 20
check_true("Chudnovsky series gives 10^5 digits of pi", abs(426880 * mpmath.sqrt(10005) * Q / T - mpmath.pi) < mpmath.mpf(10) ** (-D))

# ---- numbers added in the Volume 1-style rewrite ----
pari.default("seriesprecision", 40)
fq = [int(x) for x in pari("Vec(x*eta(x+O(x^12))^2*eta(x^11+O(x^12))^2)")]
check_true("opening: product = q-2q^2-q^3+2q^4+q^5+2q^6-2q^7+0q^8", fq[:8] == [1, -2, -1, 2, 1, 2, -2, 0])
def npts(p): return 1 + sum(1 for x in range(p) for y in range(p) if (y*y + y - x**3 + x**2) % p == 0)
check_true("N_2=N_3=N_5=5, N_7=10 by hand count", [npts(2), npts(3), npts(5), npts(7)] == [5, 5, 5, 10])
check_true("F_5 tables: y^2+y and x^3-x^2", [(y*y+y) % 5 for y in range(5)] == [0, 2, 1, 2, 0] and [(x**3-x*x) % 5 for x in range(5)] == [0, 0, 4, 3, 3])
check_true("F_7 tables", [(y*y+y) % 7 for y in range(7)] == [0, 2, 6, 5, 6, 2, 0] and [(x**3-x*x) % 7 for x in range(7)] == [0, 0, 4, 4, 6, 2, 5])
import sympy as sp
qq = sp.symbols('q')
check_true("(1-q-q^2+q^5)^2 to q^6", sp.Poly(sp.expand((1-qq-qq**2+qq**5)**2), qq).all_coeffs()[::-1][:7] == [1, -2, -1, 2, 1, 2, -2])
B2 = 200
fb = pari(f"Vec(x*eta(x+O(x^{B2}))^2*eta(x^11+O(x^{B2}))^2)")
check_true("figure c17-agree: a_p=c_p and |a_p|<=2sqrt p for p<200", all(int(fb[int(p)-1]) == int(pari.ellap(E, p)) and int(pari.ellap(E, p))**2 <= 4*int(p) for p in pari.primes(pari.primepi(B2)) if int(p) != 11))
# reduction example
t = complex(0.4, 0.3); u = -1/t + 2
check_true("T^2 S (0.4+0.3i) = 0.4+1.2i in F", abs(u - complex(0.4, 1.2)) < 1e-12 and abs(u.real) <= 0.5 and abs(u) >= 1)
# forced zeros
import cmath
check_true("(rho+1)^k = 1 iff 3|k (k even)", all((abs(cmath.exp(1j*cmath.pi*k/3) - 1) < 1e-12) == (k % 3 == 0) for k in range(2, 40, 2)))
# cancellation table
E43 = [int(x) for x in pari("Vec((1+240*sum(n=1,6,sigma(n,3)*x^n)+O(x^5))^3)")]
E62 = [int(x) for x in pari("Vec((1-504*sum(n=1,6,sigma(n,5)*x^n)+O(x^5))^2)")]
check_true("E4^3 table", E43 == [1, 720, 179280, 16954560, 396974160])
check_true("E6^2 table", E62 == [1, -1008, 220752, 16519104, 399517776])
check_true("difference/1728 = Delta", [(a-b) for a, b in zip(E43, E62)] == [0, 1728, -41472, 435456, -2543616] and [(a-b)//1728 for a, b in zip(E43, E62)] == [0, 1, -24, 252, -1472])
# Ramanujan tau, T_2 and T_3 examples
tau = [0] + [int(x) for x in pari("Vec(x*eta(x+O(x^12))^24)")]
check_true("tau(1..6)", tau[1:7] == [1, -24, 252, -1472, 4830, -6048])
check_true("T_2 Delta coefficients -24, 576, -6048", [tau[2], tau[4] + 2**11*tau[1], tau[6]] == [-24, 576, -6048])
check("tau(9) = 252^2-3^11", tau[9], 252**2 - 3**11, 0)
check("tau(9)", tau[9], -113643, 0)
taup = pari("Vec(x*eta(x+O(x^500))^24)")
check_true("figure c17-tau: |tau(p)| < 2p^{11/2} for p<500", all(abs(int(taup[int(p)-1])) < 2*int(p)**5.5 for p in pari.primes(pari.primepi(499))))
# sublattice counts
check_true("sigma_1(2)=3, sigma_1(4)=7, sigma_1(p^2)=p^2+p+1", int(pari.sigma(2)) == 3 and int(pari.sigma(4)) == 7 and all(int(pari.sigma(p*p)) == p*p+p+1 for p in (2, 3, 5, 7)))
check_true("chain count (p+1)^2 = (p^2+p) + (p+1)", all((p+1)**2 == (p*p+p) + (p+1) for p in (2, 3, 5, 7)))
check_true("S_24 has dimension 2", int(pari("mfdim([1,24],1)")) == 2)
# Delta on the imaginary axis
mpmath.mp.dps = 30
def Dl(y):
    q = mpmath.exp(-2*mpmath.pi*y); pr = mpmath.mpf(1)
    for n in range(1, 300): pr *= (1 - q**n)
    return q*pr**24
check("Delta(2i)", round(float(Dl(2))*1e6, 5), 3.48705, 0)
check("Delta(i/2)", round(float(Dl(mpmath.mpf(1)/2)), 7), 0.0142830, 0)
check("g(2)=g(1/2)", round(float(2**6*Dl(2)), 9), 0.000223171, 0)
check("Delta(i)", round(float(Dl(1)), 8), 0.00178537, 0)
# workshop
mpmath.mp.dps = 50
vals = {19: "885479.777", 23: "3493969.643", 43: "884736743.99977", 67: "147197952743.9999986", 163: "262537412640768743.99999999999925"}
for d, txt in vals.items():
    x = mpmath.e**(mpmath.pi*mpmath.sqrt(d))
    check_true(f"e^(pi sqrt {d}) starts {txt}", mpmath.nstr(x, 45, strip_zeros=False).startswith(txt))
for d, c in [(19, 96), (43, 960), (67, 5280), (163, 640320)]:
    check_true(f"j(tau_{d}) = -{c}^3, class number 1", int(pari(f"polcoef(polclass(-{d}),0)")) == c**3 and int(pari.qfbclassno(-d)) == 1)
check("h(-23)", int(pari.qfbclassno(-23)), 3, 0)
check("gap d=19", round(196884/885480, 4), 0.2223, 0)
check("gap d=163", round(196884/(640320**3+744)*1e13, 1), 7.5, 0)
check("gap d=67", round(196884/147197952744*1e6, 2), 1.34, 0)
check("next term d=19 ~ 3e-5", round(21493760/885480**2*1e5, 1), 2.7, 0)
check("next term d=163 ~ 3e-28", round(21493760/(640320**3+744)**2*1e28, 0), 3, 0)
check_true("j(tau_23) real root of polclass(-23) is not an integer", pari("polisirreducible(polclass(-23))") == 1)
check_true("Chudnovsky terms for 10^5 digits ~ 7000", 7000 <= D // 14 + 2 <= 7200)
# second review pass
check_true("prime gap after 436273009 is 282 (281 composites)", int(pari.nextprime(436273010)) == 436273291 and pari.isprime(436273009))
g8 = [int(x) for x in pari("Vec(eta(x+O(x^6))^8*eta(x^2+O(x^6))^8)")]
check_true("eta^8 eta(2tau)^8 = q-8q^2+12q^3+64q^4", g8[:4] == [1, -8, 12, 64])
check_true("E_4 = 1+240q+2160q^2, E_6 = 1-504q-16632q^2", [240 * int(pari.sigma(n, 3)) for n in (1, 2)] == [240, 2160] and [-504 * int(pari.sigma(n, 5)) for n in (1, 2)] == [-504, -16632])
inv = [int(x) for x in pari("Vec(1/(1-24*x+252*x^2+O(x^3)))")]
check_true("1/(1-24q+252q^2) = 1+24q+324q^2", inv == [1, 24, 324])
check_true("dim S_k = 1 exactly for k = 12,16,18,20,22,26 (k<=40)", [k for k in range(4, 41, 2) if int(pari(f"mfdim([1,{k}],1)")) == 1] == [12, 16, 18, 20, 22, 26])
x67 = mpmath.e**(mpmath.pi*mpmath.sqrt(67))
check_true("e^(pi sqrt 67) = 147197952743.99999866...", mpmath.nstr(x67, 20).startswith("147197952743.999998"))
check("next term d=67 ~ 1e-15", round(21493760 / 147197952744**2 * 1e15, 0), 1, 0)
check("E_8 lattice roots", 240 * int(pari.sigma(1, 3)), 240, 0)
finish()
