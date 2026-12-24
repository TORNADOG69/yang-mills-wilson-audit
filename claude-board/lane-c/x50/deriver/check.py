import numpy as np, itertools
import sys
EIG=sys.argv[1]=="eig"
SCALE=float(sys.argv[2])
rng=np.random.default_rng(12345)
def model(n,m,herm=True):
    E=np.concatenate([[0.0],m+rng.exponential(1.0,n-1)*rng.choice([0.3,1,3])])
    Uu=np.eye(n) if EIG else np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
    Xb=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    X=(Xb+Xb.conj().T)/2 if herm else Xb
    return E,Uu,X
def Pt(E,Uu,t): return (Uu*np.exp(-t*E))@Uu.conj().T
worst={}
def rec(k,v):
    worst[k]=max(worst.get(k,-np.inf),v)
for trial in range(3000):
    n=int(rng.integers(6,41)); m=float(rng.uniform(0.2,2.0))
    E,Uu,X=model(n,m)
    Om=Uu[:,0]; Q=np.eye(n)-np.outer(Om,Om.conj())
    b=float(rng.uniform(0.1,2)); tau=float(rng.uniform(0,1)); d=b+tau
    s=float(rng.uniform(0.05,3))
    sp=s+b
    P=2*(sp+2*d)+float(rng.uniform(0.01,SCALE))   # delta>0, fractional
    delta=P/2-sp-2*d
    l=P-s-2*d; lp=l-b
    Pb=Pt(E,Uu,b); D=Pb@X-X@Pb; Ds=D.conj().T
    rec('D*=-D',np.abs(Ds+D).max())
    U=lambda ll,ss: np.trace(Pt(E,Uu,ll)@D@Pt(E,Uu,ss)@Ds)
    V=lambda ss: np.linalg.norm(Pt(E,Uu,ss/2)@Ds@Om)**2
    F=U(l,s); Up=U(lp,sp)
    sc=abs(F)+1e-300
    rec('Im U',abs(F.imag)/sc)
    # (a)
    M=Pt(E,Uu,sp/2)@Ds@Pt(E,Uu,lp/2)@Q
    hs=np.linalg.norm(M,'fro')**2
    rec('(a) identity',abs(Up-V(sp)-hs)/abs(Up))
    # decomposition in eigenbasis
    Dm=Uu.conj().T@D@Uu; w=np.exp(-lp*E)[:,None]*np.exp(-sp*E)[None,:]*np.abs(Dm)**2
    rec('(a) i>=1 all j',abs(w[1:,:].sum()-hs)/abs(Up))
    rec('(a) V= i=0 row',abs(w[0,:].sum()-V(sp))/abs(Up))
    # (b)
    rec('(b) <Om,D*Om>',abs(np.vdot(Om,Ds@Om)))
    rec('(b) V_{s+b}-e^{-bm}V_s',(V(sp)-np.exp(-b*m)*V(s))/V(s))
    rec('(b) V_s-U_l(s)',(V(s)-F.real)/sc)
    # (c)
    Z=Pt(E,Uu,sp/2)@Ds@Pt(E,Uu,delta/2); W=Pt(E,Uu,(lp-delta)/2)@Q
    rec('(c) ZW=M',np.abs(Z@W-M).max()/np.abs(M).max())
    rec('(c) l\'-delta-P/2',abs(lp-delta-P/2))
    nu=np.exp(-P*E[1:]).sum(); ZP=1+nu
    rec('(c) Tr(W*W)^2-nu',abs(np.trace((W.conj().T@W)@(W.conj().T@W))-nu)/nu)
    A=D@Pt(E,Uu,sp)@Ds
    rec('A herm',np.abs(A-A.conj().T).max()/np.abs(A).max())
    rec('A psd (-min eig/max)',-np.linalg.eigvalsh((A+A.conj().T)/2).min()/np.abs(A).max())
    ZZ=Z.conj().T@Z
    Cbal=np.trace(Pt(E,Uu,delta)@A@Pt(E,Uu,delta)@A)
    rec('(c) Tr(Z*Z)^2-Cbal',abs(np.trace(ZZ@ZZ)-Cbal)/abs(Cbal))
    holder=np.sqrt(Cbal.real*nu)
    rec('(c) hs-holder',(hs-holder)/holder)
    # (d)
    f=lambda t: np.trace(Pt(E,Uu,2*delta-t)@A@Pt(E,Uu,t)@A).real
    for r in [1e-6*delta,0.01*delta,float(rng.uniform(0,delta)),delta,float(rng.uniform(delta,2*delta)),2*delta]:
        rec('(d) f(delta)-f(r)',(f(delta)-f(r))/f(r))
    t1,t2=sorted(rng.uniform(0,2*delta,2)); lam=rng.uniform()
    rec('(d) convexity',(f(lam*t1+(1-lam)*t2)-lam*f(t1)-(1-lam)*f(t2))/abs(f(t1)+f(t2)))
    rec('(d) symmetry',abs(f(t1)-f(2*delta-t1))/f(t1))
    r=float(rng.uniform(0,1))*delta
    Ccl=f(r)
    rec('(e) total time - P',abs((2*delta-r)+r+2*sp+4*d-P))
    # (f) 16-term expansion; X in slot either 'late' (P_b X) or 'early' (X P_b)
    # D = P_b X - X P_b ; D* = X P_b - P_b X (Hermitian X)
    fac={0:lambda: Pb@X, 1:lambda: X@Pb}
    tot=0; absum=0
    for c in itertools.product([0,1],repeat=4):
        sgn=1
        mats=[]
        for k,ci in enumerate(c):
            if k%2==0: sgn*= (1 if ci==0 else -1)   # D
            else: sgn*= (1 if ci==1 else -1)        # D* = X Pb - Pb X
            mats.append(fac[ci]())
        T=Pt(E,Uu,2*delta-r)@mats[0]@Pt(E,Uu,sp)@mats[1]@Pt(E,Uu,r)@mats[2]@Pt(E,Uu,sp)@mats[3]
        tot+=sgn*np.trace(T); absum+=abs(np.trace(T))
    rec('(f) 16-term sum - Ccluster (rel sum|terms|)',abs(tot-Ccl)/absum)
    rec('(f) sum|terms|/Ccluster',absum/Ccl)
    # (g)
    kappa=float(rng.uniform(0.1,10))*rng.choice([-1,1])
    Creg=kappa**4*Ccl/ZP; Freg=kappa**2*F.real/ZP
    bound=np.exp(-b*m)+np.sqrt(Creg*nu)/(np.sqrt(ZP)*Freg)
    ratio=Up.real/F.real
    rec('(g) ratio-bound',(ratio-bound)/bound)
    rec('(g) bound(ZP) - bound(ZP->1)',np.sqrt(Creg*nu)/(np.sqrt(ZP)*Freg)-np.sqrt(Creg*nu)/Freg)
    rec('(g) 1-ZP',1-ZP)
for k,v in worst.items(): print(f'{k:35s} {v: .3e}')
