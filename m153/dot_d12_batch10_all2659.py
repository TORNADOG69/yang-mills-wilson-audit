"""
Batch 10: Complete Intra-Orbit CG Quadratic-Dual Evaluation Across ALL 2,659 Mixed12 Rows
(Diagonal + 0-Shared + 1-Shared + >=2-Shared, all 2,812,806 invariant modes, exact 1e-12 units).

Uses:
  - Exact 2-valent, 3-valent (cg_9j_vertex_table), and 4-valent (cg_4val_vertex_table) vertex norms
    (falling back safely to Dot's min t_e for any vertex with >4 legs or spins >3).
  - Proved Spanning-Forest Chordal Residual Cap Theorem (Batch 9A):
        ||mu_{R(k)}||_2 <= (prod_{c in C} (k_c + 1)) * (prod_{e in I} r_{k_e}(4)),
    with exact 0 whenever any vertex fails SU(2) admissibility or R(k) has a bridge with k_e >= 1.
  - Exact mode multiplicity: ||M^* mu_R||_2^2 on H_A (x) H_B ALREADY sums over all t_A * t_B
    orthonormal mode pairs for each fixed support pair (A, B).
  - Exact centered covariance:
      * Diagonal (A = B): ||C_AA||_HS^2 <= ||G_AA||_HS^2 = ||M^* mu_R||_2^2 (PSD dominance).
      * Off-diagonal (A != B): ||C_AB||_HS <= ||M^* mu_R||_2 + ||mu_A||_2 * ||mu_B||_2.

Scope note: This computes the complete INTRA-ORBIT (block-diagonal, row i x row i) mixed12 self
sum across all 2,659 rows. Inter-row (row i x row j, i != j) pairs are NOT included here; for the
full mixed12 self bound including all inter-row pairs, Dot's complete 08:15 assembly (0.000469032332)
remains the active complete upper bound until inter-row CG is implemented.
"""
import itertools, json, math, pathlib, sys, time
import numpy as np
from scipy import special
sys.path.append(r"D:\yang-mills-wilson-audit\m153")
from dot_d12_9j_benchmark import EDGE_ENDS, build_transforms, decode_graph, exact_vertex_norm2
from dot_d12_cg_dual_prototype import R_M4, COPLAQ, quad_dual

# Exact r_n(1) = I_{n+1}(1) / I_1(1)
R1 = {n: float(special.iv(n + 1, 1.0) / special.iv(1, 1.0)) for n in range(1, 9)}

# Extend R_M4 safely up to n = 10 using our exact directed uppers from dot_d12_higher_spin_caps.py
R_M4_EXT = dict(R_M4)
R_M4_EXT[9] = 0.000041374088
R_M4_EXT[10] = 0.000007306572

def chordal_residual_cap(res_edges):
    """
    Exact proved Spanning-Forest Chordal Residual Cap (Batch 9A):
      - Returns 1.0 if res_edges is empty (singlet identity mode).
      - Returns 0.0 if any vertex fails SU(2) parity/triangle admissibility or any edge is a bridge.
      - Otherwise returns (prod_{c in C} (k_c + 1)) * (prod_{e in I} r_{k_e}(4)),
        where C = E \ F (max-weight spanning forest F by weight k_e) and I is greedy coplaquette-free.
    """
    if not res_edges:
        return 1.0
    # 1. Build vertex incidence & check SU(2) admissibility (parity + triangle inequality at every vertex)
    v_adj = {}
    for e, k in res_edges.items():
        u, v = EDGE_ENDS[e]
        v_adj.setdefault(u, []).append((v, e, k))
        v_adj.setdefault(v, []).append((u, e, k))
    for v, inc in v_adj.items():
        if len(inc) == 1:
            return 0.0  # degree-1 dangling edge with k >= 1 is a bridge -> exact 0
        s = 0
        mx = 0
        for (_, _, k) in inc:
            s += k
            if k > mx: mx = k
        if (s & 1) != 0 or 2 * mx > s:
            return 0.0  # fails SU(2) parity or triangle admissibility -> exact 0

    # 2. Fast Tarjan bridge check (any cut-edge with k >= 1 forces exact 0 by Haar invariance)
    disc = {}
    low = {}
    timer = [0]
    has_bridge = [False]
    for start in v_adj:
        if start in disc:
            continue
        # Iterative Tarjan DFS
        stack = [(start, -1, 0)]
        disc[start] = low[start] = timer[0]
        timer[0] += 1
        while stack:
            u, pe, idx = stack[-1]
            inc = v_adj[u]
            if idx < len(inc):
                stack[-1] = (u, pe, idx + 1)
                w, e, _ = inc[idx]
                if e == pe:
                    continue
                if w not in disc:
                    disc[w] = low[w] = timer[0]
                    timer[0] += 1
                    stack.append((w, e, 0))
                else:
                    if disc[w] < low[u]:
                        low[u] = disc[w]
            else:
                stack.pop()
                if stack:
                    parent = stack[-1][0]
                    if low[u] < low[parent]:
                        low[parent] = low[u]
                    if low[u] > disc[parent]:
                        has_bridge[0] = True
                        break
        if has_bridge[0]:
            return 0.0

    # 3. Max-weight spanning forest F (Kruskal sorted by descending k_e) -> minimizes prod_{c in C} (k_c + 1)
    parent_uf = {v: v for v in v_adj}
    def find(x):
        while parent_uf[x] != x:
            parent_uf[x] = parent_uf[parent_uf[x]]
            x = parent_uf[x]
        return x
    sorted_e = sorted(res_edges.items(), key=lambda kv: -kv[1])
    chord_prod = 1.0
    for e, k in sorted_e:
        u, v = EDGE_ENDS[e]
        ru, rv = find(u), find(v)
        if ru != rv:
            parent_uf[ru] = rv
        else:
            chord_prod *= (k + 1.0)

    # 4. Greedy coplaquette-free subset I maximizing -sum log r_k(4) (largest k first)
    blocked = set()
    r_prod = 1.0
    for e, k in sorted_e:
        if e not in blocked:
            r_prod *= R_M4_EXT[k]
            blocked.add(e)
            blocked.update(COPLAQ[e])
    return chord_prod * r_prod


def eval_pair_dual(base_e, base_v, mem_e, shared, non_shared):
    """Evaluate CG quadratic dual ||M^* mu_R||_2 for a pair with |shared| >= 2 using exact vertex norms."""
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
        sp_pairs = [(idxA[e], idxB[e]) for e in sp_edges]
        sp_pos = [shared.index(e) for e in sp_edges]
        # Parity of non-shared legs at vertex v (must match sum of k_e mod 2 for residual admissibility!)
        ns_par = (sum(n for e, n in lsA if e not in idxB) + sum(m for e, m in lsB if e not in idxA)) & 1
        v_info.append(([n for _, n in lsA], [m for _, m in lsB], sp_pairs, sp_pos, ns_par))

    # Precompute legal k options per shared edge
    n_sh = len(shared)
    k_opts = [list(range(abs(base_e[e] - mem_e[e]), base_e[e] + mem_e[e] + 1, 2)) for e in shared]
    # Fast recursive backtracking over shared edges with early 2-valent & vertex-parity pruning!
    # Map each vertex to its maximum edge index in `shared` so we check vertex norm as soon as all its shared edges are assigned!
    vert_check_at = [[] for _ in range(n_sh)]
    for vi, (_, _, _, sp_pos, _) in enumerate(v_info):
        vert_check_at[max(sp_pos)].append(vi)

    ks_cur = [0] * n_sh
    ts_cur = [0.0] * n_sh
    bs = []
    us = []

    def dfs(pos, denom_acc, num_acc):
        if pos == n_sh:
            res_e = dict(non_shared)
            for i in range(n_sh):
                if ks_cur[i] > 0:
                    res_e[shared[i]] = ks_cur[i]
            u_r = chordal_residual_cap(res_e)
            if u_r > 0.0:
                bs.append(num_acc / denom_acc)
                us.append(u_r)
            return
        e = shared[pos]
        dn_dm = (base_e[e] + 1.0) * (mem_e[e] + 1.0)
        for k in k_opts[pos]:
            ks_cur[pos] = k
            t = (k + 1.0) / dn_dm
            ts_cur[pos] = t
            n_new = num_acc
            ok = True
            for vi in vert_check_at[pos]:
                sA, sB, sp_pairs, sp_pos, ns_par = v_info[vi]
                # Parity check first (instant!)
                if ((sum(ks_cur[p] for p in sp_pos) + ns_par) & 1) != 0:
                    ok = False; break
                vn = exact_vertex_norm2(sA, sB, sp_pairs, [ks_cur[p] for p in sp_pos])
                if vn <= 1e-13:
                    ok = False; break
                n_new *= vn
            if ok:
                dfs(pos + 1, denom_acc * t, n_new)

    dfs(0, 1.0, 1.0)
    if not bs:
        return 0.0
    return quad_dual(bs, us, sum(bs))


def main():
    t0 = time.time()
    base_dir = pathlib.Path(r"C:\Users\PC\.gemini\antigravity\brain\203a34b9-7850-455e-84f6-f6dc1ed8d92f\scratch\dot_r7_0815")
    prof_lines = [l.split("\t") for l in (base_dir / "zip_0745/native/d12profile.tsv").read_text().splitlines() if l.strip()]
    old = {x["d"]: x for x in map(json.loads, (base_dir / "r7-dec25-q48-0745/d12fast_results.jsonl").read_text().splitlines())}
    a12 = old[12]["rows"]
    assert len(prof_lines) == 2659 and len(a12) == 2659

    # Load assembled 08:15 self per row for comparison
    e12_0815 = [int(x[3]) for x in a12]
    q = base_dir / "r7-dec25-q48-0815"
    done = 0
    for l in (q / "d12local_12.txt").read_text().splitlines():
        t = l.split()
        if not t or t[0] == "TOTAL" or len(t) != 5: continue
        e12_0815[done] = min(e12_0815[done], int(t[3])); done += 1
    for fn in [q / "d12selected_12.txt", q / "d12selected_extra_12.txt"]:
        for l in fn.read_text().splitlines():
            t = l.split()
            if len(t) != 6 or t[0] == "TOTAL": continue
            e12_0815[int(t[0])] = min(e12_0815[int(t[0])], int(t[4]))

    T_list = build_transforms()
    print(f"=== BATCH 10: ALL 2,659 MIXED12 ROWS (DIAG + 0-SH + 1-SH + >=2-SH, EXACT 1e-12 UNITS) ===")

    tot_diag = 0.0
    tot_sh0 = 0.0
    tot_sh1 = 0.0
    tot_sh2 = 0.0
    tot_neut = 0.0
    tot_doub = 0.0
    tot_modes = 0
    per_row_results = []

    for row_idx in range(2659):
        label_str = prof_lines[row_idx][0]
        q_charge = int(prof_lines[row_idx][1])
        t_mult = int(prof_lines[row_idx][2])
        N_exp = int(prof_lines[row_idx][3])
        base_e, base_v = decode_graph(label_str)

        lam_a = 1.0
        for n in base_e.values():
            lam_a *= R1[n]
        u_self = chordal_residual_cap(base_e)
        mu2_pair = u_self * u_self  # ||mu_A||_2 * ||mu_B||_2 <= u_self^2

        # Precompute coplaquette neighborhood of base_e for O(1) disjoint-support fast path
        base_set = set(base_e.keys())
        base_coplaq = set(base_set)
        for e in base_set:
            base_coplaq.update(COPLAQ[e])

        # Enumerate distinct orbit members
        seen = set()
        members = []
        for z in T_list:
            me = tuple(sorted((z[e], n) for e, n in base_e.items()))
            if me not in seen:
                seen.add(me)
                members.append(dict(me))
        N = len(members)
        assert N == N_exp, f"Row {row_idx}: N={N} != {N_exp}"
        tot_modes += N * t_mult

        # 1. Diagonal (mem == base): centered ||C_AA||_HS^2 <= ||G_AA||_HS^2 = dual(base, base)^2
        d_diag = eval_pair_dual(base_e, base_v, base_e, sorted(base_e.keys()), {})
        sq_diag = d_diag * d_diag

        # 2. Off-diagonal pairs (mem != base): 0-shared, 1-shared, >=2-shared
        sq_sh0 = 0.0
        sq_sh1 = 0.0
        sq_sh2 = 0.0
        for mem_e in members:
            if mem_e == base_e:
                continue
            shared = [e for e in base_e if e in mem_e]
            n_sh = len(shared)
            if n_sh == 0:
                # Check if coplaquette-disjoint from base_e!
                if base_coplaq.isdisjoint(mem_e.keys()):
                    u_ab = mu2_pair  # exact: F(A) U F(B) and I(A) U I(B) are completely disjoint!
                else:
                    res_e = dict(base_e)
                    res_e.update(mem_e)
                    u_ab = chordal_residual_cap(res_e)
                cov_ub = u_ab + mu2_pair
                sq_sh0 += cov_ub * cov_ub
            elif n_sh == 1:
                e0 = shared[0]
                n0, m0 = base_e[e0], mem_e[e0]
                non_sh = {e: n for e, n in base_e.items() if e != e0}
                for e, m in mem_e.items():
                    if e != e0: non_sh[e] = m
                bs, us = [], []
                for k in range(abs(n0 - m0), n0 + m0 + 1, 2):
                    res_e = dict(non_sh)
                    if k > 0: res_e[e0] = k
                    u_r = chordal_residual_cap(res_e)
                    if u_r > 0.0:
                        bs.append((k + 1.0) / ((n0 + 1.0) * (m0 + 1.0)))
                        us.append(u_r)
                d1 = quad_dual(bs, us, sum(bs)) if bs else 0.0
                cov_ub = d1 + mu2_pair
                sq_sh1 += cov_ub * cov_ub
            else:
                shared.sort()
                non_sh = {e: n for e, n in base_e.items() if e not in mem_e}
                for e, m in mem_e.items():
                    if e not in base_e: non_sh[e] = m
                d2 = eval_pair_dual(base_e, base_v, mem_e, shared, non_sh)
                cov_ub = d2 + mu2_pair
                sq_sh2 += cov_ub * cov_ub

        fac = N * (lam_a ** 2) * 1e12
        e_diag = fac * sq_diag
        e_sh0 = fac * sq_sh0
        e_sh1 = fac * sq_sh1
        e_sh2 = fac * sq_sh2
        e_row = e_diag + e_sh0 + e_sh1 + e_sh2

        tot_diag += e_diag
        tot_sh0 += e_sh0
        tot_sh1 += e_sh1
        tot_sh2 += e_sh2
        if q_charge == 0:
            tot_neut += e_row
        else:
            tot_doub += e_row
        per_row_results.append((row_idx, q_charge, t_mult, N, e12_0815[row_idx], e_row, e_diag, e_sh0, e_sh1, e_sh2))

        if (row_idx + 1) % 500 == 0 or row_idx == 2658:
            tot_all = tot_diag + tot_sh0 + tot_sh1 + tot_sh2
            print(f"  [{row_idx+1:4d}/2659] t={time.time()-t0:5.1f}s | cum intra-orbit={tot_all:12.1f} "
                  f"(diag={tot_diag:10.1f}, sh0={tot_sh0:9.1f}, sh1={tot_sh1:10.1f}, sh2={tot_sh2:10.1f})")

    tot_all = tot_diag + tot_sh0 + tot_sh1 + tot_sh2
    print("\n=== BATCH 10 COMPLETE SUMMARY (ALL 2,659 ROWS, 2,812,806 MODES, 1e-12 UNITS) ===")
    print(f"  Total modes verified:          {tot_modes}")
    print(f"  Diagonal (A = B):              {tot_diag:14.2f}  ({tot_diag/1e12:.12f})")
    print(f"  0-shared (disjoint A != B):    {tot_sh0:14.2f}  ({tot_sh0/1e12:.12f})")
    print(f"  1-shared (|S| = 1):            {tot_sh1:14.2f}  ({tot_sh1/1e12:.12f})")
    print(f"  >=2-shared (|S| >= 2):         {tot_sh2:14.2f}  ({tot_sh2/1e12:.12f})")
    print(f"  TOTAL INTRA-ORBIT MIXED12:     {tot_all:14.2f}  ({tot_all/1e12:.12f})")
    print(f"    Neutral sector (q=0):        {tot_neut:14.2f}  ({tot_neut/1e12:.12f})")
    print(f"    Double-center sector (q!=0): {tot_doub:14.2f}  ({tot_doub/1e12:.12f})")
    print(f"  Dot 08:15 complete self (incl. inter-row): {sum(e12_0815):14d}  ({sum(e12_0815)/1e12:.12f})")
    print(f"  Ratio intra-orbit / Dot_0815_full:         {100.0*tot_all/sum(e12_0815):.4f}%")

    # Top 10 heaviest intra-orbit rows
    per_row_results.sort(key=lambda x: -x[5])
    print("\n  Top 10 heaviest intra-orbit rows (1e-12 units):")
    for r in per_row_results[:10]:
        print(f"    row={r[0]:4d} q={r[1]} t={r[2]:2d} N={r[3]:4d} | intra={r[5]:10.1f} (diag={r[6]:9.1f}, sh0={r[7]:7.1f}, sh1={r[8]:8.1f}, sh2={r[9]:9.1f}) | Dot_0815={r[4]:8d}")

    print(f"\nElapsed: {time.time()-t0:.1f}s")

if __name__ == "__main__":
    main()
