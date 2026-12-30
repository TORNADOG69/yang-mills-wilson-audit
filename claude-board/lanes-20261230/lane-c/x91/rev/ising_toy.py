# Counting check of Theorem 1's normalisation on 2D Ising (Hamming metric, monotone coupling = one measurable family,
# optimal for every site at once). Block X = LxL sites, boundary dX = 4L outer neighbours, n = |X| blocks contain a site.
# alpha0 = (1/|X|) sum_{z in X} sum_{y in dX} k(z,y), k = sup_tau [P(s_z=+|tau,y=+) - P(s_z=+|tau,y=-)].
# Theorem 1 => uniqueness when alpha0 < 1. Must never certify beta > beta_c = 0.4407.
import itertools, numpy as np, math
def setup(L):
    X=[(i,j) for i in range(L) for j in range(L)]
    B=[(-1,j) for j in range(L)]+[(L,j) for j in range(L)]+[(i,-1) for i in range(L)]+[(i,L) for i in range(L)]
    S=np.array(list(itertools.product((-1,1),repeat=len(X))),float)      # block states
    T=np.array(list(itertools.product((-1,1),repeat=len(B))),float)      # boundary states
    xi={p:k for k,p in enumerate(X)}; bi={p:k for k,p in enumerate(B)}
    Eint=np.zeros(len(S)); A=np.zeros((len(X),len(B)))
    for (i,j) in X:
        for (a,b) in ((i+1,j),(i,j+1)):
            if (a,b) in xi: Eint+=S[:,xi[(i,j)]]*S[:,xi[(a,b)]]
        for (a,b) in ((i+1,j),(i-1,j),(i,j+1),(i,j-1)):
            if (a,b) in bi: A[xi[(i,j)],bi[(a,b)]]=1
    return X,B,S,T,Eint,A
def alpha0(L,beta,cache={}):
    if L not in cache: cache[L]=setup(L)
    X,B,S,T,Eint,A=cache[L]
    field=T@A.T                       # (nT, nX) boundary field on each block site
    logw=beta*(Eint[None,:]+field@S.T)  # (nT,nS)
    logw-=logw.max(1,keepdims=True); w=np.exp(logw); w/=w.sum(1,keepdims=True)
    m=w@S                              # magnetisation per site (nT,nX)
    P=(1+m)/2
    tot=0.0
    nb=len(B)
    idx=np.arange(len(T))
    for yb in range(nb):
        bit=1<<(nb-1-yb)
        plus=idx[T[:,yb]>0]; minus=plus+bit  # itertools order: -1 first -> bit 0 = -1
        # with product((-1,1)), value -1 <-> bit 0, +1 <-> bit 1; T[:,yb]>0 rows have bit set
        minus=plus-bit
        k=(P[plus]-P[minus]).max(0)    # sup over tau per z
        tot+=k.sum()
    return tot/len(X)
bc=0.5*math.log(1+math.sqrt(2))
for L in (1,2,3):
    lo,hi=0.01,1.0
    for _ in range(40):
        mid=(lo+hi)/2
        if alpha0(L,mid)<1: lo=mid
        else: hi=mid
    print("L=%d: alpha0<1 iff beta < %.4f   (beta_c=%.4f); alpha0 at beta=.3: %.3f"%(L,lo,bc,alpha0(L,.3)))
print("L=1 check vs closed form 2*tanh(2beta)<1 -> beta<%.4f"%(0.5*math.atanh(0.5)))
