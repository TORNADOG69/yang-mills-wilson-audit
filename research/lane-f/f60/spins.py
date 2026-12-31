# link spin distribution in one time slice of the thermal state: P_j = E[ d_j k_j chi_j(U_p) c_b e^{-b x} ], p a temporal plaquette
import numpy as np, math, time
rng=np.random.default_rng(1)
def I(n,x): return sum((x/2)**(2*k+n)/math.factorial(k)/math.factorial(k+n) for k in range(60))
def mul(a,b):
    a0,a1,a2,a3=np.moveaxis(a,-1,0); b0,b1,b2,b3=np.moveaxis(b,-1,0)
    return np.stack([a0*b0-a1*b1-a2*b2-a3*b3,a0*b1+a1*b0+a2*b3-a3*b2,a0*b2-a1*b3+a2*b0+a3*b1,a0*b3+a1*b2-a2*b1+a3*b0],-1)
def cj(a): return a*np.array([1,-1,-1,-1])
def run(shape,b,sw,th):
    d=len(shape); U=np.zeros((d,)+shape+(4,)); U[...,0]=1
    par=sum(np.indices(shape))%2; acc=[]
    sh=lambda A,m,s:np.roll(A,-s,axis=m)
    for t in range(sw):
        for mu in range(d):
            for pr in (0,1):
                St=0
                for nu in range(d):
                    if nu==mu: continue
                    St=St+mul(mul(sh(U[nu],mu,1),cj(sh(U[mu],nu,1))),cj(U[nu]))
                    Un=sh(U[nu],nu,-1); St=St+mul(mul(cj(sh(Un,mu,1)),cj(sh(U[mu],nu,-1))),Un)
                k=np.linalg.norm(St,axis=-1); msk=par==pr
                kk=np.maximum(b*k[msk],1e-9); n=kk.size; x0=np.empty(n); todo=np.arange(n)   # Creutz / Kennedy-Pendleton
                while todo.size:
                    r=1-rng.random((4,todo.size)); K=kk[todo]
                    lam=-(np.log(r[0])+np.cos(2*np.pi*r[1])**2*np.log(r[2]))/K
                    ok=(r[3]**2<=1-lam/2)&(lam<2); x0[todo[ok]]=1-lam[ok]; todo=todo[~ok]
                v=rng.normal(size=(n,3)); v/=np.linalg.norm(v,axis=1)[:,None]
                X=np.concatenate([x0[:,None],np.sqrt(np.maximum(0,1-x0**2))[:,None]*v],1)
                U[mu][msk]=mul(X,cj(St[msk]/k[msk][:,None]))
        if t>=th:
            nu=d-1; xs=[]
            for mu in range(d-1):
                P=mul(mul(U[mu],sh(U[nu],mu,1)),cj(mul(U[nu],sh(U[mu],nu,1)))); xs.append(P[...,0])
            acc.append(np.array(xs).ravel())
    return np.array(acc)
t0=time.time(); b=2.3
x=run((8,8,8,8),b,250,60); cb=2*I(1,b)/b
print("4D plaq",x.mean(),time.time()-t0)
thv=np.arccos(np.clip(x,-1,1)); s=np.maximum(np.sin(thv),1e-9); tot=0
for m in range(5):
    v=((m+1)*I(m+1,b)/I(1,b)*np.sin((m+1)*thv)/s*cb*np.exp(-b*x)).mean(1); tot+=v.mean(); print("spin",m/2,round(v.mean(),4),"+-",round(v.std()/len(v)**.5,4))
y=run((8,8,8),b,400,80); print("3D plaq",y.mean(), "E chi^2",4*(y**2).mean(),time.time()-t0)
e=(I(2,b)/I(1,b))**4; u=2*y.mean(); g=e*u*u-e*e*(4*(y**2).mean())**2/2/(1-4*e)**0
print("gain per disjoint plaquette",g,"x864x8 =",g*864*8)
