"""
Batch 11A (CONDITIONAL on X71 Spanning-Forest Chordal Residual Cap + vertex-norm dual):
COMPLETE ALL-PAIRS (INTRA-ROW + INTER-ROW) Chordal CG Dual for ALL of D8 x D8
(all 55 rows / all 33,534 invariant modes in d8profile.tsv on 3^3 SU(2) Wilson at beta = 1).

Key exactness features:
  1. Deduplicates split mode suborbits by unique 81-link support orbit and verifies that
     sum_u (N_u * dim(H_u)) == 33,534 (exact match to d8profile.tsv total modes).
     Because M: H_A (x) H_B -> L^2 acts on the FULL invariant space H_A (x) H_B, each support pair
     (A, B) simultaneously bounds all dim(H_A) * dim(H_B) mode pairs with zero double-counting.
  2. Exact Z_2^3 center-charge vector matching: q_vec(A) != q_vec(B) has exact zero covariance.
  3. Includes EVERY pair class:
       - Diagonal (u == v, A == B): centered ||C_AA||_HS^2 <= ||G_AA||_HS^2 = ||M^* mu_R||_2^2.
       - 0-shared (A != B, |S| == 0): O(1) bitmask fast-path when coplaquette-disjoint!
       - 1-shared (|S| == 1): exact single-leg Schur lemma.
       - >=2-shared (|S| >= 2): exact 2/3/4-valent vertex norms + proved chordal residual cap.
  4. Compares directly against Dot's current D8 self bounds:
       E8_N = 141,959,109e-12, E8_D = 68,251,682e-12 (total = 210,210,791e-12).
"""
import itertools, math, pathlib, sys, time
import numpy as np
from scipy import special
sys.path.append(r"D:\yang-mills-wilson-audit\m153")
from dot_d12_9j_benchmark import EDGE_ENDS, build_transforms, decode_graph, exact_vertex_norm2, co
from dot_d12_cg_dual_prototype import COPLAQ, quad_dual
from dot_d12_batch10_all2659 import R1, R_M4_EXT, chordal_residual_cap, eval_pair_dual

# Precompute seam bits for exact Z_2^3 center charge vector q_vec in {0..7}
SEAM_BIT = [0] * 81
for e in range(81):
    v = e // 3; d = e % 3
    if co(v)[d] == 2:
        SEAM_BIT[e] = 1 << d

def center_charge(edges_dict):
    q = 0
    for e, n in edges_dict.items():
        if n & 1:
            q ^= SEAM_BIT[e]
    return q

def edge_mask(edges_dict):
    m = 0
    for e in edges_dict:
        m |= (1 << e)
    return m

def coplaq_mask(edges_dict):
    m = 0
    for e in edges_dict:
        m |= (1 << e)
        for c in COPLAQ[e]:
            m |= (1 << c)
    return m

def load_unique_orbits(tsv_path, T_list):
    lines = [l.split("\t") for l in pathlib.Path(tsv_path).read_text().splitlines() if l.strip()]
    # Group by canonical orbit representative (smallest sorted tuple of (e, n) across T_list)
    by_canon = {}
    raw_modes = 0
    for idx, l in enumerate(lines):
        s = l[0]; q = int(l[1]); t = int(l[2]); N = int(l[3])
        raw_modes += t * N
        base_e, _ = decode_graph(s)
        # Build all distinct members of orbit
        seen = set()
        members = []
        for z in T_list:
            me = tuple(sorted((z[e], n) for e, n in base_e.items()))
            if me not in seen:
                seen.add(me)
                members.append(me)
        assert len(members) == N
        canon = min(members)
        if canon not in by_canon:
            # Store orbit grouped by exact center charge q_vec in {0..7}!
            by_q = {}
            for me in members:
                d_me = dict(me)
                qv = center_charge(d_me)
                by_q.setdefault(qv, []).append((d_me, edge_mask(d_me)))
            base_dict = dict(canon)
            _, base_v = decode_graph("".join(str(base_dict.get(e, 0)) for e in range(81)))
            lam = 1.0
            for n in base_dict.values():
                lam *= R1[n]
            u_self = chordal_residual_cap(base_dict)
            by_canon[canon] = {
                "rows": [idx],
                "q_pop": bin(center_charge(base_dict)).count("1"),
                "q_base": center_charge(base_dict),
                "t_sum": t,
                "N": N,
                "base_e": base_dict,
                "base_v": base_v,
                "base_mask": edge_mask(base_dict),
                "base_coplaq": coplaq_mask(base_dict),
                "lam": lam,
                "u_self": u_self,
                "by_q": by_q,
            }
        else:
            by_canon[canon]["rows"].append(idx)
            by_canon[canon]["t_sum"] += t

    orbits = list(by_canon.values())
    check_modes = sum(o["N"] * o["t_sum"] for o in orbits)
    assert check_modes == raw_modes, f"Mode mismatch {check_modes} != {raw_modes}"
    return orbits, raw_modes, len(lines)

def eval_orbit_pair(oi, oj, is_same):
    """
    Exact sum_{B in O_j, q(B)==q(A_i)} ||Cov(H_{A_i}, H_B)||_HS^2 (unweighted; caller multiplies by N_i * lam_i * lam_j * 1e12).
    Returns (sq_diag, sq_sh0, sq_sh1, sq_sh2).
    """
    base_e = oi["base_e"]
    base_v = oi["base_v"]
    base_mask = oi["base_mask"]
    base_coplaq = oi["base_coplaq"]
    q_base = oi["q_base"]
    mu_prod = oi["u_self"] * oj["u_self"]

    mems = oj["by_q"].get(q_base, [])
    if not mems:
        return 0.0, 0.0, 0.0, 0.0

    sq_diag = 0.0
    sq_sh0 = 0.0
    sq_sh1 = 0.0
    sq_sh2 = 0.0
    n_coplaq_disj = 0

    for (mem_e, mem_m) in mems:
        if is_same and mem_m == base_mask and mem_e == base_e:
            d0 = eval_pair_dual(base_e, base_v, base_e, sorted(base_e.keys()), {})
            sq_diag += d0 * d0
            continue
        inter = base_mask & mem_m
        if inter == 0:
            if (base_coplaq & mem_m) == 0:
                n_coplaq_disj += 1
            else:
                res_e = dict(base_e)
                res_e.update(mem_e)
                cov_ub = chordal_residual_cap(res_e) + mu_prod
                sq_sh0 += cov_ub * cov_ub
        elif (inter & (inter - 1)) == 0:
            # Exactly 1 shared edge!
            e0 = inter.bit_length() - 1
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
            cov_ub = d1 + mu_prod
            sq_sh1 += cov_ub * cov_ub
        else:
            shared = sorted(e for e in base_e if e in mem_e)
            non_sh = {e: n for e, n in base_e.items() if e not in mem_e}
            for e, m in mem_e.items():
                if e not in base_e: non_sh[e] = m
            d2 = eval_pair_dual(base_e, base_v, mem_e, shared, non_sh)
            cov_ub = d2 + mu_prod
            sq_sh2 += cov_ub * cov_ub

    if n_coplaq_disj > 0:
        # For coplaquette-disjoint A and B, u_chord(A U B) <= u_self(A) * u_self(B) = mu_prod,
        # so cov_ub <= mu_prod + mu_prod = 2 * mu_prod!
        sq_sh0 += n_coplaq_disj * (2.0 * mu_prod) ** 2

    return sq_diag, sq_sh0, sq_sh1, sq_sh2

def main():
    t0 = time.time()
    T_list = build_transforms()
    d8_path = r"C:\Users\PC\.gemini\antigravity\brain\203a34b9-7850-455e-84f6-f6dc1ed8d92f\scratch\dot_r7_0815\zip_0745\native\d8profile.tsv"
    orbits, raw_modes, n_rows = load_unique_orbits(d8_path, T_list)
    neut = [o for o in orbits if o["q_pop"] == 0]
    doub = [o for o in orbits if o["q_pop"] != 0]
    print(f"=== BATCH 11A: COMPLETE ALL-PAIRS D8 x D8 (CONDITIONAL ON X71) ===")
    print(f"Loaded {n_rows} rows -> {len(orbits)} unique support orbits (neut={len(neut)}, doub={len(doub)}), {raw_modes} modes verified.")

    for sec_name, sec_orbs, dot_ref in [
        ("NEUTRAL D8 (q=0)", neut, 141959109),
        ("DOUBLE  D8 (q!=0)", doub, 68251682),
    ]:
        m = len(sec_orbs)
        tot_intra = 0.0
        tot_inter = 0.0
        tot_diag = tot_sh0 = tot_sh1 = tot_sh2 = 0.0
        for i in range(m):
            oi = sec_orbs[i]
            for j in range(i, m):
                oj = sec_orbs[j]
                is_same = (i == j)
                sd, s0, s1, s2 = eval_orbit_pair(oi, oj, is_same)
                # Factor: N_i * lam_i * lam_j * (1 if i==j else 2) * 1e12
                mult = 1.0 if is_same else 2.0
                fac = oi["N"] * oi["lam"] * oj["lam"] * mult * 1e12
                e_pair = fac * (sd + s0 + s1 + s2)
                tot_diag += fac * sd
                tot_sh0 += fac * s0
                tot_sh1 += fac * s1
                tot_sh2 += fac * s2
                if is_same:
                    tot_intra += e_pair
                else:
                    tot_inter += e_pair
        tot = tot_intra + tot_inter
        print(f"\n  {sec_name} ({m} unique orbits, {m*(m+1)//2} orbit pairs):")
        print(f"    Intra-orbit (i == j): {tot_intra:12.2f}  ({tot_intra/1e12:.12f})")
        print(f"    Inter-orbit (i != j): {tot_inter:12.2f}  ({tot_inter/1e12:.12f})")
        print(f"    Breakdown: diag={tot_diag:.1f}, sh0={tot_sh0:.1f}, sh1={tot_sh1:.1f}, sh2={tot_sh2:.1f}")
        print(f"    ALL-PAIRS TOTAL:      {tot:12.2f}  ({tot/1e12:.12f})")
        print(f"    Dot current cap:      {dot_ref:12d}  ({dot_ref/1e12:.12f})")
        print(f"    Ratio new / Dot:      {tot/dot_ref:.4f}x  (reduction: {dot_ref/max(1e-12,tot):.2f}x)")

    print(f"\nElapsed: {time.time()-t0:.1f}s")

if __name__ == "__main__":
    main()
