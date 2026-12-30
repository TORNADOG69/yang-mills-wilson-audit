# F29 Lemma 1 test: sup |U_q - 1| under Euler flow steps dt=1/16, and |Q_e - P_e| / max|U_q-1|, SU(2), n^4 torus
import numpy as np
rng=np.random.default_rng(2);n=8;dt=1/16
def mul(p,q): 
    return np.concatenate([p[...,:1]*q[...,:1]-(p[...,1:]*q[...,1:]).sum(-1,keepdims=True),p[...,:1]*q[...,1:]+q[...,:1]*p[...,1:]+np.cross(p[...,1:],q[...,1:])],-1)
cj=lambda q:q*np.array([1,-1,-1,-1.])
def ex(y): r=np.linalg.norm(y,axis=-1,keepdims=True);return np.concatenate([np.cos(r),y*np.sinc(r/np.pi)],-1)
sh=lambda A,m,s:np.roll(A,-s,axis=m)
def plaq(U,m,k): return mul(mul(U[m],sh(U[k],m,1)),mul(cj(sh(U[m],k,1)),cj(U[k])))
def sup(U): return max(np.linalg.norm(plaq(U,m,k)-np.array([1,0,0,0]),axis=-1).max() for m in range(4) for k in range(m))
def step(U):
    out=[]
    for m in range(4):
        Z=0
        for k in range(4):
            if k==m: continue
            Z=Z+plaq(U,m,k)[...,1:]
            D=mul(mul(U[m],cj(sh(sh(U[k],m,1),k,-1))),mul(cj(sh(U[m],k,-1)),sh(U[k],k,-1)));Z=Z+D[...,1:]
        out.append(mul(ex(-dt*Z),U[m]))
    return out
for amp in (.01,.05,.2,.5,3):
    U=[ex(amp*rng.normal(size=(n,)*4+(3,))) for _ in range(4)]
    g=ex(3*rng.normal(size=(n,)*4+(3,)));U=[mul(mul(g,U[m]),cj(sh(g,m,1))) for m in range(4)]
    s0=sup(U);L=3;N=int(np.ceil(L*L));line=lambda U:mul(mul(U[0],sh(U[0],0,1)),sh(U[0],0,2));P=line(U);S=[s0]
    worst=-9
    for _ in range(N):
        U=step(U);S.append(sup(U));worst=max(worst,(S[-1]-S[-2])/S[-2]**2)
    print("amp %.2f sup0 %.3f after1 %.3f end %.4f  worst (s'-s)/s^2 %.3f  |Q-P|/(L^3 sup0) %.4f"%(amp,s0,S[1],S[-1],worst,np.linalg.norm(line(U)-P,axis=-1).max()/(L**3*s0)))
