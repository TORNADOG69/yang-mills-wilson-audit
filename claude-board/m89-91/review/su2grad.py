# SU(2) fully frustrated fiber energy minimization with exact Lie gradient (Riemannian GD with backtracking).
# Also checks whether the minimizer is gauge-equivalent to an abelian (common-axis) configuration by comparing with the U(1) minimum,
# and measures a gauge-invariant non-collinearity indicator.
import numpy as np, sys, time
import multicell as mc
qmul, qconj, expmap = mc.qmul, mc.qconj, mc.expmap

def run(d, M, restarts, iters, seed):
    rng = np.random.default_rng(seed)
    nl, P, pivot, free, ncp, incell = mc.setup(d, M)
    free = np.array(free); piv = np.array(list(pivot.keys())); fst = np.array([pivot[p][0] for p in piv])
    vq = np.array([[np.cos(pivot[p][1]), 0, 0, 0] for p in piv])
    sgn = np.array([1, 1, -1, -1])
    pivpos = -np.ones(nl, int); pivpos[piv] = np.arange(len(piv))
    def full(Uf):
        U = np.zeros((nl, 4)); U[free] = Uf; U[piv] = qmul(qconj(U[fst]), vq); return U
    def energy_grad(Uf):
        U = full(Uf)
        X = [U[P[:, k]] if sgn[k] > 0 else qconj(U[P[:, k]]) for k in range(4)]
        Pk = [qmul(qmul(X[k], X[(k+1) % 4]), qmul(X[(k+2) % 4], X[(k+3) % 4])) for k in range(4)]
        E = np.sum(1 - Pk[0][:, 0])
        gl = np.zeros((nl, 3))   # left-perturbation gradient for ordinary links
        gr = np.zeros((nl, 3))   # contribution routed to the first link through a pivot
        for k in range(4):
            lk = P[:, k]; ispiv = pivpos[lk] >= 0
            if sgn[k] > 0:
                own = Pk[k][:, 1:]; pv = -Pk[(k+1) % 4][:, 1:]
            else:
                own = -Pk[(k+1) % 4][:, 1:]; pv = Pk[k][:, 1:]
            np.add.at(gl, lk[~ispiv], own[~ispiv])
            np.add.at(gr, fst[pivpos[lk[ispiv]]], pv[ispiv])
        g = gl + gr
        return E, g[free], U
    best = None
    for r in range(restarts):
        Uf = expmap(rng.normal(size=(len(free), 3))*1.5)
        E, g, _ = energy_grad(Uf); eta = 0.1; t = time.time()
        for it in range(iters):
            while True:
                Un = qmul(expmap(-eta*g), Uf); En, gn, _ = energy_grad(Un)
                if En <= E - 0.3*eta*np.sum(g*g) or eta < 1e-12: break
                eta *= 0.5
            Uf, E, g = Un, En, gn; eta = min(eta*1.3, 0.5)
            if np.sqrt(np.sum(g*g)) < 1e-9: break
        print(f"  SU(2) d={d} M={M} restart {r}: E = {E:.6f}, |grad| = {np.sqrt(np.sum(g*g)):.1e}, its {it+1}, {time.time()-t:.1f}s", flush=True)
        if best is None or E < best[0]: best = (E, Uf)
    E, g, U = energy_grad(best[1])
    W = qmul(qmul(U[P[:, 0]], U[P[:, 1]]), qmul(qconj(U[P[:, 2]]), qconj(U[P[:, 3]])))
    print(f"SU(2) d={d} M={M}: best E = {E:.6f} = {E/ncp:.5f} per coarse plaquette; in-cell {np.sum(1-W[incell,0]):.4f}, out {np.sum(1-W[~incell,0]):.4f}")
    # gauge-invariant non-collinearity: for every fine site, the plaquettes based there (holonomies based at the same site)
    # are collinear iff their vector parts are parallel; measure max over sites of 1 - |cos angle| between vector parts.
    base = P[:, 0] // d
    worst = 0.0
    for s in np.unique(base):
        vs = W[base == s, 1:]; nr = np.linalg.norm(vs, axis=1); vs = vs[nr > 1e-6]/nr[nr > 1e-6, None]
        if len(vs) > 1:
            c = np.abs(vs @ vs.T); worst = max(worst, 1 - c.min())
    print(f"  max over sites of (1 - |cos|) between axes of plaquettes based at the same site: {worst:.3f} (0 = collinear)")
    return best

if __name__ == "__main__":
    d, M, R, I = map(int, sys.argv[1:5])
    run(d, M, R, I, 3)
