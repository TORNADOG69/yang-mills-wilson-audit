import numpy as np, sys
sys.argv=[sys.argv[0],'4','0']; ns={}; exec(open('eq_constant.py').read().split('w0=spectrum')[0],ns)
K=ns['K']; spectrum=ns['spectrum']; rng=np.random.default_rng(7)
w0=spectrum([[0,0,0]]*3); kappa=(2*K*np.sin(np.pi/K))**2/w0[w0>1e-9].min()
Eq=lambda w: 0.5*np.sqrt(np.clip(kappa*w,0,None)).sum(); E0=Eq(w0)
ratio=0; lip=0
for d in range(10):
    u=rng.standard_normal((3,3)); u/=np.linalg.norm(u)
    prev=None
    for t in np.linspace(0.4,5.4,6):
        W=Eq(spectrum(t*u))-E0; ratio=max(ratio,-W/t**2)
        if prev is not None: lip=max(lip,abs(W-prev[1])/(t-prev[0]))
        prev=(t,W)
    print(f"dir {d}: max -W/|C|^2 so far {ratio:.3f}, max |dW/dt| along rays so far {lip:.3f}",flush=True)
