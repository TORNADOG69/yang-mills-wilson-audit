import numpy as np
from numpy.polynomial.legendre import leggauss
N=800; t,w=leggauss(N); th=(t+1)*np.pi/2; wt=w*np.pi/2; haar=(2/np.pi)*np.sin(th)**2*wt
J=24; chi=np.array([np.sin((j+1)*th)/np.sin(th) for j in range(J)]); d=np.arange(J)+1
def coeffs(rho): z=(rho*haar).sum(); return np.array([(rho*chi[j]*haar).sum()/(d[j]*z) for j in range(J)])
def fromc(a): return (a[:,None]*d[:,None]*chi).sum(0)
def gks2(rho):
    z=(rho*haar).sum(); E=lambda f:(f*rho*haar).sum()/z; m=1
    for i in range(1,5):
        for k in range(i,5):
            c=E(chi[i]*chi[k])-E(chi[i])*E(chi[k]); s=np.sqrt(abs((E(chi[i]**2)-E(chi[i])**2)*(E(chi[k]**2)-E(chi[k])**2)))+1e-300
            m=min(m,c/s)
    return m
def lc_seq(a,tol=1e-9):  # log-concave character sequence a_j^2 >= a_{j-1}a_{j+1} (where significant)
    a=a[:12]; return min(a[j]**2-a[j-1]*a[j+1] for j in range(1,11))>=-tol*max(a[1],1e-12)
def lc_cos(rho):  # log-concave in x = cos th
    x=np.cos(th); l=np.log(np.maximum(rho,1e-300)); order=np.argsort(x); x=x[order]; l=l[order]
    s=np.diff(l)/np.diff(x); return np.all(np.diff(s)<=1e-6*np.abs(s).max())
rng=np.random.default_rng(1)
res={'seqLC':[1,0,0,0],'cosLC':[1,0,0,0]}  # min gks2, members, closure-fail powering, closure-fail conv
for trial in range(3000):
    # random log-concave sequence: a_j = exp(-phi_j) with phi convex increasing, a_0 = 1
    inc=np.cumsum(np.sort(rng.exponential(rng.uniform(0.05,1.5),J))[::1]) ; inc=np.concatenate([[0],inc[:-1]])
    a=np.exp(-inc - rng.uniform(0,2)*np.arange(J)); a[0]=1
    rho=fromc(a)
    if rho.min()<=0: continue
    r=res['seqLC']; r[1]+=1; r[0]=min(r[0],gks2(rho))
    p=coeffs(rho**4); 
    if not lc_seq(p): r[2]+=1
    if not lc_seq(a**4): r[3]+=1
    # random log-concave in cos: rho = exp(f(x)), f concave
    cs=rng.normal(size=3); f=lambda x: rng.uniform(0,4)*x - rng.exponential(1.0)*x**2
    rho2=np.exp(f(np.cos(th)))
    q=res['cosLC']; q[1]+=1; q[0]=min(q[0],gks2(rho2))
    if not lc_cos(rho2**4): q[2]+=1
    b=coeffs(rho2); b4=b**4; b4[0]=1; r4=fromc(b4)
    if r4.min()<=0 or not lc_cos(r4): q[3]+=1
for k,v in res.items(): print(k,"min normalized GKS-II cov:",round(v[0],5)," members:",v[1]," closure fails powering:",v[2]," conv:",v[3])
