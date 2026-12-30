import numpy as np,sys,subprocess
rng=np.random.default_rng(int(sys.argv[4]) if len(sys.argv)>4 else 5)
def mul(p,q):
    a,x,y,z=np.moveaxis(p,-1,0);b,u,v,w=np.moveaxis(q,-1,0)
    return np.stack([a*b-x*u-y*v-z*w,a*u+x*b+y*w-z*v,a*v+y*b+z*u-x*w,a*w+z*b+x*v-y*u],-1)
C=np.array([1,-1,-1,-1.])
def staple(U,m,D):  # U[m][x0..xD-1][4]; S contribution Sc(U A)
    A=0
    for n in range(D):
        if n==m: continue
        r=lambda F,ax,s:np.roll(F,-s,ax)
        A=A+mul(mul(r(U[n],m,1),r(U[m],n,1)*C),U[n]*C)
        W=mul(mul(r(U[n],m,1)*C,U[m]*C),U[n]); A=A+r(W,n,-1)
    return A
def plaq(U,D):
    s=[]
    for m in range(D):
        for n in range(m+1,D):
            P=mul(mul(U[m],np.roll(U[n],-1,m)),mul(U[n],np.roll(U[m],-1,n))*C); s.append(P[...,0].mean())
    return np.mean(s)
def sweep(U,beta,D,L,par):  # Creutz/KP heat bath + 2 overrelax
    for kind in (0,1,1):
      for m in range(D):
        for e in (0,1):
            A=staple(U,m,D); k=np.linalg.norm(A,axis=-1); w=A/k[...,None]*C; msk=par==e
            if kind: new=mul(mul(w,U[m]*C),w)
            else:
                a0=np.full(k.shape,np.nan); todo=np.ones(k.shape,bool)
                while todo.any():
                    r=1-rng.random((4,)+k.shape); l=-(np.log(r[0])+np.cos(2*np.pi*r[1])**2*np.log(r[2]))/(beta*k)
                    ok=todo&(r[3]**2<=1-l/2)&(l<=2); a0[ok]=1-l[ok]; todo&=~ok
                v=rng.normal(size=k.shape+(3,)); v/=np.linalg.norm(v,axis=-1,keepdims=True)
                new=mul(np.concatenate([a0[...,None],np.sqrt(1-a0**2)[...,None]*v],-1),w)
            U[m][msk]=new[msk]
    return U
def therm(D,L,beta,n):
    U=np.zeros((D,)+(L,)*D+(4,));U[...,0]=1; par=np.indices((L,)*D).sum(0)%2; o=[]
    for i in range(n):
        sweep(U,beta,D,L,par); o.append(plaq(U,D))
    return U,np.array(o)
if __name__=="__main__":
    L=int(sys.argv[1]);b=float(sys.argv[2]);n=int(sys.argv[3])
    U,o=therm(4,L,b,n);q=o[n//4:];print("plaq",L,b,q.mean(),"+-",q.reshape(5,-1).mean(1).std()/2 if len(q)%5==0 else q.std())
