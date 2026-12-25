# NON-RIGOROUS sanity estimate (M137) of the normalized 3D SU(2) Wilson partition function z3(1, 2^3)
# (periodic 2x2x2, 24 links, 24 plaquettes, each face weight exp(b cos theta)/c0(b), c0(b)=2 I1(b)/b).
# d/db log z3(b) = sum_p ( <cos theta_p>_b - r1(b) ),  r1 = I2/I1  (since c0'/c0 = r1).
# Heat-bath Monte Carlo, many parallel chains, Simpson rule in b.  Gives an estimate with a statistical error bar only.
import numpy as np, mpmath as mp, sys
rng = np.random.default_rng(12345)
NCH = int(sys.argv[1]) if len(sys.argv) > 1 else 4000
NSW = int(sys.argv[2]) if len(sys.argv) > 2 else 1500
NTH = 100
sites = [(x, y, z) for x in range(2) for y in range(2) for z in range(2)]
sidx = {s: i for i, s in enumerate(sites)}
def sh(s, mu): t = list(s); t[mu] = (t[mu] + 1) % 2; return sidx[tuple(t)]
def qmul(a, b):
    a0, a1, a2, a3 = a[..., 0], a[..., 1], a[..., 2], a[..., 3]
    b0, b1, b2, b3 = b[..., 0], b[..., 1], b[..., 2], b[..., 3]
    return np.stack([a0*b0 - a1*b1 - a2*b2 - a3*b3,
                     a0*b1 + a1*b0 + a2*b3 - a3*b2,
                     a0*b2 - a1*b3 + a2*b0 + a3*b1,
                     a0*b3 + a1*b2 - a2*b1 + a3*b0], axis=-1)
def qconj(a): return a * np.array([1, -1, -1, -1])
plaqs = []  # (link list with orientation)
for s in sites:
    i = sidx[s]
    for mu in range(3):
        for nu in range(mu + 1, 3):
            plaqs.append([(i, mu, 1), (sh(sites[i], mu), nu, 1), (sh(sites[i], nu), mu, -1), (i, nu, -1)])
assert len(plaqs) == 24
# for each link, the 4 plaquettes containing it, written as U_link * staple (staple = remaining 3 links in cyclic order)
link_staples = {}
for P in plaqs:
    for k, (i, mu, o) in enumerate(P):
        rest = P[k + 1:] + P[:k]
        link_staples.setdefault((i, mu), []).append((o, rest))
assert all(len(v) == 4 for v in link_staples.values()) and len(link_staples) == 24
def get(U, i, mu, o):
    q = U[:, i, mu]; return q if o == 1 else qconj(q)
def staple_sum(U, i, mu):
    # returns A such that sum_p cos theta_p (over p containing link) = a0 of (U_link * A), handling orientation
    A = np.zeros((U.shape[0], 4))
    for o, rest in link_staples[(i, mu)]:
        q = np.zeros((U.shape[0], 4)); q[:, 0] = 1
        for (j, nu, oo) in rest: q = qmul(q, get(U, j, nu, oo))
        # plaquette = (U^o) * q ; cos = a0. if o=-1: a0(U^dag q) = a0(q^dag U) ... use a0(X)=a0(X^dag): a0(U^dag q)=a0(q^dag U)=a0(U q^dag)
        A += q if o == 1 else qconj(q)
    return A
def sample_w0(a):
    # density prop. to sqrt(1-w^2) exp(a w) on [-1,1]
    n = a.shape[0]; out = np.empty(n); todo = np.arange(n)
    while todo.size:
        aa = a[todo]; u = rng.random(todo.size)
        w = 1 + np.log(u + (1 - u) * np.exp(-2 * aa)) / aa   # inverse cdf of exp(a w)
        acc = rng.random(todo.size) < np.sqrt(np.clip(1 - w * w, 0, None))
        out[todo[acc]] = w[acc]; todo = todo[~acc]
    return out
def heatbath(U, b):
    for (i, mu) in link_staples:
        A = staple_sum(U, i, mu)
        k = np.linalg.norm(A, axis=1); V = A / k[:, None]
        w0 = sample_w0(b * k)
        # random direction for vector part
        v = rng.normal(size=(U.shape[0], 3)); v /= np.linalg.norm(v, axis=1)[:, None]
        W = np.concatenate([w0[:, None], np.sqrt(np.clip(1 - w0 ** 2, 0, None))[:, None] * v], axis=1)
        # want U*V' with a0 = w0 where V' = A/k ; U = W * V'^dag  (a0(U V') = a0(W))
        U[:, i, mu] = qmul(W, qconj(V))
def mean_cos(U):
    tot = np.zeros(U.shape[0])
    for P in plaqs:
        q = np.zeros((U.shape[0], 4)); q[:, 0] = 1
        for (j, nu, o) in P: q = qmul(q, get(U, j, nu, o))
        tot += q[:, 0]
    return tot  # sum over 24 plaquettes
bs = np.linspace(0, 1, 11)
vals, errs = [], []
for b in bs:
    if b == 0: vals.append(0.0); errs.append(0.0); continue
    U = rng.normal(size=(NCH, 8, 3, 4)); U /= np.linalg.norm(U, axis=-1)[..., None]
    for _ in range(NTH): heatbath(U, b)
    meas = []
    for _ in range(NSW):
        heatbath(U, b); meas.append(mean_cos(U))
    meas = np.array(meas)  # (NSW, NCH)
    chain_means = meas.mean(axis=0)
    r1 = float(mp.besseli(2, b) / mp.besseli(1, b))
    vals.append(chain_means.mean() - 24 * r1); errs.append(chain_means.std(ddof=1) / np.sqrt(NCH))
    print(f"b={b:.1f}  sum_p <cos> - 24 r1 = {vals[-1]:.6f} +- {errs[-1]:.6f}", flush=True)
h = bs[1] - bs[0]
wts = np.array([1, 4, 2, 4, 2, 4, 2, 4, 2, 4, 1]) * h / 3
logz = float(np.dot(wts, vals)); err = float(np.sqrt(np.dot(wts ** 2, np.array(errs) ** 2)))
print(f"log z3(1,2^3) ~ {logz:.5f} +- {err:.5f} (stat, 1 sigma) ; z3 ~ {np.exp(logz):.5f}")
print("Dot's rigorous upper bound claim: 1.065142317390  (log = %.5f)" % np.log(1.065142317390))
