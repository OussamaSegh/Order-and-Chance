#!/usr/bin/env python3
"""Volume 9, Appendices A-K: check the printed numbers and finite counts."""
import itertools, math
import numpy as np
from fractions import Fraction as Fr
from common import check, check_true, finish

# B (inversion): Descartes' circle theorem on (-1, 2, 2, 3) and its second root
k = [-1, 2, 2, 3]
check("Descartes: 2 sum k^2 = (sum k)^2", 2*sum(x*x for x in k), sum(k)**2, 0)
check("other root k4' = 2(k1+k2+k3) - k4", 2*(-1+2+2)-3, 3, 0)

# ---- Appendices A and B, December 2026 rewrite: new printed numbers (own block; edit only here) ----
def _ab_checks():
    import cmath
    from fractions import Fraction as F
    # A opening: reflect (2,1) in y=0 then y=x -> (-1,2); other order -> (1,-2); parallel mirrors y=0, y=1 -> (2,3)
    s1 = lambda p: (p[0], -p[1]); s2 = lambda p: (p[1], p[0]); s3 = lambda p: (p[0], 2-p[1])
    check_true("A: two mirrors send (2,1) to (-1,2), (0,3) to (-3,0); reversed order gives (1,-2)",
               s2(s1((2, 1))) == (-1, 2) and s2(s1((0, 3))) == (-3, 0) and s1(s2((2, 1))) == (1, -2))
    check_true("A: parallel mirrors y=0, y=1 send (2,1) to (2,3)", s3(s1((2, 1))) == (2, 3))
    c = 2/(1-1j); check("A: centre of iz+2 is 1+i", abs(c-(1+1j)) + abs(1j*c+2-c), 0, 1e-12)
    f = lambda z: 1j*z.conjugate()+2
    check_true("A: i conj z + 2 squares to +(2+2i), axis y=x-1 moved by 1+i",
               all(abs(f(f(z))-z-(2+2j)) < 1e-12 for z in (0.3+0.7j, -2+1j)) and
               all(abs(f(t+(t-1)*1j)-(t+(t-1)*1j)-(1+1j)) < 1e-12 for t in (0, 1, 2.5)))
    g = lambda z: -1j*z.conjugate()+3
    check_true("A exercise: -i conj z + 3: square +(3-3i), axis x+y=3/2",
               abs(g(g(0.2+0.9j))-(0.2+0.9j)-(3-3j)) < 1e-12 and abs(g(0.75+0.75j)-(0.75+0.75j)-(1.5-1.5j)) < 1e-12)
    check("A: affine example det [[3,1],[1,4]] = 11", 3*4-1*1, 11, 0)
    check_true("A: centroid goes to (7/3, 8/3)", (1+F(4, 3), 1+F(5, 3)) == (F(7, 3), F(8, 3)))
    w = cmath.exp(2j*math.pi/3); r = cmath.exp(1j*math.pi/3)
    check("A: sixth turn sends omega to -1 (matrix [[1,-1],[1,0]], trace 1)", abs(r*w+1)+abs(r-(1+w)), 0, 1e-12)
    check("A: 2cos72 printed 0.618", 2*math.cos(2*math.pi/5), 0.618, 5e-4)
    check_true("A: 2cos(2pi/n) integral exactly for n in {1,2,3,4,6} (n <= 12)",
               [n for n in range(1, 13) if abs(2*math.cos(2*math.pi/n)-round(2*math.cos(2*math.pi/n))) < 1e-9] == [1, 2, 3, 4, 6])
    q = lambda z: 1j*(z-1)+1; h = lambda z: -1j*(z-1)+1
    check("A workshop: quarter turns about 0 then 1 = half-turn about (1-i)/2", abs(q(1j*0.37)-(-0.37+1-1j)), 0, 1e-12)
    check("A workshop mission: translation by 1+i", abs(h(1j*(2+5j))-(2+5j)-(1+1j)), 0, 1e-12)
    # Fagnano 13-14-15: orthic perimeter 1344/65, midpoint triangle 21
    A_, B_, C_ = (F(5), F(12)), (F(0), F(0)), (F(14), F(0))
    def foot(P, Q, R):
        d = (R[0]-Q[0], R[1]-Q[1]); t = ((P[0]-Q[0])*d[0]+(P[1]-Q[1])*d[1])/(d[0]**2+d[1]**2)
        return (Q[0]+t*d[0], Q[1]+t*d[1])
    D, E, Fp = foot(A_, B_, C_), foot(B_, C_, A_), foot(C_, A_, B_)
    check_true("A: altitude feet (5,0), (224/25,168/25), (350/169,840/169)",
               D == (5, 0) and E == (F(224, 25), F(168, 25)) and Fp == (F(350, 169), F(840, 169)))
    d2 = lambda P, Q: (P[0]-Q[0])**2+(P[1]-Q[1])**2
    check_true("A: orthic sides 39/5, 462/65, 75/13", d2(D, E) == F(39, 5)**2 and d2(E, Fp) == F(462, 65)**2 and d2(Fp, D) == F(75, 13)**2)
    check_true("A: 1344/65 = 2 h_a sin A = 2 Delta / R, R = 65/8", F(39, 5)+F(462, 65)+F(75, 13) == F(1344, 65) == 2*12*F(56, 65) == 2*84/F(65, 8))
    check("A: 1344/65 printed 20.68", 1344/65, 20.68, 5e-3)
    # B opening: |z-3|=1 -> centre 3/8 radius 1/8; 3+i -> (3+i)/10; Re z = 2 -> centre 1/4 radius 1/4
    inv = lambda z: 1/z.conjugate()
    check_true("B: images of 2, 4, 3+i lie on |w-3/8| = 1/8",
               all(abs(abs(inv(z)-0.375)-0.125) < 1e-12 for z in (2+0j, 4+0j, 3+1j)) and abs(inv(3+1j)-(0.3+0.1j)) < 1e-12)
    check_true("B: line Re z = 2 -> circle |w-1/4| = 1/4", all(abs(abs(inv(2+t*1j)-0.25)-0.25) < 1e-12 for t in (-3, 0, 2, 7)))
    check("B: |1/2 - i/2| = 2 sqrt2/(2*2)", abs(inv(2+0j)-inv(2j)), 2*math.sqrt(2)/4, 1e-12)
    check("B exercise: |z-3|=2 -> centre 3/5", abs(abs(inv(3+2*cmath.exp(0.7j))-0.6)-0.4), 0, 1e-12)
    # Ptolemy examples
    pt = lambda a, b, c, d: (abs(a-b)*abs(c-d)+abs(a-d)*abs(b-c), abs(a-c)*abs(b-d))
    l, rr = pt(1, 1j, -1, -1j); check("B: square Ptolemy 4 = 4", l-rr, 0, 1e-12)
    l, rr = pt(0, 1, 1+1j, 2j); check_true("B: lopsided quadrilateral 3.41 > 3.16", abs(l-3.414) < 5e-3 and abs(rr-3.162) < 5e-3)
    # Steiner six: invert |z|=1, |z|=3 about 1/2
    def icirc(c, rad, p):
        qq = c-p; Dd = abs(qq)**2-rad**2; return qq/Dd+p, abs(rad/Dd)
    (c1, r1), (c2, r2) = icirc(0, 1, 0.5), icirc(0, 3, 0.5)
    check("B: images centres 7/6, 39/70, radii 4/3, 12/35", abs(c1-7/6)+abs(c2-39/70)+abs(r1-4/3)+abs(r2-12/35), 0, 1e-12)
    dd = abs(c1-c2); check("B: inversive distance 5/3 kept", (r1**2+r2**2-dd**2)/(2*r1*r2), 5/3, 1e-12)
    check("B: centre distance 64/105", dd, 64/105, 1e-12)
    # Pappus t = 1/2: r_1 = 1/6 at height 1/3, r_2 = 1/12 at height 1/3
    check_true("B: Pappus first circle tangencies", abs(abs(complex(0.5, 1/3)-0.5)-(0.5-1/6)) < 1e-12 and abs(abs(complex(0.5, 1/3)-0.25)-(0.25+1/6)) < 1e-12)
    # Descartes root with centres, coins, workshop
    ks = [-1, 2, 2, 3]; cs = [0, 0.5, -0.5, 2j/3]
    wc = [k*c for k, c in zip(ks, cs)]
    check("B: root weighted centres: (sum)^2 = 2 sum squares = -4", abs(sum(wc)**2-2*sum(x*x for x in wc))+abs(sum(wc)**2+4), 0, 1e-12)
    for c4, rad in ((3+4j, 6), ((21+20j)/23, 6/23)):
        sgn = -1 if rad == 6 else 1
        check_true(f"B: coin circle centre {c4} radius {rad} tangent to coins",
                   all(abs(abs(c4-c)-(rad+sgn*rc if sgn == 1 else rad-rc)) < 1e-12 for c, rc in ((0, 1), (3, 2), (4j, 3))))
    check_true("B: coins: k = 11/6 +- 2", F(11, 6)+2 == F(23, 6) and F(11, 6)-2 == F(-1, 6))
    q4 = [-2, 3, 6, 7]
    check_true("B workshop: (-2,3,6,7) Descartes and first generation 34,19,10,7",
               sum(q4)**2 == 2*sum(x*x for x in q4) == 196 and [2*(sum(q4)-x)-x for x in q4] == [34, 19, 10, 7])
    check_true("B workshop: q = 16, 1, 0 for the root gaps; 3+-2 sqrt3 for (1,1,1)",
               [a*b+b*c+c*a for a, b, c in ((2, 2, 3), (-1, 2, 3), (-1, 2, 2))] == [16, 1, 0])
    cr = lambda a, b, c, d: (a-c)*(b-d)/((a-d)*(b-c))
    check("B: cross-ratios 2, 1+i, 4/3", abs(cr(1, 1j, -1, -1j)-2)+abs(cr(1, 1j, -1, 0)-(1+1j))+abs(cr(0, 1, 2, 3)-4/3), 0, 1e-12)
_ab_checks()
# ---- end of the Appendices A and B block ----

# C (projective): P^2(F_q) has q^2+q+1 points, each line q+1 points; brute force for q = 2, 3, 5
for q in (2, 3, 5):
    pts = set()
    for v in itertools.product(range(q), repeat=3):
        if any(v):
            i = next(j for j in range(3) if v[j]); inv = pow(v[i], -1, q)
            pts.add(tuple(x*inv % q for x in v))
    check(f"#P^2(F_{q})", len(pts), q*q+q+1, 0)
    line = [p for p in pts if (p[0]+2*p[1]+p[2]) % q == 0]
    check(f"points on a line of P^2(F_{q})", len(line), q+1, 0)

# D (conics): Poncelet with R = 1, r = 0.36, d^2 = R^2 - 2Rr: the zigzag closes after 3 steps
R, r = 1.0, 0.36; d = math.sqrt(R*R-2*R*r)
def poncelet(t0, steps=3):
    P = np.array([math.cos(t0), math.sin(t0)]); c = np.array([d, 0.0]); start = P.copy(); prev = None
    for _ in range(steps):
        # tangent lines from P to the circle (c, r): direction angles
        v = c-P; L = np.linalg.norm(v); a = math.atan2(v[1], v[0]); s = math.asin(r/L)
        dirs = [a+s, a-s]
        cand = []
        for th in dirs:
            u = np.array([math.cos(th), math.sin(th)]); tpar = -2*P.dot(u)   # second intersection with unit circle
            Q = P+tpar*u; cand.append(Q)
        Q = cand[0] if prev is None or np.linalg.norm(cand[0]-prev) > 1e-9 else cand[1]
        prev, P = P, Q
    return np.linalg.norm(P-start)
check_true("Poncelet triangles close for three starting points", all(poncelet(t) < 1e-9 for t in (0.3, 1.9, 4.0)))

# E (quadrics): points of nondegenerate quadric surfaces over F_q: (q+1)^2 hyperbolic, q^2+1 elliptic
def count(form, q):
    n = 0
    for v in itertools.product(range(q), repeat=4):
        if any(v) and form(v) % q == 0: n += 1
    return n//(q-1)
for q in (3, 5, 7):
    nonsq = next(a for a in range(2, q) if pow(a, (q-1)//2, q) == q-1)
    check(f"hyperbolic quadric xy - zw over F_{q}", count(lambda v: v[0]*v[1]-v[2]*v[3], q), (q+1)**2, 0)
    check(f"elliptic quadric x^2 - n y^2 + zw over F_{q}", count(lambda v: v[0]**2-nonsq*v[1]**2+v[2]*v[3], q), q*q+1, 0)

# C, D, E (rewrite Dec 2026): openings, examples, workshops, new exercises
from fractions import Fraction as _F
import itertools as _it
def _cross(p, q): return (p[1]*q[2]-p[2]*q[1], p[2]*q[0]-p[0]*q[2], p[0]*q[1]-p[1]*q[0])
def _det3(a, b, c): return a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0])
def _cr(a, b, c, d): return (c-a)*(d-b)/((c-b)*(d-a))
# C opening: sleepers y = 0..4 seen at -2/(y+1); rails meet at [0:1:0]
check_true("C rails: sleeper heights -2,-1,-2/3,-1/2,-2/5", [_F(-2, y+1) for y in range(5)] == [-2, -1, _F(-2, 3), _F(-1, 2), _F(-2, 5)])
check_true("C rails x=+-1 meet at [0:1:0]", _cross((1, 0, -1), (1, 0, 1)) == (0, -2, 0))
check_true("C example: (1,2,1)x(3,1,1) = (1,2,-5); meets x+2y=0 at [2:-1:0]", _cross((1, 2, 1), (3, 1, 1)) == (1, 2, -5) and _cross((1, 2, -5), (1, 2, 0)) == (10, -5, 0))
g = lambda x: _F(2*x-6, 2*x-3)
check_true("C example: g = (2x-6)/(2x-3) sends 0,1 to 2,4; determinant 6", g(0) == 2 and g(1) == 4 and 2*(-3)-(-6)*2 == 6)
check("C Desargues example: det(P,Q,R) with P=(-4,6), Q=(-2,2), R=[1:-2:0]", _det3((-4, 6, 1), (-2, 2, 1), (1, -2, 0)), 0, 0)
check_true("C sleepers cross-ratio 4/3 on ground and glass", _cr(0, 1, 2, _F(3)) == _F(4, 3) and _cr(_F(-2), _F(-1), _F(-2, 3), _F(-1, 2)) == _F(4, 3))
lam = _F(4, 3)
check_true("C six values of 4/3", sorted([lam, 1/lam, 1-lam, 1/(1-lam), (lam-1)/lam, lam/(lam-1)]) == sorted([_F(4, 3), _F(3, 4), _F(-1, 3), _F(-3), _F(1, 4), _F(4)]))
fano = [p for p in _it.product((0, 1), repeat=3) if any(p)]
lines = [frozenset(p for p in fano if sum(a*b for a, b in zip(l, p)) % 2 == 0) for l in fano]
check_true("C Fano: 7 lines of 3 points, each point on 3 lines", len(set(lines)) == 7 and all(len(L) == 3 for L in lines) and all(sum(p in L for L in lines) == 3 for p in fano))
check_true("C workshop: middle sleeper at -4/5, cross-ratio -1 with V=0", _F(-2)/(_F(3, 2)+1) == _F(-4, 5) and _cr(_F(-2), _F(-1, 2), _F(-4, 5), _F(0)) == -1)
check_true("C workshop: diagonal from (-1,-2) to (1/4,-1/2) crosses X=0 at -4/5", _F(-2)+_F(3, 2)/_F(5, 4) == _F(-4, 5))
check_true("C mission: (-1,-2),(0,-1),(1/3,-2/3) collinear; cross-ratio 2", _det3((-1, -2, 1), (0, -1, 1), (_F(1, 3), _F(-2, 3), 1)) == 0 and _cr(_F(-2), _F(-1), _F(-2, 3), _F(0)) == 2)
gf = lambda s: _F(15*s, s+4)
check_true("C fence posts: 0,3,5, then 45/7; vanishing point 15", [gf(s) for s in range(4)] == [0, 3, 5, _F(45, 7)] and _F(5*(15-3), 2*15) == 2)
check_true("C fence: 1/(y-15) arithmetic", [1/(_F(y)-15) for y in (0, 3, 5, _F(45, 7))] == [_F(-4, 60), _F(-5, 60), _F(-6, 60), _F(-7, 60)])
# D opening: the conic through (0,0),(2,0),(0,2),(2,2),(1,3) and its variants
E = lambda x, y: 3*x*x+y*y-6*x-2*y
check_true("D ellipse 3x^2+y^2-6x-2y through the five points and (1,-1)", all(E(*p) == 0 for p in [(0, 0), (2, 0), (0, 2), (2, 2), (1, 3), (1, -1)]))
Hy = lambda x, y: -3*x*x+8*y*y+6*x-16*y
check_true("D hyperbola 8(y-1)^2-3(x-1)^2=5 through the corners and (4,3)", all(Hy(*p) == 0 for p in [(0, 0), (2, 0), (0, 2), (2, 2), (4, 3)]))
A5 = np.array([[3, 0, -3], [0, 1, -1], [-3, -1, 0]]); H5 = np.array([[-3, 0, 3], [0, 8, -8], [3, -8, 0]])
check("D det of the ellipse matrix", round(np.linalg.det(A5)), -12, 0)
check("D det of the hyperbola matrix", round(np.linalg.det(H5)), 120, 0)
check_true("D tangents: A(0,0,1)=(-3,-1,0), A(1,3,1)=(0,2,-6), A(1,5,1)=(0,4,-8)", list(A5@[0, 0, 1]) == [-3, -1, 0] and list(A5@[1, 3, 1]) == [0, 2, -6] and list(A5@[1, 5, 1]) == [0, 4, -8])
sw = lambda t: (_F(6+2*t, 3+t*t), _F(t*(6+2*t), 3+t*t))
check_true("D sweep: t=0,1,3,-1 give (2,0),(2,2),(1,3),(1,-1); t=-3 gives the origin", [sw(t) for t in (0, 1, 3, -1, -3)] == [(2, 0), (2, 2), (1, 3), (1, -1), (0, 0)])
def _line(p, q): return _cross((p[0], p[1], 1), (q[0], q[1], 1))
P6 = [(0, 0), (2, 2), (1, 3), (0, 2), (2, 0), (1, -1)]
X = _cross(_line(P6[0], P6[1]), _line(P6[3], P6[4])); Y = _cross(_line(P6[1], P6[2]), _line(P6[4], P6[5])); Z = _cross(_line(P6[2], P6[3]), _line(P6[5], P6[0]))
check_true("D Pascal example: X=(1,1), Y=(3,1), Z=(-1,1)", [(_F(v[0], v[2]), _F(v[1], v[2])) for v in (X, Y, Z)] == [(1, 1), (3, 1), (-1, 1)])
check_true("D polar example: (M,N;P,Q) = (3,-1;5,2) = -1", _cr(_F(3), _F(-1), _F(5), _F(2)) == -1)
th = math.radians(240); x0, y0 = math.sqrt(5)*math.cos(th), math.sqrt(5)*math.sin(th)
aa, bb, cc = x0*x0-4, -2*x0*y0, y0*y0-1; ms = np.roots([aa, bb, cc])
check("D workshop: tangent slopes from the director circle multiply to -1", ms[0]*ms[1], -1, 1e-9)
check_true("D workshop: printed slopes about 0.49 and -2.06", sorted(round(m, 2) for m in ms) == [-2.06, 0.49])
UV = lambda u, v: (u*u-2*u)*(v*v-2*v)
check_true("D exercise: (1,3) ellipse, (4,3) hyperbola by the sign test", UV(1, 3) < 0 and UV(4, 3) > 0)
# E opening and examples
A6 = np.array([[1, 2, 0], [2, 5, 1], [0, 1, -1]]); P6m = np.array([[1, -2, 2], [0, 1, -1], [0, 0, 1]])
check_true("E: P^T A P = diag(1,1,-2), det A = -2", (P6m.T@A6@P6m == np.diag([1, 1, -2])).all() and round(np.linalg.det(A6)) == -2)
ev = sorted(np.linalg.eigvalsh(A6))
check_true("E: eigenvalues about -1.23, 0.27, 5.95", [round(e, 2) for e in ev] == [-1.23, 0.27, 5.95])
qq = lambda x, y, z: x*x+4*x*y+5*y*y+2*y*z-z*z
check_true("E: q(1,0,1)=0, q(2,-1,1)=-2; second completion agrees", qq(1, 0, 1) == 0 and qq(2, -1, 1) == -2 and all(qq(x, y, z) == _F(x*x, 3)+6*(y+_F(x, 3))**2-(z-y)**2 for x, y, z in _it.product(range(-2, 3), repeat=3)))
check_true("E: paraboloid z = (x-y+1)^2+(y-1)^2-2", all(x*x-2*x*y+2*y*y+2*x-4*y == (x-y+1)**2+(y-1)**2-2 for x, y in _it.product(range(-3, 4), repeat=2)))
Ah = np.array([[1, -1, 0, 1], [-1, 2, 0, -2], [0, 0, 0, -0.5], [1, -2, -0.5, 0]])
check("E: det of the paraboloid's 4x4 matrix", np.linalg.det(Ah), -0.25, 1e-12)
check_true("E: F_7 squares {0,1,2,4}, -1-y^2 {2,4,5,6}, 3^2+2^2+1=0", {a*a % 7 for a in range(7)} == {0, 1, 2, 4} and {(-1-b*b) % 7 for b in range(7)} == {2, 4, 5, 6} and (9+4+1) % 7 == 0)
def _cnt(f, q=3): return sum(1 for v in _it.product(range(q), repeat=4) if any(v) and f(*v) % q == 0)//(q-1)
check("E: x^2+y^2+zw over F_3", _cnt(lambda a, b, c, d: a*a+b*b+c*d), 10, 0)
check("E: xy+zw over F_3", _cnt(lambda a, b, c, d: a*b+c*d), 16, 0)
for p_, n_ in ((3, 4), (5, 4), (7, 8), (11, 12), (13, 12), (17, 16)):
    cnt = sum(1 for a in range(p_) for b in range(p_) if (a*a+b*b-1) % p_ == 0)
    check(f"E workshop: circle over F_{p_}", cnt, n_, 0)
    sph = sum(1 for a in range(p_) for b in range(p_) for c in range(p_) if (a*a+b*b+c*c-1) % p_ == 0)
    check(f"E mission: sphere over F_{p_}", sph, p_*p_+p_ if p_ % 4 == 1 else p_*p_-p_, 0)
check_true("E exercise: eigenvalues of I+J are 4,1,1", [round(e, 9) for e in sorted(np.linalg.eigvalsh(np.ones((3, 3))+np.eye(3)))] == [1, 1, 4])

# F (curves): circle x^2+y^2 = 3.24 and y = x^3 - 3x meet in 6 real points
roots = np.roots(np.poly1d([1, 0, -3, 0])**2+np.poly1d([1, 0, 0])-3.24)
check("real intersections of the circle and the cubic", sum(abs(z.imag) < 1e-9 for z in roots), 6, 0)

# G (cubics): Bachet, the tangent at (3,5) on y^2 = x^3 - 2
lam = Fr(27, 10); x3 = lam**2-6; y3 = -(5+lam*(x3-3))
check_true("2P = (129/100, -383/1000) and it is on the curve", x3 == Fr(129, 100) and y3 == Fr(-383, 1000) and y3**2 == x3**3-2)
lam = (y3-5)/(x3-3); x4 = lam**2-3-x3; y4 = -(5+lam*(x4-3))
check_true("3P = (164323/29241, -66234835/5000211), on the curve", x4 == Fr(164323, 29241) and y4 == Fr(-66234835, 5000211) and y4**2 == x4**3-2)
p = 101
aff = sum(1 for x in range(p) for y in range(p) if (y*y-(x**3-x+1)) % p == 0)
check("affine points of y^2 = x^3 - x + 1 over F_101", aff, 99, 0)
check_true("Hasse: |100 - 102| <= 2 sqrt 101", abs(aff+1-p-1) <= 2*math.sqrt(p))
check("# points of y^2=x^3+1 over F_11 (p = 2 mod 3): p+1", 1+sum(1 for x in range(11) for y in range(11) if (y*y-x**3-1) % 11 == 0), 12, 0)
# multiples of (0,1) on y^2 = x^3 + x + 1 over F_5, and of (2,3) on y^2 = x^3 + 1 over Q
def addp(P, Q, a, mod=None):
    inv = (lambda t: pow(t, -1, mod)) if mod else (lambda t: 1/Fr(t))
    red = (lambda t: t % mod) if mod else (lambda t: t)
    if P is None: return Q
    if Q is None: return P
    (x1, y1), (x2, y2) = P, Q
    if red(x1-x2) == 0 and red(y1+y2) == 0: return None
    l = red((3*x1*x1+a)*inv(2*y1)) if P == Q else red((y2-y1)*inv(x2-x1))
    x3 = red(l*l-x1-x2); return (x3, red(-(y1+l*(x3-x1))))
M = []; Q = None
for n in range(9): Q = addp(Q, (0, 1), 1, 5); M.append(Q)
check_true("F_5: multiples of (0,1) are (4,2),(2,1),(3,4),(3,1),(2,4),(4,3),(0,4), then O",
           M == [(0, 1), (4, 2), (2, 1), (3, 4), (3, 1), (2, 4), (4, 3), (0, 4), None])
M = []; Q = None
for n in range(6): Q = addp(Q, (Fr(2), Fr(3)), 0); M.append(Q)
check_true("Q: multiples of (2,3) on y^2 = x^3+1: (0,1),(-1,0),(0,-1),(2,-3),O",
           M == [(2, 3), (0, 1), (-1, 0), (0, -1), (2, -3), None])

# H (lattices)
check("hexagonal density pi/sqrt 12", math.pi/math.sqrt(12), 0.9069, 5e-5)
check("D3 density pi/sqrt 18", (4*math.pi/3)/2**2.5, 0.7405, 5e-5)
check("D3 density equals pi/sqrt 18", (4*math.pi/3)/2**2.5, math.pi/math.sqrt(18), 1e-12)
check("D4 density pi^2/16", (math.pi**2/2)/2**3, 0.617, 5e-4)
for n in (3, 4, 5, 8):
    vecs = [v for v in itertools.product(range(-1, 2), repeat=n) if sum(x*x for x in v) == 2 and sum(v) % 2 == 0]
    check(f"shortest vectors of D_{n}: 2n(n-1)", len(vecs), 2*n*(n-1), 0)
half = [v for v in itertools.product((-0.5, 0.5), repeat=8) if sum(1 for x in v if x < 0) % 2 == 0]
check("E8 roots: 112 + 128 = 240", 2*8*7+len(half), 240, 0)
check("377/233 printed 1.618", 377/233, 1.618, 5e-4)
check("(4 pi/3) and pi^4/24 unit ball volumes: V8", math.pi**4/24, math.pi**4/math.gamma(5), 1e-12)
check("Minkowski bound 4/pi printed 1.273", 4/math.pi, 1.273, 5e-4)
check("Hermite 2/sqrt3 printed 1.155", 2/math.sqrt(3), 1.155, 5e-4)
check("sum of two squares: 13 = 2^2 + 3^2", 2**2+3**2, 13, 0)

# F, G, H (rewrite Dec 2026): new examples, workshops and exercises
import sympy as _sp
_x, _y, _X = _sp.symbols('x y X')
check("F: Res(x^2-3x+2, x^2+1) = 10", int(_sp.resultant(_x**2-3*_x+2, _x**2+1, _x)), 10, 0)
check("F: Res(x^2-3x+2, x^2-4x+3) = 0", int(_sp.resultant(_x**2-3*_x+2, _x**2-4*_x+3, _x)), 0, 0)
check_true("F: Res_y(circle, ellipse) = 9(x^2-1)^2",
           _sp.expand(_sp.resultant(_x**2+_y**2-5, 4*_x**2+_y**2-8, _y) - 9*(_x**2-1)**2) == 0)
_c = (_X+_y)**2+_y**2-5; _e = 4*(_X+_y)**2+_y**2-8
check_true("F: slanted resultant = 9(X-3)(X-1)(X+1)(X+3)",
           _sp.expand(_sp.resultant(_c, _e, _y) - 9*(_X-3)*(_X-1)*(_X+1)*(_X+3)) == 0)
check_true("F: x^3-x-(y^3-y) = (x-y)(x^2+xy+y^2-1)", _sp.expand(_x**3-_x-(_y**3-_y)-(_x-_y)*(_x**2+_x*_y+_y**2-1)) == 0)
_mons = [_x**i*_y**j for i in range(4) for j in range(4) if i+j <= 3]
_grid = [(a, b) for a in (-1, 0, 1) for b in (-1, 0, 1)]
check("F: nine grid points impose rank 8 on cubics", _sp.Matrix([[m.subs({_x: a, _y: b}) for m in _mons] for a, b in _grid]).rank(), 8, 0)
_H = 2*_x**3-_x*_y**2+5*_x*_y-3*_y+7
_val = lambda a, b: _H.subs({_x: a, _y: b})
check("F workshop: corner values sum 28", sum(_val(a, b) for a in (-1, 1) for b in (-1, 1)), 28, 0)
check("F workshop: edge values sum 28", _val(0, 1)+_val(0, -1)+_val(1, 0)+_val(-1, 0), 28, 0)
check("F workshop: weights (2,-3,1) on {0,1,3} kill 1 and x", abs(2-3+1)+abs(0*2+1*(-3)+3*1), 0, 0)
check_true("F: node line y=x/2 meets y^2=x^2(x+1) again at (-3/4,-3/8)", Fr(-3, 8)**2 == Fr(-3, 4)**2*(Fr(-3, 4)+1))
check_true("F ex: y=x^2, x=y^2 gives x(x-1)(x^2+x+1)", _sp.expand(_sp.resultant(_y-_x**2, _y**2-_x, _y) - _x*(_x-1)*(_x**2+_x+1)) in (0,) or
           _sp.expand(_sp.resultant(_y-_x**2, _y**2-_x, _y) + _x*(_x-1)*(_x**2+_x+1)) == 0)
# G
check("G: Bachet 129^3 - 2*10^6 = 383^2", 129**3-2*10**6, 383**2, 0)
_P2 = (Fr(129, 100), Fr(-383, 1000)); _P4 = addp(_P2, _P2, 0)
check_true("G workshop: x(4P) = 2340922881/58675600, 58675600 = 2^4 5^2 383^2",
           _P4[0] == Fr(2340922881, 58675600) and 58675600 == 2**4*5**2*383**2)
_q = _P4
for _k in range(2):
    _q = addp(_q, _q, 0)
_d = _q[0].denominator
_v2 = 0
while _d % 2 == 0: _d //= 2; _v2 += 1
_v5 = 0
while _d % 5 == 0: _d //= 5; _v5 += 1
check_true("G workshop: x(16P) denominator has exactly 2^8 and 5^2", (_v2, _v5) == (8, 2))
check_true("G: F_5 chord (0,1)+(4,2) = (2,1)", addp((0, 1), (4, 2), 1, 5) == (2, 1))
for _p, _n in ((7, 8), (11, 12), (13, 8)):
    check(f"G: #E(F_{_p}) for y^2=x^3-x", 1+sum(1 for a in range(_p) for b in range(_p) if (b*b-a**3+a) % _p == 0), _n, 0)
check_true("G: |8-14| <= 2 sqrt 13", abs(8-14) <= 2*math.sqrt(13))
_r = 1+2/math.sqrt(3); _xf = math.sqrt(_r)
check("G: real flex x of y^2=x^3-x printed 1.468", _xf, 1.468, 5e-4)
check("G: real flex y printed 1.302", math.sqrt(_xf**3-_xf), 1.302, 5e-4)
check("G: 1-2/sqrt3 printed -0.155", 1-2/math.sqrt(3), -0.155, 5e-4)
_P, _Q, _R = (0, 1), (2, 1), (0, 4)
_neg = lambda T: None if T is None else (T[0], (-T[1]) % 5)
_S = addp(_P, _Q, 1, 5); _U = addp(_Q, _R, 1, 5)
_nine = [_P, _Q, _R, None, _S, _neg(_S), _U, _neg(_U), _neg(addp(_S, _R, 1, 5))]
check_true("G ex: nine distinct points over F_5, (3,4),(3,1),(4,2),(4,3),(2,4)",
           len(set(_nine)) == 9 and _nine[4:] == [(3, 4), (3, 1), (4, 2), (4, 3), (2, 4)])
check_true("G ex: (P+Q)+R = P+(Q+R) = (2,1)", addp(_S, _R, 1, 5) == addp(_P, _U, 1, 5) == (2, 1))
# H
check("H: det of (2,1),(1,3) = 5", 2*3-1*1, 5, 0)
_cell = [(a, b) for a in range(-2, 6) for b in range(-2, 6) if 0 <= Fr(3*a-b, 5) < 1 and 0 <= Fr(2*b-a, 5) < 1]
check_true("H: five integer points in the cell", sorted(_cell) == [(0, 0), (1, 1), (1, 2), (2, 2), (2, 3)])
check_true("H: 12^2 = -1 mod 29, (2,-5) in lattice, 29 = 2^2+5^2", (144+1) % 29 == 0 and (-5-12*2) % 29 == 0 and 4+25 == 29)
check_true("H: reduction (10,4)-3(3,1)=(1,1), (3,1)-2(1,1)=(1,-1)", (10-9, 4-3) == (1, 1) and (3-2, 1-2) == (1, -1))
check("H: Z^3 density pi/6 printed 0.524", math.pi/6, 0.524, 5e-4)
check("H: D3 density printed 0.7405", math.pi/math.sqrt(18), 0.7405, 5e-5)
check("H: bcc density pi sqrt3/8 printed 0.680", math.pi*math.sqrt(3)/8, 0.680, 5e-4)
check("H: 7^2502 mod 10009 = 3303", pow(7, 2502, 10009), 3303, 0)
check_true("H workshop: 1+3303^2 = 1090*10009, 10009 = 3^2+100^2, ratio 33",
           1+3303**2 == 1090*10009 and 9+10000 == 10009 and (-3+3303*100) == 33*10009)
# H workshop (third review): the naive search is lucky for 10009; Gauss reduction needs at most 6 steps
# for every prime p = 1 mod 4 with 9000 < p < 11000
check_true("H workshop: naive search for 10009 stops at b = 3 (10009-9 = 100^2), not before",
           10009-9 == 100**2 and all(math.isqrt(10009-b*b)**2 != 10009-b*b for b in (1, 2)))
def _gauss_steps(p):
    c = next(c for c in range(2, p) if pow(c, (p-1)//2, p) == p-1)
    u, v, n = (1, pow(c, (p-1)//4, p)), (0, p), 0
    dot = lambda x, y: x[0]*y[0]+x[1]*y[1]
    while True:
        k = round(Fr(dot(u, v), dot(u, u))); v = (v[0]-k*u[0], v[1]-k*u[1]); n += 1
        if dot(v, v) >= dot(u, u): return n
        u, v = v, u
_pp = [p for p in range(9001, 11000, 4) if all(p % d for d in range(2, math.isqrt(p)+1))]
check("H workshop: max Gauss steps for primes 1 mod 4 in (9000, 11000), printed six", max(_gauss_steps(p) for p in _pp), 6, 0)
check("H workshop: Gauss steps for 10009, printed two", _gauss_steps(10009), 2, 0)
# B steinerformula: (R^2+rho^2-d^2)/(2R rho) = 1+2tan^2(pi/n) <=> (R-rho)^2-4R rho tan^2(pi/n) = d^2
_R, _r, _n = 3.0, 1.0, 8; _t = math.tan(math.pi/_n)**2; _d2 = (_R-_r)**2-4*_R*_r*_t
check("B steinerformula: rearrangement", (_R*_R+_r*_r-_d2)/(2*_R*_r), 1+2*_t, 1e-12)
check_true("H mission: 22^2 = -1 mod 97, (0,97)-4(1,22) = (-4,9), 97 = 4^2+9^2", (484+1) % 97 == 0 and 97-88 == 9 and 16+81 == 97)
check("H: two-squares disc for 29: lattice points with a^2+b^2<58, nonzero",
      sum(1 for a in range(-8, 9) for b in range(-8, 9) if (a, b) != (0, 0) and a*a+b*b < 58 and (b-12*a) % 29 == 0), 4, 0)

# I (non-Euclidean): d(1+i, 3+i) = arcosh 3 = log(3+2 sqrt2) about 1.763
check("arcosh 3", math.acosh(3), 1.763, 5e-4)
check("arcosh 3 = log(3 + 2 sqrt 2)", math.acosh(3), math.log(3+2*math.sqrt(2)), 1e-12)
check("distance formula 1 + |z-w|^2/(2 Im z Im w) = 3", 1+4/2, 3, 0)

# I (rewrite Dec 2026): opening, examples, workshop, new exercises
R_E = 6371.0
check("Earth octant area R^2 pi/2 printed 63.8 million km^2", R_E**2*math.pi/2/1e6, 63.8, 0.05)
_a = 100/R_E; _g = math.acos(math.cos(_a)/(1+math.cos(_a)))
check("100 km triangle: angle excess over 60 deg printed 7.3 arcsec", (math.degrees(_g)-60)*3600, 7.3, 0.05)
check("100 km triangle: excess printed 22.0 arcsec", (3*_g-math.pi)*206264.806, 22.0, 0.05)
check("100 km triangle: area R^2 * excess printed 4330 km^2", R_E**2*(3*_g-math.pi), 4330, 1)
check("flat equilateral side 100: area 4330", math.sqrt(3)/4*1e4, 4330, 1)
_a2 = 200/R_E; _g2 = math.acos(math.cos(_a2)/(1+math.cos(_a2)))
check("200 km triangle excess printed 88.0 arcsec", (3*_g2-math.pi)*206264.806, 88.0, 0.05)
check("one degree of excess: area printed 708000 km^2", R_E**2*math.pi/180, 708000, 500)
check("side of that equilateral triangle printed 1279", math.sqrt(R_E**2*math.pi/180*4/math.sqrt(3)), 1279, 0.5)
_lo, _hi = 1e-4, 1.0
for _ in range(200):
    _m = (_lo+_hi)/2; _gm = math.acos(math.cos(_m)/(1+math.cos(_m)))
    if 3*_gm-math.pi < math.pi/180: _lo = _m
    else: _hi = _m
check("spherical equilateral triangle with excess 1 deg: side printed 1276 km", _lo*R_E, 1276, 0.5)
_V = np.array([[math.cos(math.pi/2+2*math.pi*k/5), math.sin(math.pi/2+2*math.pi*k/5)] for k in range(5)])/(2*math.sin(math.radians(72)))
_t0 = math.atan2(*(_V[2]-_V[0])[::-1]); _t1 = math.atan2(*(_V[3]-_V[0])[::-1])
_arc = np.array([_V[0]+[math.cos(t), math.sin(t)] for t in np.linspace(min(_t0,_t1), max(_t0,_t1), 4001)])
check_true("Reuleaux pentagon: arc centred at a corner lies within 1 of all five corners", max(np.linalg.norm(_arc-_v,axis=1).max() for _v in _V) <= 1+1e-12)
check("Reuleaux pentagon: chord of 36 deg printed 2 sin 18 = 0.618", 2*math.sin(math.radians(18)), 0.618, 5e-4)
check("d(i,2i) = log 2: cosh = 5/4", math.cosh(math.log(2)), 1.25, 1e-12)
check("circumferences at r=1: sin 1 printed 0.841", math.sin(1), 0.841, 5e-4)
check("circumferences at r=1: sinh 1 printed 1.175", math.sinh(1), 1.175, 5e-4)
_rho = math.tanh(0.5)
check("rho = tanh(1/2) printed 0.4621", _rho, 0.4621, 5e-5)
check("2 rho/(1-rho^2) = sinh 1", 2*_rho/(1-_rho**2), math.sinh(1), 1e-12)
check("cosh c = cosh^2 1 printed 2.381", math.cosh(1)**2, 2.381, 5e-4)
check("hypotenuse printed 1.513", math.acosh(math.cosh(1)**2), 1.513, 5e-4)
check("k = (1+rho^2)/(2 rho) = coth 1 printed 1.313", (1+_rho**2)/(2*_rho), 1.313, 5e-4)
_al = math.atan(1-math.tanh(.5)*math.tanh(1))
check("tan alpha = 1/cosh 1 printed 0.648", 1-math.tanh(.5)*math.tanh(1), 1/math.cosh(1), 1e-12)
check("alpha printed 0.5750", _al, 0.5750, 5e-5)
check("alpha printed 32.95 deg", math.degrees(_al), 32.95, 5e-3)
check("right triangle area pi/2 - 2 alpha printed 0.4208", math.pi/2-2*_al, 0.4208, 5e-5)
check("deficit printed 24.1 deg", 90-2*math.degrees(_al), 24.1, 0.05)
check("(2,3,7) area pi/42 printed 0.0748", math.pi/42, 0.0748, 5e-5)
check("(2,3,8) area pi/24", math.pi*(1-1/2-1/3-1/8), math.pi/24, 1e-12)
check("(2,4,5) area pi/20", math.pi*(1-1/2-1/4-1/5), math.pi/20, 1e-12)
check("hyperbolic 179 deg: flat estimate printed 0.2008", math.sqrt(4*math.pi/180/math.sqrt(3)), 0.2008, 5e-5)
_c = math.cos(math.radians(179/3))
check("hyperbolic 179 deg: cosh s printed 1.0203", _c/(1-_c), 1.0203, 5e-5)
check("hyperbolic 179 deg: exact side printed 0.2013", math.acosh(_c/(1-_c)), 0.2013, 5e-5)
check("cord 100 m: disc area printed 796", 100**2/(4*math.pi), 796, 0.5)
check("cube on sphere: face area 4*(2pi/3) - 2pi = 4pi/6", 4*2*math.pi/3-2*math.pi, 4*math.pi/6, 1e-12)
check("Earth triangle 61+62+60: area printed 2.13 million km^2", R_E**2*math.pi/60/1e6, 2.13, 5e-3)
check("circle of radius 100 km on Earth: shortfall printed 25.8 m", (2*math.pi*100-2*math.pi*R_E*math.sin(100/R_E))*1000, 25.8, 0.05)

# J (convex): Reuleaux area, Minkowski sum figure numbers
check("Reuleaux area (pi - sqrt3)/2 printed 0.705", (math.pi-math.sqrt(3))/2, 0.705, 5e-4)
check("disk of diameter 1: pi/4 printed 0.785", math.pi/4, 0.785, 5e-4)
check("sqrt 4.27 printed 2.07", math.sqrt(4.27), 2.07, 5e-3)
check("sqrt 1.4 + sqrt 0.49 printed 1.88", math.sqrt(1.4)+math.sqrt(0.49), 1.88, 5e-3)

# J (rewrite Dec 2026): needles, widths, cord, Reuleaux pentagon
check("needle 3/4: 3/(2 pi) printed 0.477", 3/(2*math.pi), 0.477, 5e-4)
check("needle 1/2: 1/pi printed 0.318", 1/math.pi, 0.318, 5e-4)
check("needle 1: 2/pi printed 0.637", 2/math.pi, 0.637, 5e-4)
check("figure estimate 2*0.8*40/20 = 3.2", 2*0.8*40/20, 3.2, 1e-12)
check("355/113 agrees with pi to 6 decimals", round(355/113, 6), round(math.pi, 6), 0)
check("square width at 30 deg printed 1.366", math.cos(math.pi/6)+math.sin(math.pi/6), 1.366, 5e-4)
check("square widths integrate to 4", 2+2, 4, 0)
_wr = 4/math.pi; _ar = (math.pi-math.sqrt(3))/2
check("cord 4: Reuleaux area printed 1.142", _ar*_wr**2, 1.142, 1e-3)
check("cord 4: (4/pi)^2 printed 1.621", _wr**2, 1.621, 5e-4)
check("cord 4: disc area 4/pi printed 1.273", 4/math.pi, 1.273, 5e-4)
check("4 pi A for square 12.57 (now printed only in Chapter 11)", 4*math.pi, 12.57, 5e-3)
check("4 pi A for Reuleaux of perimeter 4 printed 14.36", 4*math.pi*_ar*_wr**2, 14.36, 5e-3)
check("two far squares: A+A area 3 squares of side 2 = 12", 3*4, 12, 0)
check("hexagon side 1/2: across flats printed 0.866", math.sqrt(3)/2, 0.866, 5e-4)
_pent = 5/(8*math.sin(math.radians(72)))
_Rc = 1/(2*math.sin(math.radians(72)))
check("pentagon area 5/(8 sin 72) = (5/2) R^2 sin 72", _pent, 2.5*_Rc**2*math.sin(math.radians(72)), 1e-12)
check("pentagon with diagonal 1: area printed 0.6572", _pent, 0.6572, 5e-5)
check("pentagon side 1/phi printed 0.618", 2*_Rc*math.sin(math.pi/5), 0.618, 5e-4)
check("Reuleaux pentagon cap printed 0.0203", math.pi/10-math.sin(math.pi/5)/2, 0.0203, 5e-5)
check("Reuleaux pentagon area printed 0.7585", _pent+5*(math.pi/10-math.sin(math.pi/5)/2), 0.7585, 5e-5)
check("discs of radius 1 at side 1.9: circumradius printed 1.097", 1.9/math.sqrt(3), 1.097, 5e-4)

# K (curvature): osculating radii of x = 1.6 cos t, y = sin t
a, b = 1.6, 1.0
check("radius at the ends of the long axis b^2/a", b*b/a, 0.625, 1e-12)
check("radius at the ends of the short axis a^2/b", a*a/b, 2.56, 1e-12)
# Descartes: angular defects of a cube add to 4 pi; Euler V - E + F = 2 for the five Platonic solids
check("cube: 8 vertices, defect pi/2 each", 8*(2*math.pi-3*math.pi/2), 4*math.pi, 1e-12)
check_true("Euler V-E+F=2 for the Platonic solids", all(V-E+F == 2 for V, E, F in [(4, 6, 4), (8, 12, 6), (6, 12, 8), (20, 30, 12), (12, 30, 20)]))
# K (rewrite Dec 2026): opening defects, examples, workshop, new exercises
check("tetrahedron: 4 corners of defect pi", 4*(2*math.pi-3*math.pi/3), 4*math.pi, 1e-12)
check("equilateral square pyramid: 2pi/3 + 4*5pi/6 = 4 pi", 2*math.pi/3+4*5*math.pi/6, 4*math.pi, 1e-12)
check("square pyramid V-E+F", 5-8+5, 2, 0)
check("parabola curvature at x=1/2 printed 0.707", 2/(1+4*0.25)**1.5, 0.707, 5e-4)
check("parabola curvature at x=1 printed 0.179", 2/5**1.5, 0.179, 5e-4)
_x = 0.5; _k = 2/(1+4*_x*_x)**1.5; _T = np.array([1, 2*_x])/math.hypot(1, 2*_x)
_cen = np.array([_x, _x*_x]) + np.array([-_T[1], _T[0]])/_k
check("osculating centre at x=1/2: x = -1/2", _cen[0], -0.5, 1e-12)
check("osculating centre at x=1/2: y = 5/4", _cen[1], 1.25, 1e-12)
check("L hexagon signed turning 5*90 - 90 = 360", 5*90-90, 360, 0)
check("ellipse 2,1: max curvature a/b^2 = 2", 2/1**2, 2, 0)
check("ellipse 2,1: min curvature b/a^2 = 1/4", 1/2**2, 0.25, 0)
check("torus R=2 r=1 outer K = 1/3", math.cos(0)/(1*(2+1)), 1/3, 1e-12)
check("torus R=2 r=1 inner K = -1", math.cos(math.pi)/(1*(2-1)), -1, 1e-12)
check("prism corner defect 2pi/3, 6 corners", 6*(2*math.pi-math.radians(240)), 4*math.pi, 1e-12)
check("pentagonal prism defect printed 72 deg", 360-108-180, 72, 0)
check("hexagonal prism defect printed 60 deg", 360-120-180, 60, 0)
check("football: 60 corners of 12 deg", 60*(360-108-240), 720, 0)
_v = np.array([0.5, 0, 0]); _d1 = np.array([1, 0, 0]); _d2 = np.array([0, 0.5, 0]) - _v
check("truncated corner: pentagon angle 135 deg", math.degrees(math.acos(_d1@_d2/np.linalg.norm(_d2))), 135, 1e-9)
check("truncated cube total defect", 7*math.pi/2+3*math.pi/6, 4*math.pi, 1e-12)
check("truncated cube V-E+F", 10-15+7, 2, 0)
_n = [np.array(v)/np.linalg.norm(v) for v in [(1, -1, -1), (-1, 1, -1), (-1, -1, 1)]]
def _sph_angle(a, b, c):
    t1 = b-(a@b)*a; t2 = c-(a@c)*a
    return math.acos(t1@t2/np.linalg.norm(t1)/np.linalg.norm(t2))
check("tetrahedron normal triangle angle 120 deg", math.degrees(_sph_angle(*_n)), 120, 1e-9)
finish()
