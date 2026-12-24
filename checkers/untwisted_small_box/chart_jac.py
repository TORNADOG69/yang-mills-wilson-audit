# Numerical sanity check (N) for B32: the joint chart map Psi(dC, s, chi) at a = 0 has an invertible differential on Q (K = 4, d = 3).
import numpy as np, sys
K=4; D=3; rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
sig=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.array([[1,0],[0,-1]],complex)]
def E(v):  # rotation-vector exp(i v.sigma/2)
    th=np.linalg.norm(v); 
    if th<1e-14: return np.eye(2,dtype=complex)
    n=v/th; return np.cos(th/2)*np.eye(2)+1j*np.sin(th/2)*sum(n[i]*sig[i] for i in range(3))
def logv(U):  # inverse of E near identity
    c=np.real(np.trace(U))/2; c=min(1,max(-1,c)); th=2*np.arccos(c)
    if th<1e-12: return np.zeros(3)
    w=np.array([np.imag(np.trace(U@s))/2 for s in sig]); return w/np.linalg.norm(w)*th
sites=[(x,y,z) for x in range(K) for y in range(K) for z in range(K)]; idx={s:i for i,s in enumerate(sites)}
def sh(s,mu): t=list(s); t[mu]=(t[mu]+1)%K; return tuple(t)
nL=D*len(sites)*3; nS=len(sites)*3
def Psi(C,a,chi,C0=None):
    C0=C if C0 is None else C0
    out=np.zeros(nL); k=0
    for s in sites:
        for mu in range(D):
            U=E(chi[idx[s]])@E(C[mu]/K)@E(a[idx[s],mu])@np.linalg.inv(E(chi[idx[sh(s,mu)]]))
            out[k:k+3]=logv(np.linalg.inv(E(C0[mu]/K))@U); k+=3
    return out
def jac(C):
    h=1e-6; base=Psi(C,np.zeros((len(sites),D,3)),np.zeros((len(sites),3)))
    JC=[];Ja=[];Jx=[]
    for mu in range(D):
        for i in range(3):
            C2=C.copy(); C2[mu,i]+=h; JC.append((Psi(C2,np.zeros((len(sites),D,3)),np.zeros((len(sites),3)),C0=C)-base)/h)
    for j in range(len(sites)):
        for i in range(3):
            chi=np.zeros((len(sites),3)); chi[j,i]=h; Jx.append((Psi(C,np.zeros((len(sites),D,3)),chi)-base)/h)
    JC=np.array(JC).T; Jx=np.array(Jx).T
    # a-directions at a=0: identity on link tangent (left-trivialized); slice = complement of constants and D_C(nonconstant)
    const=np.zeros((nL,9))
    for k,s in enumerate(sites):
        for mu in range(D): const[(k*D+mu)*3:(k*D+mu)*3+3,mu*3:mu*3+3]=np.eye(3)
    # nonconstant scalars: orthogonal complement of constant scalars
    cs=np.zeros((nS,3)); 
    for j in range(len(sites)): cs[j*3:j*3+3]=np.eye(3)
    Q,_=np.linalg.qr(cs); P=np.eye(nS)-Q@Q.T; U_,S_,Vt=np.linalg.svd(P); NC=U_[:,:nS-3]
    DCnc=Jx@NC
    B=np.hstack([const,DCnc]); Qb,_=np.linalg.qr(B); slice_=np.linalg.svd(np.eye(nL)-Qb@Qb.T)[0][:,:nL-B.shape[1]]
    print('  rank B',np.linalg.matrix_rank(B),'of',B.shape[1]); J=np.hstack([JC,slice_,DCnc]); return J
for trial in range(4):
    # random C in Q: abelian part with |c| up to pi+0.1 plus a small non-commuting part
    c=rng.uniform(-np.pi-0.1,np.pi+0.1,D); C=np.zeros((D,3)); C[:,2]=c; C+=0.05*rng.normal(size=(D,3))
    J=jac(C); sv=np.linalg.svd(J,compute_uv=False)
    print('C abelian part',np.round(c,3),' dim',J.shape,' min singular value',round(sv[-1],5),' cond',round(sv[0]/sv[-1],2))
