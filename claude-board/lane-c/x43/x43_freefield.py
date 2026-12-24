# X43 check: free bosonic modes (a zero mode omega0 and pairs (k,-k)); zero-momentum composite A = sum over modes of c(a a + a^+ a^+ + a^+ a) (":phi^2:"-type).
# D = [T^b, A], T = e^{-H}.  U_l(s) = Tr(e^{-lH} D e^{-sH} D^*),  V_s = <0|D e^{-sH} D^*|0>,  R_l(s) = U_l(s) - V_s - V_l  (X9 S3; D_00 = 0).
# Claims: (i) R_{l0}(s) >= V_s (Z(l0+s+2b) - 1) with Z(x) = Tr e^{-xH} (ground energy 0);  (ii) de-excitation makes rho grow like e^{s(E_V - E_low)}.
import numpy as np, itertools
def run(omegas, cs, nmax, b, s, l0):
    # build Fock space of independent modes with occupation <= nmax; pairs: pair modes (k,-k) as two modes with a common coefficient
    modes=[]; 
    for w,c,kind in zip(omegas,cs,['zero']+['pair']*(len(omegas)-1)):
        modes.append((w,c,kind))
    dims=[]
    for w,c,kind in modes: dims+= [nmax+1] if kind=='zero' else [nmax+1,nmax+1]
    N=int(np.prod(dims))
    a1=np.diag(np.sqrt(np.arange(1,nmax+1)),1)
    def op(single,pos):
        mats=[np.eye(dd) for dd in dims]; mats[pos]=single
        out=mats[0]
        for m in mats[1:]: out=np.kron(out,m)
        return out
    H=np.zeros((N,N)); A=np.zeros((N,N)); pos=0
    for w,c,kind in modes:
        if kind=='zero':
            a=op(a1,pos); H+=w*a.T@a; A+=c*(a@a+a.T@a.T+2*a.T@a); pos+=1
        else:
            a=op(a1,pos); bb=op(a1,pos+1); H+=w*(a.T@a+bb.T@bb); A+=c*(a@bb+a.T@bb.T+a.T@a+bb.T@bb); pos+=2
    E=np.diag(H).copy()   # diagonal in the number basis
    Tb=np.diag(np.exp(-b*E)); D=Tb@A-A@Tb; Ds=D.T
    e=lambda x: np.diag(np.exp(-x*E))
    U=np.trace(e(l0)@D@e(s)@Ds); V=lambda x:(D@e(x)@Ds)[0,0]
    R=U-V(s)-V(l0); Z=np.exp(-(l0+s+2*b)*E).sum()
    return R, V(s), Z, E, D
b=1.0
print("(i) lower bound R >= V_s (Z(l0+s+2b)-1):")
for l0,s in [(1.0,1.0),(2.0,1.0),(1.0,3.0),(3.0,2.0)]:
    R,Vs,Z,E,D=run([0.7,0.9,1.3],[1.0,0.6,0.4],4,b,s,l0)
    print(f"  l0={l0} s={s}: R/V_s = {R/Vs:.4f} >= Z-1 = {Z-1:.4f}  {'OK' if R/Vs>=Z-1-1e-12 else 'FAIL'}")
# (ii) s-growth: state n = one zero-mode quantum + one pair; A annihilates the pair -> one zero quantum (energy m) vs vacuum threshold min(2m, 2 omega)
print("(ii) rho_n(s) = ||P_{>=1} e^{-sH/2} D^* |n>||^2 / V_s for n = (zero mode 1, pair 1,1):")
for s in [0.5,1,2,4,8]:
    R,Vs,Z,E,D=run([0.7,0.9],[1.0,0.6],3,b,s,1.0)
    dims=[4,4,4]; idx=np.ravel_multi_index((1,1,1),dims)
    v=D.T[:,idx]; w=np.exp(-s*E)*v**2; w[0]=0
    print(f"  s={s}: rho_n = {w.sum()/Vs:.4e}   e^(s(2*0.7-0.7)) = {np.exp(s*0.7):.4e}")
