import numpy as np, sys
from numpy.linalg import eigh,qr
def qm(p,q):
    a,b=p[...,0],q[...,0]; v,w=p[...,1:],q[...,1:]
    return np.concatenate([(a*b-(v*w).sum(-1))[...,None],a[...,None]*w+b[...,None]*v+np.cross(v,w)],-1)
def qc(p): return p*np.array([1,-1,-1,-1.])
E=np.eye(4)[1:]
class Lat:
    def __init__(s,D,L):
        s.D,s.L=D,L; s.N=L**D; X=np.array([[(x//L**i)%L for i in range(D)] for x in range(s.N)]); s.X=X
        s.up=np.zeros((s.N,D),int)
        for m in range(D):
            Y=X.copy();Y[:,m]=(Y[:,m]+1)%L; s.up[:,m]=(Y*L**np.arange(D)).sum(1)
def plaqs(l):
    P=[]
    for m in range(l.D):
        for n in range(m+1,l.D):
            x=np.arange(l.N); P.append(np.stack([x*l.D+m,l.up[x,m]*l.D+n,l.up[x,n]*l.D+m,x*l.D+n],1))
    return np.concatenate(P)
def insertions(l,U):
    # U_p = U1 U2 U3^-1 U4^-1. e^{s u}U on each link: insertion of basis quaternion before U (after U^-1 with minus)
    P=plaqs(l); u=[U[P[:,0]],U[P[:,1]],qc(U[P[:,2]]),qc(U[P[:,3]])]; return P,u
def hess(l,U):
    """second derivative of sum(1-Re U_p) by direct products of inserted quaternions (no adjoint matrices)"""
    P,u=insertions(l,U); n=3*l.N*l.D; H=np.zeros((n,n)); M=len(P)
    full=qm(qm(u[0],u[1]),qm(u[2],u[3]))
    for i in range(4):
        for a in range(3):
            np.add.at(H,(3*P[:,i]+a,3*P[:,i]+a),full[:,0]) # e_a^2=-1
        for j in range(i+1,4):
            for a in range(3):
                for b in range(3):
                    r=np.tile(np.eye(4)[0],(M,1))
                    for k in range(4):
                        inv=k>=2
                        q=None
                        if k==i:q=E[a]
                        if k==j:q=E[b]
                        if q is not None and not inv:r=qm(r,np.tile(q,(M,1)))
                        r=qm(r,u[k])
                        if q is not None and inv:r=qm(r,-np.tile(q,(M,1)))
                    v=-r[:,0]
                    np.add.at(H,(3*P[:,i]+a,3*P[:,j]+b),v); np.add.at(H,(3*P[:,j]+b,3*P[:,i]+a),v)
    return H
def grad(l,U):
    P,u=insertions(l,U); g=np.zeros((l.N*l.D,3));M=len(P)
    for i in range(4):
        for a in range(3):
            r=np.tile(np.eye(4)[0],(M,1))
            for k in range(4):
                if k==i and k<2:r=qm(r,np.tile(E[a],(M,1)))
                r=qm(r,u[k])
                if k==i and k>=2:r=qm(r,-np.tile(E[a],(M,1)))
            np.add.at(g,(P[:,i],a),-r[:,0])
    return g
def Dmat(l,U):
    """gauge directions: g_x = e^{s xi}: U -> g_x U g_y^-1 : du = xi_x - U xi_y U^-1"""
    G=np.zeros((3*l.N*l.D,3*l.N))
    for x in range(l.N):
        for m in range(l.D):
            e=x*l.D+m;y=l.up[x,m]
            for b in range(3):
                G[3*e+b,3*x+b]+=1; G[3*e:3*e+3,3*y+b]-=qm(qm(U[e],E[b]),qc(U[e]))[1:]
    return G
def exq(v):
    n=np.sqrt((v**2).sum(-1,keepdims=True))+1e-300; return np.concatenate([np.cos(n),np.sin(n)/n*v],-1)
def flow(l,U,t,h=0.01):  # own integrator: Luscher RK3
    n=int(round(t/h)); 
    for _ in range(n):
        z0=-grad(l,U); W=qm(exq(h*z0/4),U); z1=-grad(l,W); W=qm(exq(h*(8/9*z1-17/36*z0)),W); z2=-grad(l,W); U=qm(exq(h*(3/4*z2-8/9*z1+17/36*z0)),W)
    return U
def lowT(H,G,keep=None):
    if keep is not None: H=H[np.ix_(keep,keep)];G=G[keep]; G=G[:,np.abs(G).sum(0)>0]
    q,r=np.linalg.qr(G,mode='complete'); 
    s=np.linalg.svd(G,compute_uv=False); rk=(s>1e-8).sum()
    if rk<G.shape[1]:
        uu,ss,_=np.linalg.svd(G); q=uu
    Q=q[:,rk:]; w,v=eigh(Q.T@H@Q); return w,Q@v[:,0]
def window(l,w):
    k=[]
    for x in range(l.N):
        for m in range(l.D):
            c=l.X[x]
            if all(c<w) and c[m]<w-1: k+= [3*(x*l.D+m)+a for a in range(3)]
    return np.array(k)
def read(fn,D,L):
    d=np.fromfile(fn); N=L**D;N3=L**(D-1); G=d[:4*N*D].reshape(-1,4); o=4*N*D; T=[];B=[];e=[]
    for t in range(L):
        T.append(d[o:o+4*N3*(D-1)].reshape(-1,4));o+=4*N3*(D-1); B.append(d[o:o+3*N3*(D-1)]);o+=3*N3*(D-1); e.append(d[o]);o+=1
    assert o==len(d); return G,T,B,e
