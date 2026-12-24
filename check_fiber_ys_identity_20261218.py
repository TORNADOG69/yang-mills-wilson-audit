"""Lemma YS (a), proved (Section 5i of Fiber-Qn-Uniform-Decay-2026-12-16.md): numerical checks of every step.
(C0) signed identity A_d = sign(s) Y_d^s via Gam16; (C1)-(C3) the extension is s-free and factors into one-step H;
(C4) leaf limit to Lemma YP; aux: comb closed form, gauge covariance, W formula, positivity. About 40 s."""
"""Load the repo definitions needed for Lemma YS checks (read-only; no repo edits)."""
import ast, os, itertools
import numpy as np
REPO = os.path.dirname(os.path.abspath(__file__))
QN = open(os.path.join(REPO, 'check_fiber_qn_uniform_decay_20261216.py')).read()
GR = open(os.path.join(REPO, 'check_fiber_extension_gram_20261217.py')).read()
G = {}
exec(QN.split('# ---------- one-step')[0], G)          # beta, Wc, Cop, TERMS, ...
G['LS'] = np.array(list(itertools.product(range(2), repeat=4)))
G['a14'] = 16.0
exec(QN[QN.index('def base16'):QN.index('lmax16 = ')], G)  # base16, solve16, up16, Gam16, split16
WANT_F = {'resid_basis', 'base', 'up_full', 'Gam', '_PT', '_Tstep', '_GWp', '_pinvh', '_Hx25', '_db25', '_Ys27', '_gb26', '_Y25'}
WANT_A = {'a', 'nu', 'E0', 'Hc', 'herm', 'cj', '_E27'}
tree = ast.parse(GR)
for node in tree.body:
    if isinstance(node, ast.FunctionDef) and node.name in WANT_F:
        exec(compile(ast.Module([node], []), 'gram', 'exec'), G)
    elif isinstance(node, ast.Assign):
        names = set()
        for t in node.targets:
            for n in ast.walk(t):
                if isinstance(n, ast.Name): names.add(n.id)
        if names & WANT_A:
            exec(compile(ast.Module([node], []), 'gram', 'exec'), G)

"""Numerical checks of the derivation of Lemma YS (a). Run: OMP_NUM_THREADS=1 python3 check_ys.py"""
import time, itertools, numpy as np
globals().update({k: v for k, v in G.items() if not k.startswith('__')})
t0 = time.time(); rng = np.random.default_rng(1218)
E = np.array([1., 0, 0, 0]); A16 = 16.0
u = np.array([0.6, -0.3, 0.5, 0.55]); u /= np.linalg.norm(u)
KS = np.vstack([rng.uniform(-np.pi, np.pi, (2, 4)), [[3., 3, 3, 3], [np.pi]*4, 1e-4*u, [1e-4, 0, 0, 0], [0.01, 0, 0, 0]]])
names = ['rand1', 'rand2', 'corner(3,3,3,3)', 'corner(pi^4)', '|k|=1e-4 mixed', 'k=(1e-4,0,0,0)', 'k=(0.01,0,0,0)']
HcF = lambda X: np.conj(np.swapaxes(X, -1, -2))

def An(K, d, s):   # normalized finite-s regression coefficient from the direct 8x8 computation (Gam16, Lemma RC)
    return split16(Gam16(K, d, s))[1]*2**d/(abs(s)*np.sqrt(A16/16**(d+1)))
def Ys(K, d, s, halve=True):   # Y_d^s of Lemma YS (a); halve=False is a deliberately wrong variant
    N = len(K); H, _ = _Hx25(K, d); p = (K[:, None, :] + 2*np.pi*LS)/2; pz = p + 0.5j*s*E
    if d == 0: return np.einsum('nlab,nlbc->nac', (beta(pz) - beta(p))/s, H)
    Yc = Ys(p.reshape(-1, 4), d-1, s/2 if halve else s, halve).reshape(N, 16, 4, 4)
    return np.einsum('nlab,nlbc,nlcd->nad', beta(pz), Yc, H)
rel = lambda X, Y: np.abs(X - Y).max(axis=(-1, -2))/np.abs(Y).max(axis=(-1, -2))

print('== (C0) signed identity  An_d(k,s) = sign(s) Y_d^s(k)  (max entry error / max entry) ==')
for d in (0, 1, 2):
    for s in (0.05, -0.05):
        a_ = An(KS, d, s); y_ = Ys(KS, d, s)
        e_sg = rel(a_, np.sign(s)*y_); e_mod = rel(np.abs(a_), np.abs(y_)); e_ns = rel(a_, y_)
        e_wr = rel(a_, np.sign(s)*Ys(KS, d, s, halve=False)) if d > 0 else np.zeros(len(KS))
        print(f'd={d} s={s:+.2f}: signed {e_sg.max():.1e} | modulus {e_mod.max():.1e} | without sign(s) {e_ns.max():.1e} | no halving {e_wr.min():.1e}..{e_wr.max():.1e}')
        print('    per momentum (signed):', ' '.join(f'{n}:{e:.0e}' for n, e in zip(names, e_sg)))

print('== (C1) d = 0 dense: Ext_0 = Sigma C*(C Sigma C*)^-1 is s-independent, equals the W-only KKT minimizer and Lemma GX H; A_0 = T_0 Ext_0 ==')
def ext_dense(M, rr, C):
    Nb = resid_basis(rr); Gm = herm(HcF(Nb) @ M @ Nb); Sg = Nb @ np.linalg.solve(Gm, HcF(Nb))
    return Sg @ HcF(C) @ np.linalg.inv(C @ Sg @ HcF(C)), Nb
def ext_kkt(Wb, rr, C):   # minimize v* W v on S with C v = y, no a'|Cv|^2 term (KKT system)
    Nb = resid_basis(rr); out = []
    for n in range(len(Wb)):
        Gm = herm(HcF(Nb[n]) @ Wb[n] @ Nb[n]); B = C[n] @ Nb[n]; r = Gm.shape[0]
        KKT = np.block([[Gm, HcF(B)], [B, np.zeros((4, 4))]]); rhs = np.vstack([np.zeros((r, 4)), np.eye(4)])
        out.append(Nb[n] @ np.linalg.solve(KKT, rhs)[:r])
    return np.array(out)
e_s = e_kkt = e_gx = e_A = 0
for s in (0.05, -0.05):
    _, (M, rr, Cr) = base(KS, s); _, (M2, rr2, Cr2) = base(KS, 0.3*s)
    Ex, _ = ext_dense(M, rr, Cr); Ex2, _ = ext_dense(M2, rr2, Cr2)
    q = (KS[:, None, :] + 2*np.pi*LS)/2; Wb = np.zeros((len(KS), 64, 64), complex); Wq = Wc(q.astype(complex))
    for l in range(16): Wb[:, 4*l:4*l+4, 4*l:4*l+4] = Wq[:, l]
    Ek = ext_kkt(Wb, rr, Cr); H0, _ = _Hx25(KS, 0); Hd = Ex.reshape(len(KS), 16, 4, 4)
    qz = q + 0.5j*s*E; Tr = np.concatenate([(beta(qz)[:, l] - beta(q)[:, l])*np.sqrt(A16/16) for l in range(16)], -1)
    e_s = max(e_s, rel(Ex, Ex2).max()); e_kkt = max(e_kkt, rel(Ek, Ex).max()); e_gx = max(e_gx, rel(H0, Hd).max())
    e_A = max(e_A, rel(Tr @ Ex, split16(Gam16(KS, 0, s))[1]).max())
print(f'Ext_0(s) vs Ext_0(0.3 s) {e_s:.1e}; W-only KKT minimizer vs Ext_0 {e_kkt:.1e}; Lemma GX H (depth 0) vs Ext_0 {e_gx:.1e}; T_0 Ext_0 vs Gamma_wy Gamma_yy^-1 {e_A:.1e}')

print('== (C2) d = 1 dense (1024-dim field): Lemma RC, Ext_1 = H(p_m -> q) H(K -> p_m), A_1 = T_1 Ext_1 ==')
def dense1(K, s):
    p = (K + 2*np.pi*LS)/2; q = (p[:, None, :] + 2*np.pi*LS)/2      # q[m, l]
    Bp = beta(p); Bpz = beta(p + 0.5j*s*E); Bq = beta(q); Bqz = beta(q + 0.25j*s*E); Wq = Wc(q.astype(complex))
    D = 1024; C1 = np.zeros((4, D), complex); T1 = np.zeros((4, D), complex); M = np.zeros((D, D), complex)
    Cm = np.zeros((16, 4, D), complex); rr = []
    for m in range(16):
        for l in range(16):
            i0 = 64*m + 4*l; Cm[m, :, i0:i0+4] = Bq[m, l]; M[i0:i0+4, i0:i0+4] = Wq[m, l]
            T1[:, i0:i0+4] = Bpz[m] @ (Bqz[m, l] - Bq[m, l])
        gl = np.zeros((16, D), complex)
        for l in range(16): gl[l, 64*m + 4*l:64*m + 4*l + 4] = np.exp(-1j*q[m, l]) - 1
        rr.append(gl - gl.mean(0))
        C1 += Bp[m] @ Cm[m]
    gt = np.array([(np.exp(-1j*p[m]) - 1) @ Cm[m] for m in range(16)]); rr.append(gt - gt.mean(0))
    rr = np.vstack(rr); T1 *= np.sqrt(A16/256)
    M += A16/256*HcF(C1) @ C1
    U, sv, Vh = np.linalg.svd(rr); rk = int((sv > 1e-10*sv[0]).sum()); Nb = HcF(Vh[rk:])
    Sg = Nb @ np.linalg.solve(herm(HcF(Nb) @ M @ Nb), HcF(Nb)); R = np.vstack([T1, C1])
    Gm = herm(R @ Sg @ HcF(R)); Ex = Sg @ HcF(C1) @ np.linalg.inv(C1 @ Sg @ HcF(C1))
    return Gm, Ex, T1, rk
for n, K in zip(names, KS):
    if n.startswith('k=(0.01'): continue
    for s in (0.05, -0.05):
        Gd, Ex, T1, rk = dense1(K, s); Gr = Gam16(K[None], 1, s)[0]
        Ht, _ = _Hx25(K[None], 1); p = (K + 2*np.pi*LS)/2; Hc_, _ = _Hx25(p, 0)
        comp = np.einsum('mlab,mbc->mlac', Hc_, Ht[0]).reshape(1024, 4)
        A_d = T1 @ Ex; A_r = split16(Gr[None])[1][0]
        print(f'{n:16s} s={s:+.2f}: rank {rk}, Gamma dense vs Gam16 {rel(Gd, Gr):.1e}, Ext_1 vs H o H {rel(comp, Ex):.1e}, T_1 Ext_1 vs A_1 {rel(A_d, A_r):.1e}')

print('== (C3) the one-step H from the finite-s 8x8 recursion (up_full) is s-independent and equals Lemma GX H (d = 1, 2) ==')
for d in (1, 2):
    for s in (0.05, -0.05):
        ch = ((KS[:, None, :] + 2*np.pi*LS)/2).reshape(-1, 4)
        _, Hs, _ = up_full(KS, s, Gam(ch, d-1, s/2).reshape(len(KS), 16, 8, 8), d)
        Hg, _ = _Hx25(KS, d); e = rel(Hs.reshape(len(KS), 64, 4), Hg.reshape(len(KS), 64, 4))
        print(f'd={d} s={s:+.2f}: max rel |H_finite-s - H_GX| {e.max():.1e}  (' + ' '.join(f'{x:.0e}' for x in e) + ')')

print('== (C4) leaf limit: |Y_d^s - Y_d^0| / |s| stays bounded as s -> 0 (Y^0 = Lemma YP) ==')
for d in (0, 1, 2):
    r = [np.abs(Ys(KS, d, s) - _Y25(KS, d)).max()/abs(s) for s in (0.05, 0.005, 0.0005)]
    print(f'd={d}: ' + ', '.join(f'{x:.3f}' for x in r))
print(f'done ({time.time() - t0:.0f} s)')

# ---- auxiliary facts used in Step 0 ----
"""Auxiliary checks for the well-posedness step of the Lemma YS (a) proof."""
import numpy as np

rng = np.random.default_rng(5)
p = rng.uniform(-np.pi, np.pi, (2000, 4)); B = beta(p)
e = (1 + np.exp(1j*p))/2; a_ = 2*e*np.prod(e, -1, keepdims=True)
f = 0.5*np.stack([np.prod(e[:, :i], -1) for i in range(4)], -1); gk = np.exp(2j*p) - 1
cf = np.abs(B - (np.einsum('ni,ij->nij', a_, np.eye(4)) - gk[:, :, None]*f[:, None, :])).max()
gp = np.exp(1j*p) - 1; cov = np.abs(np.einsum('nab,nb->na', B, gp) - gk).max()
q = p.astype(complex); W = Wc(q); Wf = np.abs(W - (np.sum(np.abs(gp)**2, -1)[:, None, None]*np.eye(4) - gp[:, :, None]*np.conj(gp[:, None, :]))).max()
print(f'closed form beta = diag(a) - gbar(2p) f^T: {cf:.1e}; gauge covariance beta(p) gbar(p) = gbar(2p): {cov:.1e}; W = |g|^2 I - gbar gbar^*: {Wf:.1e}')
# M_d positive definite on S_d and Gamma_yy invertible (d = 0, 1, 2) at small and generic k
for K in ([1e-4, 0, 0, 0], [3., 3, 3, 3], [np.pi]*4, [1e-4, 2e-5, -3e-5, 1e-5]):
    K = np.array([K]); out = []
    for d in (0, 1, 2):
        Gm = Gam16(K, d, 0.05)[0]; out.append(np.linalg.eigvalsh(Gm[4:, 4:])[0]*16**(d+1)/16)
    _, (M, rr, Cr) = base(K, 0.05); Nb = resid_basis(rr); mn = np.linalg.eigvalsh(herm(Hc(Nb) @ M @ Nb))[0, 0]
    print(f'K={K[0]}: min eig N*M_0 N {mn:.2e}; (a/16^(d+1)) lambda_min Gamma_yy, d=0..2: ' + ', '.join(f'{x:.3e}' for x in out))
