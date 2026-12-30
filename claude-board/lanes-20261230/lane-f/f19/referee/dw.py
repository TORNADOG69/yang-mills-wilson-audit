import numpy as np,subprocess,sys
from my import *
import my
L=6;D=3
idx=np.indices((L,)*3).reshape(3,-1,order='F')  # x0 fastest
def exq(v):
    n=np.linalg.norm(v,axis=-1,keepdims=True)+1e-300; return np.concatenate([np.cos(n),np.sin(n)/n*v],-1)
def F(z,k):
    z=z.reshape(-1,3,k);G=np.zeros((3,L,L,L,k))
    for m in range(3): G[m][tuple(idx)]=z[:,m]
    return G
def I(G):
    return np.stack([G[m][tuple(idx)] for m in range(3)],1)
U,_=therm(4,6,2.3,60)
S=U[:3,:,:,:,0].copy()
out=subprocess.run(["./win2","0.59","0","4","5","6"],input="3 6\n"+"\n".join(" ".join("%.17g"%a for a in q) for q in I(S).reshape(-1,4)),capture_output=True,text=True).stdout.strip().split("\n")
print(*out[648:],sep="\n"); W=F(np.array([[float(a) for a in l.split()] for l in out[:648]]),4)
def grad(z):
    X=mul(exq(F(z,3)),W); return I(np.stack([mul(X[m],staple(X,m,3))[...,1:] for m in range(3)])).ravel()
N=1944;h=1e-4;H=np.zeros((N,N))
for j in range(N):
    z=np.zeros(N);z[j]=h;H[:,j]=(grad(z)-grad(-z))/(2*h)
H=(H+H.T)/2; y=idx.T
B=np.zeros((N,648))
for i in range(216):
    for a in range(3):
        w=np.zeros((L,L,L,4));w[tuple(y[i])][a+1]=1
        B[:,i*3+a]=I(np.stack([w-mul(mul(W[m],np.roll(w,-1,m)),W[m]*C) for m in range(3)]))[...,1:].ravel()
for w in (0,4,5,6):
    if w: 
        si=((y>0)&(y<w)).all(1); lm=np.stack([(y[:,m]<w)&np.all([(y[:,n]>0)&(y[:,n]<w) for n in range(3) if n!=m],0) for m in range(3)],1)
    else: si=np.ones(216,bool);lm=np.ones((216,3),bool)
    A=np.repeat(lm.ravel(),3);b=B[A][:,np.repeat(si,3)];q,s,_=np.linalg.svd(b);T=q[:,(s>1e-9).sum():]
    print("DENSE",w,np.linalg.eigvalsh(T.T@H[A][:,A]@T)[:2])
