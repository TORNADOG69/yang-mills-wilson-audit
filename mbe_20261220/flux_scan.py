"""lambda_max(Hess S)/beta for abelian-embedded uniform-flux SU(2) configurations exp(i phi sigma3), plaquette angle
theta = 2 pi k / L^2 in all 6 planes (Landau gauge with periodic twist). CHECKED (numerics)."""
import numpy as np, sys
from hess_fast import setup, lmax
L=int(sys.argv[1]); lk,idx,P,li,sg=setup(L); nl=len(lk)
def flux_config(k):
    th=2*np.pi*k/L**2; ph=np.zeros(nl)
    for i,(x,mu) in enumerate(lk):
        a=0.0
        for m in range(4):
            for n in range(m+1,4):
                if mu==n: a+=th*x[m]
                if mu==m and x[m]==L-1: a-=th*L*x[n]
        ph[i]=a
    return np.stack([np.diag([np.exp(1j*p),np.exp(-1j*p)]) for p in ph]), th
for k in range(0,L*L//2+1, max(1,L*L//16)):
    Q,th=flux_config(k)
    from check_endgame_hessian import loop_val
    pv=np.mean([loop_val(Q,p,idx) for p in P])
    print(f"theta/pi = {th/np.pi:.4f}  mean ReTr U_p = {pv:+.4f}  lambda_max/beta = {lmax(Q,li,sg,nl):.5f}")
