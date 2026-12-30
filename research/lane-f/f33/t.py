import numpy as np, itertools
rng=np.random.default_rng(1)
# (i) energy descent + open box, (ii) linearised flow = 2nd-order error, (iii) shift identity expansion ; SU(2) quaternions, open box R^4
R=6
def mul(a,b):
    a0,a=a[...,:1],a[...,1:];b0,b=b[...,:1],b[...,1:]
    return np.concatenate([a0*b0-(a*b).sum(-1,keepdims=True),a0*b+b0*a+np.cross(a,b)],-1)
inv=lambda a:a*np.array([1,-1,-1,-1])
def ex(X):
    t=np.linalg.norm(X,axis=-1,keepdims=True);return np.concatenate([np.cos(t),np.sinc(t/np.pi)*X],-1)
idx={};n=0
for m in range(4):
    for s in itertools.product(range(R),repeat=4):
        if s[m]<R-1: idx[(m,s)]=n;n+=1
P=[]
def sh(s,m): s=list(s);s[m]+=1;return tuple(s)
for s in itertools.product(range(R),repeat=4):
    for m in range(4):
        for k in range(m):
            if s[m]<R-1 and s[k]<R-1: P.append((idx[m,s],idx[k,sh(s,m)],idx[m,sh(s,k)],idx[k,s]))
P=np.array(P)
def plaq(U): 
    a,b,c,d=(U[P[:,i]] for i in range(4));return a,b,c,d,mul(mul(a,b),mul(inv(c),inv(d)))
def H(U): return (1-plaq(U)[4][:,0]).sum()
def Z(U):
    a,b,c,d,p=plaq(U);z=np.zeros((n,3))
    # products starting with each link: a: p ; b: a^-1 p a ; c: inverse plaquette starting with c: c d^-1... p^-1 = d c b^-1 a^-1
    pi=inv(p)
    np.add.at(z,P[:,0],p[:,1:]);np.add.at(z,P[:,3],pi[:,1:])
    np.add.at(z,P[:,1],mul(mul(inv(a),p),a)[:,1:]);np.add.at(z,P[:,2],mul(mul(inv(d),pi),d)[:,1:]);return z
def step(U,h=1/16): return mul(ex(-h*Z(U)),U)
worst=9
for t in range(6):
    U=ex(rng.normal(size=(n,3))*[.1,.5,1,2,3,5][t])
    for j in range(8):
        z=Z(U);V=step(U);worst=min(worst,(H(U)-H(V))/((z**2).sum()/16));U=V
print("descent ratio min (claim >=.25):",worst)
def curl(X): return X[P[:,0]]+X[P[:,1]]-X[P[:,2]]-X[P[:,3]]
def cT(F):
    z=np.zeros((n,3))
    for i,s in enumerate((1,1,-1,-1)): np.add.at(z,P[:,i],s*F)
    return z
X=rng.normal(size=(n,3));Y=rng.normal(size=(n,3))
for e in (1e-1,1e-2,1e-3):
    U=ex(e*X);x=e*X
    for j in range(4): U=step(U);x=x-cT(curl(x))/16
    err=np.abs(plaq(U)[4][:,1:]-curl(x)).max()/e**2
    s=e;U=ex(e*X);d=H(mul(ex(s*Y),U))-H(U)-s*(curl(e*X)*curl(Y)).sum()-s*s*(curl(Y)**2).sum()/2
    print(e,"flow lin err/e^2",err,"shift err/(s(e+s)^2)",d/(s*(2*e)**2)/len(P))
