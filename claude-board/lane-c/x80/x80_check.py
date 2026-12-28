# X80 (N/C): (a) B79 neutral model + ditorelons (two same-axis torelons, total e = 0 mod 2), Nambu-Goto E1;
# (b) 't Hooft fractional momentum P = pi/L * (e x m) mod 2pi/L on twisted T^3 (SU(2)); (c) flat connections for m=(1,1,1).
import math, itertools
import numpy as np
caps={1.1:.000435,1.2:.001813,1.3:.003829,1.4:.006272,1.5:.009034,1.8:.018721,2.0:.026036,2.5:.046381,3.0:.068204}
def glue(T,L):
    s=0
    for m,g in [(3.78,1),(5.45,5)]:
        for n in itertools.product(range(-5,6),repeat=3):
            p2=(2*math.pi/L)**2*sum(x*x for x in n); s+=g*math.exp(-T*math.sqrt(m*m+p2))
    return s
def E1(L):  # Nambu-Goto ground torelon, units sqrt(sigma)=1
    x=L*L-math.pi/3
    return math.sqrt(x) if x>0 else 0.0
def ditor(T,L,full=True):
    # 3 axes; pair of identical torelons with transverse momenta p,-p (unordered), total P=0 only (lower estimate)
    e=E1(L); s=0
    if not full: return 3*math.exp(-T*2*e)
    seen=set()
    for n in itertools.product(range(-4,5),repeat=2):
        k=tuple(n); km=tuple(-x for x in n)
        if km in seen: continue
        seen.add(k)
        p2=(2*math.pi/L)**2*(n[0]**2+n[1]**2)
        s+=math.exp(-T*2*math.sqrt(e*e+p2))
    return 3*s
L,r=1.5,1.3; T=L/r
print(f"(a) L=1.5 rho=1.3: E1_NG={E1(L):.3f}, glue nu0={glue(T,L):.4f}, ditorelon(P=0 pairs)={ditor(T,L):.4f}, p=0 only={ditor(T,L,False):.4f}")
print(" rho   cap       B79 L    L with ditorelons (lower est.)")
for r,c in caps.items():
    out=[]
    for f in (lambda T,L: glue(T,L), lambda T,L: glue(T,L)+ditor(T,L)):
        L=1.05
        while f(L/r,L)>c: L+=0.005
        out.append(L)
    print(f" {r:3.1f}  {c:.6f}  {out[0]:.3f}    {out[1]:.3f}")
print("(b) fractional momentum (units pi/L), SU(2): e x m mod 2")
for m in [(0,0,1),(1,1,1)]:
    deg=[]
    for e in itertools.product((0,1),repeat=3):
        if e==(0,0,0): continue
        P=np.cross(e,m)%2
        if not P.any(): deg.append(e)
    print(f"  m={m}: nontrivial e with P=0 (can stay degenerate): {deg}; lifted: {7-len(deg)}")
s=[np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.array([[1,0],[0,-1]])]
O=[1j*s[0],1j*s[1]]
sols=[]
for sg in (1,-1):
    O3=sg*1j*s[2]; ok=all(np.allclose(O3@X,-X@O3) for X in O)
    if ok: sols.append((sg,np.trace(O[0]@O[1]@O3).real/2))
print("(c) m=(1,1,1): Omega3=+-i sigma3 both anticommute:",sols,"(product Omega1Omega2Omega3 = +-1, conjugation invariant -> 2 inequivalent)")
# adjoint invariants: Ad(i sigma_k) = rotation by pi about axis k; common fixed vectors
R=[np.diag(v) for v in [(1,-1,-1),(-1,1,-1),(-1,-1,1)]]
M=np.vstack([Rk-np.eye(3) for Rk in R]); print("    dim of adjoint constant zero modes:",3-np.linalg.matrix_rank(M))
# C-periodic: U* = s2 U s2 for random SU(2)
a=np.random.default_rng(1).normal(size=4); a/=np.linalg.norm(a); U=a[0]*np.eye(2)+1j*sum(a[k+1]*s[k] for k in range(3))
print("(d) U* == s2 U s2:",np.allclose(U.conj(),s[1]@U@s[1]))
