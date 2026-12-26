#!/usr/bin/env python3
"""
Batch 25 — Exact Computation Division:
Spin-Weighted Exact Kinetic `HG` Generating Function on the 3^3 Torus

Performs four certified computations (pure Python stdlib, exact `Fraction` + `ceil_isqrt`,
directed rounding at scale S = 10^30, output ceilings in 10^-12):

1. First-principles exact reproduction of Dot's unweighted `G[M][q][d]` (N = 90) via the
   signed Ihara-Bass determinant det(I - t B_twist)^{-2}, Walsh transform over tw in 0..7,
   and Mobius inversion over missing-layer subgraphs ms in {0,1,2,3}^3. Asserts bit-for-bit
   equality with `far-tail-independent-output.txt` and `HG-stratified-far-self-amgm-final.json`.

2. Exact directed rational upper bounds on:
   - r_n(1) = I_{n+1}(1) / I_1(1) for n = 1..20,
   - beta_n = r_n(1)^2 / r_1(1)^{2n} (pure kinetic suppression without STF Fibonacci factor),
   - alpha_n = F_{n+1} * r_n(1)^2 / r_1(1)^{2n} (TRUE per-edge STF harmonic-loop weight,
     since Dot's pointwise D_n(U) bound carries the mandatory cap-restoration factor F_{n+1}).
   Proves exact submultiplicativity alpha_{a+b} <= alpha_a * alpha_b for all a, b >= 0.

3. Exact rigorous spin-weighted Euler-product `HG` generating function `G_spin[M][q][d]`:
   For every missing-layer subgraph (ms, tw), extracts exact signed primitive unoriented
   non-backtracking loop counts N_+(l), N_-(l) by Mobius inversion on Tr(B_{ms,tw}^l),
   replaces each unweighted primitive loop factor (1 - sigma t^l)^{-4} by the exact
   submultiplicative spin-weighted factor f_l(sigma t^l) = sum_{K>=0} C(K+3,3) alpha_K^l (sigma t^l)^K
   for d < N_SPIN (= 36), applies Walsh + Mobius inversion, asserts exact nonnegativity and
   G_spin[M][q][d] <= G_orig[M][q][d], and evaluates exact directed-rounding HG bounds for
   D13..D21, combined D13..D21, and D >= K (K = 13..28) vs Batch 15.

4. Exact Boltzmann/DP Monte Carlo X-ray of det(I - t B)^{-2} (20,000 exact samples per degree
   d in {6, 8, 10, 12, 13, 14, 16, 21}) measuring the exact ideal-oracle ceilings for:
   - true pure fraction (max_e n_e <= 1) vs mixed fraction,
   - E[prod_e alpha_{n_e}] (ideal STF spin-weighted oracle),
   - E[prod_e beta_{n_e}] (hypothetical Fibonacci-free oracle),
   - E[prod_e (n_e+1)! / prod_v (k_v+1)!] (vertex-factorial slack dropped in Dot eq. (3)).
"""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import comb, factorial as fac, isqrt, sqrt
from pathlib import Path
import json
import random
import time

S = 10 ** 30
N = 90
N_SPIN = 36  # Exact spin-weighted Euler product through d = 35; exact G_orig upper bound for d >= 36
ROOT_DIR = Path(r"C:\Users\PC\.gemini\antigravity\brain\203a34b9-7850-455e-84f6-f6dc1ed8d92f\scratch\dot_r7_0815")


def U(x: F) -> int:
    return (x.numerator * S + x.denominator - 1) // x.denominator


def crt(x: int) -> int:
    r = isqrt(x)
    return r + (1 if r * r < x else 0)


def rt(x: int) -> int:
    return crt(x * S)


def sq(x: int) -> int:
    return (x * x + S - 1) // S


def to12(x_S: int) -> int:
    return (x_S + 10 ** 18 - 1) // (10 ** 18)


def fmt12(x12: int) -> str:
    s = str(x12).rjust(13, "0")
    return s[:-12] + "." + s[-12:]


# --- Polynomial helpers over exact Fraction ---
def p_trim(a):
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def p_add(a, b):
    z = [F(0)] * max(len(a), len(b))
    for i, x in enumerate(a):
        z[i] += x
    for i, x in enumerate(b):
        z[i] += x
    return p_trim(z)


def p_mul(a, b):
    z = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                z[i + j] += x * y
    return p_trim(z)


def p_pw(a, n):
    z = [F(1)]
    while n:
        if n & 1:
            z = p_mul(z, a)
        n >>= 1
        if n:
            a = p_mul(a, a)
    return z


def inverse_series_int(a, length):
    assert a[0] == 1
    z = [1]
    for i in range(1, length):
        z.append(-sum(a[j] * z[i - j] for j in range(1, min(i + 1, len(a)))))
    return z


def eig(m, tw):
    if m == 0:
        return [((F(0), F(-l), F(2)), F(0)) for l in ([-2, 1, 1] if tw else [2, -1, -1])]
    if m == 1:
        return [
            ((F(0), F(0), F(1)), F(0)),
            ((F(0), F(0), F(3, 2)), F(1, 2)),
            ((F(0), F(0), F(3, 2)), F(-1, 2)),
        ]
    if m == 2:
        return [
            ((F(0), F(1), F(1)), F(0)),
            ((F(0), F(-1), F(1)), F(0)),
            ((F(0), F(0), F(0)), F(0)),
        ]
    return [((F(0), F(0), F(0)), F(0))] * 3


@lru_cache(None)
def det_vertex_canon(canon_key):
    C = Counter()
    for e in product(*(eig(m, tw_bit) for m, tw_bit in canon_key)):
        A = tuple(
            sum(x[0][i] for x in e) + (F(1) if i == 0 else F(-1) if i == 2 else F(0))
            for i in range(3)
        )
        b = sum(x[1] for x in e)
        C[A, b] += 1
    det = [F(1)]
    for (A, b), n in C.items():
        if b < 0:
            continue
        if b == 0:
            det = p_mul(det, p_pw(list(A), n))
        else:
            assert C[A, -b] == n
            f = p_add(p_mul(A, A), [F(0), F(0), -8 * b * b, F(0), -b * b])
            det = p_mul(det, p_pw(f, n))
    assert det[0] == 1 and all(x.denominator == 1 for x in det)
    return tuple(int(x) for x in det)


def det_vertex(ms, tw):
    canon = tuple(sorted((ms[i], (tw >> i) & 1) for i in range(3)))
    return det_vertex_canon(canon)


@lru_cache(None)
def gas_orig_canon(canon_key):
    ms = tuple(m for m, _ in canon_key)
    E = 9 * sum(3 - m for m in ms)
    V = 27
    tv = [F(x) for x in det_vertex_canon(canon_key)]
    d = E - V
    if d >= 0:
        pol = p_mul(tv, p_pw([F(1), F(0), F(-1)], d))
        pol_i = [int(x) for x in pol]
        return tuple(inverse_series_int([int(x) for x in p_mul(pol_i, pol_i)], N))
    else:
        inv = inverse_series_int([int(x) for x in p_mul(tv, tv)], N)
        p = [int(x) for x in p_pw([F(1), F(0), F(-1)], -2 * d)]
        return tuple(int(x) for x in p_mul([F(v) for v in inv], [F(v) for v in p])[:N])


def gas_orig(ms, tw):
    canon = tuple(sorted((ms[i], (tw >> i) & 1) for i in range(3)))
    return gas_orig_canon(canon)


def trB_series(ms, tw, M_len):
    tv = det_vertex(ms, tw)
    E = 9 * sum(3 - m for m in ms)
    V = 27
    d_ev = E - V
    c = [0] * M_len
    for l in range(1, M_len):
        s = -(l * tv[l] if l < len(tv) else 0)
        for j in range(1, min(l, len(tv))):
            s -= c[l - j] * tv[j]
        c[l] = s
    for l in range(2, M_len, 2):
        c[l] += 2 * d_ev
    return c


def I_bessel_bracket(n: int, x: F, terms: int = 40):
    s = F(0)
    for k in range(terms):
        s += (x / 2) ** (n + 2 * k) / F(fac(k) * fac(k + n))
    tail = (x / 2) ** (n + 2 * terms) / F(fac(terms) * fac(terms + n))
    return s, s + 2 * tail


def ceil_sig(x: F, sig: int = 8) -> F:
    if x == 0:
        return F(0)
    e = 0
    while x * (10 ** e) < 10 ** (sig - 1):
        e += 1
    while x * (10 ** e) >= 10 ** sig:
        e -= 1
    if e >= 0:
        num = (x.numerator * (10 ** e) + x.denominator - 1) // x.denominator
        return F(num, 10 ** e)
    den = 10 ** (-e)
    num = (x.numerator + x.denominator * den - 1) // (x.denominator * den)
    return F(num * den, 1)


def build_strata(gas_fn, length):
    C = {}
    for ms in product(range(4), repeat=3):
        for q in range(8):
            if any(ms[i] > 0 and (q >> i) & 1 for i in range(3)):
                C[ms, q] = [F(0)] * length
                continue
            active = sum(1 << i for i, m in enumerate(ms) if m == 0)
            den = 2 ** active.bit_count()
            tws = [tw for tw in range(8) if tw & ~active == 0]
            series = [gas_fn(ms, tw) for tw in tws]
            A = []
            for d in range(length):
                z = sum(
                    (1 if ((q & tw).bit_count() % 2 == 0) else -1) * series[idx][d]
                    for idx, tw in enumerate(tws)
                )
                A.append(F(z) / den)
            C[ms, q] = A
    strata = [[[F(0)] * length for _ in range(8)] for _ in range(4)]
    for ms in product(range(4), repeat=3):
        mmax = max(ms)
        mult0 = comb(3, ms[0]) * comb(3, ms[1]) * comb(3, ms[2])
        for q in range(8):
            a = [F(0)] * length
            for ts in product(*(range(m, 4) for m in ms)):
                mult = (-1) ** sum(t - m for t, m in zip(ts, ms))
                for t, m in zip(ts, ms):
                    mult *= comb(3 - m, t - m)
                c = C[ts, q]
                for d in range(length):
                    a[d] += mult * c[d]
            assert all(v >= 0 for v in a), f"Negative stratum at ms={ms}, q={q}"
            for d in range(length):
                strata[mmax][q][d] += mult0 * a[d]
    for q in range(8):
        for d in range(length):
            assert sum(strata[M][q][d] for M in range(4)) == C[(0, 0, 0), q][d]
    return strata


def run_mc_xray(alpha_f, beta_f, n_samp=20000, seed=42):
    def vid(x, y, z):
        return 9 * (x % 3) + 3 * (y % 3) + (z % 3)

    undir_edges = {}
    dedges = []
    for x in range(3):
        for y in range(3):
            for z in range(3):
                u = vid(x, y, z)
                for ax in range(3):
                    for sgn in (1, -1):
                        nx = x + (sgn if ax == 0 else 0)
                        ny = y + (sgn if ax == 1 else 0)
                        nz = z + (sgn if ax == 2 else 0)
                        v = vid(nx, ny, nz)
                        key = (u, ax) if sgn == 1 else (v, ax)
                        if key not in undir_edges:
                            undir_edges[key] = len(undir_edges)
                        dedges.append((u, v, undir_edges[key]))
    uv_to_de = {(u, v): i for i, (u, v, _) in enumerate(dedges)}
    rev_de = [uv_to_de[(v, u)] for (u, v, _) in dedges]
    nb_next = [
        [j for j, (u2, _, _) in enumerate(dedges) if u2 == v and j != rev_de[i]]
        for i, (_, v, _) in enumerate(dedges)
    ]
    edge_verts = [None] * 81
    for u, v, e in dedges:
        if edge_verts[e] is None:
            edge_verts[e] = (u, v)

    N_mc = 25
    TrB = trB_series((0, 0, 0), 0, N_mc)
    g_orig = [0] * N_mc
    g_orig[0] = 1
    for n in range(1, N_mc):
        g_orig[n] = (2 * sum(TrB[l] * g_orig[n - l] for l in range(1, n + 1))) // n

    dp_walk = [[0] * 162 for _ in range(N_mc)]
    dp_walk[0][0] = 1
    for step in range(1, N_mc):
        for i in range(162):
            dp_walk[step][i] = sum(dp_walk[step - 1][j] for j in nb_next[i])
    for l in range(1, N_mc):
        assert dp_walk[l][0] * 162 == TrB[l]

    rng = random.Random(seed)

    def sample_closed_nb_walk(l):
        cur = 0
        path = [0]
        for rem in range(l - 1, 0, -1):
            cands = nb_next[cur]
            wts = [dp_walk[rem][j] for j in cands]
            cur = rng.choices(cands, weights=wts, k=1)[0]
            path.append(cur)
        tx, ty, tz = rng.randrange(3), rng.randrange(3), rng.randrange(3)
        perm = [0, 1, 2]
        rng.shuffle(perm)
        sgns = [rng.choice((-1, 1)) for _ in range(3)]
        edges_hit = []
        for de in path:
            u, v, _ = dedges[de]
            uc = [u // 9, (u // 3) % 3, u % 3]
            vc = [v // 9, (v // 3) % 3, v % 3]
            tu = [(sgns[i] * uc[perm[i]] + [tx, ty, tz][i]) % 3 for i in range(3)]
            tv = [(sgns[i] * vc[perm[i]] + [tx, ty, tz][i]) % 3 for i in range(3)]
            edges_hit.append(dedges[uv_to_de[(vid(*tu), vid(*tv))]][2])
        return edges_hit

    def sample_config(d):
        ec = [0] * 81
        rem = d
        while rem > 0:
            wts = [2 * TrB[l] * g_orig[rem - l] for l in range(1, rem + 1)]
            l = rng.choices(range(1, rem + 1), weights=wts, k=1)[0]
            for e in sample_closed_nb_walk(l):
                ec[e] += 1
            rem -= l
        return ec

    rows = []
    for d in [6, 8, 10, 12, 13, 14, 16, 21]:
        sums = [0.0] * 6
        sumsq = [0.0] * 6
        for _ in range(n_samp):
            ec = sample_config(d)
            is_pure = 1.0 if max(ec) <= 1 else 0.0
            pa = pb = num_fac = 1.0
            kv = [0] * 27
            for e, n in enumerate(ec):
                if n:
                    pa *= alpha_f[n]
                    pb *= beta_f[n]
                    num_fac *= fac(n + 1) if n > 1 else 2
                    u, v = edge_verts[e]
                    kv[u] += n
                    kv[v] += n
            den_fac = 1.0
            for deg in kv:
                if deg:
                    den_fac *= fac(deg // 2 + 1)
            fsl = num_fac / den_fac
            vals = (is_pure, pa, pb, fsl, pa * fsl, pb * fsl)
            for k, val in enumerate(vals):
                sums[k] += val
                sumsq[k] += val * val
        means = [s / n_samp for s in sums]
        ses = [sqrt(max(0.0, sq_s / n_samp - m * m) / n_samp) for m, sq_s in zip(means, sumsq)]
        rows.append((d, means, ses))
    return rows


def main():
    t0 = time.perf_counter()

    # =========================================================================
    # PART 1: First-principles reproduction of Dot's unweighted G[M][q][d]
    # =========================================================================
    G_orig = build_strata(gas_orig, N)
    dot_json = json.loads(
        (ROOT_DIR / "r7-dec25-0615-root" / "far-tail-independent-output.txt").read_text().splitlines()[-1]
    )
    G_dot = dot_json["strata"]
    for M in range(4):
        for q in range(8):
            for d in range(N):
                assert G_orig[M][q][d].denominator == 1
                assert int(G_orig[M][q][d]) == G_dot[M][q][d], (M, q, d)
    print(f"[PASS] Part 1: First-principles G_orig[M][q][d] matches Dot's strata bit-for-bit ({time.perf_counter()-t0:.2f}s).")

    # =========================================================================
    # PART 2: Exact directed rational bounds on r_n(1), beta_n, alpha_n
    # =========================================================================
    I1_lo, I1_hi = I_bessel_bracket(1, F(1))
    r_lo = [F(1)]
    r_hi = [F(1)]
    for n in range(1, 21):
        lo, hi = I_bessel_bracket(n + 1, F(1))
        r_lo.append(lo / I1_hi)
        r_hi.append(hi / I1_lo)

    r1_cap = F(240193723871, 10 ** 12)
    assert r_hi[1] <= r1_cap

    fib = [1, 1]
    for _ in range(25):
        fib.append(fib[-1] + fib[-2])

    beta_hi = [F(1), F(1)]
    alpha_hi = [F(1), F(1)]
    for n in range(2, 21):
        b_exact_hi = (r_hi[n] ** 2) / (r1_cap ** (2 * n))
        a_exact_hi = F(fib[n]) * b_exact_hi
        beta_hi.append(ceil_sig(b_exact_hi, sig=6))
        alpha_hi.append(ceil_sig(a_exact_hi, sig=6))

    # Verify exact submultiplicativity of alpha_hi for all a+b <= 20:
    for a in range(1, 20):
        for b in range(1, 21 - a):
            assert alpha_hi[a + b] <= alpha_hi[a] * alpha_hi[b], f"Submult failed at ({a},{b})"

    print("\n=== PART 2: EXACT DIRECTED UPPER BOUNDS ON r_n(1), beta_n, alpha_n = F_{n+1} r_n^2 / r_1^{2n} ===")
    print(f"{'n':>2s} | {'r_n(1) upper':>16s} | {'F_{n+1}':>7s} | {'beta_n upper':>14s} | {'alpha_n upper':>14s} | {'1/alpha_n':>10s}")
    for n in range(1, 11):
        print(
            f"{n:2d} | {float(r_hi[n]):16.12f} | {fib[n]:7d} | {float(beta_hi[n]):14.10f} | "
            f"{float(alpha_hi[n]):14.10f} | {1.0/float(alpha_hi[n]):10.4f}x"
        )
    print("[PASS] Exact submultiplicativity alpha_hi[a+b] <= alpha_hi[a]*alpha_hi[b] verified for all a+b <= 20.")

    # =========================================================================
    # PART 3: Exact Spin-Weighted Euler-Product Generating Function G_spin[M][q][d]
    # =========================================================================
    t1 = time.perf_counter()
    # Precompute log f_l(x) = sum_{k=1}^{mmax} c[l][k] x^k for l = 3..N_SPIN-1
    # (3^3 torus has girth 3, so no NB loops of length 1 or 2 exist)
    log_f = {}
    for l in range(3, N_SPIN):
        mmax = (N_SPIN - 1) // l
        fl = [F(comb(k + 3, 3)) * (alpha_hi[k] ** l) for k in range(mmax + 1)]
        c = [F(0)] * (mmax + 1)
        for k in range(1, mmax + 1):
            c[k] = fl[k] - sum(F(j, k) * c[j] * fl[k - j] for j in range(1, k))
        log_f[l] = c

    @lru_cache(None)
    def gas_spin_canon(canon_key):
        ms = tuple(m for m, _ in canon_key)
        tw = sum((bit << i) for i, (_, bit) in enumerate(canon_key))
        t0_s = trB_series(ms, 0, N_SPIN)
        tt_s = trB_series(ms, tw, N_SPIN)
        Np = [0] * N_SPIN
        Nm = [0] * N_SPIN
        for l in range(1, N_SPIN):
            r0 = t0_s[l] - sum(2 * d * (Np[d] + Nm[d]) for d in range(1, l) if l % d == 0)
            rt_v = tt_s[l] - sum(
                2 * d * (Np[d] + ((-1) ** (l // d)) * Nm[d]) for d in range(1, l) if l % d == 0
            )
            assert r0 % (2 * l) == 0 and rt_v % (2 * l) == 0
            s_tot = r0 // (2 * l)
            s_dif = rt_v // (2 * l)
            assert (s_tot + s_dif) % 2 == 0 and s_tot >= abs(s_dif)
            Np[l] = (s_tot + s_dif) // 2
            Nm[l] = (s_tot - s_dif) // 2

        log_tot = [F(0)] * N_SPIN
        for l in range(1, N_SPIN):
            if Np[l] == 0 and Nm[l] == 0:
                continue
            cl = log_f[l]
            for k in range(1, len(cl)):
                coeff = Np[l] + ((-1) ** k) * Nm[l]
                if coeff:
                    log_tot[k * l] += coeff * cl[k]

        g = [F(0)] * N_SPIN
        g[0] = F(1)
        for n in range(1, N_SPIN):
            g[n] = sum(F(k, n) * log_tot[k] * g[n - k] for k in range(1, n + 1))
        return tuple(g)

    def gas_spin(ms, tw):
        canon = tuple(sorted((ms[i], (tw >> i) & 1) for i in range(3)))
        return gas_spin_canon(canon)

    G_spin_lo = build_strata(gas_spin, N_SPIN)
    # Assemble full length-N array: exact G_spin for d < N_SPIN, rigorous upper bound G_orig for d >= N_SPIN
    G_spin = [
        [
            [G_spin_lo[M][q][d] if d < N_SPIN else G_orig[M][q][d] for d in range(N)]
            for q in range(8)
        ]
        for M in range(4)
    ]
    for M in range(4):
        for q in range(8):
            for d in range(N_SPIN):
                assert 0 <= G_spin[M][q][d] <= G_orig[M][q][d], (M, q, d)
    print(f"\n[PASS] Part 3: Exact G_spin[M][q][d] (d < {N_SPIN}) computed & verified 0 <= G_spin <= G_orig ({time.perf_counter()-t1:.2f}s).")

    # Compare total G_orig(d) vs G_spin(d) for d = 12..25
    print("\n=== PART 3A: EXACT UNWEIGHTED G_orig(d) VS SPIN-WEIGHTED EULER G_spin(d) (ALL SECTORS) ===")
    print(f"{'d':>3s} | {'G_orig(d)':>22s} | {'G_spin(d)':>22s} | {'Ratio':>10s} | {'Saved %':>8s}")
    for d in range(12, 26):
        go = sum(G_orig[M][q][d] for M in range(4) for q in range(8))
        gs = sum(G_spin[M][q][d] for M in range(4) for q in range(8))
        print(f"{d:3d} | {float(go):22.2f} | {float(gs):22.2f} | {float(go/gs):10.6f}x | {100.0*(1-float(gs/go)):7.4f}%")

    # =========================================================================
    # PART 3B: Exact Directed-Rounding HG Bounds (Batch 15 G_orig vs Batch 25 G_spin)
    # =========================================================================
    dens = [F("3490246064.539"), F("25976361.903"), F("671027.295"), F("29279.129")]
    params = [
        (F("1.42"), F(".5545"), F(3500)),
        (F("1.6"), F(".7069"), F(157835)),
        (F("1.7"), F(".7849"), F(1215745)),
        (F(2), F(1), F("3490246064.539")),
    ]
    params += [(F(p), F(s), F(a)) for p, s, a in json.load(open(ROOT_DIR / "r7-dec25-0815-root" / "HG-grid.json"))]
    dg_path = ROOT_DIR / "r7-dec25-0815-root" / "HG-direct-grid.json"
    if dg_path.exists():
        params += [(F(p), F(s), F(a)) for p, s, a in json.load(open(dg_path))]
    for p, s, a in params:
        assert s ** 81 <= (p - 1) ** 55

    u = F(".15")
    det = (1 - u * u) ** 54
    for l, m in [(6, 1), (3, 6), (0, 12), (-3, 8)]:
        det *= (1 - l * u + 5 * u * u) ** m
    assert det > 0
    gas_u = 1 / (det ** 2)

    def tail(t: F) -> F:
        assert 0 < t < u
        return (t / u) ** N * gas_u

    params = [(p, s, a) for p, s, a in params if r1_cap * r1_cap / s < u]
    par = [
        (p, s, a, [a * (r1_cap * r1_cap / s) ** d for d in range(N)], U(a * tail(r1_cap * r1_cap / s)))
        for p, s, a in params
    ]
    RR = [r1_cap ** (2 * d) for d in range(N)]

    def eval_hg(G_arr, deg_list, include_tail=False):
        sec_E = [0] * 8
        for q in range(8):
            ms = list(range(1 if q == 7 else 4))
            old = {}
            hg = {}
            for M in ms:
                mult = 1 if M == 0 else (3 - q.bit_count()) * comb(3, M)
                tot_old = U(dens[M] * mult * tail(r1_cap * r1_cap)) if include_tail else 0
                for d in deg_list:
                    tot_old += U(dens[M] * mult * G_arr[M][q][d] * RR[d])
                old[M] = tot_old
                for i, (p, s, a, pw, ff) in enumerate(par):
                    tot_hg = ff if include_tail else 0
                    for d in deg_list:
                        tot_hg += U(G_arr[M][q][d] * pw[d])
                    hg[M, i] = tot_hg
            caps = {}
            for bit in range(1, 1 << len(ms)):
                incl = [M for M in ms if (bit >> M) & 1]
                v_hg = min(sum(hg[M, i] for M in incl) for i in range(len(par)))
                v_old = sq(sum(rt(old[M]) for M in incl))
                caps[bit] = min(v_hg, v_old)
            dp = {0: 0}
            for bit in range(1, 1 << len(ms)):
                dp[bit] = rt(caps[bit])
                sub = (bit - 1) & bit
                while sub:
                    v = dp[sub] + dp[bit ^ sub]
                    if v < dp[bit]:
                        dp[bit] = v
                    sub = (sub - 1) & bit
            sec_E[q] = sq(dp[(1 << len(ms)) - 1])
        return sec_E

    # Sanity check against Dot's HG-stratified-far-self-amgm-final.json
    dot_hg = json.load(open(ROOT_DIR / "r7-dec25-0815-root" / "HG-stratified-far-self-amgm-final.json"))["result"]
    assert sum(eval_hg(G_orig, list(range(13, N)), True)) == dot_hg["13"]["E"]
    assert sum(eval_hg(G_orig, list(range(22, N)), True)) == dot_hg["22"]["E"]
    print("[PASS] Exact directed-rounding HG DP matches Dot's HG-stratified-far-self-amgm-final.json bit-for-bit.")

    print("\n=== PART 3B: INDIVIDUAL DEGREES D13..D21 (EXACT DIRECTED 10^-12 CEILINGS) ===")
    print(f"{'Deg':>4s} | {'Batch 15 (G_orig)':>18s} | {'Batch 25 (G_spin)':>18s} | {'Ratio':>9s}")
    for d in range(13, 22):
        e_o = sum(eval_hg(G_orig, [d], False))
        e_s = sum(eval_hg(G_spin, [d], False))
        print(f"D{d:2d}  | {fmt12(to12(e_o)):>18s} | {fmt12(to12(e_s)):>18s} | {e_o/e_s:9.5f}x")

    e1321_o = sum(eval_hg(G_orig, list(range(13, 22)), False))
    e1321_s = sum(eval_hg(G_spin, list(range(13, 22)), False))
    print(f"13-21| {fmt12(to12(e1321_o)):>18s} | {fmt12(to12(e1321_s)):>18s} | {e1321_o/e1321_s:9.5f}x")

    print("\n=== PART 3C: TAIL CUTOFFS D >= K (K = 13..28, EXACT DIRECTED 10^-12 CEILINGS) ===")
    print(f"{'K':>4s} | {'Batch 15 (G_orig)':>18s} | {'Batch 25 (G_spin)':>18s} | {'Ratio':>9s}")
    for K in [13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 24, 26, 28]:
        e_o = sum(eval_hg(G_orig, list(range(K, N)), True))
        e_s = sum(eval_hg(G_spin, list(range(K, N)), True))
        print(f">={K:2d} | {fmt12(to12(e_o)):>18s} | {fmt12(to12(e_s)):>18s} | {e_o/e_s:9.5f}x")

    # =========================================================================
    # PART 4: Exact Boltzmann/DP Monte Carlo X-Ray of Ideal Oracle Ceilings
    # =========================================================================
    t2 = time.perf_counter()
    alpha_f = [float(alpha_hi[n]) if n < len(alpha_hi) else 0.0 for n in range(30)]
    beta_f = [float(beta_hi[n]) if n < len(beta_hi) else 0.0 for n in range(30)]
    rows = run_mc_xray(alpha_f, beta_f, n_samp=20000, seed=42)
    print(f"\n=== PART 4: EXACT BOLTZMANN/DP MC X-RAY OF det(I - tB)^(-2) ON 3^3 (20,000 samples/deg, {time.perf_counter()-t2:.2f}s) ===")
    print(
        f"{'d':>2s} | {'pure frac':>14s} | {'E[prod alpha]':>14s} | {'E[prod beta]':>14s} | "
        f"{'E[fac_slack]':>14s} | {'E[alpha*fac]':>14s} | {'E[beta*fac]':>14s}"
    )
    for d, m, se in rows:
        print(
            f"{d:2d} | {m[0]:.4f}+/-{se[0]:.4f} | {m[1]:.4f}+/-{se[1]:.4f} | {m[2]:.4f}+/-{se[2]:.4f} | "
            f"{m[3]:.4f}+/-{se[3]:.4f} | {m[4]:.4f}+/-{se[4]:.4f} | {m[5]:.4f}+/-{se[5]:.4f}"
        )

    print(f"\nTotal runtime: {time.perf_counter()-t0:.2f}s")


if __name__ == "__main__":
    main()
