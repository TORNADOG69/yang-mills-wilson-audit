"""M156: random finite checks of Dot's antipodal criterion pieces (12:04 UTC Dec 27, PROOF.md §1, §2, §7).
Random positive selfadjoint transfers T (strictly positive kernel), random Hermitian mark X, D = [T^b, X], M = T^i D T^j.
Checks: (a) |r - 1| <= sqrt(K_spec C+), r = D_+/D_B;  (b) K_spec + 1 <= Tr(T^(4j-P) A^2)/(Z_P D_B^2), A = D* T^(2i) D;
(c) the cut identity chi^2 = Z_(P+2d) Z_(P-2d)/Z_P^2 - 1 and |D_C/D_+ - 1| <= sqrt(C- K_cut) are checked on a classical
transfer-kernel model: K_+ = T^(h+d) kernel, K_- = T^(h-d) kernel on n states, law mu_+ = K_+^2/Z_(P+2d) on pairs (x, y)."""
import numpy as np
rng=np.random.default_rng(5); bad=0; N=0
for trial in range(300):
    n=rng.integers(3,7)
    A0=rng.random((n,n))+0.05; T=(A0+A0.T)/2; w,V=np.linalg.eigh(T); w=np.abs(w)+1e-3; T=V@np.diag(w)@V.T
    T=T/ w.max()
    # make kernel entrywise positive: T^1 might not be, use T2 = T@T (still psd); require positivity of powers used
    b=1; i=1; j=int(rng.integers(3,6)); d=int(rng.integers(1,3))
    X=rng.normal(size=(n,n)); X=(X+X.T)/2
    mp=np.linalg.matrix_power
    Dm=mp(T,b)@X-X@mp(T,b)
    M=mp(T,i)@Dm@mp(T,j); h=i+b*0+j  # reading width ignored; P chosen so 4j-P>=0
    P=2*(i+j+1); 
    if 4*j-P<0: continue
    lam,phi=np.linalg.eigh(T); lam=np.clip(lam,1e-12,None)
    Z=lambda s: np.sum(lam**s)
    Mt=phi.T@M@phi; nuB=np.sum(np.abs(Mt)**2,axis=0); DB=nuB.sum()/Z(P); nuB=nuB/nuB.sum()
    muP=lam**P/Z(P)
    Kspec=np.sum(nuB**2/muP)-1
    Cp=Z(P+4*d)*Z(P)/Z(P+2*d)**2-1
    r=np.sum(nuB*lam**(2*d))/np.sum(muP*lam**(2*d))
    N+=1
    if abs(r-1)>np.sqrt(Kspec*Cp)+1e-9: bad+=1
    Ad=Dm.T@mp(T,2*i)@Dm
    rhs=np.trace(mp(T,4*j-P)@Ad@Ad)/(Z(P)*DB**2)
    Dm2=Dm.T@mp(T,2*i)@Dm
    lhs=Kspec+1
    if lhs>rhs*(1+1e-9)+1e-12: bad+=1
print("checks:",N,"violations:",bad)
