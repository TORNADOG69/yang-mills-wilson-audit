# D31: spectral-gas proxy for Dot's seed z(n) = 2 log Z(t=n) - log Z(t=2n) on the slice (2n)^3 (time axis = any axis, hypercubic).
# Z(t) = Tr e^{-tH} over the full periodic Hilbert space: free Bose gas of glueballs (lattice momenta, lattice dispersion) + torelons (Nambu-Goto
# levels, all 3 directions) + optional Hagedorn tail. Masses in sqrt(sigma) units are literature values QUOTED FROM MEMORY (label C), varied for systematics.
import numpy as np, sys
from scipy.optimize import brentq
GB_full=[(3.78,1),(5.45,5),(6.0,1),(6.0,5),(6.1,1),(7.7,3),(7.8,7),(8.5,3)]
GB_min=[(3.78,1),(5.45,5)]
def p2(N): # partitions of N into 2 colours (two transverse polarisations)
    c=[0]*(N+1); c[0]=1
    for col in range(2):
        for k in range(1,N+1):
            for m in range(k,N+1): c[m]+=c[m-k]
    return c
P2=p2(8)
def logZ(t,Ls,asq,gb,tor=True,hag=None,boltz=False,kmax=12):
    kk=min(kmax,Ls//2); ks=np.arange(-kk,kk+(0 if 2*kk==Ls else 1)); K=np.array(np.meshgrid(ks,ks,ks,indexing='ij')).reshape(3,-1)
    phat2=(4*np.sin(np.pi*K/Ls)**2).sum(0)          # lattice momentum^2 in lattice units
    lz=0.0
    spec=list(gb)
    if hag is not None:   # tail: rho(M) = A exp(M/TH)/M^2 for M > Mc, binned
        A,TH,Mc=hag
        for M in np.arange(Mc,14,0.05): spec.append((M+0.025, A*np.exp((M+0.025)/TH)/(M+0.025)**2*0.05))
    for M,g in spec:
        m=M*asq; E=2*np.arcsinh(np.sqrt(np.sinh(m/2)**2+phat2/4))   # lattice dispersion cosh E = cosh m + sum(1-cos p)
        x=np.exp(-t*E); lz+= g*(x.sum() if boltz else -np.log1p(-x).sum())
    if tor:
        L=Ls*asq                                     # box side in 1/sqrt(sigma)
        k2=ks; K2=np.array(np.meshgrid(k2,k2,indexing='ij')).reshape(2,-1)
        pp2=(4*np.sin(np.pi*K2/Ls)**2).sum(0)/asq**2  # transverse momentum^2 in sigma units
        for N in range(0,7):
            for Nt in range(0,7):
                E2=L**2+4*np.pi*(N+Nt-1/6)+(2*np.pi*(N-Nt)/L)**2
                if E2<=0: continue
                E=np.sqrt(E2+pp2)*asq                # lattice units
                x=np.exp(-t*E); lz+=3*P2[N]*P2[Nt]*(x.sum() if boltz else -np.log1p(-x).sum())
    return lz
def z(n,asq,**kw):
    Ls=2*n; return 2*logZ(n,Ls,asq,**kw)-logZ(2*n,Ls,asq,**kw)
asqs={2.3:0.369,2.4:0.268,2.5:0.188,2.6:0.136,2.7:0.100}
variants={'min (0++,2++), no torelons':dict(gb=GB_min,tor=False),
          'min + torelons':dict(gb=GB_min),
          'full set + torelons':dict(gb=GB_full),
          'full + torelons + Hagedorn tail':dict(gb=GB_full,hag=(0.8,0.72,8.6)),
          'full + torelons, masses -5%':dict(gb=[(M*0.95,g) for M,g in GB_full]),
          'full + torelons, Boltzmann':dict(gb=GB_full,boltz=True)}
for name,kw in variants.items():
    row=[]
    for b,a in asqs.items():
        ns=list(range(2,80)); zs=[z(n,a,**kw) for n in ns]
        n0=next((n for n,zz in zip(ns,zs) if zz<=0.022 and all(z2<=0.022 for z2 in zs[ns.index(n):ns.index(n)+3])),None)
        row.append(f"b{b}: n0={n0} (n0 a sqrt(sig)={n0*a:.2f})" if n0 else f"b{b}: >79")
    print(f"{name:38s} | "+" | ".join(row))
# continuum version: crossing x where z=0.022 with continuous n (asq -> 0 limit approximated by asq=0.03)
print()
def xcross(a,**kw):
    ns=np.arange(2,90); zs=np.array([z(n,a,**kw) for n in ns]); i=np.where(zs<=0.022)[0][0]
    n=ns[i-1]+(np.log(zs[i-1])-np.log(0.022))/(np.log(zs[i-1])-np.log(zs[i])); return n, n*a
for name,kw in [('full + torelons',dict(gb=GB_full)),('glueballs only',dict(gb=GB_full,tor=False)),('torelons only',dict(gb=[],tor=True))]:
    print(f"{name:20s} continuous crossing n0*a*sqrt(sigma): "+"  ".join(f"b{b}: {xcross(a,**kw)[1]:.3f} (n0 {xcross(a,**kw)[0]:.1f})" for b,a in asqs.items()))
# breakdown at the crossing (beta 2.5)
a=0.188; n=12
for name,kw in [('0++ only',dict(gb=[(3.78,1)],tor=False)),('2++ only',dict(gb=[(5.45,5)],tor=False)),('rest of set',dict(gb=GB_full[2:],tor=False)),('torelons',dict(gb=[],tor=True))]:
    print(f"  beta 2.5 n=12 contribution to z: {name:12s} {z(n,a,**kw):.5f}")
print("kmax check beta 2.3 n=7:", z(7,0.369,gb=GB_full,kmax=4), z(7,0.369,gb=GB_full,kmax=12), ' (BZ exact for Ls=14)')
