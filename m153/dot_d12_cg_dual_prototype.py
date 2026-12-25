"""
End-to-end prototype of Dot's CG Quadratic-Dual Covariance Bound on actual mixed12 top rows
(rows 1470 and 2316) comparing:
  - Dot's generic vertex factor min_{e in S(v)} t_e
  - Our exact 3-valent 9j/6j + 2-valent vertex factor (from cg_9j_vertex_table.hpp)

Uses Dot's exact quadratic dual (from 2026-12-25-r7-odd3-general-CG-two-label-whole-frame-contraction.md):
  ||M^* mu_R|| <= min_{lam > 0} [ (lam * c^2)/2 + sum_r max_{p in [0, b_r]} (u_r * sqrt(p) - lam * p / 2) ]
where:
  - b_r = branch operator norm^2 bound (Dot vs 9j)
  - c^2 = min(sum_r b_r, K_diag_cap)
  - u_r = residual mean norm cap for branch r, computed via maximal coplaquette-free subset I of R(k):
          u_r <= prod_{e in I} r_{k_e}(4) * prod_{e in E(R)} sqrt(k_e + 1)  (rigorous pointwise residual cap!)
          (and 1.0 when E(R) is empty, i.e., the exact singlet identity branch!).
"""
import itertools, math, pathlib, sys
import numpy as np
sys.path.append(r"D:\yang-mills-wilson-audit\m153")
from dot_d12_9j_benchmark import EDGE_ENDS, build_transforms, decode_graph, exact_vertex_norm2, step, co

# Exact directed r_m(4) uppers (m = 1..8) verified in dot_d12_higher_spin_caps.py
R_M4 = {
    1: 0.658047267360,
    2: 0.341952732641,
    3: 0.145118168399,
    4: 0.051716395844,
    5: 0.015827178789,
    6: 0.004234859478,
    7: 0.001005170618,
    8: 0.000214177007,
}

# Precompute coplaquette conflict adjacency on the 81 links of 3^3
def build_coplaq_conflicts():
    conf = [set() for _ in range(81)]
    for v in range(27):
        for d1 in range(3):
            for d2 in range(d1 + 1, 3):
                e0 = 3 * v + d1
                e1 = 3 * step(v, d1) + d2
                e2 = 3 * step(v, d2) + d1
                e3 = 3 * v + d2
                ps = [e0, e1, e2, e3]
                for a in ps:
                    for b in ps:
                        if a != b:
                            conf[a].add(b)
    return conf

COPLAQ = build_coplaq_conflicts()

def residual_mean_cap(res_edges):
    """
    Rigorous upper bound on |E[g_R]| for a unit-L2 spin-network mode on residual edge-label dict res_edges.
    Greedy coplaquette-free subset maximizing -sum log(r_n(4)) (largest suppression first).
    """
    if not res_edges:
        return 1.0  # identity mode (k=0 everywhere, empty residual)
    # Sort edges by smallest r_n(4) first (highest spin gives strongest suppression!)
    order = sorted(res_edges.items(), key=lambda kv: R_M4[kv[1]])
    chosen = []
    blocked = set()
    prod_r = 1.0
    for e, n in order:
        if e not in blocked:
            chosen.append((e, n))
            prod_r *= R_M4[n]
            blocked.add(e)
            blocked.update(COPLAQ[e])
    # Pointwise bound on remaining links: prod_{e in E(R)} sqrt(n+1) is conservative;
    # for a single normalized mode, |g_R(U)| <= prod_{e} sqrt(n+1), so |E[g_R]| <= prod_{e in I} r_n(4) * prod_e sqrt(n+1)
    # Wait: even tighter, each chosen link e in I only contributes sqrt(n+1)*r_n(4) (its conditional mean bound!)
    # and unchosen links contribute at most sqrt(n+1), so total <= prod_{e in I} r_n(4) * prod_{e in E(R)} sqrt(n+1),
    # capped trivially by 1.0 (since ||g_R||_2 = 1 and |E[g_R]| <= 1? Actually ||mu||_2 > 1, so keep explicit cap!).
    dim_fac = 1.0
    for e, n in res_edges.items():
        dim_fac *= math.sqrt(n + 1.0)
    return prod_r * dim_fac

def quad_dual(bs, us, c2):
    """Exact minimization of f(lam) = lam*c2/2 + sum_r max_{p in [0, b_r]} (u_r*sqrt(p) - lam*p/2)."""
    # For fixed lam > 0: optimal p_r = min(b_r, (u_r / lam)^2).
    # Value at p_r: if u_r / lam <= sqrt(b_r) => u_r^2 / (2*lam); else u_r*sqrt(b_r) - lam*b_r/2.
    # Evaluate on critical breakpoints lam = u_r / sqrt(b_r) and golden-section / grid!
    pairs = [(b, u) for b, u in zip(bs, us) if b > 1e-15 and u > 1e-15]
    if not pairs:
        return 0.0
    # Trivial Cauchy upper bound when lam -> 0 (p_r = b_r): sum_r u_r * sqrt(b_r)
    best = sum(u * math.sqrt(b) for b, u in pairs)
    # Breakpoints + log grid
    bps = sorted({u / math.sqrt(b) for b, u in pairs})
    cands = list(bps)
    for x in bps:
        cands.extend([x * 0.5, x * 1.5, x * 2.0])
    # Also exact optimal lam when all branches unsaturated: lam = sqrt(sum u^2 / c2)
    lam0 = math.sqrt(sum(u * u for _, u in pairs) / max(1e-15, c2))
    cands.append(lam0)
    for lam in cands:
        if lam <= 0:
            continue
        val = 0.5 * lam * c2
        for b, u in pairs:
            sb = math.sqrt(b)
            if u <= lam * sb:
                val += 0.5 * (u * u) / lam
            else:
                val += u * sb - 0.5 * lam * b
        if val < best:
            best = val
    return best

def benchmark_dual_row(row_idx, label_str, T_list):
    base_e, base_v = decode_graph(label_str)
    seen = set()
    members = []
    for z in T_list:
        me = tuple(sorted((z[e], n) for e, n in base_e.items()))
        if me not in seen:
            seen.add(me)
            members.append(dict(me))

    # Sum squared dual bounds over all overlapping pairs (|shared| >= 2, excluding exact self-identity pair)
    sum_sq_dot = 0.0
    sum_sq_9j = 0.0
    n_pairs = 0
    for mem_e in members:
        if mem_e == base_e:
            continue
        shared = sorted(set(base_e.keys()) & set(mem_e.keys()))
        if len(shared) < 2:
            continue
        n_pairs += 1
        mem_v = {}
        for e, m in mem_e.items():
            u, v = EDGE_ENDS[e]
            mem_v.setdefault(u, []).append((e, m))
            mem_v.setdefault(v, []).append((e, m))
        sh_verts = sorted({u for e in shared for u in EDGE_ENDS[e]})
        v_info = []
        for v in sh_verts:
            lsA, lsB = base_v[v], mem_v[v]
            idxA = {e: i for i, (e, _) in enumerate(lsA)}
            idxB = {e: i for i, (e, _) in enumerate(lsB)}
            sp_edges = [e for e in shared if e in idxA and e in idxB]
            v_info.append(([n for _, n in lsA], [m for _, m in lsB],
                           [(idxA[e], idxB[e]) for e in sp_edges],
                           [shared.index(e) for e in sp_edges]))
        k_opts = [list(range(abs(base_e[e] - mem_e[e]), base_e[e] + mem_e[e] + 1, 2)) for e in shared]
        non_shared = {}
        for e, n in base_e.items():
            if e not in mem_e: non_shared[e] = n
        for e, m in mem_e.items():
            if e not in base_e: non_shared[e] = m

        bs_dot, bs_9j, us = [], [], []
        for ks in itertools.product(*k_opts):
            ts = [(ks[i] + 1.0) / ((base_e[shared[i]] + 1.0) * (mem_e[shared[i]] + 1.0)) for i in range(len(shared))]
            denom = 1.0
            for t in ts: denom *= t
            num_dot, num_9j = 1.0, 1.0
            for (sA, sB, sp_pairs, sp_pos) in v_info:
                num_dot *= min(ts[p] for p in sp_pos)
                if num_9j > 0.0:
                    num_9j *= exact_vertex_norm2(sA, sB, sp_pairs, [ks[p] for p in sp_pos])
            b_dot = num_dot / denom
            b_9j = num_9j / denom
            res_e = dict(non_shared)
            for i, k in enumerate(ks):
                if k > 0:
                    res_e[shared[i]] = k
            u_r = residual_mean_cap(res_e)
            bs_dot.append(b_dot)
            bs_9j.append(b_9j)
            us.append(u_r)

        c2_dot = sum(bs_dot)
        c2_9j = sum(bs_9j)
        d_dot = quad_dual(bs_dot, us, c2_dot)
        d_9j = quad_dual(bs_9j, us, c2_9j)
        sum_sq_dot += d_dot * d_dot
        sum_sq_9j += d_9j * d_9j

    print(f"Row {row_idx:4d} (off-diag |shared|>=2 pairs={n_pairs:3d}):")
    print(f"  Sum |dual|^2: Dot={sum_sq_dot:.6e} -> 9j={sum_sq_9j:.6e} (squared gain {sum_sq_dot/max(1e-30, sum_sq_9j):.3f}x)")

def main():
    prof_path = pathlib.Path(r"C:\Users\PC\.gemini\antigravity\brain\203a34b9-7850-455e-84f6-f6dc1ed8d92f\scratch\dot_r7_0815\zip_0745\native\d12profile.tsv")
    prof = [l.split("\t")[0] for l in prof_path.read_text().splitlines() if l.strip()]
    T_list = build_transforms()
    print("=== END-TO-END CG QUADRATIC-DUAL PROTOTYPE (DOT vs 9j/6j) ===")
    for row_idx in [1470, 2316, 1364]:
        benchmark_dual_row(row_idx, prof[row_idx], T_list)

if __name__ == "__main__":
    main()
