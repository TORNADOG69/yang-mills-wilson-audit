# B66 sanity (N only): Monte Carlo of <Tr U_P> on the 3D 3^3 periodic Wilson law at beta=1 (weight exp((beta/2) Re Tr U_P)),
# heat bath (Creutz/Kennedy-Pendleton not needed at small kappa: exact SU(2) heat bath by rejection on a0).
import numpy as np, itertools
rng=np.random.default_rng(7); n=3; beta=1.0
def qmul(a,b):
    return np.array([a[0]*b[0]-a[1]*b[1]-a[2]*b[2]-a[3]*b[3], a[0]*b[1]+a[1]*b[0]+a[2]*b[3]-a[3]*b[2],
                     a[0]*b[2]-a[1]*b[3]+a[2]*b[0]+a[3]*b[1], a[0]*b[3]+a[1]*b[2]-a[2]*b[1]+a[3]*b[0]])
def qinv(a): return np.array([a[0],-a[1],-a[2],-a[3]])
U=np.zeros((n,n,n,3,4)); U[...,0]=1
def sh(x,a,s=1): y=list(x); y[a]=(y[a]+s)%n; return tuple(y)
def staple(x,a):
    S=np.zeros(4)
    for b in range(3):
        if b==a: continue
        xa=sh(x,a); xb=sh(x,b); 
        S+=qmul(qmul(U[xa][b],qinv(U[xb][a])),qinv(U[x][b]))
        xmb=sh(x,b,-1); xamb=sh(xa,b,-1)
        S+=qmul(qmul(qinv(U[xamb][b]),qinv(U[xmb][a])),U[xmb][b])
    return S
def heat(x,a):
    S=staple(x,a); k=np.linalg.norm(S); V=S/k   # weight exp(beta*k*<U,V^-1-ish>): sample W=U*V with density exp(beta k w0)
    bk=beta*k
    while True:
        w0=1+np.log(rng.uniform(np.exp(-2*bk),1))/bk
        if rng.uniform()<np.sqrt(max(0,1-w0*w0)): break
    v=rng.normal(size=3); v/=np.linalg.norm(v); W=np.concatenate([[w0],np.sqrt(1-w0*w0)*v])
    U[x][a]=qmul(W,qinv(V))
def plaq():
    s=0
    for x in itertools.product(range(n),repeat=3):
        for a in range(3):
            for b in range(a+1,3):
                P=qmul(qmul(qmul(U[x][a],U[sh(x,a)][b]),qinv(U[sh(x,b)][a])),qinv(U[x][b])); s+=2*P[0]
    return s/81
vals=[]
for sweep in range(4000):
    for x in itertools.product(range(n),repeat=3):
        for a in range(3): heat(x,a)
    if sweep>=200: vals.append(plaq())
v=np.array(vals); m=v.mean(); bins=v[:len(v)//20*20].reshape(20,-1).mean(1)
print("<Tr U_P> = %.4f +- %.4f   vs 2 r1(1) = 0.4804"%(m,bins.std()/np.sqrt(20)))
