"""Checks for Wilson-Matched-Block-Energy-Ladder-2026-12-10.md.

On the exact SU(2) ladder of check_electric_sum_rule_ladder_20261210.py,
compare window quotients of the block kinetic insertion D_B, the block
magnetic insertion tau V_B and the matched block energy H_B = D_B - tau V_B
(faces wholly inside the block), against the cut bound 1 + 2w/gap with
w = |tau| times the number of crossing faces. Numerical checks only.
"""
import numpy as np
import scipy.sparse as sp
from scipy.linalg import eigh
from check_electric_sum_rule_ladder_20261210 import Ladder, window


def face_ops(L):
    n = len(L.states)
    ops = []
    for f in range(L.N):
        rows, cols, vals = [], [], []
        for i, s in enumerate(L.states):
            for new, c in L.face_moves(f, tuple(int(x) for x in s)):
                j = L.index.get(new)
                if j is not None:
                    rows.append(j); cols.append(i); vals.append(c.real)
        ops.append(sp.csr_matrix((vals, (rows, cols)), shape=(n, n)))
    assert abs(sum(ops) - L.S.real).max() < 1e-12
    return ops


def quotient(E, V, idx, op):
    v0, W = V[:, 0], V[:, idx]
    Ar = W.T @ (op @ W) - (v0 @ (op @ v0)) * np.eye(len(idx))
    return max(abs(eigh(Ar, np.diag(E[idx] - E[0]), eigvals_only=True)))


def scan(L, Sf, tau, Ecut):
    E, V, idx = window(L, tau, Ecut)
    gap = E[1] - E[0]
    rows = []
    for b in range(1, L.N):
        links = sorted({l for f in range(b) for l, _ in L.faces[f]})
        DB = sp.diags(L.Dl[:, links].sum(1))
        VB = sum(Sf[f] for f in range(b))
        cross = sum(1 for f in range(b, L.N) if any(l in links for l, _ in L.faces[f]))
        rows.append((quotient(E, V, idx, DB), quotient(E, V, idx, tau * VB),
                     quotient(E, V, idx, DB - tau * VB), 1 + 2 * abs(tau) * cross / gap))
    return len(idx), rows


if __name__ == "__main__":
    results = {}
    for N, M in ((4, 4), (3, 4), (3, 5)):
        L = Ladder(N, M)
        Sf = face_ops(L)
        taus = (1.0, 4.0, 8.0) if N == 4 else (8.0,)
        for tau in taus:
            nwin, rows = scan(L, Sf, tau, 13)
            results[N, M, tau] = rows
            for b, (rd, rv, rh, bd) in enumerate(rows, 1):
                print(f"N={N} M={M} tau={tau} block {b}: R(D_B)={rd:.3f} R(tau V_B)={rv:.3f} "
                      f"R(H_B)={rh:.3f} cut bound={bd:.2f}")
                assert abs(rh - 1) < 0.04            # matched energy stays near 1
                assert rh <= bd + 1e-9               # consistent with the proved cut bound
                assert (bd - 1) > 40 * abs(rh - 1)   # cut bound excess is far larger
    for b in range(2):                               # cutoff agreement at tau = 8
        assert abs(results[3, 4, 8.0][b][2] - results[3, 5, 8.0][b][2]) < 2e-3
    # kinetic and magnetic pieces alone move a lot; matched combination does not
    k = [results[4, 4, t][0][0] for t in (1.0, 4.0, 8.0)]
    h = [results[4, 4, t][0][2] for t in (1.0, 4.0, 8.0)]
    assert max(k) - min(k) > 0.4 and max(h) - min(h) < 0.02
    print("matched block energy quotient stays within 4% of 1; all checks pass")
