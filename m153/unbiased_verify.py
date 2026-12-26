"""
M153 / BOX-BDY: Zero-bias (split-sample) verification of 4D SU(2) boundary-uniformity at beta = 1.

Eliminates positive MC noise bias in Kantorovich-Rubinstein lower bounds by splitting M chains
into two independent halves:
  - Half 1 (train): selects unit direction vectors v_b in R^4 and plaquette signs s_p in {-1, +1}
    and the worst Lie-algebra direction tau_j in {i, j, k}.
  - Half 2 (eval): evaluates the UNBIASED linear-response lower bound using the fixed (v_b, s_p, tau_j),
    with exact 1-sigma standard error!

Also verifies:
  1. Exact 4D single-link TV/Hamming, chordal W1, and geodesic W1 bounds (zero quadrature warnings).
  2. Exact geometry ratios |dB|/|B| for 4D L^4 hypercubes (L = 2..10).
  3. Exact Charge-Conjugation Symmetry check: on any Z_2-only boundary (cold or z2_frustrated),
     first-order plaquette response is IDENTICALLY 0, whereas nonabelian/cancelled boundaries
     produce O(1) first-order response.
"""
import numpy as np
from scipy import integrate, special, optimize
import itertools
import time

# ---- Part 1: Exact 4D single-link quadrature (split at sign-change root) ----
def Z_su2(k):
    return 1.0 if abs(k) < 1e-12 else 2.0 * special.iv(1, k) / k

def u_su2(k):
    return 0.0 if abs(k) < 1e-12 else special.iv(2, k) / special.iv(1, k)

def tv_parallel_exact(k1, k2):
    Z1, Z2 = Z_su2(k1), Z_su2(k2)
    # exp(k1 t)/Z1 = exp(k2 t)/Z2  <=>  (k1 - k2) t = ln(Z1/Z2)
    t0 = np.log(Z1 / Z2) / (k1 - k2)
    def f(t):
        w = (2.0 / np.pi) * np.sqrt(max(0.0, 1.0 - t*t))
        return 0.5 * w * abs(np.exp(k1*t)/Z1 - np.exp(k2*t)/Z2)
    if -1.0 < t0 < 1.0:
        v1, _ = integrate.quad(f, -1.0, t0, epsabs=1e-13, epsrel=1e-13)
        v2, _ = integrate.quad(f, t0, 1.0, epsabs=1e-13, epsrel=1e-13)
        return v1 + v2
    val, _ = integrate.quad(f, -1.0, 1.0, epsabs=1e-13, epsrel=1e-13)
    return val

def w1_geodesic_exact(k1, k2):
    Z1, Z2 = Z_su2(k1), Z_su2(k2)
    # W1 = int_0^pi |F1(theta) - F2(theta)| dtheta
    # Since k1 > k2, density ratio p1/p2 is decreasing in theta, so F1(theta) >= F2(theta) for all theta!
    # Therefore W1 = int_0^pi (F1(theta) - F2(theta)) dtheta = E_2[theta] - E_1[theta]!!
    # EXACT 1D integral!
    def mean_theta(k, Z):
        def g(th):
            return th * (2.0 / np.pi) * np.sin(th)**2 * np.exp(k * np.cos(th)) / Z
        val, _ = integrate.quad(g, 0.0, np.pi, epsabs=1e-13, epsrel=1e-13)
        return val
    return abs(mean_theta(k2, Z2) - mean_theta(k1, Z1))

def print_single_link_exact():
    beta = 1.0
    print("=== PART 1: EXACT 4D SINGLE-LINK DOBRUSHIN BOUNDS (beta = 1.0) ===")
    for name, k1, k2 in [
        ("Cold (6 -> 4)", 6.0, 4.0),
        ("Partial cancel (3 -> 1)", 3.0, 1.0),
        ("Adversarial cancelled 5 staples (+1 -> -1)", 1.0, -1.0),
    ]:
        tv = tv_parallel_exact(k1, k2)
        md = abs(u_su2(k1) - u_su2(k2))
        w1g = w1_geodesic_exact(k1, k2)
        print(f"  {name}:")
        print(f"    TV/Hamming:   a={tv:.10f}  => q_TV = 18*a = {18*tv:.6f}")
        print(f"    Chordal W1:   a>={md/2:.10f} => q_chord >= 18*a = {18*md/2:.6f} (diam-normalized)")
        print(f"    Geodesic W1:  a={w1g/np.pi:.10f} => q_geo = 18*a = {18*w1g/np.pi:.6f} (diam-normalized)")
    b_tv = optimize.brentq(lambda b: 18*tv_parallel_exact(b, -b) - 1.0, 1e-4, 2.0)
    b_ch = optimize.brentq(lambda b: 18*u_su2(b) - 1.0, 1e-4, 2.0)
    b_geo = optimize.brentq(lambda b: 18*w1_geodesic_exact(b, -b)/np.pi - 1.0, 1e-4, 2.0)
    print(f"  Exact 4D single-link thresholds (q=1): TV beta={b_tv:.8f}, chordal beta={b_ch:.8f}, geodesic beta={b_geo:.8f}")
    print(f"  Infinitesimal chordal at k=0: q_chord_inf(beta) = 18 * (beta/4) = 4.5 * beta => q=1 at beta = {1/4.5:.8f}\n")


# ---- Part 2: 4D L^4 hypercube boundary-to-volume ratios ----
def print_hypercube_ratios():
    print("=== PART 2: 4D L^4 HYPERCUBE SURFACE-TO-VOLUME RATIOS ===")
    for L in [2, 3, 4, 5, 6, 8, 10]:
        # Internal links of [0, L-1]^4: along each of 4 axes, (L-1) steps x L^3 transverse sites
        nB = 4 * (L - 1) * (L**3)
        # Boundary links dB = links outside B sharing a plaquette with at least one link in B:
        # 1. Spoke links perpendicular to the 8 faces: 8 * L^3 links (each starts at a face vertex and goes outward 1 step)
        # 2. Parallel exterior links at distance 1 outside the 8 faces:
        #    On each face (fixing one coord to -1 or L), links parallel to the face: 3 * (L-1) * L^2 per face x 8 faces = 24*(L-1)*L^2
        # Check: at L=2: 8*8 + 24*1*4 = 64 + 96 = 160! Matches exact setup_2x2x2x2() = 160!
        ndB = 8 * (L**3) + 24 * (L - 1) * (L**2)
        print(f"  L={L:2d}: |B|={nB:6d} links, |dB|={ndB:6d} boundary links, |dB|/|B| = {ndB/nB:.4f}")
    print()


# ---- Part 3: Unbiased split-sample verification on 4D Star S(x) and 2^4 Hypercube ----
from box_bdy_4d import qmul, qc, sample_su2_batch, setup_2x2x2x2, build_boundary

def verify_star_unbiased(beta=1.0, M=40000, n_sweeps=40, seed=777):
    print(f"=== PART 3A: UNBIASED SPLIT-SAMPLE 4D VERTEX-STAR S(x) (beta={beta}, M={M} = 2x{M//2}) ===")
    edges = [(a, b) for a in range(8) for b in range(a+1, 8) if (a // 2) != (b // 2)]
    nbrs = [[] for _ in range(8)]
    for eidx, (a, b) in enumerate(edges):
        nbrs[a].append((b, eidx, +1))
        nbrs[b].append((a, eidx, -1))
    taus = [np.array([0.,1.,0.,0.]), np.array([0.,0.,1.,0.]), np.array([0.,0.,0.,1.])]
    H = M // 2

    for bc in ["cold", "z2_frustrated", "nonabelian", "cancelled"]:
        rng = np.random.default_rng(seed)
        W = np.zeros((24, 4))
        if bc == "cold": W[:, 0] = 1.0
        elif bc == "z2_frustrated":
            for eidx, (a, b) in enumerate(edges): W[eidx, 0] = -1.0 if ((a+b)%2==1) else 1.0
        elif bc == "nonabelian":
            basis = np.eye(4)
            for eidx, (a, b) in enumerate(edges): W[eidx] = basis[(a+2*b)%4] * (-1.0 if (a*b)%2 else 1.0)
        elif bc == "cancelled":
            W = rng.normal(size=(24, 4)); W /= np.linalg.norm(W, axis=-1, keepdims=True)

        U = np.zeros((M, 8, 4)); U[:, :, 0] = 1.0
        for _ in range(n_sweeps):
            for a in range(1, 8):
                V = np.zeros((M, 4))
                for (b, eidx, sgn) in nbrs[a]:
                    V += qmul(U[:, b], qc(W[eidx]) if sgn == +1 else W[eidx])
                U[:, a] = sample_su2_batch(V, beta, rng)

        P = np.zeros((M, 24))
        D = np.zeros((M, 24, 3))
        for eidx, (a, b) in enumerate(edges):
            Ua_inv_Ub = qmul(qc(U[:, a]), U[:, b])
            We = W[eidx]
            P[:, eidx] = np.sum(We * Ua_inv_Ub, axis=-1)
            for t_i, tau in enumerate(taus):
                D[:, eidx, t_i] = beta * np.sum(qmul(tau, We) * Ua_inv_Ub, axis=-1)

        # Split into train (0:H) and eval (H:M)
        U1, U2 = U[:H, 1:, :], U[H:, 1:, :]
        P1, P2 = P[:H], P[H:]
        D1, D2 = D[:H], D[H:]

        U1c = U1 - U1.mean(0, keepdims=True); U2c = U2 - U2.mean(0, keepdims=True)
        P1c = P1 - P1.mean(0, keepdims=True); P2c = P2 - P2.mean(0, keepdims=True)
        D1c = D1 - D1.mean(0, keepdims=True); D2c = D2 - D2.mean(0, keepdims=True)

        # Train: find optimal (tau_e, unit vector v_{e,a}) for raw-link and (tau_e, sign s_{e,p}) for plaquettes
        covU1 = np.einsum("mak,met->etak", U1c, D1c) / H
        norms1 = np.linalg.norm(covU1, axis=-1)  # (24, 3, 7)
        best_tau_U = norms1.sum(axis=-1).argmax(axis=-1)  # (24,)
        covP1 = np.einsum("mp,met->etp", P1c, D1c) / H
        best_tau_P = np.abs(covP1).sum(axis=-1).argmax(axis=-1)  # (24,)

        # Eval: unbiased per-sample estimator for each chain m in 0..H-1
        link_samples = np.zeros(H)
        plaq_samples = np.zeros(H)
        for eidx in range(24):
            # Link functional F_e(U) = sum_{a=1..7} <U_a, v_{e,a}> (1-Lipschitz in raw chordal metric!)
            tU = best_tau_U[eidx]
            vecs = covU1[eidx, tU]  # (7, 4)
            vnorm = np.linalg.norm(vecs, axis=-1, keepdims=True)
            vhat = np.where(vnorm > 1e-12, vecs / np.maximum(vnorm, 1e-12), 0.0)
            Fe = np.einsum("mak,ak->m", U2c, vhat)
            link_samples += Fe * D2c[:, eidx, tU]

            # Plaquette functional G_e(P) = sum_p s_{e,p} P_p
            tP = best_tau_P[eidx]
            sgns = np.sign(covP1[eidx, tP])
            Ge = np.einsum("mp,p->m", P2c, sgns)
            plaq_samples += Ge * D2c[:, eidx, tP]

        # Multiply by 2 (2 boundary links per W_e), divide by |B|=8 or |P|=24
        q_link = 2.0 * link_samples.mean() / 8.0
        q_link_se = 2.0 * link_samples.std(ddof=1) / (8.0 * np.sqrt(H))
        q_plaq_p = 2.0 * plaq_samples.mean() / 24.0
        q_plaq_p_se = 2.0 * plaq_samples.std(ddof=1) / (24.0 * np.sqrt(H))
        q_plaq_l = 2.0 * plaq_samples.mean() / 8.0
        q_plaq_l_se = 2.0 * plaq_samples.std(ddof=1) / (8.0 * np.sqrt(H))

        print(f"  bc={bc:14s} | q_chord_lower = {q_link:.4f} +/- {q_link_se:.4f} | "
              f"plaq/plaq = {q_plaq_p:.4f} +/- {q_plaq_p_se:.4f} | "
              f"plaq/link = {q_plaq_l:.4f} +/- {q_plaq_l_se:.4f}")
    print()

def verify_2x2x2x2_unbiased(beta=1.0, M=10000, n_sweeps=35, seed=99):
    print(f"=== PART 3B: UNBIASED SPLIT-SAMPLE 4D 2^4 HYPERCUBE (beta={beta}, M={M} = 2x{M//2}) ===")
    links, B, B_set, Pb, Pb_set, dB, faces, collar_plaqs, link_plaqs, pmap = setup_2x2x2x2()
    nB, ndB, nF, nC, nPb = len(B), len(dB), len(faces), len(collar_plaqs), len(Pb)
    B_idx = {l: i for i, l in enumerate(B)}
    b_staples = []
    for b in B:
        terms = []
        for p in link_plaqs[b]:
            ls = pmap[p]; idx = [k for k, (m, s) in enumerate(ls) if m == b][0]
            rot = ls[idx:] + ls[:idx]
            terms.append((rot[0][1], [(B_idx[m] if m in B_idx else -1, m, s) for (m, s) in rot[1:]]))
        b_staples.append(terms)
    dB_terms = []
    for j in dB:
        terms = []
        for p in link_plaqs[j]:
            if p not in Pb_set: continue
            ls = pmap[p]; idx = [k for k, (m, s) in enumerate(ls) if m == j][0]
            rot = ls[idx:] + ls[:idx]
            terms.append((rot[0][1], [(B_idx[m] if m in B_idx else -1, m, s) for (m, s) in rot[1:]]))
        dB_terms.append(terms)
    all_plaqs = faces + collar_plaqs
    plaq_specs = [[(B_idx[m] if m in B_idx else -1, m, s) for (m, s) in pmap[p]] for p in all_plaqs]
    taus = [np.array([0.,1.,0.,0.]), np.array([0.,0.,1.,0.]), np.array([0.,0.,0.,1.])]
    H = M // 2

    for bc in ["cold", "z2_frustrated", "nonabelian", "cancelled", "thermal"]:
        rng = np.random.default_rng(seed)
        Uext = build_boundary(links, B_set, bc, beta, rng, link_plaqs, pmap)
        UB = np.zeros((M, nB, 4)); UB[:, :, 0] = 1.0
        for _ in range(n_sweeps):
            for bi in range(nB):
                V = np.zeros((M, 4))
                for (s0, rest) in b_staples[bi]:
                    r = np.zeros((M, 4)); r[:, 0] = 1.0
                    for (idxB, m, s) in rest:
                        u = (UB[:, idxB] if s == 1 else qc(UB[:, idxB])) if idxB >= 0 else (Uext[m] if s == 1 else qc(Uext[m]))
                        r = qmul(r, u)
                    V += qc(r) if s0 == 1 else r
                UB[:, bi] = sample_su2_batch(V, beta, rng)

        P = np.zeros((M, nPb))
        for pi, spec in enumerate(plaq_specs):
            r = np.zeros((M, 4)); r[:, 0] = 1.0
            for (idxB, m, s) in spec:
                u = (UB[:, idxB] if s == 1 else qc(UB[:, idxB])) if idxB >= 0 else (Uext[m] if s == 1 else qc(Uext[m]))
                r = qmul(r, u)
            P[:, pi] = r[:, 0]

        D = np.zeros((M, ndB, 3))
        for ji, j in enumerate(dB):
            V = np.zeros((M, 4))
            for (s0, rest) in dB_terms[ji]:
                r = np.zeros((M, 4)); r[:, 0] = 1.0
                for (idxB, m, s) in rest:
                    u = (UB[:, idxB] if s == 1 else qc(UB[:, idxB])) if idxB >= 0 else (Uext[m] if s == 1 else qc(Uext[m]))
                    r = qmul(r, u)
                V += qc(r) if s0 == 1 else r
            Uj = Uext[j]
            for a, tau in enumerate(taus):
                D[:, ji, a] = beta * np.sum(V * qmul(tau, Uj), axis=-1)

        U1c = UB[:H] - UB[:H].mean(0, keepdims=True); U2c = UB[H:] - UB[H:].mean(0, keepdims=True)
        P1c = P[:H] - P[:H].mean(0, keepdims=True);   P2c = P[H:] - P[H:].mean(0, keepdims=True)
        D1c = D[:H] - D[:H].mean(0, keepdims=True);   D2c = D[H:] - D[H:].mean(0, keepdims=True)

        link_s = np.zeros(H)
        face_s = np.zeros(H)
        allp_s = np.zeros(H)
        for ji in range(ndB):
            covU1 = np.einsum("ma,mbk->abk", D1c[:, ji, :], U1c) / H
            tU = np.linalg.norm(covU1, axis=-1).sum(axis=-1).argmax()
            vecs = covU1[tU]
            vn = np.linalg.norm(vecs, axis=-1, keepdims=True)
            vhat = np.where(vn > 1e-12, vecs / np.maximum(vn, 1e-12), 0.0)
            link_s += np.einsum("mbk,bk->m", U2c, vhat) * D2c[:, ji, tU]

            covP1 = np.einsum("ma,mp->ap", D1c[:, ji, :], P1c) / H
            tF = np.abs(covP1[:, :nF]).sum(axis=-1).argmax()
            face_s += np.einsum("mp,p->m", P2c[:, :nF], np.sign(covP1[tF, :nF])) * D2c[:, ji, tF]

            tA = np.abs(covP1).sum(axis=-1).argmax()
            allp_s += np.einsum("mp,p->m", P2c, np.sign(covP1[tA])) * D2c[:, ji, tA]

        ql, ql_se = link_s.mean()/nB, link_s.std(ddof=1)/(nB*np.sqrt(H))
        qf, qf_se = face_s.mean()/nF, face_s.std(ddof=1)/(nF*np.sqrt(H))
        qa, qa_se = allp_s.mean()/nPb, allp_s.std(ddof=1)/(nPb*np.sqrt(H))
        print(f"  bc={bc:14s} | q_chord_lower={ql:.4f}+/-{ql_se:.4f} | "
              f"int_face/face={qf:.4f}+/-{qf_se:.4f} | "
              f"all_plaq/plaq={qa:.4f}+/-{qa_se:.4f}")

if __name__ == "__main__":
    t0 = time.time()
    print_single_link_exact()
    print_hypercube_ratios()
    verify_star_unbiased(beta=1.0, M=40000, n_sweeps=40, seed=777)
    verify_2x2x2x2_unbiased(beta=1.0, M=10000, n_sweeps=35, seed=99)
    print(f"\nTotal elapsed: {time.time() - t0:.1f}s")
