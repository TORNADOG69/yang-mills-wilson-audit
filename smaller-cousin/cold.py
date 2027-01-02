# (COLD) test. Container D x T, D side 2 (centre site + 4 mid-edge wall sites), T = circle of 1 link (3D).
# wall: links of boundary of D =1, wall T-link at all sites = h. Centre T-link integrated out exactly:
# Z^s(h) = int prod dU_i exp(b/2 tr(s U1U2*+U2U3*+U3U4*+U4U1*)) H(b|sum_i U_i h U_i*|), H(z)=2I1(z)/z
import numpy as np
from scipy.special import ive,iv
rng=np.random.default_rng(1)
def ring(b,s):  # exact cold ring
    n=np.arange(1,40); l=2*iv(n,b)/b; return np.sum((s**(n-1))*n**2*l**4)
def qm(p,q):
    a=p[...,0]*q[...,0]-np.sum(p[...,1:]*q[...,1:],-1)
    v=p[...,:1]*q[...,1:]+q[...,:1]*p[...,1:]+np.cross(p[...,1:],q[...,1:])
    return np.concatenate([a[...,None],v],-1)
def conj(q): return q*np.array([1,-1,-1,-1.])
def H(z): return np.where(z<1e-8,1.,2*iv(1,np.maximum(z,1e-8))/np.maximum(z,1e-8))
# exact sampling of chain step: density exp(b a) on S^3 by rejection on a
def vmf(b,N):
    out=[];n=0
    while n<N:
        a=1+np.log(rng.random(4*N)+(1-rng.random(4*N))*np.exp(-2*b)*0+1e-300)/b if b>2 else 2*rng.random(4*N)-1
        if b>2:
            a=a[a>-1]; acc=rng.random(a.size)<np.sqrt(1-a*a)
        else: acc=rng.random(a.size)<np.sqrt(1-a*a)*np.exp(b*(a-1))
        a=a[acc];out.append(a);n+=a.size
    a=np.concatenate(out)[:N]; v=rng.normal(size=(N,3)); v/=np.linalg.norm(v,axis=1)[:,None]
    return np.concatenate([a[:,None],np.sqrt(1-a*a)[:,None]*v],1)
def rot3(q): # q (i s3) q* direction
    e=np.zeros_like(q);e[:,3]=1;return qm(qm(q,e),conj(q))[:,1:]
N=1000000
print(" b   Z-/Z+ cold   Z-/Z+ h=i s3   err   R cold   R(h)")
for b in [.5,1,2,3,4,6,8]:
    # U1=1 ; U2,U3,U4 chain with weights, closing plaquette s as reweight
    g=[vmf(b,N) for _ in range(3)]
    U1=np.zeros((N,4));U1[:,0]=1; U2=qm(g[0],U1);U3=qm(g[1],U2);U4=qm(g[2],U3)
    a=U4[:,0]; S=sum(rot3(u) for u in (U1,U2,U3,U4)); w=H(b*np.linalg.norm(S,axis=1))/H(4*b)
    p=np.exp(b*(a-1));m=np.exp(b*(-a-1))
    r0=ring(b,-1)/ring(b,1); r=(m*w).mean()/(p*w).mean()
    B=[ (m*w)[k::20].mean()/(p*w)[k::20].mean() for k in range(20)]
    print(b,"%.5f"%r0,"(mc %.5f)"%(m.mean()/p.mean()),"%.5f"%r,"%.5f"%(np.std(B)/20**.5),"%.5f %.5f"%((1-r0)/(1+r0),(1-r)/(1+r)))
