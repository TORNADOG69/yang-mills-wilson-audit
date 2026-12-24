# Proof-dependency graph for the continuum SU(2) gap (Claude main). Each node: label, status, depends-on, board section.
# Status: V proved here; N numerical; C argued; BPC published but conditional / not re-read; DOT Dot's lane; OPEN nobody.
# Run: python3 dependency_graph.py   -> prints the open leaves under the target and a status count.
G = {
 "G":     ("continuum gap / registered shear q<1 (ordered limits)", "OPEN", ["A7","A3","A8","A6","A5"], "CHAIN"),
 "A7":    ("uniform-over-characters gap => q = e^{-Db} (via #210); converse m >= -log q/(2b)", "V", ["A7p","STD"], "M44,M46,X24"),
 "A7p":   ("gap uniform over #64's averaged characters (absorbed by X22 under M46's reading)", "C", [], "M46,X22"),
 "STD":   ("standing inputs for Arrow 7 converse: (CR-T+W), Lorentz, OS/LSZ, (IR), (ISO)/(FFA)", "C", [], "X16,X17,X24"),
 "A3":    ("ordered limits at fixed box: Lemma R9'", "V", ["TR","SRET","FLUX"], "M40,M64"),
 "TR":    ("uniform trace bound (two-sided UV stability)", "BPC", ["A1"], "M40,M43"),
 "SRET":  ("calibrated source retention c_V, common scale S", "OPEN", ["SRETmic","RTC"], "M52,M57,M65,X9"),
 "RTC":   ("relative thermal control sup_a R_l0(s)/V_s < inf at fixed physical (s,l0); non-UV", "OPEN", [], "X9,M69"),
 "SRETmic":("microscopic source retention, L <= beta^(1/80)", "DOT", [], "M65"),
 "FLUX":  ("flux-sector ground gaps in the box used", "OPEN", [], "M64"),
 "A8":    ("volume limit: (A8a) pointwise convergence + (A8b) period-uniform q; Lemma P-inf V", "C", [], "M51,X23"),
 "A1":    ("UV RG while coupling small (Balaban)", "BPC", ["S1","TRAJ","U1","U3","U4"], "M36-M43,M57"),
 "S1":    ("one RG step, explicit norms", "V", [], "M36"),
 "TRAJ":  ("remove running-coupling hypothesis (Lemma TRAJ)", "C", ["Ta","Tb"], "M62,M63"),
 "Ta":    ("coupling recursion with |r_k| <= C g_k^2 in Balaban Thm 1", "OPEN", [], "M62"),
 "Tb":    ("continuity of g_k in the bare coupling", "OPEN", [], "M62"),
 "U1":    ("twist inside the RG (locality reading)", "C", [], "M38.3"),
 "U3":    ("complex fine sources (slack)", "V", [], "M38.2"),
 "U4":    ("1-form block floor at flat backgrounds (Lemma 1F)", "V", [], "M38.1,M44"),
 "A5":    ("crossover: hand-over (H) + acceptance (A) + pull-back (P)", "OPEN", ["H","Aacc","P"], "X1,X2,M61"),
 "H":     ("hand-over through the window (<= robust gap at one weak coupling; fixed-cutoff gap restated)", "OPEN", [], "M53,M57,M59"),
 "Aacc":  ("acceptance class for strong-side expansions", "C", [], "X1,X7"),
 "P":     ("pull-back coarse decay -> fine decay (Lemma T + SCM)", "C", ["SCMsf"], "X2,X5,M50,M66"),
 "SCMsf": ("small-field fiber mixing: Lemma WC (V-sketch, product domains) + hole gluing via repaired route (C with defects D1 geometry covariance, D2 uniform p) + large-field bound", "C", [], "M66,M74,M75,X28"),
 "A6":    ("strong side: unrestricted normalized surface sum (center-resolved class closed: R7-D)", "OPEN", [], "D10,D16,R7,R7-D,M69"),
}
def leaves(n, seen=None):
    seen = seen or set()
    if n in seen: return []
    seen.add(n); lab, st, dep, _ = G[n]
    out = []
    if (st in ("C","BPC","DOT") and not dep) or (st == "OPEN" and n != "G"): out.append(n)
    for d in dep: out += leaves(d, seen)
    return out
if __name__ == "__main__":
    from collections import Counter
    print("status count:", dict(Counter(v[1] for v in G.values())))
    print("unresolved leaves under G:")
    for n in leaves("G"):
        lab, st, _, sec = G[n]; print(f"  {n:8s} [{st:4s}] {lab}  ({sec})")
