# Exact transfer matrix, 2+1D Z2 gauge theory (isotropic Wilson, coupling beta) on L1 x L2 spatial torus,
# ring of period P. Gauge-invariant basis = Z2 electric-flux cycles (all 4 winding sectors).
# T = Tm^{1/2} Te Tm^{1/2}, Te = diag tanh(beta)^{#flux}, Tm = exp(beta sum_p B_p), B_p = flux flip around p.
# Source S = B_{p0} - <B_{p0}>_P (centered single spatial plaquette). Reports
#   rho1 = g(1)/g(0), g(t)=Tr(S T^t S T^{P-t})/Tr T^P;  eps = -(log g)'(0+) (Lemma J: rho1 >= e^{-eps});
#   strong-coupling guess tanh(beta)^4 ; and weak-coupling vortex-pair guess.
import numpy as np, sys
def build(L1,L2):
    lk=lambda x1,x2,d: ((x1%L1)*L2+(x2%L2))*2+d
    pm=[]
    for x1 in range(L1):
        for x2 in range(L2):
            m=0
            for l in [lk(x1,x2,0),lk(x1+1,x2,1),lk(x1,x2+1,0),lk(x1,x2,1)]: m^=1<<l
            pm.append(m)
    w1=0
    for x1 in range(L1): w1^=1<<lk(x1,0,0)
    w2=0
    for x2 in range(L2): w2^=1<<lk(0,x2,1)
    confs=[0]
    for g in pm[:-1]+[w1,w2]: confs=confs+[c^g for c in confs]
    confs=sorted(set(confs)); idx={c:i for i,c in enumerate(confs)}
    n=len(confs); nf=np.array([bin(c).count('1') for c in confs])
    B=[]
    for m in pm:
        M=np.zeros((n,n))
        for i,c in enumerate(confs): M[idx[c^m],i]=1
        B.append(M)
    return nf,B
def run(L1,L2,betas,Ps):
    nf,B=build(L1,L2); Bs=sum(B)
    ev,EV=np.linalg.eigh(Bs)
    for beta in betas:
        Tm_h=(EV*np.exp(beta*ev/2))@EV.T
        T=Tm_h@np.diag(np.tanh(beta)**nf)@Tm_h; T=(T+T.T)/2
        lam,W=np.linalg.eigh(T); lam=np.clip(lam,1e-300,None); E=-np.log(lam); E0=E.min(); E-=E0; lam=np.exp(-E)
        Sb=W.T@B[0]@W
        for P in Ps:
            wP=lam**P; Z=wP.sum(); mean=(np.diag(Sb)*wP).sum()/Z
            S=Sb-mean*np.eye(len(lam)); A=S**2
            g=lambda t: (A*np.outer(lam**(P-t),lam**t)).sum()/Z
            g0,g1=g(0),g(1)
            num=(A*np.outer(wP,np.ones_like(lam))*(E[None,:]-E[:,None])).sum()/Z
            eps=num/g0
            print(f"L={L1}x{L2} beta={beta:5.2f} P={P:4d}: rho1={g1/g0:.3e} e^-eps={np.exp(-eps):.3e} "
                  f"tanh^4={np.tanh(beta)**4:.3e} gap={np.sort(E)[1]:.3f}",flush=True)
if __name__=="__main__":
    L1,L2=int(sys.argv[1]),int(sys.argv[2])
    run(L1,L2,[0.05,0.1,0.2,0.3,0.5,0.7,1.0,1.5,2.0,2.5,3.0],[L1,40])
