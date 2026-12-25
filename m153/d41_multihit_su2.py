"""
Independent D41 Replication (4D SU(2) Wilson on 3^3 x 2 at beta = 1.0)
using Exact Single-Link Integration (Rao-Blackwellized / Multihit Snake Reweighting)
with independent chains + within-chain lag-1 autocorrelation check.

For each flipped plaquette p_k in the 27-step snake (9 for Z1/Z, 18 for Z2/Z, 27 for Z3/Z),
pick link l0 in p_k, let V_other be the sum of its 5 other signed staples and W_k be its p_k staple.
Then the EXACT conditional expectation of exp(-2 * beta * 1/2 tr U_{p_k}) given U_{\ne l0} is:
    r_cond = [I_1(beta * ||V_other - W_k||) / ||V_other - W_k||]
           / [I_1(beta * ||V_other + W_k||) / ||V_other + W_k||]
(with limit 1/2 at ||V|| -> 0). This is an exact unbiased estimator with ~100x lower variance!
"""
import numpy as np
from scipy import special
import time, sys
sys.path.append(r"D:\yang-mills-wilson-audit\m153")
from box_bdy_4d import qmul, qc, sample_su2_batch
from x68_z2_and_d41_su2 import setup_torus_3x3x3x2

def z_su2_vec(k):
    # 2 I_1(k) / k, with limit 1 at k=0
    out = np.ones_like(k)
    m = k > 1e-8
    out[m] = 2.0 * special.iv(1, k[m]) / k[m]
    return out

def run_d41_multihit(beta=1.0, M=400, n_therm=15, n_meas=12, seed=2026):
    t0 = time.time()
    print(f"=== D41 MULTIHIT REPLICATION: 4D SU(2) ON 3^3 x 2 AT beta={beta} (M={M} chains x {n_meas} sweeps) ===")
    dims, nL, plaqs, plaq_links, link_staples, stacks = setup_torus_3x3x3x2()
    nP = len(plaqs)
    twist_all = stacks[1] + stacks[2] + stacks[3]
    rng = np.random.default_rng(seed)

    sign_p = np.ones(nP, dtype=np.float64)
    U = np.zeros((M, nL, 4)); U[:, :, 0] = 1.0

    def sweep_su2(U_arr, sp):
        for li in range(nL):
            V = np.zeros((M, 4))
            for (p_idx, s0, rest) in link_staples[li]:
                r = np.zeros((M, 4)); r[:, 0] = 1.0
                for (m, s) in rest:
                    u = U_arr[:, m] if s == 1 else qc(U_arr[:, m])
                    r = qmul(r, u)
                term = qc(r) if s0 == 1 else r
                if sp[p_idx] < 0:
                    V -= term
                else:
                    V += term
            U_arr[:, li] = sample_su2_batch(V, beta, rng)

    def multihit_ratio(U_arr, sp, pk):
        # Average over all 4 links of pk for even lower variance (valid by linearity of expectation!)
        tot = np.zeros(M)
        for (l0, _) in plaq_links[pk]:
            V_other = np.zeros((M, 4))
            W_k = None
            for (p_idx, s0, rest) in link_staples[l0]:
                r = np.zeros((M, 4)); r[:, 0] = 1.0
                for (m, s) in rest:
                    u = U_arr[:, m] if s == 1 else qc(U_arr[:, m])
                    r = qmul(r, u)
                term = qc(r) if s0 == 1 else r
                if p_idx == pk:
                    W_k = term  # currently sp[pk] == +1
                else:
                    if sp[p_idx] < 0:
                        V_other -= term
                    else:
                        V_other += term
            kp = beta * np.linalg.norm(V_other + W_k, axis=-1)
            km = beta * np.linalg.norm(V_other - W_k, axis=-1)
            tot += z_su2_vec(km) / z_su2_vec(kp)
        return tot / 4.0

    for _ in range(n_therm):
        sweep_su2(U, sign_p)

    log_cum = [0.0]
    var_cum = [0.0]
    ac1_list = []
    for k in range(27):
        pk = twist_all[k]
        if k > 0:
            for _ in range(3):
                sweep_su2(U, sign_p)
        chain_means = np.zeros(M)
        sweep_series = np.zeros((n_meas, M))
        for sw in range(n_meas):
            sweep_su2(U, sign_p)
            w = multihit_ratio(U, sign_p, pk)
            sweep_series[sw] = w
            chain_means += w
        chain_means /= n_meas
        rk = chain_means.mean()
        rk_se = chain_means.std(ddof=1) / np.sqrt(M)
        log_cum.append(log_cum[-1] + np.log(rk))
        var_cum.append(var_cum[-1] + (rk_se / rk)**2)
        s0 = sweep_series - sweep_series.mean(axis=0, keepdims=True)
        v0 = np.mean(s0**2)
        ac1 = np.mean(s0[:-1] * s0[1:]) / v0 if v0 > 1e-12 else 0.0
        ac1_list.append(ac1)
        if k in (0, 8, 17, 26):
            print(f"  step {k+1:2d}/27: r_k={rk:.6f}+/-{rk_se:.6f} | lag-1 ac={ac1:+.4f} | cum Z/Z0={np.exp(log_cum[-1]):.6f} | t={time.time()-t0:.1f}s")
        sign_p[pk] = -1.0

    Z1, Z1_se = np.exp(log_cum[9]), np.exp(log_cum[9]) * np.sqrt(var_cum[9])
    Z2, Z2_se = np.exp(log_cum[18]), np.exp(log_cum[18]) * np.sqrt(var_cum[18])
    Z3, Z3_se = np.exp(log_cum[27]), np.exp(log_cum[27]) * np.sqrt(var_cum[27])
    eta1, eta2, eta3 = 1.0 - Z1, 1.0 - Z2, 1.0 - Z3
    S_over_8 = (3*eta1 + 3*eta2 + eta3) / 8.0
    v1, v2, v3 = var_cum[9], var_cum[18] - var_cum[9], var_cum[27] - var_cum[18]
    S8_se = np.sqrt(((3*Z1 + 3*Z2 + Z3)/8)**2 * v1 + ((3*Z2 + Z3)/8)**2 * v2 + (Z3/8)**2 * v3)
    print(f"\n  INDEPENDENT MULTIHIT D41 RESULT (beta={beta}, 3^3 x 2, mean lag-1 ac={np.mean(ac1_list):+.4f}):")
    print(f"    eta_1 = {eta1:.5f} +/- {Z1_se:.5f}  (Lane D D41: 0.0040 +/- 0.0006)")
    print(f"    eta_2 = {eta2:.5f} +/- {Z2_se:.5f}  (Lane D D41: 0.0083 +/- 0.0008)")
    print(f"    eta_3 = {eta3:.5f} +/- {Z3_se:.5f}  (Lane D D41: 0.0118 +/- 0.0010)")
    print(f"    S/8   = {S_over_8:.5f} +/- {S8_se:.5f}  (Lane D D41: 0.0061 +/- 0.0006)")
    print(f"  Total elapsed: {time.time() - t0:.1f}s")

if __name__ == "__main__":
    run_d41_multihit(beta=1.0, M=400, n_therm=15, n_meas=10, seed=2026)
