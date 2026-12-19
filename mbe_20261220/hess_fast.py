"""Vectorized Hessian of S/beta = (1/2) sum_p Re Tr U_p (repo convention) on an L^4 torus, plus searches for
sup_Q lambda_max(Hess S)/beta. Imported pieces from check_endgame_hessian.py. Labels: CHECKED (numerics)."""
import numpy as np, sys, itertools
from check_endgame_hessian import expsu2, links, plaquettes, haar, T
rng=np.random.default_rng(7)
def setup(L):
    lk=links(L); idx={l:i for i,l in enumerate(lk)}; P=plaquettes(L)
    li=np.array([[idx[l] for (l,s) in p] for p in P]); sg=np.array([[s for (l,s) in p] for p in P])
    return lk,idx,P,li,sg
def plaq_hess_batch(Q,li,sg,h=1e-3):
    nP=li.shape[0]; base=Q[li]  # (nP,4,2,2)
    def f(S):  # S: (nP,12)
        U=np.broadcast_to(np.eye(2,dtype=complex),(nP,2,2)).copy()
        for k in range(4):
            q=expsu2(S[:,3*k:3*k+3])@base[:,k]
            q=np.where((sg[:,k]==1)[:,None,None],q,np.conj(np.transpose(q,(0,2,1))))
            U=U@q
        return np.real(U[:,0,0]+U[:,1,1])
    H=np.zeros((nP,12,12)); E=np.eye(12)*h
    for i in range(12):
        for j in range(i,12):
            a=np.broadcast_to(E[i]+E[j],(nP,12)); b=np.broadcast_to(E[i]-E[j],(nP,12))
            v=(f(a)-f(b)-f(-b)+f(-a))/(4*h*h); H[:,i,j]=v; H[:,j,i]=v
    return H
def full(Q,li,sg,nl):
    Hp=plaq_hess_batch(Q,li,sg); H=np.zeros((3*nl,3*nl))
    ii=(3*li[:,:,None]+np.arange(3)).reshape(len(li),12)
    for p in range(len(li)): H[np.ix_(ii[p],ii[p])]+=0.5*Hp[p]
    return H
def lmax(Q,li,sg,nl,vec=False):
    w,V=np.linalg.eigh(full(Q,li,sg,nl)); return (w[-1],V[:,-1]) if vec else w[-1]
if __name__=="__main__":
    L=int(sys.argv[1]); its=int(sys.argv[2])
    lk,idx,P,li,sg=setup(L); nl=len(lk)
    out={}
    I=np.stack([np.eye(2,dtype=complex)]*nl)
    out['identity']=lmax(I,li,sg,nl)
    if L%2==0:
        out['pi-flux']=lmax(np.stack([((-1)**sum(x[:mu]))*np.eye(2,dtype=complex) for (x,mu) in lk]),li,sg,nl)
    # nonabelian 'maximally frustrated' guesses: links = random elements of the quaternion group {±1,±i s_a}
    quat=[np.eye(2,dtype=complex),-np.eye(2,dtype=complex)]+[1j*s for s in (np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1]))]+[-1j*s for s in (np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1]))]
    quat=[np.array(q,complex) for q in quat]
    for k in range(3):
        out[f'quaternion{k}']=lmax(np.stack([quat[rng.integers(8)] for _ in range(nl)]),li,sg,nl)
    for k in range(3): out[f'haar{k}']=lmax(haar(nl),li,sg,nl)
    for k,v in out.items(): print(f"{k:14s} lambda_max(Hess S)/beta = {v:.5f}")
    # ascent: perturb along random tangent, accept improvements, from best start and from haar
    for start in (['pi-flux'] if L%2==0 else [])+['haar0','quaternion0']:
        Q = (np.stack([((-1)**sum(x[:mu]))*np.eye(2,dtype=complex) for (x,mu) in lk]) if start=='pi-flux' else haar(nl) if start=='haar0' else np.stack([quat[rng.integers(8)] for _ in range(nl)]))
        cur=lmax(Q,li,sg,nl); step=0.5
        for it in range(its):
            Qn=np.stack([expsu2(step*rng.normal(size=3))@q for q in Q]); c=lmax(Qn,li,sg,nl)
            if c>cur: Q,cur=Qn,c
            else: step*=0.97
        print(f"ascent from {start:12s}: {cur:.5f}")
