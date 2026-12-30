# Independent referee check of free-field D_G(L) (no symmetry reduction, pseudo-inverse mean, dual LP).
import sys, itertools, numpy as np
from scipy.optimize import linprog
L=int(sys.argv[1])
inC=lambda x: all(0<=c<L for c in x)
def e(m): return tuple(1 if i==m else 0 for i in range(4))
def add(x,y): return tuple(a+b for a,b in zip(x,y))
R=range(-3,L+3)
# V: links with >=1 end in cube
V=[]
for x in itertools.product(R,repeat=4):
    for m in range(4):
        y=add(x,e(m))
        if inC(x) or inC(y): V.append((x,m))
Vs=set(V); vi={l:i for i,l in enumerate(V)}
P=[];Bset=set()
for x in itertools.product(R,repeat=4):
    for m in range(4):
        for n in range(m+1,4):
            ls=[((x,m),1),((add(x,e(m)),n),1),((add(x,e(n)),m),-1),((x,n),-1)]
            if any(l in Vs for l,_ in ls):
                P.append(ls); Bset|={l for l,_ in ls if l not in Vs}
B=sorted(Bset); bi={l:i for i,l in enumerate(B)}
nV,nB,nP=len(V),len(B),len(P)
print("nV",nV,4*L**3*(L+1),"nB",nB,24*L**2*(L+1),"nP",nP)
MV=np.zeros((nP,nV)); MB=np.zeros((nP,nB))
for k,p in enumerate(P):
    for l,s in p:
        if l in Vs: MV[k,vi[l]]+=s
        else: MB[k,bi[l]]+=s
assert all((MB[:,j]!=0).sum()==1 for j in range(nB))
C=list(itertools.product(range(L),repeat=4)); ci={x:i for i,x in enumerate(C)}
G=np.zeros((nV,len(C)))   # A_l -> A_l + lam_x - lam_y? use (d lam)_l = lam_y - lam_x
for (x,m),i in vi.items():
    y=add(x,e(m))
    if y in ci: G[i,ci[y]]+=1
    if x in ci: G[i,ci[x]]-=1
assert np.abs(MV@G).max()<1e-12
Pinv=np.linalg.pinv(MV,rcond=1e-10)
def D_of(mvec):
    nC=len(C)
    import scipy.sparse as sp
    Gs=sp.csr_matrix(G); I=sp.eye(nV)
    A=sp.vstack([sp.hstack([Gs,-I]),sp.hstack([-Gs,-I])]).tocsc()
    mvec=np.round(mvec,12)
    r2=linprog(np.r_[np.zeros(nC),np.ones(nV)],A_ub=A,b_ub=np.r_[-mvec,mvec],bounds=[(None,None)]*nC+[(0,None)]*nV,method='highs')
    y=r2.ineqlin.marginals  # <=0
    c=-(y[:nV]-y[nV:])       # candidate test current: c = y2 - y1 (sign so that c.m = primal)
    c=-c if c@mvec<0 else c
    # certify: |c|<=1 and divergence-free; project small violations
    div=np.abs(G.T@c).max(); cinf=np.abs(c).max()
    lb=(c@mvec)/max(cinf,1.0)
    assert div<1e-8, div
    return lb, r2.fun
Ds=[];Mtot={m:np.zeros(nV) for m in range(4)}
for l in B:
    ev=np.zeros(nB); ev[bi[l]]=1
    mv=-Pinv@(MB@ev)
    d1,d2=D_of(mv); Ds.append(d1); assert abs(d1-d2)<1e-7
    Mtot[l[1]]+=mv
Ds=np.array(Ds)
print(f"L={L} meanD={Ds.mean():.4f} Gamma={6*Ds.mean()/L:.4f} min {Ds.min():.4f} max {Ds.max():.4f}")
# sum-rule check: collective response to shifting all mu boundary links by +1 (pure gauge outside)
for m in range(4):
    d1,_=D_of(Mtot[m]); 
    # compare with uniform shift of all mu-links in V
    u=np.array([ 1.0 if l[1]==m else 0.0 for l in V])
    du,_=D_of(Mtot[m]-u); 
    print(f" mu={m}: W1-cost of collective response={d1:.4f}  (L^3(L+1)={L**3*(L+1)}), residual vs -uniform shift={du:.2e}, sum_b||D_b={Ds[[i for i,l in enumerate(B) if l[1]==m]].sum():.3f}")
