"""
Exact quantitative benchmark of our audited 3-valent Wigner 9j/6j CG vertex sharpening
vs Dot's generic min_{e in S(v)} t_e bound on Dot's top 5 heaviest mixed12 rows
(rows 1470, 2316, 1364, 1429, 1873 from d12profile.tsv on 3^3 SU(2) Wilson at beta = 1).

Uses exact 81-link 3^3 geometry from member_tr.cpp and exact precomputed vertex projection norms
(from audit_dot_cg_contraction.py) for all 2-valent and 3-valent vertices with n, m in {1, 2}.
"""
import itertools, pathlib, sys
import numpy as np
sys.path.append(r"D:\yang-mills-wilson-audit\m153")
from audit_dot_cg_contraction import invariant_subspace, cg_matrix

def vv(x, y, z): return (x + 6) % 3 + 3 * ((y + 6) % 3) + 9 * ((z + 6) % 3)
def co(v): return (v % 3, (v // 3) % 3, v // 9)
def step(v, k, d=1):
    c = list(co(v)); c[k] += d; return vv(c[0], c[1], c[2])

# Precompute edge endpoints and the 1296 symmetry transforms of 3^3
EDGE_ENDS = [(e // 3, step(e // 3, e % 3)) for e in range(81)]

def build_transforms():
    T = []
    for p in itertools.permutations([0, 1, 2]):
        for g in range(8):
            for t in range(27):
                sh = co(t)
                def f(v):
                    c = co(v)
                    a = [sh[j] + (-1 if (g >> j) & 1 else 1) * c[p[j]] for j in range(3)]
                    return vv(a[0], a[1], a[2])
                z = [0] * 81
                for e in range(81):
                    u, v = f(EDGE_ENDS[e][0]), f(EDGE_ENDS[e][1])
                    for j in range(3):
                        if step(u, j) == v: z[e] = 3 * u + j; break
                        if step(v, j) == u: z[e] = 3 * v + j; break
                T.append(z)
    assert len(T) == 1296
    return T

# Memoized exact vertex projection squared norm ||Pi_v^{(k)}|_{H_A (x) H_B}||_op^2
_VERT_CACHE = {}
_INV_CACHE = {}
_CG_CACHE = {}

def get_inv(spins_tuple):
    if spins_tuple not in _INV_CACHE:
        _INV_CACHE[spins_tuple] = invariant_subspace(list(spins_tuple))
    return _INV_CACHE[spins_tuple]

def get_P(n, m, k):
    key = (n, m, k)
    if key not in _CG_CACHE:
        C = cg_matrix(n, m, k)
        _CG_CACHE[key] = C.T @ C
    return _CG_CACHE[key]

def exact_vertex_norm2(spins_A, spins_B, shared_pairs, ks):
    """Exact ||Pi_v^{(k)}|_{H_A (x) H_B}||_op^2 for any 2-valent or 3-valent vertex (and 4-valent if dim<=2)."""
    # Fast exact analytic shortcuts:
    # 1. Single shared edge -> exact t_e by Schur depolarizing lemma!
    if len(shared_pairs) == 1:
        (ia, ib) = shared_pairs[0]
        k = ks[0]
        return (k + 1.0) / ((spins_A[ia] + 1.0) * (spins_B[ib] + 1.0))
    # 2. 2-valent x 2-valent with 2 shared edges: exact 0 if k1 != k2, else t_e!
    if len(spins_A) == 2 and len(spins_B) == 2 and len(shared_pairs) == 2:
        if ks[0] != ks[1]:
            return 0.0
        (ia, ib) = shared_pairs[0]
        return (ks[0] + 1.0) / ((spins_A[ia] + 1.0) * (spins_B[ib] + 1.0))
    # Canonicalize key
    key = (tuple(spins_A), tuple(spins_B), tuple(shared_pairs), tuple(ks))
    if key in _VERT_CACHE:
        return _VERT_CACHE[key]
    # For high-valence vertices (>4 legs), fall back safely to Dot's min t_e
    if len(spins_A) > 4 or len(spins_B) > 4:
        val = min((k + 1.0) / ((spins_A[ia] + 1.0) * (spins_B[ib] + 1.0)) for (ia, ib), k in zip(shared_pairs, ks))
        _VERT_CACHE[key] = val
        return val
    QA = get_inv(tuple(spins_A))
    QB = get_inv(tuple(spins_B))
    dimA, dimB = QA.shape[1], QB.shape[1]
    dims_A = [n + 1 for n in spins_A]
    dims_B = [m + 1 for m in spins_B]
    nA = len(spins_A)
    basis_vecs, proj_vecs = [], []
    for a in range(dimA):
        for b in range(dimB):
            T = np.outer(QA[:, a], QB[:, b]).reshape(*(dims_A + dims_B))
            basis_vecs.append(T.ravel())
            Tp = T.copy()
            for (ia, ib), k in zip(shared_pairs, ks):
                n, m = spins_A[ia], spins_B[ib]
                P = get_P(n, m, k)
                ax1, ax2 = ia, nA + ib
                Tp = np.moveaxis(Tp, [ax1, ax2], [0, 1])
                sh = Tp.shape
                Tp = (P @ Tp.reshape((n + 1) * (m + 1), -1)).reshape(sh)
                Tp = np.moveaxis(Tp, [0, 1], [ax1, ax2])
            proj_vecs.append(Tp.ravel())
    Bmat = np.column_stack(basis_vecs)
    Pmat = np.column_stack(proj_vecs)
    G = Bmat.T @ Pmat
    val = max(0.0, float(np.linalg.eigvalsh(0.5 * (G + G.T))[-1]))
    _VERT_CACHE[key] = val
    return val

def decode_graph(label_str):
    edges = {e: int(c) for e, c in enumerate(label_str) if c != '0'}
    verts = {}
    for e, n in edges.items():
        u, v = EDGE_ENDS[e]
        verts.setdefault(u, []).append((e, n))
        verts.setdefault(v, []).append((e, n))
    return edges, verts

def analyze_row(row_idx, label_str, T_list):
    base_e, base_v = decode_graph(label_str)
    # Enumerate distinct orbit members
    seen = set()
    members = []
    for z in T_list:
        me = tuple(sorted((z[e], n) for e, n in base_e.items()))
        if me not in seen:
            seen.add(me)
            members.append(dict(me))

    # Vertex valence histogram of base
    v_hist = {}
    for v, ls in base_v.items():
        sig = tuple(sorted(n for _, n in ls))
        v_hist[sig] = v_hist.get(sig, 0) + 1

    # Compare Dot vs 9j/6j on all overlapping pairs with |shared| >= 2 (where multi-shared vertices occur!)
    n_overlap_ge2 = 0
    total_branches = 0
    killed_branches = 0
    sum_dot_all = 0.0
    sum_9j_all = 0.0
    sum_dot_singlet = 0.0  # k_e = 0 on all shared edges (lowest residual degree, largest Wilson mean!)
    sum_9j_singlet = 0.0
    max_pair_gain = 1.0

    for mem_e in members:
        shared = sorted(set(base_e.keys()) & set(mem_e.keys()))
        if len(shared) < 2:
            continue
        n_overlap_ge2 += 1
        # Build vertex incidence for mem_e
        mem_v = {}
        for e, m in mem_e.items():
            u, v = EDGE_ENDS[e]
            mem_v.setdefault(u, []).append((e, m))
            mem_v.setdefault(v, []).append((e, m))
        # Vertices touching at least one shared edge
        sh_verts = sorted({u for e in shared for u in EDGE_ENDS[e]})
        # Precompute per-vertex shared edge indices
        v_info = []
        for v in sh_verts:
            lsA = base_v[v]
            lsB = mem_v[v]
            idxA = {e: i for i, (e, _) in enumerate(lsA)}
            idxB = {e: i for i, (e, _) in enumerate(lsB)}
            sp_edges = [e for e in shared if e in idxA and e in idxB]
            sp_pairs = [(idxA[e], idxB[e]) for e in sp_edges]
            sp_pos = [shared.index(e) for e in sp_edges]
            v_info.append(([n for _, n in lsA], [m for _, m in lsB], sp_pairs, sp_pos))

        # Legal k choices per shared edge
        k_opts = [list(range(abs(base_e[e] - mem_e[e]), base_e[e] + mem_e[e] + 1, 2)) for e in shared]
        # Skip huge full-self overlap enumeration > 2048 branches by sampling? No, for |shared|<=11, 2^11=2048 is tiny!
        # Only if product > 10000 (exact self overlap of {1:8,2:2} has 2^8 * 3^2 = 2304, totally fast!).
        pair_dot = 0.0
        pair_9j = 0.0
        for ks in itertools.product(*k_opts):
            total_branches += 1
            ts = [(ks[i] + 1.0) / ((base_e[shared[i]] + 1.0) * (mem_e[shared[i]] + 1.0)) for i in range(len(shared))]
            denom = 1.0
            for t in ts: denom *= t
            num_dot = 1.0
            num_9j = 1.0
            for (sA, sB, sp_pairs, sp_pos) in v_info:
                v_ts = [ts[p] for p in sp_pos]
                num_dot *= min(v_ts)
                if num_9j > 0.0:
                    v_ks = [ks[p] for p in sp_pos]
                    num_9j *= exact_vertex_norm2(sA, sB, sp_pairs, v_ks)
            b_dot = num_dot / denom
            b_9j = num_9j / denom
            pair_dot += b_dot
            pair_9j += b_9j
            if b_9j < 1e-13 and b_dot > 1e-13:
                killed_branches += 1
            if all(k == 0 for k in ks):
                sum_dot_singlet += b_dot
                sum_9j_singlet += b_9j
        sum_dot_all += pair_dot
        sum_9j_all += pair_9j
        if pair_9j > 1e-13:
            max_pair_gain = max(max_pair_gain, pair_dot / pair_9j)

    print(f"Row {row_idx:4d} (N={len(members):4d}, verts={v_hist}):")
    print(f"  |shared|>=2 pairs: {n_overlap_ge2:4d} | total branches: {total_branches:7d} | killed to 0: {killed_branches:7d} ({100*killed_branches/max(1,total_branches):5.2f}%)")
    print(f"  All-branch sum:   Dot={sum_dot_all:10.3f} -> 9j={sum_9j_all:10.3f} (overall gain {sum_dot_all/max(1e-12,sum_9j_all):.3f}x, max pair {max_pair_gain:.2f}x)")
    if sum_dot_singlet > 0:
        print(f"  Singlet (k=0) br: Dot={sum_dot_singlet:10.3f} -> 9j={sum_9j_singlet:10.3f} (singlet gain {sum_dot_singlet/max(1e-12,sum_9j_singlet):.3f}x)")

def main():
    prof_path = pathlib.Path(r"C:\Users\PC\.gemini\antigravity\brain\203a34b9-7850-455e-84f6-f6dc1ed8d92f\scratch\dot_r7_0815\zip_0745\native\d12profile.tsv")
    prof = [l.split("\t")[0] for l in prof_path.read_text().splitlines() if l.strip()]
    T_list = build_transforms()
    print("=== EXACT DOT vs 3-VALENT 9j/6j CG BENCHMARK ON TOP 5 MIXED12 ROWS ===")
    for row_idx in [1470, 2316, 1364, 1429, 1873]:
        analyze_row(row_idx, prof[row_idx], T_list)

if __name__ == "__main__":
    main()
