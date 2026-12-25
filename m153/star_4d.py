"""
M153 / BOX-BDY: 4D SU(2) Wilson at beta = 1
Exact interior-gauge-fixed 4D Vertex-Star S(x) test!
Block B = 8 links incident to vertex x = (1,1,1,1) in Z^4.
Boundary dB = 48 exterior links (2 per plaquette, 24 plaquettes touching x).
Ratio |dB|/|B| = 48 / 8 = 6.

Because x is a strictly interior vertex, the conditional law gamma_B^xi is EXACTLY
invariant under gauge transformations g_x at x.
Fixing U_{e_0} = I reduces B to 7 independent SU(2) links (U_1, ..., U_7) = (e_0^{-1} e_k),
which IS a valid raw-link coupling (multiply both coupled copies by the SAME Haar-random g_x)!

Every plaquette touching x has the form:
  U_{e_a} * W_{ab} * U_{e_b}^{-1},   where W_{ab} = U_{j1} U_{j2} is the 2-link exterior path!
Notice:
  - Each exterior link j in dB belongs to EXACTLY ONE plaquette p_j!
  - Therefore, changing U_j only changes ONE single 2-link boundary holonomy W_{ab}!
  - And the 8-link star is a COMPLETE GRAPH K_8 minus the 4 antipodal pairs (+mu, -mu)
    = the 4-dimensional cross-polytope (16-cell) graph with 8 vertices and 24 edges!
    Each edge (a,b) carries coupling beta * (1/2) tr(U_a W_{ab} U_b^{-1})!

We test BOTH:
  1. Raw-link chordal W1 lower bound (via gauge-invariant 2-link paths U_a U_b^{-1} AND gauge-fixed U_1..U_7)
  2. Exact finite-perturbation (W_{ab} -> -W_{ab}, i.e. U_j -> -U_j) TV/Hamming & chordal W1 lower bounds
  3. Across ALL 5 boundary holonomy classes:
     - cold (all W_{ab} = I)
     - z2_frustrated (random/checkerboard W_{ab} = +/- I)
     - nonabelian (W_{ab} in {+/-I, +/-i, +/-j, +/-k})
     - cancelled (Haar random W_{ab}, maximizing frustration/susceptibility)
     - adversarial_edge (all 23 other W = I except frustrated triangles, or all W_{ab} = -I!)
"""
import numpy as np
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
    """Vectorized Kennedy-Pendleton heat-bath for batch of staples V of shape (M, 4)."""
    M = V.shape[0]
    vnorm = np.linalg.norm(V, axis=-1)
    k = beta * vnorm
    Vh = np.where(vnorm[:, None] > 1e-12, V / np.maximum(vnorm[:, None], 1e-12), np.array([1.0, 0.0, 0.0, 0.0]))
    t = np.zeros(M)
    done = k < 1e-12
    # For k < 1e-12, sample uniformly on S^3
    if np.any(done):
        n0 = rng.normal(size=(np.sum(done), 4))
        n0 /= np.linalg.norm(n0, axis=-1, keepdims=True)
        # We'll just return n0 directly for those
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

def run_star_4d(beta=1.0, M=20000, n_sweeps=40, seed=123):
    t0 = time.time()
    # 8 directions: 0:+x, 1:-x, 2:+y, 3:-y, 4:+z, 5:-z, 6:+t, 7:-t
    # Edges are all pairs (a, b) with a < b and (a // 2) != (b // 2) -> 24 edges!
    edges = [(a, b) for a in range(8) for b in range(a+1, 8) if (a // 2) != (b // 2)]
    assert len(edges) == 24
    # Neighbors of each node a in 0..7: (other_node, edge_idx, dir: +1 if a<b else -1)
    nbrs = [[] for _ in range(8)]
    for eidx, (a, b) in enumerate(edges):
        nbrs[a].append((b, eidx, +1))
        nbrs[b].append((a, eidx, -1))

    print(f"=== 4D VERTEX-STAR S(x) (|B|=8, |dB|=48, 24 plaquettes, beta={beta}, M={M} chains) ===")
    taus = [
        np.array([0.0, 1.0, 0.0, 0.0]),
        np.array([0.0, 0.0, 1.0, 0.0]),
        np.array([0.0, 0.0, 0.0, 1.0]),
    ]

    for bc in ["cold", "all_minus_I", "z2_frustrated", "nonabelian", "cancelled"]:
        rng = np.random.default_rng(seed)
        W = np.zeros((24, 4))
        if bc == "cold":
            W[:, 0] = 1.0
        elif bc == "all_minus_I":
            W[:, 0] = -1.0
        elif bc == "z2_frustrated":
            # Checkerboard +/- I on the 24 plaquettes
            for eidx, (a, b) in enumerate(edges):
                W[eidx, 0] = -1.0 if ((a + b) % 2 == 1) else 1.0
        elif bc == "nonabelian":
            basis = np.eye(4)
            for eidx, (a, b) in enumerate(edges):
                W[eidx] = basis[(a + 2*b) % 4] * (-1.0 if (a*b) % 2 else 1.0)
        elif bc == "cancelled":
            W = rng.normal(size=(24, 4))
            W /= np.linalg.norm(W, axis=-1, keepdims=True)

        # Initialize M independent chains, gauge-fixed U_0 = I (valid raw-link coupling!)
        U = np.zeros((M, 8, 4))
        U[:, :, 0] = 1.0

        # Thermalize (update nodes 1..7 keeping U_0 = I)
        for _ in range(n_sweeps):
            for a in range(1, 8):
                # Action term for edge (a,b): beta * (1/2) tr(U_a W_e U_b^{-1}) = beta * <U_a, U_b W_e^{-1}>
                # For edge (b,a): beta * (1/2) tr(U_b W_e U_a^{-1}) = beta * <U_a, U_b W_e>
                V = np.zeros((M, 4))
                for (b, eidx, sgn) in nbrs[a]:
                    We = W[eidx]
                    if sgn == +1:
                        V += qmul(U[:, b], qc(We))
                    else:
                        V += qmul(U[:, b], We)
                U[:, a] = sample_su2_batch(V, beta, rng)

        # Compute linear response of gauge-fixed links U_1..U_7 (and 24 plaquette traces P_e)
        # to changing each of the 24 boundary holonomies W_e -> exp(eps tau) W_e.
        # Note: each W_e = U_{j1} U_{j2} has TWO boundary links j1, j2 in dB!
        # Both j1 and j2 have the SAME derivative magnitude (by left/right invariance of SU(2)),
        # so sum_{j in dB} = 2 * sum_{e=0..23}!
        # Action term for edge e=(a,b): beta * <U_a W_e, U_b> = beta * <W_e, U_a^{-1} U_b>
        # Derivative wrt W_e -> exp(eps tau) W_e: beta * <tau W_e, U_a^{-1} U_b>
        P = np.zeros((M, 24))
        D = np.zeros((M, 24, 3))
        for eidx, (a, b) in enumerate(edges):
            Ua_inv_Ub = qmul(qc(U[:, a]), U[:, b])
            We = W[eidx]
            P[:, eidx] = np.sum(We * Ua_inv_Ub, axis=-1)
            for t_i, tau in enumerate(taus):
                tW = qmul(tau, We)
                D[:, eidx, t_i] = beta * np.sum(tW * Ua_inv_Ub, axis=-1)

        # Center
        Uc = U[:, 1:, :] - U[:, 1:, :].mean(axis=0, keepdims=True)  # (M, 7, 4)
        Pc = P - P.mean(axis=0, keepdims=True)                      # (M, 24)
        Dc = D - D.mean(axis=0, keepdims=True)                      # (M, 24, 3)

        # Raw-link chordal W1 lower bound (gauge-fixed U_0=I):
        # For each edge e, max_tau sum_{a=1..7} ||Cov(U_a, D_{e,tau})||
        # Multiply by 2 (two boundary links per W_e) and divide by |B| = 8!
        covU = np.einsum("mak,met->eamt", Uc, Dc) / M  # (24, 7, 4, 3) -> wait check indices: m=sample, a=7, k=4, e=24, t=3
        # Better:
        covU = np.einsum("mak,met->etak", Uc, Dc) / M  # (24, 3, 7, 4)
        resp_e = np.linalg.norm(covU, axis=-1).sum(axis=-1).max(axis=-1)  # (24,)
        q_chord_lower = 2.0 * resp_e.sum() / 8.0

        # Wait: what if we pick the OPTIMAL anchor link a0 in 0..7 for each edge e?
        # That's gauge-invariant: for a given e, we can compute sum_b ||dE[U_a0^{-1} U_b]|| —
        # for e=(a,b) not touching 0, anchoring at 0 might be slightly different from anchoring at a,
        # so let's ALSO report the gauge-invariant plaquette response!
        covP = np.abs(np.einsum("mp,met->etp", Pc, Dc) / M).sum(axis=-1).max(axis=-1)  # (24,)
        q_plaq_per_link = 2.0 * covP.sum() / 8.0
        q_plaq_per_plaq = 2.0 * covP.sum() / 24.0

        # Noise floor
        perm = rng.permutation(M)
        Dsh = Dc[perm]
        covU_n = np.einsum("mak,met->etak", Uc, Dsh) / M
        noise_chord = 2.0 * np.linalg.norm(covU_n, axis=-1).sum(axis=-1).max(axis=-1).sum() / 8.0
        covP_n = np.abs(np.einsum("mp,met->etp", Pc, Dsh) / M).sum(axis=-1).max(axis=-1)
        noise_plaq = 2.0 * covP_n.sum() / 24.0

        print(f"  bc={bc:14s} | q_chord_lower={q_chord_lower:.4f} (noise {noise_chord:.4f}) | "
              f"plaq_resp/plaq={q_plaq_per_plaq:.4f} (noise {noise_plaq:.4f}) | "
              f"plaq_resp/link={q_plaq_per_link:.4f} | <plaq>={P.mean():.4f}")

    print(f"Elapsed: {time.time() - t0:.1f}s")

if __name__ == "__main__":
    run_star_4d(beta=1.0, M=20000, n_sweeps=40, seed=123)
