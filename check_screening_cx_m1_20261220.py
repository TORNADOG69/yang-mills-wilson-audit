"""M1: exact rational counterexample for the #229 / #230 reductions.
Slice state s=(x,y,z) in {+-1}^3.  x = interior source variable (L), y = shell/label
(the retained wall data Y, or the frozen spectator history E of #230), z = exterior (R).
pi(y)=1/2, pi(x|y)=(1+rho x y)/2, pi(z|y)=(1+sig z y)/2.
K(s,s') = Q(y,y') k_{yy'}(x,x') k_{yy'}(z,z'),  Q = [[1-eps,eps],[eps,1-eps]],
k_{yy'} = pi(.|y') if y!=y'  (fresh draw),  (1-a) pi(.|y) + a*Id  if y=y' (lazy).
Source S = x.  Everything is exact Fraction arithmetic."""
from fractions import Fraction as Fr
from itertools import product
import sys

def build(eps, rho, sig, a):
    S = list(product((1,-1), repeat=3))           # (x,y,z)
    px = lambda x,y: (1+rho*x*y)/2
    pz = lambda z,y: (1+sig*z*y)/2
    def k(p, u, v, y, yp):
        if y != yp: return p(v, yp)
        return (1-a)*p(v, y) + (a if u == v else 0)
    Q = lambda y,yp: (1-eps) if y == yp else eps
    K = [[Q(y,yp)*k(px,x,xp,y,yp)*k(pz,z,zp,y,yp) for (xp,yp,zp) in S] for (x,y,z) in S]
    pi = [Fr(1,2)*px(x,y)*pz(z,y) for (x,y,z) in S]
    return S, K, pi

def mm(A,B):
    n=len(A); return [[sum(A[i][l]*B[l][j] for l in range(n)) for j in range(n)] for i in range(n)]
def mv(A,v): return [sum(A[i][j]*v[j] for j in range(len(v))) for i in range(len(A))]

def check_structure(eps, rho, sig, a):
    S,K,pi = build(eps,rho,sig,a)
    n=len(S)
    assert all(sum(r)==1 for r in K) and all(e>=0 for r in K for e in r)       # Markov
    assert all(pi[i]*K[i][j]==pi[j]*K[j][i] for i in range(n) for j in range(n))  # reversible
    X=[s[0] for s in S]; Y=[s[1] for s in S]; Z=[s[2] for s in S]
    xh=[X[i]-rho*Y[i] for i in range(n)]; zh=[Z[i]-sig*Y[i] for i in range(n)]
    s_, f_ = 1-2*eps, a*(1-eps)
    fams=[([1]*n,1),(Y,s_),(xh,f_),([Y[i]*xh[i] for i in range(n)],f_),(zh,f_),
          ([Y[i]*zh[i] for i in range(n)],f_),([xh[i]*zh[i] for i in range(n)],a*f_),
          ([Y[i]*xh[i]*zh[i] for i in range(n)],a*f_)]
    for v,lam in fams: assert mv(K,v)==[lam*c for c in v]                    # exact eigenvectors
    G=[[sum(pi[i]*u[i]*w[i] for i in range(n)) for (w,_) in fams] for (u,_) in fams]
    assert all(G[i][j]==0 for i in range(8) for j in range(8) if i!=j) and all(G[i][i]>0 for i in range(8))
    lams=sorted(l for _,l in fams)
    assert min(lams)>=0          # PSD in L^2(pi)  => reflection positive path measure
    return lams

def eta_and_conditional(eps,rho,sig,a,P=4):
    """Periodic chain of length P: check x-path and z-path are exactly independent given the
    y-path (cross-odds eta = 0), and the conditional x-kernel Dobrushin coefficient <= a."""
    S,K,pi = build(eps,rho,sig,a); idx={s:i for i,s in enumerate(S)}
    for ys in product((1,-1),repeat=P):
        W={}
        for xs in product((1,-1),repeat=P):
            for zs in product((1,-1),repeat=P):
                w=Fr(1)
                for t in range(P):
                    w*=K[idx[(xs[t],ys[t],zs[t])]][idx[(xs[(t+1)%P],ys[(t+1)%P],zs[(t+1)%P])]]
                W[(xs,zs)]=w
        Zt=sum(W.values())
        mx={}; mz={}
        for (xs,zs),w in W.items():
            mx[xs]=mx.get(xs,0)+w; mz[zs]=mz.get(zs,0)+w
        assert all(W[(xs,zs)]*Zt==mx[xs]*mz[zs] for (xs,zs) in W)   # L indep R | Y  exactly
    # conditional x-kernels: TV contraction
    px=lambda x,y:(1+rho*x*y)/2
    worst=0
    for y,yp in product((1,-1),repeat=2):
        k=lambda u,v: px(v,yp) if y!=yp else (1-a)*px(v,y)+(a if u==v else 0)
        tv=sum(abs(k(1,v)-k(-1,v)) for v in (1,-1))/2
        worst=max(worst,tv)
    return worst

def cross_odds_lsteps(rho,a,lmax=10):
    """#230-style quantity: sup over spectator histories y_0..y_l and endpoints of the log cross-odds
    of the l-step conditional x-bridge kernel.  Computed exactly by enumeration; returned as floats."""
    import math
    px=lambda x,y:(1+rho*x*y)/2
    def k(y,yp):
        return [[px(v,yp) if y!=yp else (1-a)*px(v,y)+(a if u==v else 0) for v in (1,-1)] for u in (1,-1)]
    out=[]
    for l in range(1,lmax+1):
        best=0
        for ys in product((1,-1),repeat=l+1):
            M=[[Fr(1),Fr(0)],[Fr(0),Fr(1)]]
            for t in range(l): M=mm(M,k(ys[t],ys[t+1]))
            co=M[0][0]*M[1][1]/(M[0][1]*M[1][0])
            best=max(best,abs(math.log(co)))
        out.append(best)
    return out

def B_inf(n,eps,rho,a):
    """ordered-limit (infinite period) two-point function <x, K^n x>_pi, closed form"""
    s,f=1-2*eps,a*(1-eps); return rho**2*s**n+(1-rho**2)*f**n

def decomposition_check(eps,rho,a,nmax=8):
    """stationary open chain: E Cov(x0,xn|Y) and Cov(E[x0|Y],E[xn|Y]) by enumeration of y-paths."""
    px=lambda x,y:(1+rho*x*y)/2
    def k(u,v,y,yp): return px(v,yp) if y!=yp else (1-a)*px(v,y)+(a if u==v else 0)
    Q=lambda y,yp:(1-eps) if y==yp else eps
    res=[]
    for n in range(1,nmax+1):
        tot=Fr(0); fore=Fr(0); ccov=Fr(0)
        for ys in product((1,-1),repeat=n+1):
            py=Fr(1,2)
            for t in range(n): py*=Q(ys[t],ys[t+1])
            # forward conditional law of x given y path (Markov, stochastic kernels)
            dist={x:px(x,ys[0]) for x in (1,-1)}
            # joint of (x0, xn): propagate per starting value
            joint={}
            for x0 in (1,-1):
                d={x0:Fr(1)}
                for t in range(n):
                    d={v:sum(d[u]*k(u,v,ys[t],ys[t+1]) for u in d) for v in (1,-1)}
                for xn in d: joint[(x0,xn)]=dist[x0]*d[xn]
            e0=sum(x0*w for (x0,xn),w in joint.items()); en=sum(xn*w for (x0,xn),w in joint.items())
            e0n=sum(x0*xn*w for (x0,xn),w in joint.items())
            assert e0==rho*ys[0] and en==rho*ys[n]          # forecast m_t(Y) = rho*y_t exactly
            tot+=py*e0n; fore+=py*e0*en; ccov+=py*(e0n-e0*en)
        s,f=1-2*eps,a*(1-eps)
        assert tot==B_inf(n,eps,rho,a) and fore==rho**2*s**n and ccov==(1-rho**2)*f**n
        res.append((n,float(fore),float(ccov)))
    return res

def finite_period(eps,rho,sig,a,P,b,kmax):
    """exact same-period B_P(t)=Tr(K^t X K^{P-t} X)/Tr K^P, filtered F, best aligned pre-midpoint ratio."""
    S,K,pi=build(eps,rho,sig,a); n=len(S); X=[s[0] for s in S]
    pw=[[[Fr(int(i==j)) for j in range(n)] for i in range(n)]]
    for t in range(P): pw.append(mm(pw[-1],K))
    Z=sum(pw[P][i][i] for i in range(n))
    def B(t): return sum(pw[t][i][j]*X[j]*pw[P-t][j][i]*X[i] for i in range(n) for j in range(n))/Z
    H=P//2
    Bt={t:B(t) for t in range(0,P+1)}
    F=lambda t: Bt[t-b]+Bt[t+b]-2*Bt[t]
    rows=[]
    for k in range(1,kmax+1):
        us=[u for u in range(b+k*b,H-b+1,b)]          # aligned, u+b <= midpoint
        if not us: break
        rs=[F(u+b)/F(u) for u in us]
        assert all(F(u)>0 for u in us)
        assert all(rs[i]<=rs[i+1] for i in range(len(rs)-1))   # log-convex: earliest is best
        rows.append((k,float(min(rs))))
    return rows

if __name__=="__main__":
    rho,sig,a=Fr(1,2),Fr(1,2),Fr(1,4)
    print("== M1 structure (exact) ==")
    for eps in (Fr(1,10),Fr(1,100)):
        lams=check_structure(eps,rho,sig,a)
        print(f"eps={eps}: Markov, reversible, 8 exact orthogonal eigenvectors, spectrum >=0:",[str(l) for l in lams])
    print("== #229 screening: eta = 0 exactly (P=4 periodic, all y-paths); conditional TV contraction ==")
    print("max conditional Dobrushin coefficient =",eta_and_conditional(Fr(1,10),rho,sig,a))
    print("== #230-style sup log cross-odds of l-step conditional bridge (all spectator histories) ==")
    co=cross_odds_lsteps(rho,a,10)
    print(" ".join(f"l={i+1}:{c:.3e}" for i,c in enumerate(co)))
    print("   successive ratios:"," ".join(f"{co[i+1]/co[i]:.4f}" for i in range(len(co)-1)))
    print("== Cov decomposition (exact, open stationary chain, eps=1/10) ==")
    for n,fo,cc in decomposition_check(Fr(1,10),rho,a,8):
        print(f"n={n}: forecast Cov(E[x0|Y],E[xn|Y])={fo:.6f}  E Cov(x0,xn|Y)={cc:.3e}")
    print("== ordered limit, b=1: filtered ratio at earliest watchpoint u=b+kb, slow fraction ==")
    b=1
    for eps in (Fr(1,10),Fr(1,100),Fr(1,1000),Fr(1,10000)):
        s,f=1-2*eps,a*(1-eps)
        Fn=lambda n: B_inf(n-b,eps,rho,a)+B_inf(n+b,eps,rho,a)-2*B_inf(n,eps,rho,a)
        slow=lambda n: rho**2*s**(n-b)*(1-s**b)**2
        line=[f"eps={eps}: slowfrac(D0:u=b)={float(slow(b)/Fn(b)):.2e}"]
        for k in (5,10,20,40):
            u=b+k*b; line.append(f"k={k}: q={float(Fn(u+b)/Fn(u)):.6f} slowfrac={float(slow(u)/Fn(u)):.4f}")
        line.append(f"lim q = s^b = {float(s**b):.6f}")
        print(" | ".join(line))
    print("== finite period, exact trace, eps=1/20, b=1: best aligned pre-midpoint ratio for u>=b+kb ==")
    for P in (40,80):
        rows=finite_period(Fr(1,20),rho,sig,a,P,1,12)
        print(f"P={P}:"," ".join(f"k={k}:{r:.5f}" for k,r in rows if k in (1,3,6,9,12)))
    print("ordered-limit values for comparison (eps=1/20):",
          " ".join(f"k={k}:{float((lambda e:(B_inf(k+1,e,rho,a)+B_inf(k+3,e,rho,a)-2*B_inf(k+2,e,rho,a))/(B_inf(k,e,rho,a)+B_inf(k+2,e,rho,a)-2*B_inf(k+1,e,rho,a)))(Fr(1,20))):.5f}" for k in (1,3,6,9,12)))
    print("ALL M1 ASSERTIONS PASSED")
