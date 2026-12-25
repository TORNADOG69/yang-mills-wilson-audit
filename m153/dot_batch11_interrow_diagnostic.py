"""
Batch 11B (CONDITIONAL on X71): Inter-row Chordal CG Diagnostic on D10 (top 30x30) and Mixed12 (top 30x30).
Tests whether standalone chordal CG (without Dot's cut-layer transfer profiles) beats or loses to
Dot's assembled bounds once inter-row (i != j) pairs are included, and breaks down the exact
contribution of sh0 (disjoint), sh1 (1-shared), and sh2 (>=2-shared) pairs.
"""
import json, pathlib, sys, time
sys.path.append(r"D:\yang-mills-wilson-audit\m153")
from dot_d12_9j_benchmark import build_transforms
from dot_d8_allpairs_batch11a import load_unique_orbits, eval_orbit_pair

def run_block(name, orbits, dot_sum_est):
    m = len(orbits)
    t0 = time.time()
    tot_intra = tot_inter = 0.0
    tot_diag = tot_sh0 = tot_sh1 = tot_sh2 = 0.0
    for i in range(m):
        oi = orbits[i]
        for j in range(i, m):
            oj = orbits[j]
            is_same = (i == j)
            sd, s0, s1, s2 = eval_orbit_pair(oi, oj, is_same)
            mult = 1.0 if is_same else 2.0
            fac = oi["N"] * oi["lam"] * oj["lam"] * mult * 1e12
            e_pair = fac * (sd + s0 + s1 + s2)
            tot_diag += fac * sd
            tot_sh0 += fac * s0
            tot_sh1 += fac * s1
            tot_sh2 += fac * s2
            if is_same: tot_intra += e_pair
            else: tot_inter += e_pair
    tot = tot_intra + tot_inter
    print(f"  {name} ({m} unique orbits, {m*(m+1)//2} pairs, t={time.time()-t0:.1f}s):")
    print(f"    Intra-orbit (i == j): {tot_intra:12.2f}  ({tot_intra/1e12:.12f})")
    print(f"    Inter-orbit (i != j): {tot_inter:12.2f}  ({tot_inter/1e12:.12f})  [inter/intra = {tot_inter/max(1e-12,tot_intra):.2f}x]")
    print(f"    Breakdown: diag={tot_diag:.1f}, sh0={tot_sh0:.1f}, sh1={tot_sh1:.1f}, sh2={tot_sh2:.1f}")
    print(f"    Block ALL-PAIRS:      {tot:12.2f}  ({tot/1e12:.12f})  vs Dot ref {dot_sum_est}")

def main():
    base = pathlib.Path(r"C:\Users\PC\.gemini\antigravity\brain\203a34b9-7850-455e-84f6-f6dc1ed8d92f\scratch\dot_r7_0815")
    T_list = build_transforms()

    print("=== BATCH 11B: INTER-ROW CHORDAL CG DIAGNOSTIC (D10 & MIXED12, CONDITIONAL ON X71) ===")
    # 1. D10: top 25 neutral orbits by N * lam^2 * u_self^2 (heaviest)
    d10_orbs, d10_modes, d10_rows = load_unique_orbits(base / "zip_0745/native/d10profile.tsv", T_list)
    d10_neut = sorted([o for o in d10_orbs if o["q_pop"] == 0], key=lambda o: -(o["N"] * (o["lam"]**2)))
    d10_doub = sorted([o for o in d10_orbs if o["q_pop"] != 0], key=lambda o: -(o["N"] * (o["lam"]**2)))
    print(f"D10: {d10_rows} rows -> {len(d10_orbs)} unique orbits (neut={len(d10_neut)}, doub={len(d10_doub)}), {d10_modes} modes")
    run_block("D10 NEUTRAL top-25x25", d10_neut[:25], "Dot whole E10_N = 316,626,436")
    run_block("D10 DOUBLE  top-25x25", d10_doub[:25], "Dot whole E10_D = 303,630,625")

    # 2. Mixed12: top 25 heaviest neutral rows by Dot's assembled 08:15 e12[i]!
    old = {x["d"]: x for x in map(json.loads, (base / "r7-dec25-q48-0745/d12fast_results.jsonl").read_text().splitlines())}
    a12 = old[12]["rows"]
    e12 = [int(x[3]) for x in a12]
    q = base / "r7-dec25-q48-0815"
    done = 0
    for l in (q / "d12local_12.txt").read_text().splitlines():
        t = l.split()
        if not t or t[0] == "TOTAL" or len(t) != 5: continue
        e12[done] = min(e12[done], int(t[3])); done += 1
    for fn in [q / "d12selected_12.txt", q / "d12selected_extra_12.txt"]:
        for l in fn.read_text().splitlines():
            t = l.split()
            if len(t) != 6 or t[0] == "TOTAL": continue
            e12[int(t[0])] = min(e12[int(t[0])], int(t[4]))

    # Load only the top 30 heaviest neutral rows as unique orbits
    prof = [l.split("\t") for l in (base / "zip_0745/native/d12profile.tsv").read_text().splitlines() if l.strip()]
    neut_rows = sorted([i for i in range(2659) if int(prof[i][1]) == 0], key=lambda i: -e12[i])[:30]
    tmp_tsv = base / "tmp_top30_d12.tsv"
    tmp_tsv.write_text("\n".join("\t".join(prof[i]) for i in neut_rows) + "\n")
    d12_top, _, _ = load_unique_orbits(tmp_tsv, T_list)
    dot_top30_sum = sum(e12[i] for i in neut_rows)
    run_block("MIXED12 NEUTRAL top-30 rows", d12_top, f"Dot assembled top-30 rows = {dot_top30_sum:,}")

if __name__ == "__main__":
    main()
