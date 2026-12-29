"""Checks for E7 (gap = positive superharmonic function of complex beta). ~20 s.
A 2D Ising ring transfer matrix, B SU(2) one-plaquette (2+1) Wilson transfer matrix,
C half-strip comparison constant, D N=oo O(N) model in d=2: critical domain is sharp."""
import numpy as np, mpmath as mp, itertools
from scipy.special import iv
def gap(T):
    w=np.sort(np.abs(np.linalg.eigvals(T)))[::-1]; return np.log(w[0]/w[1])
def top(T):
    w=np.linalg.eigvals(T); i=np.argsort(-np.abs(w)); return w[i[0]]
# ---------- A Ising ring
def ising(L):
    S=np.array(list(itertools.product([1,-1],repeat=L)))
    ring=(S*np.roll(S,1,axis=1)).sum(1); ov=S@S.T
    return lambda K: np.exp(K*(ring[:,None]/2+ov+ring[None,:]/2)-abs(np.real(K))*2*L)
# ---------- B SU(2), one spatial plaquette, gauge-invariant space chi_j(U), action beta*(1/2)tr
n=24; N=400; th=(np.arange(N)+.5)*np.pi/N
chi=np.array([np.sin((k+1)*th)/np.sin(th) for k in range(n)])
wt=(2/np.pi)*np.sin(th)**2*np.pi/N
def su2(b):
    M=(chi*wt*np.exp(b/2*np.cos(th)))@chi.T
    c=np.array([iv(k+1,b)*2*(1/b) for k in range(n)]); c=c/c[0]
    return (M*c**4)@M      # similar to the symmetric form
def test(f,pts,rad,name):
    worst=1e9; used=0
    for z in pts:
        for r in rad:
            zz=z+r*np.exp(2j*np.pi*np.arange(48)/48)
            # dominance on the whole disc: track the top eigenvalue: winding of top along circle = 0 and continuous
            disc=[z+s*r*np.exp(2j*np.pi*np.arange(24)/24) for s in (.33,.66,1)]
            if min(gap(f(x)) for d in disc for x in d)<.03: continue
            used+=1; worst=min(worst,gap(f(z))-np.mean([gap(f(x)) for x in zz]))
    print(f" {name}: discs used {used}, min of u(centre)-mean = {worst:.2e} (must be >= -1e-6)")
print("A/B mean-value inequality for u = log|lambda0/lambda1|")
for L in (3,4,5,6): test(ising(L),[a+1j*b for a in np.linspace(.15,.6,5) for b in (0,.05,.1)],(.03,.06,.1),f"Ising ring L={L}")
test(su2,[a+1j*b for a in np.linspace(.5,8,8) for b in (0,.3,.6)],(.1,.3,.6),"SU(2) one plaquette")
for b in (1,2,4,8): 
    y=0
    while gap(su2(b+1j*y))>.01 and y<6: y+=.05
    print(f"   SU(2) toy: beta={b}: gap={gap(su2(b+0j)):.4f}, u first < .01 at Im beta ~ {y:.2f}")
print("C half strip |y|<pi/2: 1-sum_{n odd>=3} n q^(n-1) at q=1/e:",1-sum(k*np.exp(-(k-1.)) for k in range(3,60,2)))
rng=np.random.default_rng(1); mn=9
yy=np.linspace(-np.pi/2,np.pi/2,2001)
for _ in range(300):
    a,b=np.sort(rng.uniform(-1.5,1.5,2)); f=((yy>a)&(yy<b))*1.
    an=[2/np.pi*np.trapezoid(f*np.sin(k*(yy+np.pi/2)),yy) for k in range(1,60)]
    if an[0]<1e-3: continue
    for x in (1,1.5,3): mn=min(mn,sum(an[k-1]*np.exp(-k*x)*np.sin(k*np.pi/2) for k in range(1,60))/(an[0]*np.exp(-x)))
print("   worst v(x,0)/(a1 e^-x), x>=1, random end data:",mn)
print("D N=oo O(N), d=2: beta(M^2)=kK(k)/(2pi), k=4/(4+M^2); gap u=Re arccosh(1+M^2/2)")
def beta(M2):
    k=4/(4+mp.mpc(M2)); return k*mp.ellipk(k*k)/(2*mp.pi)
for s in (1e-1,1e-2,1e-4,1e-8):
    z=beta(mp.mpc(-s,1e-25)); u=mp.re(mp.acosh(1+mp.mpc(-s,1e-25)/2))
    print(f"   M^2=-{s:g}+i0: beta={mp.nstr(z,8)}, u={mp.nstr(u,3)}   (critical half-width pi/(2c)=1/4, c=2pi)")
for M in (.1,.01,.001): print(f"   M={M}: gap*e^(2 pi beta)/sqrt(32)={mp.nstr(mp.acosh(1+M*M/2)*mp.exp(2*mp.pi*mp.re(beta(M*M)))/mp.sqrt(32),8)}")
c=3*mp.pi**2/11; print("SU(2), beta=4/g^2: c=3pi^2/11 =",mp.nstr(c,5)," critical half-width pi/(2c) = 11/(6pi) =",mp.nstr(mp.pi/2/c,5))
