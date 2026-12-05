"""Volume 10, Chapter 7 (Homological algebra): homology of the small complexes and the Tor/Ext values printed."""
import math
from sympy import Matrix
from sympy.matrices.normalforms import smith_normal_form
from common import check_true, finish

def homology_Z(dims, ds):
    """ds[n]: matrix of d_n: C_n -> C_{n-1} (rows = dim C_{n-1}); return (rank, torsion) of H_n."""
    out = {}
    for n, dn in enumerate(dims):
        d_in = ds.get(n + 1); d_out = ds.get(n)
        rk_out = d_out.rank() if d_out is not None else 0
        ker = dn - rk_out
        if d_in is None or d_in.shape[1] == 0:
            out[n] = (ker, []); continue
        snf = smith_normal_form(d_in)
        diag = [abs(snf[i, i]) for i in range(min(snf.shape)) if snf[i, i] != 0]
        out[n] = (ker - len(diag), [x for x in diag if x != 1])
    return out
# RP^2: Z -2-> Z -0-> Z
H = homology_Z([1, 1, 1], {2: Matrix([[2]]), 1: Matrix([[0]])})
check_true("RP2: H0=Z, H1=Z/2, H2=0", H == {0: (1, []), 1: (0, [2]), 2: (0, [])})
# Klein bottle: Z -(0,2)-> Z^2 -0-> Z
H = homology_Z([1, 2, 1], {2: Matrix([[0], [2]]), 1: Matrix([[0, 0]])})
check_true("Klein: H1 = Z + Z/2, H2 = 0", H[1] == (1, [2]) and H[2] == (0, []))
# cohomology of the Klein bottle: dual complex Z -0-> Z^2 -(0 2)-> Z ; H^2 = Z/2, H^1 = Z
d2T = Matrix([[0, 2]])
check_true("Klein: H^2 = Z/2", [abs(x) for x in smith_normal_form(d2T).diagonal() if x != 0] == [2])
check_true("Klein: H^1 = ker d2^T has rank 1", 2 - d2T.rank() == 1)
# Example ex:torextz: Tor_1(Z/m,Z/n) = Z/n[m] and Ext^1 = (Z/n)/m(Z/n) both of order gcd
ok = all(sum(1 for x in range(n) if m * x % n == 0) == math.gcd(m, n) == n // len({m * x % n for x in range(n)}) for m in range(1, 30) for n in range(1, 30))
check_true("|Tor_1(Z/m,Z/n)| = |Ext^1(Z/m,Z/n)| = gcd(m,n)", ok)
# ex:extzp2: E_a has class a^{-1} mod p
for p in (3, 5, 7):
    for a in range(1, p):
        b1 = next(b for b in range(p * p) if (a * b) % p == 1)   # lift of 1 in Z/p^2, any representative
        phi_p = (p * b1) % (p * p) // p                        # beta(p) = j(phi(p)) = p * phi(p)
        if (phi_p * a) % p != 1: check_true(f"E_{a} mod {p}", False)
check_true("class of E_a is a^{-1} mod p (p = 3, 5, 7)", True)
# Koszul: (x y) . (-y, x) = 0
import sympy as sp
x, y = sp.symbols("x y")
check_true("Koszul complex is a complex", sp.expand(x * (-y) + y * x) == 0)

# ---- numbers added in the Volume 1 style rewrite ----
# Two resolutions of Z/6: ker((a,b) -> 2a+3b mod 6) is the lattice spanned by (3,0),(0,2)
ker = {(a, b) for a in range(-12, 13) for b in range(-12, 13) if (2 * a + 3 * b) % 6 == 0}
lat = {(3 * s, 2 * t) for s in range(-4, 5) for t in range(-6, 7)}
check_true("ker(2a+3b mod 6) = <(3,0),(0,2)> on a box", ker == {v for v in lat if abs(v[0]) <= 12 and abs(v[1]) <= 12})
def kersize_diag(diag, n):
    tot = 1
    for c in diag: tot *= sum(1 for x in range(n) if c * x % n == 0)
    return tot
for n in (2, 4):
    check_true(f"Z/6 resolutions lose the same kernel after tensoring with Z/{n}",
               kersize_diag([6], n) == kersize_diag([3, 2], n) == 2)
# opening: ker(2 on Z/3)=0, ker(2 on Z/4)={0,2}, ker(2 on Z/2)=Z/2
check_true("opening kernels of 2 on Z/3, Z/4, Z/2", [kersize_diag([2], n) for n in (3, 4, 2)] == [1, 2, 2])
# Z -2-> Z with N = Z/4: kernel {0,2}, cokernel order 2
check_true("Tor_1(Z/2,Z/4) = Ext^1(Z/2,Z/4) = Z/2", {2 * x % 4 for x in range(4)} == {0, 2} and kersize_diag([2], 4) == 2)
# Tor_1(Z/4,Z/6): kernel {0,3}, image {0,2,4}
check_true("4 on Z/6: kernel {0,3}, image {0,2,4}",
           {x for x in range(6) if 4 * x % 6 == 0} == {0, 3} and {4 * x % 6 for x in range(6)} == {0, 2, 4})
# Ext^1(Z/2,Z) = Z/2: restrictions 2*psi(1) are the even integers
check_true("Ext^1(Z/2,Z) = Z/2", math.gcd(*[2 * k for k in range(1, 5)]) == 2)
# Z/4 class 1 (2u = j(1) for u = 1, 3); Klein class 0
check_true("Z/4: lifts 1,3 double to j(1)=2", all(2 * u % 4 == 2 for u in (1, 3)))
check_true("Klein: lifts (0,1),(1,1) double to 0", all(((2 * a) % 2, (2 * b) % 2) == (0, 0) for a, b in ((0, 1), (1, 1))))
# Z/9 think box: automorphisms v with 3v = 3 mod 9 never carry q_1 to q_2
check_true("Z/9: no equivalence between a=1 and a=2",
           not any((3 * v) % 9 == 3 and all((2 * v * x) % 3 == x % 3 for x in range(9)) for v in range(1, 9) if math.gcd(v, 9) == 1))
# RP^2 over Z/3 and Z/5: 2 injective; over Z/6: kernel {0,3}
check_true("RP2: new top class for Z/6, not for Z/3 or Z/5", [kersize_diag([2], n) for n in (3, 5, 6)] == [1, 1, 2])
# Workshop: theta = 3 on Z/8 is an equivalence from a=1 to a=3
check_true("workshop: x -> 3x fixes j(1)=4 and carries q_3 to q_1",
           (3 * 4) % 8 == 4 and all((3 * (3 * x)) % 4 == x % 4 for x in range(8)))
check_true("workshop: 4u = 4 for every odd u in Z/8", all(4 * u % 8 == 4 for u in (1, 3, 5, 7)))
check_true("workshop: Ext^1(Z/4,Z/2) has 2 elements", math.gcd(4, 2) == 2)
# Mission: Ext^1(Z/6,Z/4) = Z/2; Z/24 class nonzero; Z/4+Z/6 = Z/2+Z/12
check_true("mission: 6(Z/4) = {0,2}", {6 * x % 4 for x in range(4)} == {0, 2})
check_true("mission: Z/24, j(n)=6n has image ker(mod 6)", {6 * n % 24 for n in range(4)} == {x for x in range(24) if x % 6 == 0})
from sympy.matrices.normalforms import smith_normal_form as snf
check_true("Z/4+Z/6 ~ Z/2+Z/12", [abs(x) for x in snf(Matrix([[4, 0], [0, 6]])).diagonal()] == [2, 12])
# Exercise c7:ex:horseshoe: d1 = [[2,-1],[0,2]], eps(x,y) = 2x+y mod 4
d1 = Matrix([[2, -1], [0, 2]])
check_true("horseshoe: eps o d1 = 0", all((2 * d1[0, c] + d1[1, c]) % 4 == 0 for c in range(2)))
check_true("horseshoe: coker d1 = Z/4", [abs(x) for x in snf(d1).diagonal()] == [1, 4])
check_true("horseshoe: lambda(1)=3 also forces an odd entry", all(x % 2 == 1 for x in range(-5, 6) if (2 * x + 3 * 2) % 4 == 0))
# Exercise c7:ex:polytor: dim ker / coker of x^a on K[x]/(x^b) = min(a,b)
def polydims(a, b):
    M = sp.zeros(b, b)
    for i in range(b):
        if i + a < b: M[i + a, i] = 1
    return b - M.rank(), b - M.rank()
check_true("polytor: dims = min(a,b)", all(polydims(a, b) == (min(a, b), min(a, b)) for a in range(1, 7) for b in range(1, 7)))
# gcd grid figure
check_true("gcd grid: orders symmetric", all(math.gcd(m, n) == math.gcd(n, m) for m in range(1, 13) for n in range(1, 13)))
finish()
