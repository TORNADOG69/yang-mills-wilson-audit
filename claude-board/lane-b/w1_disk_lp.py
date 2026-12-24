# W1 dual norm of the signed measure g(x0,t) dHaar on S^3, reduced (by the O(2) symmetry fixing the x0 and t axes) to the unit disk with
# uniform marginal and the quotient metric d(p,q) = arccos(p.q + sqrt(1-|p|^2) sqrt(1-|q|^2)). Solved as min-cost flow on a local graph.
import numpy as np, scipy.sparse as sp
from scipy.optimize import linprog
def w1(gfun, h=0.04, R=3):
    xs=np.arange(-1+h/2,1,h); P=np.array([(a,b) for a in xs for b in xs if a*a+b*b<1]); N=len(P)
    mass=gfun(P[:,0],P[:,1])*h*h/np.pi; mass-=mass.mean()   # exact zero total
    from scipy.spatial import cKDTree
    T=cKDTree(P); pairs=np.array(list(T.query_pairs(R*h*1.01)))
    p,q=P[pairs[:,0]],P[pairs[:,1]]
    rp=np.sqrt(np.clip(1-(p**2).sum(1),0,1)); rq=np.sqrt(np.clip(1-(q**2).sum(1),0,1))
    d=np.arccos(np.clip((p*q).sum(1)+rp*rq,-1,1))
    E=len(pairs); i=np.r_[pairs[:,0],pairs[:,1]]; j=np.r_[pairs[:,1],pairs[:,0]]
    c=np.r_[d,d]
    # flow conservation: out - in = mass
    A=sp.csr_matrix((np.r_[np.ones(2*E),-np.ones(2*E)],(np.r_[i,j],np.r_[np.arange(2*E),np.arange(2*E)])),shape=(N,2*E))
    r=linprog(c,A_eq=A,b_eq=mass,bounds=(0,None),method='highs')
    return r.fun
print("Wilson check g=t:", w1(lambda x0,t: t), " (exact K=0.28294)")
for b in [0.05,0.1,0.2,-0.1]:
    print(f"g=(1+{b} x0) t:", w1(lambda x0,t,b=b:(1+b*x0)*t))
print("pure x0*t:", w1(lambda x0,t: x0*t))
