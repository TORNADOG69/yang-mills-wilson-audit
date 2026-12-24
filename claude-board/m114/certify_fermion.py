"""M114: interval-arithmetic certificate (mpmath iv, 30 digits, outward rounding) of the one-mode / Dirac Wilson-fermion seed value at
k = 1/2, n0 = 64 (slice 32^3, antiperiodic momenta) and k = 1/4, n0 = 128 (slice 32^3). E depends on p only through (cos p_j, sin^2 p_j); we sum over the 16^3 momenta with p_j in (0, pi) and multiply by 8 (p -> -p per axis
leaves cos and sin^2 unchanged). Run: python3 certify_fermion.py"""
from mpmath import iv, mpf
import itertools
iv.dps = 30
def cert(l, n):
    ps = [iv.pi*(2*j + 1)/l for j in range(l//2)]   # positive half (0, pi); the other half are the negatives
    c = [iv.cos(p) for p in ps]; s2 = [iv.sin(p)**2 for p in ps]
    tot = iv.mpf(0)
    for a, b, d in itertools.product(range(l//2), repeat=3):
        Ms = 3 - c[a] - c[b] - c[d]; S2 = s2[a] + s2[b] + s2[d]
        ch = ((Ms + 1)**2 + 1 + S2)/(2*(Ms + 1))
        E = iv.log(ch + iv.sqrt(ch*ch - 1))
        x = iv.exp(-n*E)
        tot += 2*iv.log(1 + x) - iv.log(1 + x*x)
    return 8*tot   # one-mode value; Dirac = 4 x
from mpmath.libmp import to_str
lo = lambda v: to_str(v._mpi_[0], 12); hi = lambda v: to_str(v._mpi_[1], 12)
for k, n in ((0.5, 64), (0.5, 128), (0.25, 128)):
    l = int(k*n); z1 = cert(l, n)
    print(f"k={k}, n0={n}, slice {l}^3: one-mode z in [{lo(z1)}, {hi(z1)}]; Dirac z in [{lo(4*z1)}, {hi(4*z1)}]")
