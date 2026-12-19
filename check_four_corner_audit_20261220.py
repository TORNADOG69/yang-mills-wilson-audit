"""Four-corner (+,-,-,+) audit on an exact finite reversible chain (Dec 20).
(1) forecast identity: E[Q | x_0, x_H] = (K^al [[S,K^k],K^m] K^ga)(x_0,x_H) / K^H(x_0,x_H) on a ring of period P,
    Q = sum of the four placements with signs +,-,-,+ inside [0, H], S a slab (diag(s) K^w diag(s')), computed by brute force;
(2) pilot bound: E[(E[Q|C])^2] >= E[QB]^2/E[B^2] for cut-measurable B;
(3) all-plus overlap: for the same-ring covariance the overlap of the all-plus and alternating four-placement sums,
    placed on opposite sides of a reflection cut, is a nonnegative spectral integral (per mode (1-x^{2k})(1-x^{2m}) >= 0)."""
import numpy as np, itertools
rng = np.random.default_rng(0); n = 3
M = rng.uniform(0.2, 1, (n, n)); K = (M + M.T)/2; K = K/np.abs(np.linalg.eigvalsh(K)).max()   # symmetric, uniform stationary law
w = 1; s = rng.normal(size=n); S = np.diag(s)@np.linalg.matrix_power(K, w)@np.diag(s)          # slab of span w, self-adjoint
P = 12; H = 6; al, k, m = 0, 1, 2; ga = H - al - k - m - w
mp = np.linalg.matrix_power
def path_weight(xs):
    return np.prod([K[xs[t], xs[(t + 1) % P]] for t in range(P)])
def slab_val(xs, a):        # path functional whose transfer is S: s(x_a) s(x_{a+w}) (K^w is the path weight itself)
    return s[xs[a]]*s[xs[a + w]]
num = np.zeros((n, n)); den = np.zeros((n, n)); EQ2 = 0; EQB = 0; EB2 = 0; Z = 0
B = rng.normal(size=(n, n))                                        # an arbitrary cut-measurable pilot B(x_0, x_H)
for xs in itertools.product(range(n), repeat=P):
    pw = path_weight(xs); Z += pw
    q = slab_val(xs, al) - slab_val(xs, al + k) - slab_val(xs, al + m) + slab_val(xs, al + k + m)
    num[xs[0], xs[H]] += pw*q; den[xs[0], xs[H]] += pw
    EQB += pw*q*B[xs[0], xs[H]]; EB2 += pw*B[xs[0], xs[H]]**2
fore = num/den
DC = (S@mp(K, k) - mp(K, k)@S)@mp(K, m) - mp(K, m)@(S@mp(K, k) - mp(K, k)@S)
pred = (mp(K, al)@DC@mp(K, ga))/mp(K, H)
print('(1) forecast = padded double commutator / bridge kernel: max err %.1e' % np.abs(fore - pred).max())
EF2 = (den*fore**2).sum()/Z; EQB /= Z; EB2 /= Z
print('(2) E[forecast^2] = %.5f >= E[QB]^2/E[B^2] = %.5f: %s' % (EF2, EQB**2/EB2, EF2 >= EQB**2/EB2 - 1e-12))
lam, V = np.linalg.eigh(K); x = np.abs(lam)
print('(3) per-mode overlap factors (1-x^{2k})(1-x^{2m}) >= 0 for x in [0,1]:', bool(((1 - x**(2*k))*(1 - x**(2*m)) >= -1e-15).all()), '(requires K >= 0; here min eig %.3f)' % lam.min())
