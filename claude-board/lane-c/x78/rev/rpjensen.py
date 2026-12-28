"""X78/a: reflection-refined Jensen in the free 2D comparator.
With two cuts at 0 and H = P/2 (equal arcs, theta = time reflection about t=0 fixing both cut slices), the arcs are
conditionally independent given the cuts and theta f has the same forecast, so H_+^2 = E[S0 * theta S0 | cuts] and
   K_cut + 1 <= E[S0^2 (theta S0)^2] / D_+^2   (Jensen on g = S0 theta S0; a SINGLE-circle separated moment)
which is <= E S0^4 / D_+^2 (Cauchy-Schwarz).  Same for raw f in place of S0 (then the contact term returns).
Joint cumulant of quadratic forms (A,A,B,B): 8[4 Tr(ACACBCBC) + 2 Tr(ACBCACBC)].
"""
import numpy as np, importlib.util
spec = importlib.util.spec_from_file_location('free2d', 'lc/x78/rev/free2d.py')
F = importlib.util.module_from_spec(spec); spec.loader.exec_module(F)

def run(a, P=10.0, ell=4.0, m=0.3, rho=0.5, c1=1.5, c2=3.0, wl=0.5, wr=4.0, x0=2.0):
    H = P/2
    Nt, Nx = int(round(P/a)), int(round(ell/a))
    Cf = F.cov_torus(Nt, Nx, m*a)
    def C(p, q):
        dt = (p[:, None, 0]-q[None, :, 0]) % Nt; dx = (p[:, None, 1]-q[None, :, 1]) % Nx
        return Cf[dt, dx]
    def bump(t, x, c):
        r2 = ((t-c)**2 + (x-x0)**2)/rho**2
        return np.where(r2 < 1, (1-r2)**3, 0.0)
    T, X = np.meshgrid(np.arange(Nt)*a, np.arange(Nx)*a, indexing='ij')
    f = bump(T, X, c2) - bump(T, X, c1)
    sites = np.argwhere(np.abs(f) > 0)
    allv = {}
    def vid(t, x):
        key = (t % Nt, x % Nx)
        if key not in allv: allv[key] = len(allv)
        return allv[key]
    terms = [(f[t, x], vid(t, x), vid(t+1, x), vid(t, x+1)) for (t, x) in sites]
    n = len(allv); B = np.zeros((n, n))
    for w, i0, it, ix in terms:
        u = np.zeros(n); v = np.zeros(n); u[ix] += 1; u[i0] -= 1; v[it] += 1; v[i0] -= 1
        B += 0.5*w*(np.outer(u, v)+np.outer(v, u))
    S = np.array(list(allv.keys())); Sth = S.copy(); Sth[:, 0] = (-S[:, 0]) % Nt
    def slices(times): return np.array([(int(round(tt/a)) % Nt, x) for tt in times for x in range(Nx)])
    cut = slices([0.0, H]); win = slices([wl, wr]); winth = win.copy(); winth[:, 0] = (-win[:, 0]) % Nt
    def qform(src, Bm, data):  # matrix of E[phi_src^T Bm phi_src | phi_data] in data variables
        L = np.linalg.solve(C(data, data), C(src, data).T).T
        return L.T@Bm@L
    # forecasts
    Mc = qform(S, B, cut); Ccc = C(cut, cut); Y = Mc@Ccc; Dp = 2*np.trace(Y@Y)
    Kcut = 2 + 48*np.trace(Y@Y@Y@Y)/Dp**2
    # check theta-forecast equals forecast
    Mcth = qform(Sth, B, cut)
    sym_err = np.abs(Mcth - Mc).max()/np.abs(Mc).max()
    # S0 and theta S0 as quadratic forms on (win, winth)
    Mw = qform(S, B, win); Mwt = qform(Sth, B, winth)
    J = np.vstack([win, winth]); CJ = C(J, J); k = len(win)
    A1 = np.zeros((2*k, 2*k)); A1[:k, :k] = Mw
    B1 = np.zeros((2*k, 2*k)); B1[k:, k:] = Mwt
    AC, BC = A1@CJ, B1@CJ
    EA2 = 2*np.trace(AC@AC); EB2 = 2*np.trace(BC@BC); EAB = 2*np.trace(AC@BC)
    k22 = 8*(4*np.trace(AC@AC@BC@BC) + 2*np.trace(AC@BC@AC@BC))
    EA2B2 = k22 + EA2*EB2 + 2*EAB**2
    EA4 = 48*np.trace(AC@AC@AC@AC) + 3*EA2**2
    return dict(a=a, Kcut1=Kcut+1, RPJensenS0=EA2B2/Dp**2, JensenS0=EA4/Dp**2, sym_err=sym_err)

if __name__ == '__main__':
    for a in [1/4, 1/8, 1/12, 1/16]:
        r = run(a)
        print(' '.join(f'{k}={v:.5g}' for k, v in r.items()))
