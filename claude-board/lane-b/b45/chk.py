import numpy as np
rng=np.random.default_rng(1)
worst=-1e9;fails=0
for t in range(3000):
    n=rng.integers(3,9); m=rng.uniform(0.2,2)
    E=np.concatenate([[0],m+rng.exponential(1.5,n-1)])
    E[1]=m
    W=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
    Xd=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); Xd=Xd+Xd.conj().T  # Hermitian in energy basis
    Pt=lambda tt: np.diag(np.exp(-tt*E))
    b=rng.uniform(0.1,1); s=rng.uniform(0,2); c0=rng.uniform(0,1)
    u=s+b; P=2*(u+2*b+c0)+rng.uniform(0.01,6)
    l=P-u-b-c0
    D=Pt(b)@Xd-Xd@Pt(b)
    U=lambda ll,ss: np.trace(Pt(ll)@D@Pt(ss)@D.conj().T).real
    F=U(l,s); num=U(l-b,s+b)
    nu=np.exp(-P*E[1:]).sum()
    A=D@Pt(s+b)@D.conj().T
    dl=(l-b)-P/2; r=rng.uniform(0,2*dl)
    f=np.trace(Pt(2*dl-r)@A@Pt(r)@A).real
    bound=np.exp(-b*m)+np.sqrt(nu*f)/F
    # also Theorem B (b): l0 with l-b>=l0
    l0=rng.uniform(s,l-b)
    V=lambda ss: np.sum(np.exp(-ss*E)*np.abs(D[0,:])**2)
    K=U(l0,s)/V(s)
    bB=np.exp(-b*m)+(K-1)*np.exp(-m*(l-b-l0))
    for bd in (bound,bB):
        if num/F>bd*(1+1e-10): fails+=1
    worst=max(worst,num/F-bound)
print("fails",fails,"worst",worst)
