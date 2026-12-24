import numpy as np
from math import exp, log
np.random.seed(1)
print("== M85 (b) independent closed form: nu(dE) = w(E)dE, w=min(E,1,2-E) on [0,2]")
from scipy import integrate
def G(n,b=1.0):
    f=lambda E: min(E,1.0,2.0-E)*exp(-n*E)*(1-exp(-b*E))**2
    return integrate.quad(f,0,1,epsabs=1e-16,epsrel=1e-12,limit=400)[0]+integrate.quad(f,1,2,epsabs=1e-16,epsrel=1e-12,limit=400)[0]
for n in [5,20,80,320,1280]:
    print(n, G(n+1)/G(n), "  (n/(n+1))^4 =", (n/(n+1))**4)
print("== M85 stronger cex: gap at EVERY character, inf = 0, moments continuous")
# mu_s = (1-s) delta_{E=1} + s delta_{E=s} for s in (0,1]; mu_0 = delta_1 (gap 1). Delta_s = s.
def m(s,n): return (1-s)*exp(-n)+s*exp(-n*s) if s>0 else exp(-n)
for n in [1,5,20]:
    print(" n=%d continuity at 0:"%n, [round(abs(m(s,n)-m(0,n)),5) for s in [1e-1,1e-2,1e-3,1e-4]])
def G2(n,b=1.0):
    # int_0^1 ds [ (1-s) e^{-n}(1-e^{-b})^2 + s e^{-n s}(1-e^{-b s})^2 ]
    f=lambda s: (1-s)*exp(-n)*(1-exp(-b))**2 + s*exp(-n*s)*(1-exp(-b*s))**2
    return integrate.quad(f,0,1,epsabs=1e-16,epsrel=1e-12,limit=400)[0]
for n in [5,20,80,320]:
    print(" n=%d G(n+1)/G(n) = %.5f"%(n,G2(n+1)/G2(n)))
print("== M87: finite periodic time is not a [0,1] moment sequence")
# two-level torus: states E0=0 (vacuum, removed: zero mean), E1, E2. B(n)=sum_ij e^{-(P-n-d)E_i} e^{-(n+d)E_j}|O_ij|^2 /Z
P=12.0; d=0.0
E=np.array([0.0,0.7,1.1,1.6]); O=np.random.rand(4,4); O=O+O.T; O[0,0]=0.0
Z=np.exp(-P*E).sum()
def B(n):
    return sum(np.exp(-(P-n)*E[i])*np.exp(-n*E[j])*O[i,j]**2 for i in range(4) for j in range(4))/Z
R=[B(n)/B(0) for n in range(0,13)]
print(" R_p(n), n=0..12:", np.round(R,4))
print(" R monotone nonincreasing?", all(R[k+1]<=R[k]+1e-15 for k in range(12)), " max over window:", max(R))
# Hankel and shifted Hankel PSD on the window (Stieltjes positivity) hold
K=6
H0=np.array([[R[a+c] for c in range(K)] for a in range(K)]); H1=np.array([[R[a+c+1] for c in range(K)] for a in range(K)])
print(" min eig H0, H1:", np.linalg.eigvalsh(H0).min(), np.linalg.eigvalsh(H1).min())
rho=sorted(set(np.round([exp(E[i]-E[j]) for i in range(4) for j in range(4)],6)))
print(" atoms rho=e^{E_i-E_j} of the representing measure (some >1):", rho)
# as P grows the lambda>1 atoms lose weight e^{-P E_i}: the limit is a [0,1] moment sequence
for P in [12,24,48,96]:
    Z=np.exp(-P*E).sum()
    w_gt1=sum(np.exp(-P*E[i])*O[i,j]**2 for i in range(4) for j in range(4) if E[i]>E[j])/Z
    tot=sum(np.exp(-P*E[i])*O[i,j]**2 for i in range(4) for j in range(4))/Z
    print("  P=%d weight on lambda>1 / total: %.3e"%(P,w_gt1/tot))
print("== M86: shooting with a history-dependent remainder")
L=2; b0=11*2/(48*np.pi**2); bp=2*b0*log(L); C=0.8; gp=np.sqrt(bp/(2*C)); gam=0.9*gp
print(" beta'=%.4f, gamma'=%.4f, gamma=%.4f"%(bp,gp,gam))
def flow(g0,N,seed):
    rng=np.random.RandomState(seed); u=[1/g0**2]; amp=rng.uniform(-1,1,N); ph=rng.uniform(0,6,N)
    for k in range(N):
        if u[-1] < 1/gp**2: return u, False
        hist=np.mean(np.sin(u))  # smooth dependence on whole history
        r=C*(1/u[-1])*amp[k]*np.cos(ph[k]+hist)
        u.append(u[-1]-bp+r)
    return u, True
fails=0
for N in [5,20,80,300]:
    for seed in range(5):
        gs=0.8*gam; target=1/gs**2
        lo=1e-4; hi=gp
        # bisection on h(g0)=u_N-target over the component: lo has u_N>target
        u,ok=flow(lo,N,seed); assert ok and u[-1]>target
        for it in range(200):
            mid=0.5*(lo+hi); u,ok=flow(mid,N,seed)
            if ok and u[-1]>target: lo=mid
            else: hi=mid
        u,ok=flow(lo,N,seed); gN=1/np.sqrt(u[-1]); mono=all(u[k+1]<u[k] for k in range(N))
        bound=(2*C/bp)*log(1+N*bp*gs**2/2)
        dev=u[0]-target-N*bp
        if not (abs(gN-gs)<1e-6 and mono and abs(dev)<=bound+1e-9): fails+=1
    print(" N=%d last: g_N=%.6f target %.6f mono=%s  |u0-1/g*^2-N b'|=%.4f <= %.4f"%(N,gN,gs,mono,abs(dev),bound))
print(" failures:",fails)
