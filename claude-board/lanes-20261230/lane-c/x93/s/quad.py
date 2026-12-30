# Quadratic (even, two-particle-continuum) source O_k = phi(x0,t=k)^2 - <phi^2>_P in the 1+1D free lattice field.
# Exact Wick formulas for D (chronological loss), L (Dot's spectral loss, global Z ratio R), F; kappa* = min L/D.
import numpy as np
from gauss import modes, C, kap
def realbasis0(N):  # values at x0=0 of real orthonormal Fourier basis, matched with modes() ordering
    return None
def setup(N,m,anti):
    om=modes(N,m,anti)  # complex modes q_j; use real combos: at x0=0 only cos parts survive, weight 1/N each complex mode
    w=np.ones(N)/N      # |e_q(0)|^2 for complex plane waves; A_{qq'} = e_q(0) e_q'(0)^* -> use complex Wick carefully
    return om,w
def cond_coeffs(om,P,H,d,k):
    # per mode: phi_k = al*phi_0 + be*phi_H + noise ; then residual of phi_0 given (phi_{P-d},phi_H): var tau; mu=E[phi_0|z,y]
    S=lambda ts: np.array([[C(om,P,abs(s-t)%P) for t in ts] for s in ts])
    c0=[0,H]; coef=np.linalg.solve(S(c0),np.array([C(om,P,abs(k-c)%P) for c in c0])); al,be=coef
    c1=[P-d,H]; S1=S(c1); s01=np.array([C(om,P,abs(0-c)%P) for c in c1]); bcoef=np.linalg.solve(S1,s01)
    tau=C(om,P,0)-s01@bcoef
    # joint cov of (mu, eta=phi_H): mu=bcoef.(phi_z,phi_H)
    Vmu=bcoef@S1@bcoef; Cme=bcoef@S1[:,1]; Ve=S1[1,1]
    return al,be,tau,Vmu,Cme,Ve
def run(N,m,anti,H,d):
    om,wq=setup(N,m,anti); P=2*H; l=np.exp(-om)
    R=np.exp(np.sum(np.log((1-l**P)/(1-l**(P+2*d)))))
    ks=np.arange(0,H); nk=len(ks)
    cc=[[cond_coeffs(o,P,H,d,k) for o in om] for k in ks]
    # complex modes: phi(0)=sum_q phi_q/sqrt(N), <phi_q phi_q'^*>=delta C_q; phi^2 Wick with complex modes:
    # Var-type sums reduce to products of mode-diagonal 2-point functions with weight 1/N each (pairing q with q'), factor 2.
    D=np.zeros((nk,nk))
    for i in range(nk):
        for j in range(nk):
            ai=np.array([c[0] for c in cc[i]]); aj=np.array([c[0] for c in cc[j]]); bi=np.array([c[1] for c in cc[i]]); bj=np.array([c[1] for c in cc[j]])
            tau=np.array([c[2] for c in cc[i]]); Vmu=np.array([c[3] for c in cc[i]]); Cme=np.array([c[4] for c in cc[i]]); Ve=np.array([c[5] for c in cc[i]])
            # residual cov of linear piece ell_k(x0)=sum_q (al phi_q(0)+be phi_q(H))/sqrt N given (z,y): eps-cov = sum_q ai aj tau /N
            Se=np.sum(ai*aj*tau)/N
            Mm=np.sum(ai*aj*Vmu+(ai*bj+bi*aj)*Cme+bi*bj*Ve)/N   # Cov(m_i,m_j) for the conditional means
            # g_k - r_k = (eps_k^2 - E) + 2 m_k eps_k  with eps_k,m_k scalar Gaussians (field at x0)
            D[i,j]=2*Se**2+4*Se*Mm
    G=lambda PP,t: np.sum(C(om,PP,t))/N
    KK=ks[:,None]+ks[None,:]
    F=2*np.vectorize(lambda t:G(P,t))(KK)**2
    L=F-R*(2*np.vectorize(lambda t:G(P+2*d,t+2*d))(KK)**2+(G(P+2*d,0)-G(P,0))**2)
    # vacuum (P->inf, R->1) Hankel loss for comparison
    Gv=lambda t: np.sum(np.exp(-om*t)/(2*np.sinh(om)))/N
    Fv=2*np.vectorize(Gv)(KK)**2; Lv=Fv-2*np.vectorize(lambda t:Gv(t+2*d))(KK)**2
    return R,D,L,F,Lv,Fv
if __name__=='__main__':
    # sanity: F (reflection) vs Var(g) from conditional formula: Var g_k = 2 (sum_q (al^2 V0+2al be C0H+be^2 V0)/N)^2
    print('# kappa*=min L/D over quadratic depth span; Dmax/F, etc.')
    for (m,anti,lab) in [(0.0,True,'MASSLESS'),(0.5,False,'GAPPED m=0.5')]:
        print('##',lab)
        for N in [16,64,256]:
            for H,d in [(4,1),(8,2),(16,4),(32,8),(32,2)]:
                R,D,L,F,Lv,Fv=run(N,m,anti,H,d)
                E=D-L
                print(f'N={N:4d} H={H:2d} d={d} R={R:.3e} kappa*={kap(L,D):.4f} maxeig(E rel D)={-kap(-E,D) if False else 1-kap(L,D):.4f} '
                      f'min D/F={kap(D,F):.4f} min L/F={kap(L,F):.4f} min Lvac/Fvac={kap(Lv,Fv):.4f}')
