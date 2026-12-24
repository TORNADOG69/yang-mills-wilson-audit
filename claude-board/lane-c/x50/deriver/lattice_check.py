# lattice-style check: positive transfer T=e^{-aH}, all times integer multiples of a except spectral delta/2 etc.
import numpy as np
rng=np.random.default_rng(7)
worst=-np.inf; worst_nh=-np.inf
for trial in range(2000):
    n=int(rng.integers(6,41)); N=int(rng.integers(2,9)); a=1.0/N; m=float(rng.uniform(0.3,2))
    E=np.concatenate([[0],m+rng.exponential(1,n-1)])
    herm = trial%2==0
    Xb=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); X=(Xb+Xb.conj().T)/2 if herm else Xb
    P_=lambda t: np.diag(np.exp(-t*E))
    kb,ks,kt,kr=[int(rng.integers(1,2*N+1)) for _ in range(4)]
    b,s,tau,r=kb*a,ks*a,kt*a,kr*a; d=b+tau; sp=s+b
    kP=int(2*round((sp+2*d+r)/a))+int(rng.integers(0,3))   # P/a may be odd -> half-step delta
    P=kP*a; delta=P/2-sp-2*d
    if delta<r: continue
    l=P-s-2*d; lp=l-b
    D=P_(b)@X-X@P_(b); Ds=D.conj().T
    U=lambda ll,ss: np.trace(P_(ll)@D@P_(ss)@Ds).real
    F=U(l,s); Up=U(lp,sp)
    A=D@P_(sp)@Ds; Ccl=np.trace(P_(2*delta-r)@A@P_(r)@A).real
    nu=np.exp(-P*E[1:]).sum(); ZP=1+nu
    bound=np.exp(-b*m)+np.sqrt(Ccl*nu)/F
    v=(Up/F-bound)/bound
    if herm: worst=max(worst,v)
    else: worst_nh=max(worst_nh,v)
    # (2delta-r)/a integer?
    assert abs((2*delta-r)/a-round((2*delta-r)/a))<1e-9
print('lattice Hermitian X max (ratio-bound)/bound',worst)
print('lattice non-Hermitian X max (ratio-bound)/bound',worst_nh)
