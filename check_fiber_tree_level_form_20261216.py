#!/usr/bin/env python3
"""Checker for Fiber-Tree-Level-Form-2026-12-16.md: the tree-level (quadratic) output action of one comb block-spin step.
1. Lemma S (proved): curl_c x = L F with L = (1/16)(1,2,1)x(1,2,1) in-plane x 1 on the 2x2 transverse block; L A = 0 and
   L JQ = C exactly on random momenta; Schur row/column sums 4 and 1/4, so ||L|| <= 1 and Q_1 >= W.
2. Lemma U (proved): comb lift. Exact quaternion check that every fine plaquette of the lift is 1 or a coarse plaquette, 4
   fine copies per coarse plaquette, so min fiber action <= 4 W_coarse(V) for every V. Quadratic: Q_1 <= 4 W.
3. Checked: spectrum of Q_1/W on 20000 random momenta is inside [1, 4]; the alias recursion reproduces Q_1 = T^* T.
4. Checked: iterates Q_n (n = 2, 3, 4) by the alias recursion: Q_n >= W holds, Q_n/W at test momenta.
5. Checked: exact quaternion action on 2^4 blocks, Newton minimizer at a random coarse field: S_min / W_coarse in [1, 4]
   and equal to the quadratic prediction |T x|^2 / |C x|^2.
Run: python3 check_fiber_tree_level_form_20261216.py   (numpy/scipy, about 3 minutes)."""
import sys, os, time, itertools
import numpy as np, scipy.sparse.linalg as sla
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_fiber_background_large_field_20261216 as BL
import check_fiber_background_minimizer_20261216 as M
import check_flat_harmonic_parity_20261213 as F
FAIL = []
def report(ok, msg):
    print(("PASS " if ok else "FAIL ") + msg, flush=True)
    if not ok: FAIL.append(msg)
PL = list(itertools.combinations(range(4), 2))
E4 = np.eye(4, dtype=int)

# ---------- kernels ----------
def coarse_curl_kernel():
    CK = {}
    def add(t, r, c, v): CK.setdefault(t, np.zeros((6, 4)))[r, c] += v
    z = (0, 0, 0, 0); neg = lambda m: tuple(-x for x in E4[m])
    for r, (m, n) in enumerate(PL):
        add(z, r, m, 1); add(neg(m), r, n, 1); add(neg(n), r, m, -1); add(z, r, n, -1)
    return CK
def stokes_kernel(s):
    blk = lambda x: tuple(c//2 for c in x)
    pkeys = sorted({(tuple(c % 2 for c in x), m, nu) for (x, m, nu) in s.prow}); pidx = {k: j for j, k in enumerate(pkeys)}
    LK = {}; w = [1, 2, 1]
    for r, (m, n) in enumerate(PL):
        tr = [i for i in range(4) if i not in (m, n)]
        for am, an, t0, t1 in itertools.product(range(3), range(3), range(2), range(2)):
            a = [0]*4; a[m] = am; a[n] = an; a[tr[0]] = t0; a[tr[1]] = t1
            b = tuple(ai//2 for ai in a); pos = tuple(ai % 2 for ai in a)
            LK.setdefault(b, np.zeros((6, 96)))[r, pidx[(pos, m, n)]] += w[am]*w[an]/16
    return LK
def symb(K, k, sign=-1): return sum(v*np.exp(sign*1j*np.dot(k, t)) for t, v in K.items())
def symV(K, ks):
    T = np.array(list(K.keys())); V = np.array(list(K.values()))
    return np.einsum('kt,tab->kab', np.exp(-1j*ks@T.T), V)
def herm(X): return np.conj(np.swapaxes(X, -1, -2))
def ratio_eigs(q, w):
    ew, V = np.linalg.eigh(w); R = V[..., :, 1:]
    qr = herm(R)@q@R; wr = herm(R)@w@R; Li = np.linalg.inv(np.linalg.cholesky(wr))
    return np.linalg.eigvalsh(Li@qr@herm(Li))

# ---------- alias recursion ----------
def comb(Y, r):
    out = []; x = np.array(Y)
    for i in range(4):
        if r[i]: out.append((tuple(x), i)); x = x + E4[i]
    return out
BS = {m: {} for m in range(4)}
for m in range(4):
    Y = np.zeros(4, int)
    for r in itertools.product(range(2), repeat=4):
        x = Y + np.array(r); Y2 = Y + 2*E4[m]
        path = [(l, 1) for l in comb(Y, r)] + [((tuple(x), m), 1), ((tuple(x + E4[m]), m), 1)] + [(l, -1) for l in reversed(comb(Y2, r))]
        for (d, i), sg in path: BS[m][(d, i)] = BS[m].get((d, i), 0) + sg/16
TERMS = [(m, i, np.array(d), c) for m in range(4) for (d, i), c in BS[m].items()]
TD = np.array([t[2] for t in TERMS]); TC = np.array([t[3] for t in TERMS])
EPSL = np.array(list(itertools.product(range(2), repeat=4)))
def betaV(q):
    ph = np.exp(1j*q@TD.T)*TC; B = np.zeros(q.shape[:-1] + (4, 4), complex)
    for t, (m, i, _, _) in enumerate(TERMS): B[..., m, i] += ph[..., t]
    return B
def WV(k):
    g = np.exp(1j*k) - 1; C = np.zeros(k.shape[:-1] + (6, 4), complex)
    for r, (m, n) in enumerate(PL): C[..., r, m] = -g[..., n]; C[..., r, n] = g[..., m]
    return herm(C)@C
def gproj(g):
    gn = g/np.linalg.norm(g, axis=-1, keepdims=True); G = gn[..., :, None]*np.conj(gn)[..., None, :]
    return np.eye(4) - G, G
def QV(k, n):
    """tree-level form after n steps: Q_{n+1}(x) = min over fine fields with block spin x of Q_n; exact gauge projections"""
    if n == 0: return WV(k)
    q = (k[..., None, :] + 2*np.pi*EPSL)/2
    Qf = QV(q, n - 1); _, Gf = gproj(np.exp(1j*q) - 1); Qp = np.linalg.inv(Qf + Gf) - Gf
    B = betaV(q); S = (B@Qp@herm(B)).sum(-3)
    P, G = gproj(np.exp(1j*k) - 1)
    return 16*(np.linalg.inv(P@S@P + G) - G)

def line1(s, AK, QK, CK, LK):
    rng = np.random.default_rng(1); err = 0; nrm = 0
    for _ in range(200):
        k = rng.uniform(-np.pi, np.pi, 4); L = symb(LK, k, +1)
        err = max(err, np.abs(L@symb(AK, k)).max(), np.abs(L@symb(QK, k) - symb(CK, k)).max()); nrm = max(nrm, np.linalg.norm(L, 2))
    rows = sum(np.abs(v).sum(1) for v in LK.values()).max(); cols = sum(np.abs(v).sum(0) for v in LK.values()).max()
    report(err < 1e-12 and abs(rows*cols - 1) < 1e-12 and nrm <= 1 + 1e-12,
           f"Lemma S: L A = 0 and L JQ = C to {err:.0e} on 200 random momenta; Schur row sum {rows:g}, column sum {cols:g}, "
           f"so ||L|| <= 1 (largest ||L(k)|| seen {nrm:.4f}); hence Q_1 >= W")
def line2():
    rng = np.random.default_rng(5); n = 3; N = 2*n
    qm = M.qmulv; CONJ = M.CONJ
    worst = 0; count = 0
    for trial in range(2):
        V = rng.normal(size=(n,)*4 + (4, 4)); V /= np.linalg.norm(V, axis=-1, keepdims=True)
        one = np.array([1., 0, 0, 0])
        def B(x, i): return V[tuple(c//2 for c in x) + (i,)] if x[i] % 2 else one
        for x in itertools.product(range(N), repeat=4):
            for i, j in PL:
                xi = tuple((x[k] + E4[i][k]) % N for k in range(4)); xj = tuple((x[k] + E4[j][k]) % N for k in range(4))
                P = qm(qm(qm(B(x, i), B(xi, j)), B(xj, i)*CONJ), B(x, j)*CONJ).real
                if x[i] % 2 and x[j] % 2:
                    b = tuple(c//2 for c in x); bi = tuple((b[k] + E4[i][k]) % n for k in range(4)); bj = tuple((b[k] + E4[j][k]) % n for k in range(4))
                    Q = qm(qm(qm(V[b + (i,)], V[bi + (j,)]), V[bj + (i,)]*CONJ), V[b + (j,)]*CONJ).real; count += 1
                else: Q = one
                worst = max(worst, np.abs(P - Q).max())
    ncoarse = 2*n**4*6
    report(worst < 1e-12 and count == 4*ncoarse,
           f"Lemma U: comb lift of random coarse SU(2) fields on a side-3 torus: every fine plaquette is 1 or its coarse plaquette "
           f"(worst {worst:.0e}); {count} nontrivial = 4 per coarse plaquette. So min fiber action <= 4 W_coarse(V) for every V")
def line3(AK, QK, CK):
    rng = np.random.default_rng(0); ks = rng.uniform(-np.pi, np.pi, (20000, 4)); lo, hi, dmax = [], [], 0
    for c in np.array_split(np.arange(len(ks)), 40):
        k = ks[c]; A = symV(AK, k); J = symV(QK, k); C = symV(CK, k)
        T = J - A@np.linalg.solve(herm(A)@A, herm(A)@J); q = herm(T)@T; w = herm(C)@C
        ev = ratio_eigs(q, w); lo.append(ev[:, 0]); hi.append(ev[:, -1])
        if c[0] == 0: dmax = np.abs(QV(k[:200], 1) - q[:200]).max()/np.abs(q[:200]).max()
    lo = np.concatenate(lo); hi = np.concatenate(hi)
    k0 = np.array([[1e-2, 0, 0, 0], [0, np.pi, np.pi, 0]]); e0 = ratio_eigs(QV(k0, 1), WV(k0))
    report(lo.min() >= 1 - 1e-9 and hi.max() <= 4 + 1e-9 and dmax < 1e-8,
           f"spectrum of Q_1/W on 20000 random momenta: [{lo.min():.5f}, {hi.max():.5f}] inside [1, 4]; at k = (0.01,0,0,0) "
           f"{e0[0, 0]:.6f}, at (0,pi,pi,0) top {e0[1, -1]:.4f}; alias recursion = T^* T to {dmax:.0e}")
def line4():
    rng = np.random.default_rng(2); out = []; ok = True
    kt = np.array([[1e-2, 0, 0, 0], [np.pi, 0, 0, 0], [0, np.pi, np.pi, 0], [np.pi]*4])
    for n in (2, 3, 4):
        if n < 4:
            k = rng.uniform(-np.pi, np.pi, ({2: 2000, 3: 200}[n], 4))
            ev = np.concatenate([ratio_eigs(QV(kk, n), WV(kk)) for kk in np.array_split(k, max(1, len(k)//100))]); ok &= ev.min() >= 1 - 1e-9
            rs = f"random min {ev.min():.4f} max {ev.max():.3f}"
        else: rs = ""
        e = ratio_eigs(QV(kt, n), WV(kt)); ok &= e.min() >= 1 - 1e-9
        out.append(f"n={n}: {rs}; tops at (0.01,0,0,0), (pi,0,0,0), (0,pi,pi,0), (pi,pi,pi,pi): " + ", ".join(f"{x:.4f}" for x in e[:, -1]))
    report(ok, "iterates Q_n >= W (induction from Lemma S): " + " | ".join(out))
def line5(s4, CK):
    v = M.Vec(4); H, _ = F.build(4, 0.0, sparse_out=True); lu = sla.splu(H.tocsc())
    eid = {e: i for i, e in enumerate(v.edges)}; L = 4
    def coarseW(X):
        V = M.qexpv(X[None])[0]; tot = 0
        add = lambda y, d: tuple((c + (2 if i == d else 0)) % L for i, c in enumerate(y))
        for (Y, m) in v.edges:
            for n in range(m + 1, 4):
                p = M.qmulv(M.qmulv(M.qmulv(V[eid[(Y, m)]], V[eid[(add(Y, m), n)]]), V[eid[(add(Y, n), m)]]*M.CONJ), V[eid[(Y, n)]]*M.CONJ)
                tot += 1 - p[0].real
        return tot
    A, JQ = s4.A, s4.JQ; lus = sla.splu((A.T@A).tocsc())
    # coarse curl on the 2^4-block torus in v.edges order
    rng = np.random.default_rng(11); X = 1e-3*rng.normal(size=(len(v.edges), 3)); a = np.zeros((v.nf, 3))
    for _ in range(8):
        g = v.grad(a, X); a = a - lu.solve(g).reshape(-1, 3)
        if np.abs(g).max() < 1e-15: break
    S = v.action(a[None].astype(complex), X[None])[0].real; W = coarseW(X)
    # quadratic prediction: |T x|^2/2 summed over fine plaquettes, x in s4 edge order (same (Y,m) keys)
    sid = {e: i for i, e in enumerate(s4.edges)}; Xs = np.zeros((len(s4.edges), 3))
    for e, i in eid.items(): Xs[sid[e]] = X[i]
    Tx = np.stack([JQ@Xs[:, c] - A@lus.solve(A.T@(JQ@Xs[:, c])) for c in range(3)], 1)
    Sq = 0.5*(Tx**2).sum()
    report(1 <= S/W <= 4 and abs(S/Sq - 1) < 1e-2,
           f"exact quaternion action on 2^4 blocks, random coarse field 1e-3: Newton residual {np.abs(g).max():.0e}; "
           f"S_min / W_coarse = {S/W:.4f} (inside [1, 4]); S_min / quadratic prediction = {S/Sq:.5f}")
def main():
    t0 = time.time()
    s8 = BL.RS(8); AK, QK, _, _ = BL.kernels(s8); CK = coarse_curl_kernel(); LK = stokes_kernel(s8)
    line1(s8, AK, QK, CK, LK); line2(); line3(AK, QK, CK); line4(); line5(BL.RS(4), CK)
    print(f"{'ALL PASS' if not FAIL else 'FAILURES: ' + str(len(FAIL))}  ({time.time() - t0:.0f} s)")
if __name__ == '__main__':
    main()
