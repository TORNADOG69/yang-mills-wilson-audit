# X51 task 1: free lattice Maxwell in d=4 (Feynman gauge; only gauge-invariant F enters).
# Insertion X = sum_x a^4 h(x) q(x), q = F10 F20 + F13 F23 (off-diagonal shear T_12, index 0 = time),
# h = mass-one radial bump of physical radius 1/4.  Lattice N_t x N^3, a = 1/N, L_s = 1, L_t = 4.
# Whitened kernel B = C^{1/2} F^* (h m) F C^{1/2}; zeta = e^{-lam TrB} det(1-2 lam B)^{-1/2}.
# Prints ||B||, ||h||_inf, Tr B, Tr B^2 (= Var X / 2), and the filtered separated two-point V_s = G(s)-2G(s+b)+G(s+2b),
# G(u) = Cov(X_shifted, X) at centre separation 2R+u (gap u between the slabs), and kappa = r^2 V_s with r = 1/(2||B||).
import numpy as np, sys, time
from scipy.sparse.linalg import LinearOperator, eigsh

def setup(N, Lt=4.0, Ls=1.0, R=0.25):
    a = 1.0 / N; Nt = int(round(Lt * N)); shape = (Nt, N, N, N)
    ks = [2 * np.pi * np.fft.fftfreq(n, d=a) for n in shape]
    K = np.meshgrid(*ks, indexing='ij')
    D = [(np.exp(1j * k * a) - 1) / a for k in K]                     # forward difference multipliers
    khat2 = sum(np.abs(d) ** 2 for d in D)
    csq = np.zeros(shape); m0 = khat2 > 1e-12; csq[m0] = 1 / np.sqrt(khat2[m0])   # C^{1/2}, zero mode dropped
    comps = [(1, 0), (2, 0), (1, 3), (2, 3)]
    # F_{mu nu} = D_mu A_nu - D_nu A_mu : c[alpha][nu]
    c = []
    for (mu, nu) in comps:
        row = [0] * 4; row[nu] = D[mu]; row[mu] = -D[nu]; c.append(row)
    x = [np.arange(n) * a for n in shape]
    X = np.meshgrid(*x, indexing='ij')
    ctr = [Lt / 2, Ls / 2, Ls / 2, Ls / 2]
    rr = np.sqrt(sum((X[i] - ctr[i]) ** 2 for i in range(4))) / R
    h = np.where(rr < 1, np.exp(-1 / np.clip(1 - rr ** 2, 1e-300, None)), 0.0)
    h /= h.sum() * a ** 4                                              # mass one
    m = np.zeros((4, 4)); m[0, 1] = m[1, 0] = m[2, 3] = m[3, 2] = 0.5
    return dict(a=a, shape=shape, c=c, csq=csq, khat2=khat2, h=h, m=m, Nt=Nt)

def matvec_factory(S):
    shape, c, csq, h, m = S['shape'], S['c'], S['csq'], S['h'], S['m']
    n = int(np.prod(shape))
    def mv(v):
        v = v.reshape((4,) + shape)
        vh = [np.fft.fftn(v[nu]) * csq for nu in range(4)]
        F = [np.real(np.fft.ifftn(sum(c[al][nu] * vh[nu] for nu in range(4) if not np.isscalar(c[al][nu])))) for al in range(4)]
        G = [h * sum(m[al, be] * F[be] for be in range(4)) for al in range(4)]
        Gh = [np.fft.fftn(g) for g in G]
        out = [np.real(np.fft.ifftn(csq * sum(np.conj(c[al][nu]) * Gh[al] for al in range(4) if not np.isscalar(c[al][nu])))) for nu in range(4)]
        return np.concatenate([o.ravel() for o in out])
    return LinearOperator((4 * n, 4 * n), matvec=mv, dtype=float)

def twopoint(S, s=0.25, b=0.25, R=0.25):
    a, shape, c, khat2, h, m = S['a'], S['shape'], S['c'], S['khat2'], S['h'], S['m']
    V = np.prod(shape) * a ** 4
    inv = np.zeros(shape); m0 = khat2 > 1e-12; inv[m0] = 1 / khat2[m0]
    # K_{al ga}(z) = E[F_al(x+z) F_ga(x)]
    Kz = {}
    for al in range(4):
        for ga in range(4):
            mult = sum(c[al][nu] * np.conj(c[ga][nu]) for nu in range(4) if not np.isscalar(c[al][nu]) and not np.isscalar(c[ga][nu]))
            Kz[al, ga] = np.real(np.fft.ifftn(mult * inv)) * np.prod(shape) / V   # (1/V) sum_k e^{ikz} ...
    P = np.zeros(shape)
    for al in range(4):
        for be in range(4):
            if m[al, be] == 0: continue
            for ga in range(4):
                for de in range(4):
                    if m[ga, de] == 0: continue
                    P += 2 * m[al, be] * m[ga, de] * Kz[al, ga] * Kz[be, de]
    hf = np.fft.fftn(h)
    Ah = np.real(np.fft.ifftn(np.conj(hf) * hf))      # Ah(w) = sum_y h(y+w) h(y)
    def G(sep):                                       # Cov(X shifted by sep in time, X)
        k = int(round(sep / a))
        return a ** 8 * np.sum(P * np.roll(Ah, k, axis=0))
    TrB = a ** 4 * np.sum(h * sum(m[al, be] * Kz[al, be][0, 0, 0, 0] for al in range(4) for be in range(4)))
    var = G(0.0)
    d = 2 * R
    Gs = [G(d + s), G(d + s + b), G(d + s + 2 * b)]
    Vs = Gs[0] - 2 * Gs[1] + Gs[2]
    return TrB, var, Gs, Vs

if __name__ == '__main__':
    for N in [int(t) for t in sys.argv[1:]] or [8, 12, 16]:
        t0 = time.time(); S = setup(N)
        Bop = matvec_factory(S)
        lmax = eigsh(Bop, k=1, which='LA', tol=1e-4, return_eigenvectors=False)[0]
        lmin = eigsh(Bop, k=1, which='SA', tol=1e-4, return_eigenvectors=False)[0]
        nB = max(abs(lmax), abs(lmin))
        TrB, var, Gs, Vs = twopoint(S)
        r = 1 / (2 * nB)
        print(f"N={N:3d} a={S['a']:.4f}: ||B||={nB:.4f} (eig {lmin:.4f},{lmax:.4f})  ||h||_inf={S['h'].max():.2f}  ||B||/||h||_inf={nB/S['h'].max():.4f}"
              f"  TrB={TrB:.4e}  TrB^2=VarX/2={var/2:.4e}  a^4*VarX={var*S['a']**4:.4e}  G={[f'{g:.4e}' for g in Gs]}  V_s={Vs:.4e}"
              f"  r^2 V_s={r*r*Vs:.4e}  r^2 G(s)={r*r*Gs[0]:.4e}  ({time.time()-t0:.0f}s)", flush=True)
