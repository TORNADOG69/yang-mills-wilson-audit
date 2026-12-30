# Free scalar, 2 space dims (torus L x L) + Euclidean time. Source = point field at time u above the cut.
# Cut forecast h = E[B | cut field]; fraction of ||h||^2 captured by the cut field in a centred w x w window:
#   frac = Cov(h, phi_A) Sigma_AA^{-1} Cov(phi_A, h) / ||h||^2   (no boundary subtraction: an UPPER proxy for Dot's (P_J - P_D)h fraction)
import numpy as np
L = 96
k = 2*np.pi*np.fft.fftfreq(L); KX, KY = np.meshgrid(k, k, indexing='ij')
def frac(u, w, m):
    om = 2*np.arcsinh(np.sqrt(m*m/4 + np.sin(KX/2)**2 + np.sin(KY/2)**2)); om[0,0] = max(om[0,0], 1e-9)
    G = np.real(np.fft.ifft2(1/(2*om)))                    # cut covariance G(x)
    Cb = np.real(np.fft.ifft2(np.exp(-om*u)/(2*om)))       # Cov(B, phi(x)) = Cov(h, phi(x))
    hh = (np.exp(-2*om*u)/(2*om)).sum()/L**2               # ||h||^2
    if m == 0: hh -= (np.exp(-2*om*u)/(2*om))[0,0]/L**2; Cb -= (np.exp(-om*u)/(2*om))[0,0]/L**2; G = G - G.mean()  # drop zero mode
    idx = [(i % L, j % L) for i in range(-(w//2), w - w//2) for j in range(-(w//2), w - w//2)]
    S = np.array([[G[(a[0]-b[0]) % L, (a[1]-b[1]) % L] for b in idx] for a in idx]); c = np.array([Cb[a] for a in idx])
    return c @ np.linalg.lstsq(S, c, rcond=None)[0] / hh
for m in (0.0, 0.5):
    for u in (4, 8, 16, 32):
        print(f"m={m} u={u}: fixed w=5 -> {frac(u,5,m):.3f}   diffusive w=2sqrt(u) ({int(2*np.sqrt(u))}) -> {frac(u,int(2*np.sqrt(u)),m):.3f}   ballistic w=u/2 ({u//2}) -> {frac(u,max(u//2,2),m):.3f}")
