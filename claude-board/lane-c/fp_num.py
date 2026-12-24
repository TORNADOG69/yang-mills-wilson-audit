import numpy as np, scipy.linalg as sl
# vMF on S^3: weight w(th)=exp(k cos th) sin^2 th on (0,pi); sector l: -(w g')'/w + l(l+1) g/sin^2
def gaps(k, l, n=1500):
    th = np.linspace(0, np.pi, n+2)[1:-1]; h = th[1]-th[0]
    thm = th - h/2; thp = th + h/2
    W = lambda t: np.exp(k*(np.cos(t)-1))*np.sin(t)**2
    w, wm, wp = W(th), W(thm), W(thp)
    # symmetric form: A g = lam B g with B=diag(w h), A from Dirichlet form sum w_{i+1/2}(g_{i+1}-g_i)^2/h
    main = (wm+wp)/h + l*(l+1)*w/np.sin(th)**2*h
    # Neumann-like at ends: drop outer flux terms (w vanishes at ends anyway)
    main[0] -= wm[0]/h; main[-1] -= wp[-1]/h
    off = -wp[:-1]/h
    A = np.diag(main)+np.diag(off,1)+np.diag(off,-1)
    B = w*h
    ev = sl.eigh(A, np.diag(B), eigvals_only=True, subset_by_index=[0,2])
    return ev
mins = []
for k in [0,0.5,1,2,3,5,8,12,20,35,60,100,200]:
    r = gaps(k,0); a1 = gaps(k,1)
    mins.append((k, r[1], a1[0]))
    print(f"kappa={k:6.1f}  radial gap={r[1]:9.4f}  (r0={r[0]:.2e})  l=1 lowest={a1[0]:9.4f}")
