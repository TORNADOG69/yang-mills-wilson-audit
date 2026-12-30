"""E16: joint far-cut error E(f)=|P_I f|^2-|P_C' f|^2, I=(s,H), C'=(s,H+s), period P=2H, against 2 M^2 sqrt(chi2), chi2=Z(P+2s)Z(P-2s)/Z(P)^2-1.
Source f = path function u(x_p, x_q) inside the arc (s,H)."""
import numpy as np
rng=np.random.default_rng(3); mp=np.linalg.matrix_power
def setup(T,u,p,q,s,H):
    P=2*H; Z=lambda n:np.trace(mp(T,n)); K=lambda n:mp(T,n)
    N=lambda far:np.einsum('ab,bc,bc,cd->ad',K(p-s),K(q-p),u,K(far-q))         # source arc from s to far
    n1=N(H); G_I=(n1**2/K(H-s)*K(H+s)).sum()/Z(P); n2=N(H+s); G_C=(n2**2).sum()/Z(P)
    F_R=(n1**2).sum()/Z(P-2*s); chi=Z(P+2*s)*Z(P-2*s)/Z(P)**2-1; M=abs(u).max()
    far=np.einsum('ad,ad->d',n1,K(H+s))/Z(P); pd=np.diag(K(P))/Z(P); near=np.einsum('ad,ad->a',n1,K(H+s))/Z(P)
    return G_I-G_C,2*M*M*np.sqrt(max(chi,0)),G_C,(far**2/pd).sum(),(near**2/pd).sum(),G_I-F_R,F_R-G_C,M*M*np.sqrt(max(chi,0))
worst=0
for k in range(400):
    n=rng.integers(2,7); A=rng.random((n,n))**rng.integers(1,6)+1e-3; T=A@A.T; T/=np.linalg.eigvalsh(T)[-1]
    if rng.random()<.5: T=.9*np.eye(n)+.1*T if rng.random()<.5 else T
    s=int(rng.integers(1,3)); p=s+int(rng.integers(1,3)); q=p+int(rng.integers(1,3)); H=int(rng.integers(2*q-s+1,2*q+30)); u=rng.uniform(-1,1,(n,n))
    r=setup(T,u,p,q,s,H); assert r[0]>-1e-10 and abs(r[5])<=r[7]+1e-9 and abs(r[6])<=r[7]+1e-9; worst=max(worst,r[0]/max(r[1],1e-12) if r[1]>1e-7 else 0)
print("400 random chains: error/bound at most %.3f, both halves bounded separately"%worst)
print("two-state chain with flip probability lam, source c(x_q-x_p), c chosen so that the joint error is 1:")
for H,lam in ((50,1e-3),(200,1e-4),(1000,1e-6),(4000,1e-8)):
    T=np.array([[1-lam,lam],[lam,1-lam]]); x=np.array([1.,-1.]); u=x[None,:]-x[:,None]; r=setup(T,u,3,4,1,H); c2=1/r[0]
    print("  H %d lam %.0e: joint E 1, near+far balanced G_C' %.1e, far alone %.1e, near alone %.1e, cap^2 %.1e, bound %.2f"%(H,lam,c2*r[2],c2*r[3],c2*r[4],c2*4,c2*r[1]))
print("same chain with a fixed cap: joint error",["%.1e"%setup(np.array([[1-l,l],[l,1-l]]),np.array([1.,-1.])[None,:]-np.array([1.,-1.])[:,None],3,4,1,H)[0] for H,l in ((50,1e-3),(200,1e-4),(1000,1e-6),(4000,1e-8))])
# fixed gapped 3-state chain: a source made blind to each cut alone at that period (so it changes with P); high precision
import mpmath as mpm
mpm.mp.dps=60; n=3; s_,p,q=1,2,3; T=mpm.matrix([[6,3,1],[3,4,3],[1,3,6]])/10
print("3-state chain, source blind to each cut alone: H, E/G_C', M^2/G_C', 2 (M^2/G_C') sqrt(chi)")
for H in (6,10,16,24):
    P=2*H; K=lambda m:T**m; Z=lambda m:sum((T**m)[a,a] for a in range(n)); A,B,Ka,Kb,Kc=K(p-s_),K(q-p),K(H-q),K(H+s_-q),(K(H-s_),K(H+s_))
    pair=[(b,c) for b in range(n) for c in range(n)]
    N=lambda u,far:mpm.matrix(3,3)+mpm.matrix([[sum(A[x,b]*B[b,c]*u[k]*far[c,y] for k,(b,c) in enumerate(pair)) for y in range(n)] for x in range(n)])
    rows=[]
    for k in range(9):
        e=[mpm.mpf(j==k) for j in range(9)]; g=N(e,Ka); rows.append([sum(g[x,y]*Kc[1][x,y] for x in range(n)) for y in range(n)]+[sum(g[x,y]*Kc[1][x,y] for y in range(n)) for x in range(n)])
    C=mpm.matrix(rows).T[:5,:]; u0=mpm.matrix([1,-2,3,1,0,-1,2,1,-3]); u=u0-C.T*mpm.lu_solve(C*C.T,C*u0)      # five independent constraints
    g=N(u,Ka); h=N(u,Kb); GI=sum(g[x,y]**2*Kc[1][x,y]/Kc[0][x,y] for x in range(n) for y in range(n))/Z(P); GC=sum(h[x,y]**2 for x in range(n) for y in range(n))/Z(P)
    M2=max(abs(v) for v in u)**2; chi=Z(P+2)*Z(P-2)/Z(P)**2-1; print("  ",H,mpm.nstr((GI-GC)/GC,4),mpm.nstr(M2/GC,3),mpm.nstr(2*M2/GC*mpm.sqrt(chi),3))
