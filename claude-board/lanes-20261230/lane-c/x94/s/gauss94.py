# Massless lattice scalar on L^3 (antiperiodic space) x P (periodic time): E_N vs near book term; delta.
import numpy as np
def eps_modes(L,m=0.0):
    k=(2*np.arange(L)+1)*np.pi/L; s2=4*np.sin(k/2)**2
    w2=(s2[:,None,None]+s2[None,:,None]+s2[None,None,:]).ravel()+m*m
    return np.arccosh(1+w2/2)
def C(eps,Q,tau):  # lattice periodic propagator, period Q
    tau=np.abs(tau)%Q; return np.cosh(eps*(Q/2-tau))/(2*np.sinh(eps)*np.sinh(eps*Q/2))
def gram(eps,Q,c1,c2,t):  # single source at t, cut (c1,c2): mean over modes of c^T S^-1 c
    c0=C(eps,Q,0); cc=C(eps,Q,c2-c1); a=C(eps,Q,t-c1); b=C(eps,Q,t-c2); det=c0*c0-cc*cc
    return np.mean((a*a*c0-2*a*b*cc+b*b*c0)/det)
def logZ(eps,Q): return -np.sum(np.log1p(-np.exp(-Q*eps)))
def analyse(L,H,s=1,t=2,m=0.0):
    e=eps_modes(L,m); d=s; P=2*(H-s)
    F=gram(e,P,s,H,t)  # G_I (balanced at P)
    GC0=gram(e,P,0,H,t); GCp=gram(e,P,s,H+s,t)
    lR=logZ(e,P+2*d)-logZ(e,P); R=np.exp(lR); delta=np.exp(logZ(e,P-2*d)-logZ(e,P))+R-2
    GC0b=gram(e,P+2*d,0,H,t); GCpb=gram(e,P+2*d,s,H+s,t)
    D=F-GC0; E=F-GCp; Bn=R*GC0b-GC0; Bf=R*GCpb-GCp; Ln=F-R*GC0b; Lf=F-R*GCpb
    return dict(P=P,F=F,D=D,E=E,Bn=Bn,Bf=Bf,Ln=Ln,Lf=Lf,R=R,delta=delta,ML=GCpb-GC0b)
if __name__=='__main__':
    # sanity: closed-form propagator vs mode sum
    Q=10; e=0.7; k=np.arange(Q); tau=3
    print('propagator check',abs(C(e,Q,tau)-np.sum(np.cos(2*np.pi*k*tau/Q)/(Q*(4*np.sin(np.pi*k/Q)**2+2*np.cosh(e)-2)))))
    print('fixed P, growing L (thermodynamic order). H=9 -> P=16')
    for L in [4,8,16,32,64]:
        r=analyse(L,9); print(f" L={L:3d} delta={r['delta']:.2e} R={r['R']:.2e}  E_N/D={r['E']/r['D']:.3e}  Bnear/D={r['Bn']/r['D']:+.3e}  Lfar/D={r['Lf']/r['D']:.3e}  Bfar/D={r['Bf']/r['D']:+.3e}")
    print('L = P/2 scaling (k=3), s=1,t=2')
    for H in [5,9,17,33,65]:
        r=analyse(max(2,(H-1)),H); print(f" P={r['P']:3d} L={H-1:3d} delta={r['delta']:.2e}  E_N/D={r['E']/r['D']:.3e}  Bnear/D={r['Bn']/r['D']:+.3e}  Lfar/D={r['Lf']/r['D']:.3e}  (E_N-Bnear)/D={(r['E']-r['Bn'])/r['D']:+.3e}")
