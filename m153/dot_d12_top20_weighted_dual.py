"""
Kinetic-weighted (exact 1e-12 units) CG Quadratic-Dual Benchmark on Dot's Top 20 Mixed12 Rows
comparing:
  - Dot's assembled 08:15 self bound e12[i] (in 1e-12 units)
  - Dot's generic CG dual bound on all off-diagonal |shared|>=2 orbit pairs (in 1e-12 units)
  - Our exact 3-valent/2-valent/4-valent CG dual bound on all off-diagonal |shared|>=2 orbit pairs (in 1e-12 units)

Exact kinetic weight of a degree-12 mode with edge labels {n_e}:
    lambda_a = prod_{e} r_{n_e}(1),   where r_n(1) = I_{n+1}(1) / I_1(1).
Contribution of off-diagonal |shared|>=2 pairs within the row's own orbit of size N to E_self(row):
    E_off2(row) <= N * lambda_a^2 * sum_{mem != base, |shared|>=2} |dual(base, mem)|^2.
"""
import itertools, json, math, pathlib, sys
import numpy as np
from scipy import special
sys.path.append(r"D:\yang-mills-wilson-audit\m153")
from dot_d12_9j_benchmark import EDGE_ENDS, build_transforms, decode_graph, exact_vertex_norm2
from dot_d12_cg_dual_prototype import residual_mean_cap, quad_dual

R1 = {n: float(special.iv(n + 1, 1.0) / special.iv(1, 1.0)) for n in range(1, 9)}

def load_top_rows(top_k=20):
    base = pathlib.Path(r"C:\Users\PC\.gemini\antigravity\brain\203a34b9-7850-455e-84f6-f6dc1ed8d92f\scratch\dot_r7_0815")
    old = {x["d"]: x for x in map(json.loads, (base / "r7-dec25-q48-0745/d12fast_results.jsonl").read_text().splitlines())}
    prof = [l.split("\t")[0] for l in (base / "zip_0745/native/d12profile.tsv").read_text().splitlines() if l.strip()]
    a = old[12]["rows"]
    r = [int(x[3]) for x in a]
    q = base / "r7-dec25-q48-0815"
    done = 0
    for l in (q / "d12local_12.txt").read_text().splitlines():
        t = l.split()
        if not t or t[0] == "TOTAL" or len(t) != 5: continue
        r[done] = min(r[done], int(t[3])); done += 1
    for fn in [q / "d12selected_12.txt", q / "d12selected_extra_12.txt"]:
        for l in fn.read_text().splitlines():
            t = l.split()
            if len(t) != 6 or t[0] == "TOTAL": continue
            r[int(t[0])] = min(r[int(t[0])], int(t[4]))
    order = sorted(range(len(r)), key=lambda i: -r[i])[:top_k]
    return order, r, prof, a

def run_top20():
    order, e12, prof, a12 = load_top_rows(20)
    T_list = build_transforms()
    print("=== KINETIC-WEIGHTED CG QUADRATIC-DUAL ON TOP 20 MIXED12 ROWS (exact 1e-12 units) ===")
    tot_e12 = 0
    tot_dot_off2 = 0.0
    tot_9j_off2 = 0.0
    for rank, row_idx in enumerate(order, 1):
        label_str = prof[row_idx]
        base_e, base_v = decode_graph(label_str)
        # Kinetic weight lambda_a = prod_e r_{n_e}(1)
        lam_a = 1.0
        for n in base_e.values():
            lam_a *= R1[n]
        seen = set()
        members = []
        for z in T_list:
            me = tuple(sorted((z[e], n) for e, n in base_e.items()))
            if me not in seen:
                seen.add(me)
                members.append(dict(me))
        N = len(members)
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
                res_e = dict(non_shared)
                for i, k in enumerate(ks):
                    if k > 0: res_e[shared[i]] = k
                bs_dot.append(num_dot / denom)
                bs_9j.append(num_9j / denom)
                us.append(residual_mean_cap(res_e))

            d_dot = quad_dual(bs_dot, us, sum(bs_dot))
            d_9j = quad_dual(bs_9j, us, sum(bs_9j))
            sum_sq_dot += d_dot * d_dot
            sum_sq_9j += d_9j * d_9j

        # Convert to 1e-12 units: N * lam_a^2 * sum_sq * 1e12
        e12_dot_off2 = N * (lam_a ** 2) * sum_sq_dot * 1e12
        e12_9j_off2 = N * (lam_a ** 2) * sum_sq_9j * 1e12
        tot_e12 += e12[row_idx]
        tot_dot_off2 += e12_dot_off2
        tot_9j_off2 += e12_9j_off2
        gain = e12_dot_off2 / max(1e-30, e12_9j_off2)
        print(f"  #{rank:2d} row={row_idx:4d} (N={N:4d}, p={n_pairs:3d}) | Dot_0815={e12[row_idx]:8d} | "
              f"CG_Dot={e12_dot_off2:9.1f} -> CG_9j={e12_9j_off2:8.1f} (gain {gain:5.2f}x)")

    print(f"\nTOP 20 SUMMARY (1e-12 units):")
    print(f"  Sum Dot 08:15 assembled self (all pairs): {tot_e12:12d}")
    print(f"  Sum CG_Dot (off-diag |shared|>=2):        {tot_dot_off2:12.1f}")
    print(f"  Sum CG_9j  (off-diag |shared|>=2):        {tot_9j_off2:12.1f}  (aggregate squared gain {tot_dot_off2/tot_9j_off2:.2f}x)")

if __name__ == "__main__":
    run_top20()
