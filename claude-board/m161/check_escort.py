# M161 independent falsification test of Dot's binary escort lemmas (forward R1, type 2; backward-interior, type 6).
# Spectrum: lam_0 = 1 > lam_i > 0 (normalized transfer eigenvalues, with multiplicity). Z(t) = sum lam^t.
# d(c,a) = (a/c) log Z(c) - log Z(a)  (>= 0 by Schatten monotonicity).
# Binary root for edge (n, m) at level U: smallest t in (0,1) with m log(1+t^n) - n log(1+t^m) >= n U.
# Forward  (type 2): from d(c,a) <= U  ->  d(a,b) <= (b/a) log(1+t^a) - log(1+t^b), t = root(c,a,U), c < a < b.
# Backward (type 6): from d(c,b) <= U  ->  d(a,b) <= (b/a) log(1+t^a) - log(1+t^b), t = root(c,b,U), c < a < b.
# Guard (Dot): n U < (m - n) log 2 (the root exists and the high-purity branch is used).
import numpy as np, math
rng=np.random.default_rng(11)
def d(lam,c,a): Z=lambda t: (lam**t).sum(); return (a/c)*math.log(Z(c))-math.log(Z(a))
def g(t,n,m): return m*math.log1p(t**n)-n*math.log1p(t**m)
def root(n,m,U):
    if not n*U < (m-n)*math.log(2): return None
    lo,hi=0.0,1.0
    if g(hi,n,m) <= n*U: return None
    for _ in range(200):
        mid=(lo+hi)/2
        if g(mid,n,m) >= n*U: hi=mid
        else: lo=mid
    return hi
def env(t,a,b): return (b/a)*math.log1p(t**a)-math.log1p(t**b)
stats={'fwd':[0,0,0.0],'bwd':[0,0,0.0]}
for trial in range(200000):
    k=rng.integers(1,40)
    kind=rng.integers(0,3)
    if kind==0: lam=np.concatenate(([1.0],rng.random(k)**rng.uniform(1,8)))
    elif kind==1: lam=np.concatenate(([1.0],np.full(k,rng.uniform(0.05,0.9))))
    else: lam=np.concatenate(([1.0],rng.uniform(0,1,k)*rng.uniform(0.1,1.0)))
    c=int(rng.integers(1,8)); a=c+int(rng.integers(1,8)); b=a+int(rng.integers(1,10))
    for key,(n,m) in (('fwd',(c,a)),('bwd',(c,b))):
        U=d(lam,n,m); t=root(n,m,U*(1+1e-12)+1e-15)
        if t is None: continue
        lhs=d(lam,a,b); rhs=env(t,a,b)
        stats[key][0]+=1
        if lhs>rhs+1e-12*max(1,abs(rhs)): stats[key][1]+=1
        stats[key][2]=max(stats[key][2],(lhs-rhs))
print("forward  (type 2): tested",stats['fwd'][0],"violations",stats['fwd'][1],"max lhs-rhs",stats['fwd'][2])
print("backward (type 6): tested",stats['bwd'][0],"violations",stats['bwd'][1],"max lhs-rhs",stats['bwd'][2])
# extremality: binary spectra (one excited level) attain equality
lam=np.array([1.0,0.3]); c,a,b=2,3,5; t=root(c,a,d(lam,c,a)*(1+1e-13))
print("binary equality check: d(a,b) =",d(lam,a,b)," envelope =",env(t,a,b))
