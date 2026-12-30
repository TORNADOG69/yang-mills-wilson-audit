# Check E_mu[X^2 S] = E_mu[(X S)^2] for mu ∝ e^{-S} dHaar on SU(2)^n, X a left-invariant (Haar-divergence-free) field.
# Model: a 2x2 plaquette patch on an open 2D lattice (4 plaquettes, 12 links), Wilson S = beta*sum_p (1 - tr U_p / 2).
# Haar samples plus self-normalised importance weights; derivatives by central differences along a chosen fixed direction.
import numpy as np
rng = np.random.default_rng(1)
s0 = np.array([[1,0],[0,1]], complex); s = [np.array([[0,1],[1,0]],complex), np.array([[0,-1j],[1j,0]]), np.array([[1,0],[0,-1]],complex)]
def haar(n):
    q = rng.normal(size=(n,4)); q /= np.linalg.norm(q, axis=1, keepdims=True)
    return np.einsum('ni,ijk->njk', q, np.stack([s0, 1j*s[0], 1j*s[1], 1j*s[2]]))
def expm(c):  # exp(i c.sigma/2) with c a 3-vector; -> SU(2)
    th = np.linalg.norm(c); n = c/th if th > 0 else np.zeros(3)
    return np.cos(th/2)*s0 + 1j*np.sin(th/2)*sum(n[i]*s[i] for i in range(3))
# links: horizontal h[x][y] for x=0,1 y=0..2 ; vertical v[x][y] for x=0..2 y=0,1  -> 6 + 6 = 12 links
def action(L, beta):
    h, v = L[:6].reshape(2,3,*L.shape[1:]), L[6:].reshape(3,2,*L.shape[1:])
    S = 0
    for x in range(2):
        for y in range(2):
            P = h[x,y] @ v[x+1,y] @ np.conj(np.swapaxes(h[x,y+1],-1,-2)) @ np.conj(np.swapaxes(v[x,y],-1,-2))
            S = S + beta*(1 - np.real(np.trace(P, axis1=-2, axis2=-1))/2)
    return S
def run(beta, N=400000, eps=1e-3):
    L = np.stack([haar(N) for _ in range(12)])          # shape 12,N,2,2
    w = np.exp(-action(L, beta)); w /= w.sum()
    dirs = rng.normal(size=(12,3))                       # a fixed constant-coefficient direction on all links (incl. the NO-type 'magnetic' combination)
    def shifted(t):
        return np.stack([np.einsum('jk,nkl->njl', expm(t*dirs[e]), L[e]) for e in range(12)])
    Sp, S0, Sm = action(shifted(eps), beta), action(L, beta), action(shifted(-eps), beta)
    d1 = (Sp - Sm)/(2*eps); d2 = (Sp - 2*S0 + Sm)/eps**2
    return (w*d2).sum(), (w*d1**2).sum()
for beta in (1.0, 2.4, 4.0):
    a, b = run(beta); print(f"beta {beta}: E[X^2 S] = {a:.4f}   E[(X S)^2] = {b:.4f}   rel diff {(a-b)/b:+.3f}")
