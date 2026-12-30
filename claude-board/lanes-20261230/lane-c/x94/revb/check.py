# Independent check of Lemma B (x93). Own code. python3 -I
import numpy as np
mp=np.linalg.matrix_power; rng=np.random.default_rng(2027)
def setup(T,H,d):
    ev,U=np.linalg.eigh(T); i=np.argmax(np.abs(ev)); T=T/ev[i]; ev=ev/ev[i]
    Om=U[:,i]*np.sign(U[:,i].sum()); assert (Om>0).all()
    P=2*H; Z=np.trace(mp(T,P)); s=np.sqrt(Z); OO=np.outer(Om,Om); pi2=np.outer(Om**2,Om**2)
    KH=mp(T,H); a=mp(T,H-d)/(s*OO); b=mp(T,H+d)/(s*OO); w=KH/(s*OO)
    return T,ev,Om,P,Z,s,OO,pi2,KH,a,b,w
worst=dict(Ea2=0,Eb2=0,Eab=0,dspec=0,rcond=0,lemma=0,lemmaH=0,cor=0,DleF=0,Dpsd=0)
for t in range(1500):
    n=int(rng.integers(2,8)); H=int(rng.integers(1,6)); d=int(rng.integers(1,H+1))
    A=rng.random((n,n)); A=A+A.T
    if t%2: A=A@A            # PSD half the time; indefinite (still positive entries) otherwise
    T,ev,Om,P,Z,s,OO,pi2,KH,a,b,w=setup(A,H,d)
    E=lambda f:(pi2*f).sum()            # baseline expectation over (z,y) or (x,y): both pi x pi
    Ea2,Eb2,Eab=E(a*a),E(b*b),E(a*b)
    Zn=lambda m:np.trace(mp(T,m))
    worst['Ea2']=max(worst['Ea2'],abs(Ea2-Zn(P-2*d)/Z)); worst['Eb2']=max(worst['Eb2'],abs(Eb2-Zn(P+2*d)/Z)); worst['Eab']=max(worst['Eab'],abs(Eab-1))
    delta=Ea2+Eb2-2*Eab; dsp=(ev**(P-2*d)*(1-ev**(2*d))**2).sum()/Z
    worst['dspec']=max(worst['dspec'],abs(delta-dsp))
    k=4; G=[rng.uniform(-1,1,(n,n)) for _ in range(k)]   # bounded g on (x,y)
    G+= [ (mp(T,j)@np.diag(rng.normal(size=n))@mp(T,H-j))/KH for j in range(H+1)][:2]
    m=len(G); M=[KH*g for g in G]
    u=[Mi/(s*OO) for Mi in M]; v=[mp(T,d)@Mi/(s*OO) for Mi in M]
    # original-period conditional E[g|z,y] directly from triple density K_H(x,y)T^d(x,z)K_{H-d}(z,y)
    Td=mp(T,d)
    for g,vi in zip(G,v):
        num=np.einsum('xy,xz,xy->zy',KH,Td,g); den=np.einsum('xy,xz->zy',KH,Td)
        worst['rcond']=max(worst['rcond'],np.abs(num/den-vi/b).max())
    F=np.array([[E(ui*uj) for uj in u] for ui in u]); V=np.array([[E(vi*vj) for vj in v] for vi in v])
    Q=np.array([[E(a/b*vi*vj) for vj in v] for vi in v]); D=F-Q; L=F-V
    worst['Dpsd']=min(worst['Dpsd'],np.linalg.eigvalsh(D).min()); worst['DleF']=min(worst['DleF'],np.linalg.eigvalsh(F-D).min())
    # generalized c = min eig of D in F-metric
    wF,UF=np.linalg.eigh(F); keep=wF>1e-10*wF.max(); Bm=UF[:,keep]/np.sqrt(wF[keep]); c=np.linalg.eigvalsh(Bm.T@D@Bm).min()
    for _ in range(40):
        xi=Bm@rng.normal(size=Bm.shape[1]); gx=sum(x*g for x,g in zip(xi,G)); vx=sum(x*q for x,q in zip(xi,v)); rx=vx/b
        Ex=xi@(D-L)@xi; Fx=xi@F@xi; Lx=xi@L@xi
        rb=np.abs(rx).max(); assert rb<=np.abs(gx).max()+1e-12
        bd=rb*np.sqrt(max(delta,0))*np.sqrt(xi@V@xi)
        if bd>1e-14: worst['lemma']=max(worst['lemma'],abs(Ex)/bd)
        bh=np.sqrt(E((a-b)**2*rx**2))*np.sqrt(xi@V@xi)    # weighted (no-sup) refinement
        if bh>1e-14: worst['lemmaH']=max(worst['lemmaH'],abs(Ex)/bh)
        K2=np.abs(gx).max()**2/Fx; rhs=(c-np.sqrt(K2*delta))*Fx
        worst['cor']=max(worst['cor'],rhs-Lx)
for kk,vv in worst.items(): print(kk,vv)
print("need: identities ~0, lemma<=1, lemmaH<=1, cor<=0, Dpsd>=0, DleF>=0")
# delta decay in P at fixed finite T, and the periodic (bipartite) counterexample
A=rng.random((5,5)); A=A+A.T; T=A@A
for H in [2,4,8,16,32]:
    T1,ev,*_=setup(T,H,1); Z=(ev**(2*H)).sum(); print('H',H,'delta',(ev**(2*H-2)*(1-ev**2)**2).sum()/Z, ' lam2^(P-2d)',sorted(abs(ev))[-2]**(2*H-2))
C=np.array([[0,1,0,1],[1,0,1,0],[0,1,0,1],[1,0,1,0.]])   # nonneg, irreducible, eigenvalue -1 (period 2)
ev=np.linalg.eigvalsh(C)/2; print('bipartite eigs',ev)
for H in [4,16,64]:
    for d in [1]:
        Z=(ev**(2*H)).sum(); print(' bipartite H',H,'d=1 delta',(ev**(2*H-2)*(1-ev**2)**2).sum()/Z,' (odd d would make Z_{P+-2d} stay even: d=1 gives (1-1)^2=0 for -1)')
