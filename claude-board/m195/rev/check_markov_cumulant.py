# M195 (V, numeric check): for a reversible Markov chain with spectral gap, the time-ordered third cumulant of centered-or-not observables
# decays like lambda1^(t+s) (sum of gaps), while a pure diameter-type bound would only use max(t, s).
import numpy as np
rng=np.random.default_rng(5)
n=6; X=rng.random((n,n)); T=X@X.T; T/=T.sum(1,keepdims=True)       # random reversible? make symmetric doubly stochastic instead:
S=rng.random((n,n)); S=S+S.T; 
for _ in range(500): S/=S.sum(1,keepdims=True); S=(S+S.T)/2         # symmetric, nearly doubly stochastic -> uniform invariant law
P=S/S.sum(1,keepdims=True); pi=np.ones(n)/n
ev=np.sort(np.abs(np.linalg.eigvals(P)))[::-1]; lam=ev[1]
A=[rng.normal(size=n) for _ in range(3)]
def m(fs,ts):  # E[f1(X_t1) f2(X_t2) ...] for t1<=t2<=..., stationary start
    v=pi.copy(); out=None; cur=0
    vec=pi*fs[0]
    for f,dt in zip(fs[1:],np.diff(ts)): vec=(vec@np.linalg.matrix_power(P,dt))*f
    return vec.sum()
print("lambda_1 =",round(lam,4))
print(" t  s   |kappa_3|      lambda1^(t+s)   ratio")
for t,s in [(1,1),(2,2),(3,3),(4,4),(2,6),(6,2),(5,5)]:
    ts=[0,t,t+s]; E=lambda idx: m([A[i] for i in idx],[ts[i] for i in idx])
    k3=E([0,1,2])-E([0])*E([1,2])-E([1])*E([0,2])-E([2])*E([0,1])+2*E([0])*E([1])*E([2])
    print(f"{t:2d} {s:2d}   {abs(k3):.3e}     {lam**(t+s):.3e}     {abs(k3)/lam**(t+s):.3f}")
