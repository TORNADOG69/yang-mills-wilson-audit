"""
M153 / BOX-BDY: Vectorized 4D SU(2) Wilson at beta = 1 on the 2^4 hypercube block!
Block B = 32 internal links of a 2x2x2x2 cube of vertices in Z^4.
All 16 vertices of the 2^4 cube are on the boundary of B (no strictly interior vertices).

Measures across 5 boundary holonomy classes (cold, z2_frustrated, nonabelian, cancelled, thermal):
  1. q_chord_lower: raw-link chordal W1 linear-response lower bound = (1/|B|) sum_{j in dB} max_tau sum_{b in B} ||dE[U_b]/deps||
  2. q_face_internal: gauge-invariant response on the 24 INTERNAL faces of B (per face & per link)
  3. q_plaq_all: gauge-invariant response on ALL plaquettes touching B (internal + boundary-straddling collar plaquettes!)
     NOTE: when gluing overlapping blocks, collar plaquettes become the boundary input to adjacent blocks!
"""
import numpy as np
import itertools
import time

def qmul(a, b):
    a0, a1, a2, a3 = a[..., 0], a[..., 1], a[..., 2], a[..., 3]
    b0, b1, b2, b3 = b[..., 0], b[..., 1], b[..., 2], b[..., 3]
    return np.stack([
        a0*b0 - a1*b1 - a2*b2 - a3*b3,
        a0*b1 + a1*b0 + a2*b3 - a3*b2,
        a0*b2 - a1*b3 + a2*b0 + a3*b1,
        a0*b3 + a1*b2 - a2*b1 + a3*b0,
    ], axis=-1)

def qc(a):
    r = a.copy()
    r[..., 1:] = -r[..., 1:]
    return r

def sample_su2_batch(V, beta, rng):
    M = V.shape[0]
    vnorm = np.linalg.norm(V, axis=-1)
    k = beta * vnorm
    Vh = np.where(vnorm[:, None] > 1e-12, V / np.maximum(vnorm[:, None], 1e-12), np.array([1.0, 0.0, 0.0, 0.0]))
    t = np.zeros(M)
    done = k < 1e-12
    n0 = None
    if np.any(done):
        n0 = rng.normal(size=(np.sum(done), 4))
        n0 /= np.linalg.norm(n0, axis=-1, keepdims=True)
    todo = np.where(~done)[0]
    while len(todo) > 0:
        r1 = np.maximum(rng.random(len(todo)), 1e-15)
        r2 = np.maximum(rng.random(len(todo)), 1e-15)
        r3 = rng.random(len(todo))
        lam2 = -(np.log(r1) + np.log(r2) * np.cos(2.0 * np.pi * r3)**2) / (2.0 * k[todo])
        ok = (lam2 <= 1.0) & (rng.random(len(todo))**2 <= np.maximum(0.0, 1.0 - lam2))
        acc = todo[ok]
        t[acc] = 1.0 - 2.0 * lam2[ok]
        todo = todo[~ok]
    n = rng.normal(size=(M, 3))
    n /= np.linalg.norm(n, axis=-1, keepdims=True)
    s = np.sqrt(np.maximum(0.0, 1.0 - t*t))
    w = np.concatenate([t[:, None], s[:, None] * n], axis=-1)
    out = qmul(Vh, w)
    if np.any(done):
        out[done] = n0
    return out

def setup_2x2x2x2():
    L = 4
    def sh(x, mu, k=1):
        y = list(x); y[mu] = (y[mu] + k) % L; return tuple(y)
    sites = list(itertools.product(range(L), repeat=4))
    links = [(x, mu) for x in sites for mu in range(4)]
    plaqs = [(x, mu, nu) for x in sites for mu in range(4) for nu in range(mu+1, 4)]
    def plinks(x, mu, nu):
        return [((x, mu), 1), ((sh(x, mu), nu), 1), ((sh(x, nu), mu), -1), ((x, nu), -1)]
    link_plaqs = {l: [] for l in links}
    pmap = {}
    for p in plaqs:
        ls = plinks(*p)
        pmap[p] = ls
        for (l, s) in ls:
            link_plaqs[l].append(p)
    inB = lambda x: all(1 <= c <= 2 for c in x)
    B = [l for l in links if inB(l[0]) and inB(sh(l[0], l[1]))]
    B_set = set(B)
    Pb = sorted({p for l in B for p in link_plaqs[l]})
    Pb_set = set(Pb)
    dB = sorted({l for p in Pb for (l, s) in pmap[p] if l not in B_set})
    faces = [p for p in Pb if all(l in B_set for (l, s) in pmap[p])]
    collar_plaqs = [p for p in Pb if p not in set(faces)]
    return links, B, B_set, Pb, Pb_set, dB, faces, collar_plaqs, link_plaqs, pmap

def build_boundary(links, B_set, bc, beta, rng, link_plaqs, pmap):
    U = {l: np.array([1.0, 0.0, 0.0, 0.0]) for l in links}
    if bc == "cold":
        pass
    elif bc == "z2_frustrated":
        for (x, mu) in links:
            if (x, mu) not in B_set:
                if mu in (0, 2) and (sum(x) - x[mu]) % 2 == 1:
                    U[(x, mu)] = np.array([-1.0, 0.0, 0.0, 0.0])
    elif bc == "nonabelian":
        basis = np.eye(4)
        for (x, mu) in links:
            if (x, mu) not in B_set:
                idx = (mu + x[0] + 2*x[1] + 3*x[2] + x[3]) % 4
                sgn = -1.0 if ((x[(mu+1)%4] + x[(mu+2)%4]) % 2 == 1) else 1.0
                U[(x, mu)] = sgn * basis[idx]
    elif bc == "cancelled":
        for l in links:
            if l not in B_set:
                w = rng.normal(size=4)
                U[l] = w / np.linalg.norm(w)
    elif bc == "thermal":
        # Quick 20-sweep heat-bath on the 4^4 lattice (only 1024 links)
        for _ in range(20):
            for l in links:
                V = np.zeros(4)
                for p in link_plaqs[l]:
                    ls = pmap[p]
                    idx = [k for k, (m, s) in enumerate(ls) if m == l][0]
                    rot = ls[idx:] + ls[:idx]
                    s0 = rot[0][1]
                    r = np.array([1.0, 0.0, 0.0, 0.0])
                    for (m, s) in rot[1:]:
                        r = qmul(r, U[m] if s == 1 else qc(U[m]))
                    V += qc(r) if s0 == 1 else r
                U[l] = sample_su2_batch(V[None, :], beta, rng)[0]
    return U

def run(beta=1.0, M=6000, n_sweeps=35, seed=42):
    t0 = time.time()
    links, B, B_set, Pb, Pb_set, dB, faces, collar_plaqs, link_plaqs, pmap = setup_2x2x2x2()
    nB, ndB, nF, nC, nPb = len(B), len(dB), len(faces), len(collar_plaqs), len(Pb)
    print(f"=== 4D 2^4 HYPERCUBE BLOCK (beta={beta}, M={M} parallel chains) ===")
    print(f"|B|={nB} links, |dB|={ndB} boundary links, |Pb|={nPb} plaqs ({nF} internal faces + {nC} collar plaqs)")
    print(f"Ratio |dB|/|B| = {ndB/nB:.4f}")

    B_idx = {l: i for i, l in enumerate(B)}
    # Precompile staple terms for each b in B:
    # Each plaquette p containing b has 3 other links: each is either in B (idx >= 0) or fixed exterior (idx = -1, link l)
    b_staples = []
    for b in B:
        terms = []
        for p in link_plaqs[b]:
            ls = pmap[p]
            idx = [k for k, (m, s) in enumerate(ls) if m == b][0]
            rot = ls[idx:] + ls[:idx]
            s0 = rot[0][1]
            rest = [(B_idx[m] if m in B_idx else -1, m, s) for (m, s) in rot[1:]]
            terms.append((s0, rest))
        b_staples.append(terms)

    # Precompile dB_terms for each j in dB
    dB_terms = []
    for j in dB:
        terms = []
        for p in link_plaqs[j]:
            if p not in Pb_set:
                continue
            ls = pmap[p]
            idx = [k for k, (m, s) in enumerate(ls) if m == j][0]
            rot = ls[idx:] + ls[:idx]
            s0 = rot[0][1]
            rest = [(B_idx[m] if m in B_idx else -1, m, s) for (m, s) in rot[1:]]
            terms.append((s0, rest))
        dB_terms.append(terms)

    # Precompile plaquettes in Pb (first nF are internal faces, next nC are collar plaqs)
    all_plaqs = faces + collar_plaqs
    plaq_specs = []
    for p in all_plaqs:
        plaq_specs.append([(B_idx[m] if m in B_idx else -1, m, s) for (m, s) in pmap[p]])

    taus = [
        np.array([0.0, 1.0, 0.0, 0.0]),
        np.array([0.0, 0.0, 1.0, 0.0]),
        np.array([0.0, 0.0, 0.0, 1.0]),
    ]

    for bc in ["cold", "z2_frustrated", "nonabelian", "cancelled", "thermal"]:
        rng = np.random.default_rng(seed)
        Uext = build_boundary(links, B_set, bc, beta, rng, link_plaqs, pmap)
        # Initialize M chains for B
        UB = np.zeros((M, nB, 4))
        UB[:, :, 0] = 1.0

        for _ in range(n_sweeps):
            for bi in range(nB):
                V = np.zeros((M, 4))
                for (s0, rest) in b_staples[bi]:
                    r = np.zeros((M, 4)); r[:, 0] = 1.0
                    for (idxB, m, s) in rest:
                        if idxB >= 0:
                            u = UB[:, idxB] if s == 1 else qc(UB[:, idxB])
                        else:
                            u = Uext[m] if s == 1 else qc(Uext[m])
                        r = qmul(r, u)
                    V += qc(r) if s0 == 1 else r
                UB[:, bi] = sample_su2_batch(V, beta, rng)

        # Compute all plaquette traces (M, nPb)
        P = np.zeros((M, nPb))
        for pi, spec in enumerate(plaq_specs):
            r = np.zeros((M, 4)); r[:, 0] = 1.0
            for (idxB, m, s) in spec:
                if idxB >= 0:
                    u = UB[:, idxB] if s == 1 else qc(UB[:, idxB])
                else:
                    u = Uext[m] if s == 1 else qc(Uext[m])
                r = qmul(r, u)
            P[:, pi] = r[:, 0]

        # Compute D (M, ndB, 3)
        D = np.zeros((M, ndB, 3))
        for ji, j in enumerate(dB):
            V = np.zeros((M, 4))
            for (s0, rest) in dB_terms[ji]:
                r = np.zeros((M, 4)); r[:, 0] = 1.0
                for (idxB, m, s) in rest:
                    if idxB >= 0:
                        u = UB[:, idxB] if s == 1 else qc(UB[:, idxB])
                    else:
                        u = Uext[m] if s == 1 else qc(Uext[m])
                    r = qmul(r, u)
                V += qc(r) if s0 == 1 else r
            Uj = Uext[j]
            for a, tau in enumerate(taus):
                tU = qmul(tau, Uj)
                D[:, ji, a] = beta * np.sum(V * tU, axis=-1)

        Uc = UB - UB.mean(axis=0, keepdims=True)
        Pc = P - P.mean(axis=0, keepdims=True)
        Dc = D - D.mean(axis=0, keepdims=True)

        # 1. Raw-link chordal W1 lower bound
        covU = np.einsum("mbk,mja->jambk", Uc, Dc) if False else None
        # Compute per-j loop to save memory
        cj_link = np.zeros(ndB)
        cj_face = np.zeros(ndB)
        cj_allp = np.zeros(ndB)
        for ji in range(ndB):
            # covU_j: (3, nB, 4)
            covU_j = np.einsum("ma,mbk->abk", Dc[:, ji, :], Uc) / M
            cj_link[ji] = np.linalg.norm(covU_j, axis=-1).sum(axis=-1).max()
            # covP_j: (3, nPb)
            covP_j = np.abs(np.einsum("ma,mp->ap", Dc[:, ji, :], Pc) / M)
            cj_face[ji] = covP_j[:, :nF].sum(axis=-1).max()
            cj_allp[ji] = covP_j.sum(axis=-1).max()

        # Noise floor
        perm = rng.permutation(M)
        Dsh = Dc[perm]
        nj_link = np.zeros(ndB)
        nj_face = np.zeros(ndB)
        nj_allp = np.zeros(ndB)
        for ji in range(ndB):
            covU_j = np.einsum("ma,mbk->abk", Dsh[:, ji, :], Uc) / M
            nj_link[ji] = np.linalg.norm(covU_j, axis=-1).sum(axis=-1).max()
            covP_j = np.abs(np.einsum("ma,mp->ap", Dsh[:, ji, :], Pc) / M)
            nj_face[ji] = covP_j[:, :nF].sum(axis=-1).max()
            nj_allp[ji] = covP_j.sum(axis=-1).max()

        print(f"  bc={bc:14s} | q_chord_lower={cj_link.sum()/nB:.4f} (noise {nj_link.sum()/nB:.4f}) | "
              f"int_face/face={cj_face.sum()/nF:.4f} (noise {nj_face.sum()/nF:.4f}) | "
              f"all_plaq/plaq={cj_allp.sum()/nPb:.4f} (noise {nj_allp.sum()/nPb:.4f}) | "
              f"<face>={P[:, :nF].mean():.4f}")

    print(f"Elapsed: {time.time() - t0:.1f}s")

if __name__ == "__main__":
    run(beta=1.0, M=6000, n_sweeps=35, seed=42)
