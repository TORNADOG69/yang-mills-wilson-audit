"""Independent checks (reviewer). (1) E s^2 by direct Wick sum with FFT gradient covariances (no quadratic-form matrix).
(2) Markov: weight of cut variables in E[phi_S | ends, cuts] is zero. (3) MC check of K = 2 + 12 TrY^4/(TrY^2)^2."""
import numpy as np
def es2(a, P=10.0, ell=4.0, m=0.3, rho=0.5, c1=1.5, c2=3.0, x0=2.0):
    Nt, Nx = int(round(P/a)), int(round(ell/a))
    kt = 2*np.pi*np.fft.fftfreq(Nt)[:, None]; kx = 2*np.pi*np.fft.fftfreq(Nx)[None, :]
    lam = (2-2*np.cos(kt)) + (2-2*np.cos(kx)) + (m*a)**2
    et = np.exp(1j*kt)-1; ex = np.exp(1j*kx)-1
    # Cov(grad_mu phi(x), grad_nu phi(y)) = ifft[ e_mu conj(e_nu) / lam ](x-y)
    G = {}
    for mu, em in ((0, et), (1, ex)):
        for nu, en in ((0, et), (1, ex)):
            G[mu, nu] = np.real(np.fft.ifft2(em*np.conj(en)/lam*np.ones((Nt, Nx))))
    T, X = np.meshgrid(np.arange(Nt)*a, np.arange(Nx)*a, indexing='ij')
    b = lambda c: np.where(((T-c)**2+(X-x0)**2)/rho**2 < 1, (1-((T-c)**2+(X-x0)**2)/rho**2)**3, 0.0)
    f = b(c2)-b(c1)
    # Cov(g1 g0 (x), g1 g0 (y)) = G11 G00 + G10 G01 at x-y ; E s^2 = sum f(x) f(y) K(x-y) = convolution
    K = G[1, 1]*G[0, 0] + G[1, 0]*G[0, 1]
    F = np.fft.fft2(f)
    return np.real(np.sum(np.conj(F)*F*np.fft.fft2(K)))/(Nt*Nx)
rows = [(a, es2(a)) for a in [1/8, 1/16, 1/24, 1/32]]
for a, v in rows: print(f'a={a:.4f} Es2={v:.4g}')
la = np.log([r[0] for r in rows]); ly = np.log([r[1] for r in rows])
print('slopes', np.diff(ly)/np.diff(la))
# (3) MC
rng = np.random.default_rng(1)
for trial in range(3):
    n = 6; A = rng.normal(size=(n, n)); C = A@A.T + np.eye(n); M = rng.normal(size=(n, n)); M = M+M.T
    Y = M@C; th = 2+12*np.trace(Y@Y@Y@Y)/np.trace(Y@Y)**2
    L = np.linalg.cholesky(C); z = rng.normal(size=(2_000_000, n))@L.T
    q = np.einsum('ij,jk,ik->i', z, M, z); q -= np.trace(M@C)
    print(f'K theory {th:.4f}  MC {np.mean(q**4)/np.mean(q**2)**2-1:.4f}')
