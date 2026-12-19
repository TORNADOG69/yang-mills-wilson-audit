"""Endgame (Bakry-Emery) Hessian constant for 4D SU(2) Wilson-type actions.

Metric on su(2): |X|^2 = -Tr X^2 (basis T_a = i sigma_a / sqrt 2), Ric(SU(2)) = 1 (S^3 of radius sqrt 2).
Measure  mu ∝ exp(S(Q)) prod dHaar,  repo convention S = (beta/2) sum_p Re Tr U_p  (= SZZ with N beta_SZZ = beta/2).
Bakry-Emery: Ric - Hess S >= K  on every configuration  =>  LSI(2/K), Poincare(1/K)  (Bakry-Emery; SZZ Cor 4.4).
Lemma E bound (proved): Hess S(v,v) <= A(S)|v|^2, A = sup_e sum_{loops g ni e} |c_g| len(g) n_g(e).
This script: (1) counts A for plaquette / 1x2 rectangle actions in 4D, (2) computes c(Q) = lambda_max(Hess S)/beta
exactly (finite differences of the geodesic second derivative) on an L^4 torus for identity, Z2 pi-flux and
random configurations, and runs a crude ascent for the sup, (3) checks |Hess| <= A on all of them.
"""
import numpy as np, itertools, sys
rng = np.random.default_rng(1)
s1 = np.array([[0,1],[1,0]],complex); s2 = np.array([[0,-1j],[1j,0]]); s3 = np.array([[1,0],[0,-1]],complex)
T = np.array([1j*s1,1j*s2,1j*s3])/np.sqrt(2)
def expsu2(x):  # x: (...,3) -> exp(sum x_a T_a)
    r = np.linalg.norm(x,axis=-1)/np.sqrt(2); r = np.where(r==0,1e-300,r)
    M = np.einsum('...a,aij->...ij',x,T)
    c = np.cos(r)[...,None,None]; s = (np.sin(r)/r)[...,None,None]
    return c*np.eye(2) + s*M
d = 4
def links(L): return [(x,mu) for x in itertools.product(range(L),repeat=d) for mu in range(d)]
def shift(x,mu,L,s=1): y=list(x); y[mu]=(y[mu]+s)%L; return tuple(y)
def plaquettes(L):
    P=[]
    for x in itertools.product(range(L),repeat=d):
        for mu in range(d):
            for nu in range(mu+1,d):
                xm=shift(x,mu,L); xn=shift(x,nu,L)
                P.append([((x,mu),1),((xm,nu),1),((xn,mu),-1),((x,nu),-1)])
    return P
def rectangles(L):  # 2 (mu) x 1 (nu) and 1 x 2, one orientation each
    R=[]
    for x in itertools.product(range(L),repeat=d):
        for mu in range(d):
            for nu in range(d):
                if mu==nu: continue
                a=x; b=shift(a,mu,L); c=shift(b,mu,L); e=shift(c,nu,L); f=shift(b,nu,L); g=shift(a,nu,L)
                R.append([((a,mu),1),((b,mu),1),((c,nu),1),((f,mu),-1),((g,mu),-1),((a,nu),-1)])
    return R
def A_const(loops,coef,L):
    tot={}
    for lp in loops:
        ell=len(lp)
        for (l,s) in lp: tot[l]=tot.get(l,0)+abs(coef)*ell
    # n_g(e) handled by repeated entries
    return max(tot.values())
def loop_val(Q,lp,idx,X=None,dX=None):
    U=np.eye(2,dtype=complex)
    for (l,s) in lp:
        q=Q[idx[l]]
        if s==-1: q=q.conj().T
        U=U@q
    return np.real(np.trace(U))
def loop_hess(Q,lp,idx,h=1e-3):
    # Hessian of Re Tr U_loop in the (len*3) coordinates s, Q_e -> exp(s_e.T) Q_e
    ls=[l for (l,s) in lp]; uniq=list(dict.fromkeys(ls)); n=3*len(uniq); H=np.zeros((n,n))
    base={l:Q[idx[l]] for l in uniq}
    def f(svec):
        loc={l:expsu2(svec[3*i:3*i+3])@base[l] for i,l in enumerate(uniq)}
        U=np.eye(2,dtype=complex)
        for (l,s) in lp:
            q=loc[l]; U=U@(q if s==1 else q.conj().T)
        return np.real(np.trace(U))
    E=np.eye(n)*h
    for i in range(n):
        for j in range(i,n):
            v=(f(E[i]+E[j])-f(E[i]-E[j])-f(-E[i]+E[j])+f(-E[i]-E[j]))/(4*h*h)
            H[i,j]=H[j,i]=v
    return uniq,H
def full_hess(Q,loops,coef,idx,nl):
    H=np.zeros((3*nl,3*nl))
    for lp in loops:
        uniq,h=loop_hess(Q,lp,idx)
        ii=np.concatenate([np.arange(3*idx[l],3*idx[l]+3) for l in uniq])
        H[np.ix_(ii,ii)]+=coef*h
    return H
def haar(n):
    q=rng.normal(size=(n,4)); q/=np.linalg.norm(q,axis=1)[:,None]
    return np.stack([np.array([[a+1j*dd, c+1j*b],[-c+1j*b, a-1j*dd]]) for a,b,c,dd in q])
if __name__=="__main__":
    L=int(sys.argv[1]) if len(sys.argv)>1 else 3
    lk=links(L); idx={l:i for i,l in enumerate(lk)}; nl=len(lk)
    P=plaquettes(L)
    print(f"L={L}: links {nl}, plaquettes {len(P)}")
    A=A_const(P,0.5,L); print(f"(1) Lemma E constant, plaquette action c=beta/2: A = {A:.3f} beta  (SZZ Lemma 4.1: 12 beta)")
    if L>=3:
        R=rectangles(L); print(f"    1x2 rectangles per edge: {sum(1 for r in R for (l,s) in r if l==lk[0])}; A_rect(c=1) = {A_const(R,1.0,L):.1f}")
    configs={}
    configs['identity']=np.stack([np.eye(2,dtype=complex)]*nl)
    # Z2 pi-flux: sigma_{x,mu} = (-1)^{x_0+...+x_{mu-1}} gives every plaquette -1 (needs L even)
    if L%2==0:
        Qf=[]
        for (x,mu) in lk: Qf.append(((-1)**sum(x[:mu]))*np.eye(2,dtype=complex))
        configs['pi-flux']=np.stack(Qf)
        configs['minus-identity-links']=-configs['identity']
    for k in range(3): configs[f'haar{k}']=haar(nl)
    worst=-1e9
    for name,Q in configs.items():
        H=full_hess(Q,P,0.5,idx,nl)  # S/beta
        w=np.linalg.eigvalsh(H); worst=max(worst,w[-1])
        pv=[loop_val(Q,p,idx) for p in P]
        print(f"(2) {name:22s} lambda_max(Hess S)/beta = {w[-1]:8.4f}  lambda_min = {w[0]:8.4f}  mean ReTr U_p = {np.mean(pv):+.3f}")
    # crude ascent on lambda_max by random multiplicative moves (accept if improves)
    Q=configs['pi-flux'].copy() if L%2==0 else configs['haar0'].copy()
    H=full_hess(Q,P,0.5,idx,nl); cur=np.linalg.eigvalsh(H)[-1]
    for it in range(int(sys.argv[2]) if len(sys.argv)>2 else 60):
        Qn=np.stack([expsu2(0.3*rng.normal(size=3))@q for q in Q])
        Hn=full_hess(Qn,P,0.5,idx,nl); c=np.linalg.eigvalsh(Hn)[-1]
        if c>cur: Q,cur=Qn,c
    print(f"(3) ascent from {'pi-flux' if L%2==0 else 'haar'}: best lambda_max/beta = {cur:.4f}")
    worst=max(worst,cur)
    print(f"(4) sup found {worst:.4f} beta <= A = {A:.1f} beta : {'PASS' if worst<=A+1e-6 else 'FAIL'}")
    print(f"    BE window from this sup (GUESS if sup is attained): beta_repo < {1/worst:.4f}; proved (Lemma E/SZZ): beta_repo < {1/A:.4f}")
