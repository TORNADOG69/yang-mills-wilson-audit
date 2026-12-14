#!/usr/bin/env python3
"""Dirichlet-cube random walk expansion for the one-step fiber Hessian (explicit constants).

Run:  python3 -W error::RuntimeWarning check_fiber_random_walk_20261214.py      (~1-2 min, numpy + scipy)

Checks
 1. Kernel facts from Codex #80's exact integer kernel (pinned copy on #115): total entrywise
    row sum 176, off-diagonal-block row sum 94.5, direction-mu crossing row sums 74/72/66/54.
 2. Lemma RW1 (crossing-only weighted bound): on open chains in each direction mu, for many
    transverse momenta, lambda_min(M) >= 2/121 and lambda_min(Sym psi M psi^-1) >= 2/121 - C_mu (cosh g - 1).
 3. Entry decay of the open-chain inverse vs the bound e^{-g|x-y|}/lambda_g (and the true rate).
 4. Lemma RW2 (parametrix identity) M P = 1 - R exactly, R_cube norms vs the bound, walk series
    converges to M^-1 when ||R|| < 1, including a complex range-1 perturbation (analyticity domain).
 5. Twisted Hessian on 6^4 (theta = 0.7, 1.9): crossing row sums <= sqrt2 * flat, off-diagonal <= sqrt2 * 94.5.
 6. Explicit constants: gamma, lambda_gamma, cube side s with 544 eps(s) <= 1/2 (flat and twisted).
 7. Corollary H1: #91's (H1) constants K = 1/lambda_gamma, m = gamma, and #91's resulting eps_f threshold.
"""
import itertools, sys
import numpy as np
import check_wilson_integer_flat_kernel_20261213 as K80

LAM = 2/121
FAIL = []
def report(ok, msg):
    print(("PASS " if ok else "FAIL ") + msg); sys.stdout.flush()
    if not ok: FAIL.append(msg)

K = {d: np.array(A, float)/4 for d, A in K80.kernel4().items()}
ZERO = (0, 0, 0, 0)

def rowsum(pred, mats=K):
    return np.sum([np.abs(A) for d, A in mats.items() if pred(d)], axis=0).sum(1).max()

def chain_blocks(mu, kp):
    """A_j(k') = sum_{d_mu = j} K_d e^{i k'.d'}; open chain M[x+j, x] = A_j."""
    A = {j: np.zeros((45, 45), complex) for j in (-1, 0, 1)}
    for d, Kd in K.items():
        ph = np.exp(1j*sum(kp[i]*d[i] for i in range(4) if i != mu))
        A[d[mu]] += Kd*ph
    return A

def chain(mu, kp, n, gamma=0.0, sym=False):
    A = chain_blocks(mu, kp); M = np.zeros((45*n, 45*n), complex)
    for x in range(n):
        for j in (-1, 0, 1):
            y = x + j
            if 0 <= y < n:
                w = np.cosh(gamma*j) if sym else np.exp(gamma*j)
                M[45*y:45*y+45, 45*x:45*x+45] = A[j]*w
    return M

def kgrid(mu, m):
    pts = np.arange(m)*2*np.pi/m
    for t in itertools.product(pts, repeat=3):
        kp = [0.0]*4; it = iter(t)
        for i in range(4):
            if i != mu: kp[i] = next(it)
        yield kp

def lam_g(g, C): return LAM - C*(np.cosh(g)-1)

def constants(C, Soff, faces=8, walks=544, target=0.5, pert=False):
    """Minimise cube side s over gamma: walks * S' * faces * e^{-g s}/lam' <= target.
    pert: allow a complex range-1 E with Schur norm eta = lam_g/(4 e^g): lam' = 3 lam_g/4, S' = Soff + eta."""
    best = None
    gmax = np.arccosh(1 + LAM/C)
    for g in np.linspace(gmax*1e-3, gmax*(1-1e-3), 4000):
        lg = lam_g(g, C); sp_ = Soff
        if pert: sp_, lg = Soff + lg/(4*np.exp(g)), 0.75*lg
        s = int(np.ceil(np.log(walks*sp_*faces/(lg*target))/g))
        if best is None or s < best[0]: best = (s, g, lg)
    return best

def main():
    # 1. kernel facts
    tot, soff, diag = (float(rowsum(f)) for f in (lambda d: True, lambda d: any(d), lambda d: not any(d)))
    cross = [float(rowsum(lambda d, m=m: d[m] != 0)) for m in range(4)]
    sym_ok = all(np.array_equal(K[d], K[tuple(-a for a in d)].T) for d in K)
    report(len(K) == 33 and sym_ok and tot == 176 and soff == 94.5 and diag == 83.5 and cross == [74, 72, 66, 54],
           f"1 kernel: 33 shifts, K_-d = K_d^T, row sums total {tot}, diagonal block {diag}, off-diagonal {soff}, "
           f"crossing per direction {cross}")
    C = max(cross)

    # 6 first (constants used in 2-4)
    s_f, g_f, lg_f = constants(C, soff)
    s_t, g_t, lg_t = constants(C*np.sqrt(2), soff*np.sqrt(2))

    # 2. weighted bound on open chains
    n = 14; worst_plain = 1e9; slack = []; ok = True
    gams = [g_f, 0.05, 0.1, 0.2, 0.3]; mins = {g: 1e9 for g in gams}
    for mu in range(4):
        for kp in kgrid(mu, 4):
            e0 = np.linalg.eigvalsh(chain(mu, kp, n))[0]; worst_plain = min(worst_plain, e0)
            for g in gams:
                eg = np.linalg.eigvalsh(chain(mu, kp, n, g, sym=True))[0]
                mins[g] = min(mins[g], eg)
                if lam_g(g, cross[mu]) > 0 and eg < lam_g(g, cross[mu]) - 1e-12: ok = False
    ok &= worst_plain >= LAM - 1e-12
    report(ok, f"2 Lemma RW1 on open chains (length {n}, 4 directions x 64 transverse momenta): lambda_min(M) = {worst_plain:.5f} >= 2/121; "
           f"min Sym(psi M psi^-1) at gamma = " + ", ".join(f"{g:.4f}: {mins[g]:+.4f}" for g in gams) +
           f" (bound at {g_f:.4f}: {lg_f:.5f}; bound vacuous beyond {np.arccosh(1+LAM/C):.4f}; true positivity ends near 0.2)")

    # 3. entry decay
    n = 24; sup = np.zeros(n); okd = True
    for kp in kgrid(0, 4):
        G = np.linalg.inv(chain(0, kp, n)); x = 2
        for y in range(n):
            sup[y] = max(sup[y], np.linalg.norm(G[45*y:45*y+45, 45*x:45*x+45], 2))
    for y in range(n):
        okd &= sup[y] <= np.exp(-g_f*abs(y-2))/lg_f
    rate = -np.polyfit(np.arange(8, 20), np.log(sup[8:20]), 1)[0]
    report(okd, f"3 inverse of open chain (direction 0, length {n}): sup_k' |G(x,y)| <= e^(-{g_f:.4f}|x-y|)/{lg_f:.5f} at all distances; "
           f"observed rate {rate:.2f} per block, |G| at distance 10: {sup[12]:.2e} vs bound {np.exp(-10*g_f)/lg_f:.1f}")

    # 4. parametrix identity and walk series on a chain
    def walk_test(M, s, nb, nterms=400):
        N = M.shape[0]; I = np.eye(N, dtype=complex)
        cubes = [list(range(a, min(a+s, nb))) for a in range(0, nb, s)]
        P = np.zeros_like(M); R = np.zeros_like(M); epsmax = 0.0
        for cb in cubes:
            ext = [x for x in range(nb) if min(abs(x-c) for c in cb) <= s]
            idx = np.concatenate([np.arange(45*x, 45*x+45) for x in ext])
            cidx = np.concatenate([np.arange(45*x, 45*x+45) for x in cb])
            out = np.setdiff1d(np.arange(N), idx)
            Gx = np.linalg.inv(M[np.ix_(idx, idx)])
            pos = {v: i for i, v in enumerate(idx)}; ci = [pos[v] for v in cidx]
            P[np.ix_(idx, cidx)] += Gx[:, ci]
            Rc = -M[np.ix_(out, idx)] @ Gx[:, ci]
            R[np.ix_(out, cidx)] += Rc
            if Rc.size: epsmax = max(epsmax, np.linalg.norm(Rc, 2))
        ident = np.abs(M @ P - (I - R)).max()
        rn = np.linalg.norm(R, 2); Minv = np.linalg.inv(M)
        S, Rk, errs = P.copy(), P.copy(), []
        for t in range(nterms):
            Rk = Rk @ R; S += Rk
            if t in (4, 19, nterms-1): errs.append(np.abs(S - Minv).max())
        return ident, rn, epsmax, errs
    nb = 12; kp = [0, 0.7, 1.3, 2.1]
    M0 = chain(0, kp, nb)
    lines = []; ok4 = True
    for s in (1, 2, 3):
        ident, rn, em, errs = walk_test(M0, s, nb)
        bnd = soff*2*np.exp(-g_f*s)/lg_f        # chain: two faces
        ok4 &= ident < 1e-9 and em <= bnd
        conv = rn < 1
        if conv: ok4 &= errs[-1] < 1e-8
        lines.append(f"s={s}: identity {ident:.1e}, ||R|| {rn:.3f}, max||R_cube|| {em:.2e} <= {bnd:.0f}" +
                     (f", series error {errs[0]:.1e}/{errs[1]:.1e}/{errs[2]:.1e}" if conv else ", series diverges"))
    rng = np.random.default_rng(7)
    E = np.zeros_like(M0); eta = 0.25*lg_f/np.exp(g_f)
    for x in range(nb):
        for j in (-1, 0, 1):
            y = x+j
            if 0 <= y < nb:
                B = rng.normal(size=(45, 45)) + 1j*rng.normal(size=(45, 45))
                E[45*y:45*y+45, 45*x:45*x+45] = B
    E *= eta/max(np.abs(E).sum(1).max(), np.abs(E).sum(0).max())
    Mc = M0 + E
    psi = np.repeat(np.exp(g_f*np.arange(nb)), 45)
    W = (psi[:, None]*Mc)/psi[None, :]; nr = np.linalg.eigvalsh((W + W.conj().T)/2)[0]
    ident, rn, em, errs = walk_test(Mc, 2, nb)
    ok4 &= ident < 1e-9 and nr >= lg_f - np.exp(g_f)*eta - 1e-12 and errs[-1] < 1e-8
    lines.append(f"complex perturbation (Schur norm {eta:.2e}): Re numerical range of psi M psi^-1 {nr:.5f} >= {lg_f - np.exp(g_f)*eta:.5f}, "
                 f"s=2 identity {ident:.1e}, ||R|| {rn:.3f}, series error {errs[-1]:.1e}")
    report(ok4, "4 Lemma RW2 on a 12-block chain (direction 0, k' = (0.7, 1.3, 2.1)): " + "; ".join(lines))

    # 5. twisted Hessian row sums
    import check_flat_harmonic_parity_20261213 as F
    L = 6; sites = list(itertools.product(range(L), repeat=4)); msg = []; ok5 = True
    for th in (0.0, 0.7, 1.9):
        H, fiber = F.build(L, th, sparse_out=True); H = H.tocoo()
        blk = np.array([[c//2 for c in sites[l//4]] for l in fiber])
        bi, bj = blk[H.row//3], blk[H.col//3]; av = np.abs(H.data); nrow = H.shape[0]
        def rs(mask):
            return np.bincount(H.row[mask], weights=av[mask], minlength=nrow).max()
        cr = [float(rs(bi[:, m] != bj[:, m])) for m in range(4)]
        off = rs(np.any(bi != bj, axis=1)); tt = rs(np.ones(len(av), bool))
        f = 1 if th == 0 else np.sqrt(2)
        ok5 &= max(cr) <= f*C + 1e-9 and off <= f*soff + 1e-9 and tt <= f*176 + 1e-9
        if th == 0: ok5 &= [round(c, 9) for c in cr] == cross and abs(off - soff) < 1e-9
        msg.append(f"theta {th}: crossing {[round(c,1) for c in cr]}, off-diagonal {off:.1f}, total {tt:.1f}")
    report(ok5, f"5 twisted Hessian on 6^4 (3x45 per block): " + "; ".join(msg) + f" (bounds flat 74/94.5/176, twisted x sqrt2)")

    # 6. constants
    eps_f = soff*8*np.exp(-g_f*s_f)/lg_f; eps_t = soff*np.sqrt(2)*8*np.exp(-g_t*s_t)/lg_t
    ok6 = 544*eps_f <= 0.5 and 544*eps_t <= 0.5 and lg_f > 0 and lg_t > 0
    kap_f = np.log(2)/(2*s_f); kap_t = np.log(2)/(2*s_t)
    s_fp = constants(C, soff, pert=True)[0]; s_tp = constants(C*np.sqrt(2), soff*np.sqrt(2), pert=True)[0]
    report(ok6, f"6 constants: flat gamma = {g_f:.5f}, lambda_gamma = {lg_f:.5f}, cube side s = {s_f}, 544 eps = {544*eps_f:.3f}; "
           f"twisted gamma = {g_t:.5f}, lambda_gamma = {lg_t:.5f}, s = {s_t}, 544 eps = {544*eps_t:.3f}; "
           f"walk tail rate ln2/(2s) = {kap_f:.2e} (flat), {kap_t:.2e} (twisted) per block; with a complex range-1 perturbation of Schur norm <= lambda_gamma/(4e^gamma): s = {s_fp} (flat), {s_tp} (twisted); "
           f"analyticity domain: range-1 complex E with Schur norm <= lambda_gamma/(4 e^gamma) = {lg_f/(4*np.exp(g_f)):.2e}")
    # 7. Corollary H1 -> #91 constants
    Kc = 1/lg_f; N, B, r = 135, 81, 1; out = []
    R = np.arange(0, 400000); sh = np.where(R == 0, 1, (2*R+1)**4 - (2*R-1)**4).astype(float)
    for frac in (0.5, 0.25):
        dl = frac*g_f
        S1 = np.sum(sh*(1+R)*np.exp(-dl*R)); W = (B*N)**2*Kc*np.exp(2*g_f*r); coef = 8*np.e**2*W*S1
        out.append((dl, S1, W, coef, 1/(2*np.e*coef)))
    ok7 = abs(Kc - 582) < 1 and 2.7e-27 < out[0][4] < 2.9e-27 and out[1][4] < out[0][4]
    report(ok7, "7 Corollary H1 for #91: K = %.0f, m = %.4f; " % (Kc, g_f) + "; ".join(
        f"delta {dl:.4f}: S_1 {S1:.3e}, W {W:.3e}, eps_f <= {th:.2e} delta_f^2 (rate {g_f-dl:.4f})" for dl, S1, W, coef, th in out))
    print(f"\n{7-len(FAIL)}/7 checks passed")
    sys.exit(1 if FAIL else 0)

if __name__ == "__main__":
    main()
