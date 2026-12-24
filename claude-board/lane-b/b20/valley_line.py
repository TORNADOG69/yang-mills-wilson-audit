import numpy as np, sys
sys.argv=[sys.argv[0],sys.argv[1],'0']; ns={}; exec(open('eq_constant.py').read().split('w0=spectrum')[0],ns)
K=ns['K']; spectrum=ns['spectrum']
w0=spectrum([[0,0,0]]*3); kappa=(2*K*np.sin(np.pi/K))**2/w0[w0>1e-9].min()
Eq=lambda w: 0.5*np.sqrt(np.clip(kappa*w,0,None)).sum(); E0=Eq(w0)
for c in (1.0,2.0,np.pi):
    W=Eq(spectrum([[0,0,c],[0,0,0],[0,0,0]]))-E0; print(f"K={K} c={c:.3f}: W={W:+.4f}  c+W={c+W:+.4f}  W/c^2={W/c/c:+.4f}",flush=True)
