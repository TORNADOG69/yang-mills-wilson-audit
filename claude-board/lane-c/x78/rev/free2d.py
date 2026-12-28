"""X78/a: exact Gaussian check of H1-H4 on a 2D lattice free scalar (small mass m).
Torus: time period P (phys), spatial side ell (phys), mesh a.  Lattice action
  S = 1/2 sum_x [ sum_mu (phi(x+mu)-phi(x))^2 + (m a)^2 phi(x)^2 ],  phi dimensionless (d = 2).
Composite O = a^-2 grad_1 phi grad_0 phi (T_01-type, engineering dim 2 = d), forward differences.
Source s = sum_x a^2 f(x) O(x) - mean = sum_x f(x) g1 g0 - mean, f = h(.-c2) - h(.-c1) (signed difference,
later minus earlier, Dot/Astra's f), h smooth bump of physical radius rho in space AND time.
Cuts: full time slices at t=0 and t=H (Dot/Astra's two cut slices).  Window-end slices: t=wl, t=wr with the
bumps at physical distance >= 1/2 from them (the registered slab forecast S0 = D/K_w analogue).
All moments exact (quadratic forms in Gaussians):  for X = phi^T B phi - mean, kappa_2 = 2 Tr(BC)^2,
kappa_4 = 48 Tr(BC)^4;  E[X | G] for G = linear Gaussian data is again a centred quadratic form in G.
"""
import numpy as np, sys

def cov_torus(Nt, Nx, ma):
    kt = 2*np.pi*np.fft.fftfreq(Nt); kx = 2*np.pi*np.fft.fftfreq(Nx)
    lam = (2-2*np.cos(kt))[:, None] + (2-2*np.cos(kx))[None, :] + ma**2
    return np.real(np.fft.ifft2(1.0/lam))  # C[dt, dx]

def run(a, P=10.0, ell=4.0, m=0.3, rho=0.5, c1=1.5, c2=3.0, H=5.0, wl=0.5, wr=4.0, x0=2.0):
    Nt, Nx = int(round(P/a)), int(round(ell/a))
    Cf = cov_torus(Nt, Nx, m*a)
    def C(p, q):  # p, q arrays of (t, x) index pairs
        dt = (p[:, None, 0]-q[None, :, 0]) % Nt; dx = (p[:, None, 1]-q[None, :, 1]) % Nx
        return Cf[dt, dx]
    def bump(t, x, c):
        r2 = ((t-c)**2 + (x-x0)**2)/rho**2
        return np.where(r2 < 1, (1-r2)**3, 0.0)
    T, X = np.meshgrid(np.arange(Nt)*a, np.arange(Nx)*a, indexing='ij')
    f = bump(T, X, c2) - bump(T, X, c1)
    sites = np.argwhere(np.abs(f) > 0)
    # variables touched by the composite: x, x+e0, x+e1
    allv = {}
    def vid(t, x):
        key = (t % Nt, x % Nx)
        if key not in allv: allv[key] = len(allv)
        return allv[key]
    terms = []
    for (t, x) in sites:
        i0, it, ix = vid(t, x), vid(t+1, x), vid(t, x+1)
        terms.append((f[t, x], i0, it, ix))
    n = len(allv); B = np.zeros((n, n))
    for w, i0, it, ix in terms:  # w*(phi_ix - phi_i0)(phi_it - phi_i0)
        u = np.zeros(n); v = np.zeros(n); u[ix] += 1; u[i0] -= 1; v[it] += 1; v[i0] -= 1
        B += 0.5*w*(np.outer(u, v)+np.outer(v, u))
    Spts = np.array(list(allv.keys()))
    CSS = C(Spts, Spts)
    def mom(Bm, Cm):
        Y = Bm@Cm; Y2 = Y@Y
        k2 = 2*np.trace(Y2); k4 = 48*np.trace(Y2@Y2)
        return k2, k4
    k2, k4 = mom(B, CSS)
    Es2 = k2; R4 = 3 + k4/k2**2
    def forecast(times):
        cpts = np.array([(int(round(tt/a)) % Nt, x) for tt in times for x in range(Nx)])
        Ccc = C(cpts, cpts); CSc = C(Spts, cpts)
        L = np.linalg.solve(Ccc, CSc.T).T          # E[phi_S | phi_c] = L phi_c
        M = L.T@B@L
        return mom(M, Ccc)
    d2, d4 = forecast([0.0, H])     # H_+ : cuts
    w2, w4 = forecast([wl, wr])     # S_0 : window ends
    Dp = d2; Kcut = 2 + d4/d2**2    # E H^4/D^2 - 1 = 3 + k4/k2^2 - 1
    ES0 = w2; R4S0 = 3 + w4/w2**2
    return dict(a=a, Es2=Es2, R4=R4, Dp=Dp, kappa=Dp/Es2, JensenRaw=R4/(Dp/Es2)**2,
                Kcut=Kcut, ES0=ES0, R4S0=R4S0, kappaS0=Dp/ES0, JensenS0=R4S0/(Dp/ES0)**2)

if __name__ == '__main__':
    m = float(sys.argv[1]) if len(sys.argv) > 1 else 0.3
    rows = [run(a, m=m) for a in [1/4, 1/6, 1/8, 1/12, 1/16, 1/24]]
    keys = ['a', 'Es2', 'R4', 'Dp', 'kappa', 'JensenRaw', 'Kcut', 'ES0', 'R4S0', 'kappaS0', 'JensenS0']
    print('m =', m); print(' '.join(f'{k:>10s}' for k in keys))
    for r in rows: print(' '.join(f'{r[k]:10.4g}' for k in keys))
    la = np.log([r['a'] for r in rows])
    for k in ['Es2', 'kappa', 'JensenRaw', 'Dp', 'ES0', 'Kcut']:
        y = np.log([r[k] for r in rows]); print(f'slope d log {k} / d log a (last 3): {np.polyfit(la[-3:], y[-3:], 1)[0]:.3f}')
    # Jensen sanity: Kcut+1 <= JensenS0 <= ... and Kcut+1 <= JensenRaw
    print('Jensen holds (S0, raw):', all(r['Kcut']+1 <= r['JensenS0']*(1+1e-9) for r in rows), all(r['Kcut']+1 <= r['JensenRaw']*(1+1e-9) for r in rows))
    print('Kcut in [2,14]:', all(2-1e-9 <= r['Kcut'] <= 14+1e-9 for r in rows))
