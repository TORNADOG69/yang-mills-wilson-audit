"""Noncompact U(1) (Gaussian, = beta->inf limit of Villain spin waves) on an isotropic N^4 torus
(side = period = N, fixed mesh).  Exact Wick evaluation of the #64-type reading for the lattice
shear source T(x) = f10 f20 + f13 f23, f = clover field strength at site x, smeared by lattice bump h.
B(t) = sum_{x,y} h(x) h(y) <T(x) T(y+t e0)>,  F(t) = B(t-b)+B(t+b)-2B(t) (same period).
usage: python3 -I ab_lattice.py N [hrad]
"""
import sys, numpy as np
N = int(sys.argv[1]); hrad = float(sys.argv[2]) if len(sys.argv) > 2 else 0.0
k1 = 2*np.pi*np.fft.fftfreq(N)
K = np.meshgrid(k1, k1, k1, k1, indexing='ij')
E = [np.exp(1j*k) for k in K]
Kf = [e - 1 for e in E]                      # forward difference symbol
K2 = sum(np.abs(k)**2 for k in Kf); K2[0, 0, 0, 0] = 1.0
cl = [(1 + np.conj(e))/2 for e in E]        # clover average over the two plaquette offsets in direction mu
labels = [(1, 0), (2, 0), (1, 3), (2, 3)]
def d(a, b): return 1.0 if a == b else 0.0
def Fsym(m, n):   # symbol of clover F_mn at site acting on A (Feynman gauge <A A> = delta/|K|^2)
    return [(d(n, s)*Kf[m] - d(m, s)*Kf[n])*cl[m]*cl[n] for s in range(4)]
S = {lab: Fsym(*lab) for lab in labels}
G = {}
for i, a in enumerate(labels):
    for j, b in enumerate(labels):
        if j < i: continue
        ghat = sum(S[a][s]*np.conj(S[b][s]) for s in range(4))/K2
        ghat[0, 0, 0, 0] = 0
        g = np.fft.ifftn(ghat)                 # <f_a(x) f_b(0)> with V^-1 normalisation
        assert np.max(np.abs(g.imag)) < 1e-12 * np.max(np.abs(g.real)) + 1e-15
        G[(a, b)] = g.real
        if a != b: G[(b, a)] = None
def Gx(a, b):
    if G.get((a, b)) is not None: return G[(a, b)]
    return np.roll(np.flip(G[(b, a)], axis=(0, 1, 2, 3)), 1, axis=(0, 1, 2, 3))  # G_ab(x)=G_ba(-x)
mean = Gx((1, 0), (2, 0))[0, 0, 0, 0] + Gx((1, 3), (2, 3))[0, 0, 0, 0]
pairs = [((1, 0), (2, 0)), ((1, 3), (2, 3))]
W = np.zeros((N,)*4)
for (a, b) in pairs:
    for (c, e) in pairs:
        W += Gx(a, c)*Gx(b, e) + Gx(a, e)*Gx(b, c)     # <T(x)T(0)>_c ... indices: x-dependence G(x-0)
# smear: g = h * h (autocorrelation), B(t) = sum_z g(z) W(z + t e0)
x1 = np.minimum(np.arange(N), N - np.arange(N))
X = np.meshgrid(x1, x1, x1, x1, indexing='ij')
r2 = sum(x**2 for x in X)
h = np.where(r2 <= hrad**2, (1 - r2/(hrad**2 + 1))**3, 0.0); h /= h.sum()
g = np.fft.ifftn(np.abs(np.fft.fftn(h))**2).real
Ws = np.fft.ifftn(np.fft.fftn(g)*np.fft.fftn(W)).real
B = Ws[:, 0, 0, 0]
supp = int(np.ceil(2*hrad)) + 2       # readings with time-separated supports
print("N=%d hrad=%.1f  <T> = %.2e  B(sym err) = %.1e" % (N, hrad, mean, np.max(np.abs(B - np.roll(B[::-1], 1)))))
H = N//2
for b in (1, 2):
    ts = range(supp + b, H + 1)
    if H - b < supp + b: continue
    F = {t: B[t-b] + B[t+b] - 2*B[t] for t in ts}
    pos = all(F[t] > 0 for t in ts)
    lc = all(F[t]**2 <= F[t-1]*F[t+1]*(1+1e-12) for t in ts if t-1 in F and t+1 in F)
    late = F[H]/F[H-b]
    print("  b=%d  Lemma-MP quantity F(H)/B(H) = %.6f" % (b, F[H]/B[H]))
    fixed = {u: F[u+b]/F[u] for u in (supp+b, supp+b+2*b, supp+b+4*b) if u+b <= H}
    print("  b=%d F>0:%s logconvex:%s  latest pre-midpoint ratio F(H)/F(H-b)=%.6f   fixed-u ratios %s" %
          (b, pos, lc, late, {u: round(v, 6) for u, v in fixed.items()}))
print("  t^8 B(t)/B(t0)*t0^8 (power-law check):", [round(B[t]*t**8/(B[supp]*supp**8), 4) for t in range(supp, H+1, max(1, H//6))])
