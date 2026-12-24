# T2 checks: (1) single-link Bessel formula, (2) Bessel monotonicity, (3) Z2 2D exact center-flux quotient,
# (4) SU(2) 2D exact center-flux quotient via characters (mpmath).
import numpy as np, itertools, mpmath as mp
from scipy.special import ive
from scipy import integrate
rng=np.random.default_rng(1)
def qmul(a,b):
    a0,a1,a2,a3=a; b0,b1,b2,b3=b
    return np.array([a0*b0-a1*b1-a2*b2-a3*b3, a0*b1+a1*b0+a2*b3-a3*b2, a0*b2-a1*b3+a2*b0+a3*b1, a0*b3+a1*b2-a2*b1+a3*b0])
def randsu2(n):
    x=rng.normal(size=(n,4)); return x/np.linalg.norm(x,axis=1)[:,None]
print("== (1) single-link formula: E[exp(th*b*d_p)|staples] = e^{th b}(rho/rho_th) I1(b rho_th)/I1(b rho)")
# conditional density of X in S^3 ~ exp(b <X,W>), t_q=<X,V_q>, W=sum V_q ; d_p = 1-<X,V_p>
def exact(b,th,V,p=0):
    W=V.sum(0); r=np.linalg.norm(W); rt=np.linalg.norm(W-th*V[p])
    return np.exp(th*b)*(r/rt)*ive(1,b*rt)/ive(1,b*r)*np.exp(b*(rt-r))
def quad(b,th,V,p=0,N=400000):
    X=randsu2(N); W=V.sum(0)
    lw=b*(X@W); lw2=lw+th*b*(1-X@V[p]); m=max(lw.max(),lw2.max())
    return np.exp(lw2-m).sum()/np.exp(lw-m).sum()
for b,th in [(2.,.5),(4.,.7)]:
    V=randsu2(6); V[1:]=V[1:]+0.0; print(b,th,"exact",exact(b,th,V),"MC",quad(b,th,V))
    V=np.tile(randsu2(1),(6,1))+0.05*rng.normal(size=(6,4)); V/=np.linalg.norm(V,axis=1)[:,None]
    print(b,th,"aligned exact",exact(b,th,V),"MC",quad(b,th,V))
print("== (2) Bessel monotonicity on grid: f1=I1(x)sqrt(x)e^-x increasing, f2=I1(x)e^-x/x decreasing")
x=np.linspace(1e-4,500,500000); f1=ive(1,x)*np.sqrt(x); f2=ive(1,x)/x
print("f1 increasing:",np.all(np.diff(f1)>0)," f2 decreasing:",np.all(np.diff(f2)<0))
print("== (2b) zero-staple value vs e^{2 th b}(th b)^-1.5")
for b in [10,20,40]:
    th=.5; rt=th; G=np.exp(th*b)*(b/2)/ (ive(1,b*rt)*np.exp(b*rt)/rt) if False else None
    # rho->0: G = e^{th b} * lim rho/I1(b rho) * I1(b th)/th = e^{th b}*(2/b)*I1(b th)/th
    G=np.exp(th*b)*(2/b)*ive(1,b*th)*np.exp(b*th)/th
    print(b, "G(rho=0)=",G, " ratio to e^{2thb}(thb)^-1.5:", G/(np.exp(2*th*b)*(th*b)**-1.5))
print("== (3) Z2 2D: Omega-marked ring, A=L*H plaquettes per arc")
def z2_closed(b,th,A):
    c,s=np.cosh(b),np.sinh(b); bp=(1-th)*b
    K={+1:c**A+s**A,-1:c**A-s**A}
    Kt={+1:c**(A-1)*np.cosh(bp)+s**(A-1)*np.sinh(bp),-1:c**(A-1)*np.cosh(bp)-s**(A-1)*np.sinh(bp)}
    J={e:K[-e] for e in K}
    Z=sum(K[e]**2 for e in K); h2=sum(J[e]**2 for e in K)/Z
    Q=sum(J[e]**2*np.exp(th*b)*Kt[e]/K[e] for e in K)/Z
    return Q,h2
def z2_brute(b,th,L,H):
    # states: spatial Z2 links s_x, x=0..L-1 on a ring; transfer T(s,s')=sum_tau prod_x exp(b s_x tau_{x+1} s'_x tau_x)
    S=list(itertools.product([1,-1],repeat=L)); n=len(S)
    def T(bvec):
        M=np.zeros((n,n))
        for i,s in enumerate(S):
            for j,sp in enumerate(S):
                tot=0.
                for tau in itertools.product([1,-1],repeat=L):
                    tot+=np.exp(sum(bvec[x]*s[x]*tau[(x+1)%L]*sp[x]*tau[x] for x in range(L)))
                M[i,j]=tot/2**L
        return M
    T0=T([b]*L); Tt=T([(1-th)*b]+[b]*(L-1))
    Om=np.diag([1.]*n); Om=np.array([[1. if S[j]==tuple([-S[i][0]]+list(S[i][1:])) else 0. for j in range(n)] for i in range(n)])
    K=np.linalg.matrix_power(T0,H); Kt=Tt@np.linalg.matrix_power(T0,H-1); J=Om@K
    Z=np.trace(np.linalg.matrix_power(T0,2*H))
    h2=np.sum(J*J)/Z; Q=np.sum(J*J*np.exp(th*b)*Kt/K)/Z
    # Schatten: A=Om T^ell, |A|=T^ell
    return Q,h2
for b in [1.,3.,6.]:
    print("b",b,"closed",z2_closed(b,.5,6),"brute(L=3,H=2)",z2_brute(b,.5,3,2))
for A in [4,16,64]:
    print("A",A,[ (b, round(z2_closed(b,.5,A)[0],4), round(1+(np.exp(2*.5*b)-1)/A,4)) for b in [5,10,15]])
