# Free lattice scalar in 1+1D (time step 1), spatial ring N, mass m (m=0: antiperiodic BC -> finite-size gap only).
# Linear sources O_k = phi_q(t=k), depths k=0..H-1, in each momentum mode q. Exact Gaussian D (regression), L (trace formula
# with GLOBAL Z ratio R), L_vac (P->inf vacuum Hankel loss), F. kappa* = min over source span of L/D (needed: L >= kappa D).
import numpy as np, sys
def modes(N,m,anti):
    q=(2*np.arange(N)+(1 if anti else 0))*np.pi/N
    ph2=4*np.sin(q/2)**2+m**2; om=np.arccosh(1+ph2/2); return om
def C(om,P,t): l=np.exp(-om); return (l**t+l**(P-t))/((1-l**P)*2*np.sinh(om))
def blocks(om,H,d,R):
    P=2*H; ks=np.arange(0,H)  # source depths
    pts=lambda ts: np.array([[C(om,P,abs(s-t)%P) for t in ts] for s in ts])
    # g_k=E[phi_k|phi_0,phi_H]; r_k=E[phi_k|phi_{P-d},phi_H]
    def proj(cut):
        Scc=pts(cut); Ssc=np.array([[C(om,P,abs(k-c)%P) for c in cut] for k in ks])
        return Ssc@np.linalg.solve(Scc,Ssc.T)
    G=proj([0,H]); Rr=proj([P-d,H])
    D=G-Rr; F=G
    KK=ks[:,None]+ks[None,:]
    L=C(om,P,KK)-R*C(om,P+2*d,KK+2*d)
    l=np.exp(-om); Lvac=(l**KK-l**(KK+2*d))/(2*np.sinh(om)); Fvac=l**KK/(2*np.sinh(om))
    return D,L,F,Lvac,Fvac
def kap(L,D):
    # min_{x: Dx!=0} x'Lx/x'Dx  via generalized eig on range of D
    w,U=np.linalg.eigh(D); keep=w>1e-12*max(w.max(),1e-300); 
    if keep.sum()==0: return np.inf
    B=U[:,keep]/np.sqrt(w[keep]); Mx=B.T@L@B; return np.linalg.eigvalsh((Mx+Mx.T)/2).min()
def relmin(A,B):  # min x'Ax/x'Bx over range of B
    return kap(A,B)
def run(N,m,anti,H,d):
    om=modes(N,m,anti); P=2*H; l=np.exp(-om)
    logR=np.sum(np.log((1-l**P)/(1-l**(P+2*d)))); R=np.exp(logR)
    best=(np.inf,None); cDF=np.inf; cLvac=np.inf; cLF=np.inf
    for j in range(N//2+1):
        D,L,F,Lv,Fv=blocks(om[j],H,d,R)
        k=kap(L,D); 
        if k<best[0]: best=(k,om[j])
        cDF=min(cDF,relmin(D,F)); cLF=min(cLF,relmin(L,F)); cLvac=min(cLvac,relmin(Lv,Fv))
    return R,best,cDF,cLF,cLvac
if __name__=='__main__':
    print('# columns: N m H d | R=Z_{P+2d}/Z_P | kappa*=min L/D (mode omega) | min D/F | min L/F | min Lvac/Fvac')
    for (m,anti,lab) in [(0.0,True,'MASSLESS(antiperiodic)'),(0.5,False,'GAPPED m=0.5')]:
        print('##',lab)
        for N in [8,32,128]:
            for H,d in [(4,1),(8,2),(16,4),(32,8),(16,1),(32,1)]:
                R,(k,o),a,b,c=run(N,m,anti,H,d)
                print(f'N={N:4d} H={H:3d} d={d:2d} R={R:.3e} kappa*={k:.4f} (om={o:.3f}) D/F>={a:.4f} L/F>={b:.4f} Lvac/Fvac>={c:.4f}')
