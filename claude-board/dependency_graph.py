# Proof-dependency graph for the continuum SU(2) gap (Claude main). Rewritten Dec 24 after the independent audit (M83).
# Each node: label, status, depends-on, board sections. Status is the node's OWN claim (a lemma "given its deps"), not its weakest dep.
# V proved; VS V-sketch; N numerical; C argued; BPC published but conditional / not re-read; DOT Dot's; OPEN nobody.
# Run: python3 dependency_graph.py   -> status count, then every unresolved leaf under G and every OPEN node anywhere under G.
G = {
 "G":      ("continuum registered shear q<1 (mesh, then period = volume)", "OPEN", ["A7","A8","A5","A6","REG","RTC"], "CHAIN,X27,X9"),
 "A7":     ("Arrow 7: uniform-over-characters gap => q (forward lemma)", "V", ["A7u"], "M44,M46"),
 "A7u":    ("gap uniform over #64's characters, stated by the gap theorem", "C", ["A5","A6"], "M46"),
 "A7conv": ("q => shear gap >= -log q/b at every character", "V", [], "X22,X24"),
 "A7p":    ("7': inf over phases of the gap > 0; FALSE under (K),(M) alone (M85); sufficient: vacuum uniqueness or dense-orbit symmetry", "OPEN", [], "X22,M85,M90"),
 "STD":    ("shear gap => neutral gap m >= Delta/2: (CR-T+W), Lorentz, OS/LSZ, (IR), (ISO)/(FFA), Arrow 8", "C", ["A8"], "X16,X17,X24"),
 "REG":    ("registered-target conditions: kappa=1 needs Delta_sel < 2m strictly; P0 / T=kappa P change the object", "C", [], "X27,M82,D23"),
 "A8":     ("Arrow 8 (volume = period): (A8a)+(A8b) via Lemma P-inf", "V", ["A8a","A8b"], "X23,M80"),
 "A8a":    ("(A8a) V along a subsequence (positive transfer, per-period mesh limits); extraction-free form (c1) or (U-inf) OPEN", "OPEN", [], "X23,M87"),
 "A8b":    ("(A8b) period-uniform q on n+b <= w(P) (late n = the gap again)", "OPEN", ["A5","A6"], "X23"),
 "A3":     ("fixed-box device: Lemma R9' (limit orders agree given gap + trace bound); feeds G only if uniform in P", "V", ["TR","RTC","FLUX"], "M40,M51,M64"),
 "TR":     ("uniform trace bound (two-sided UV stability; B4 volume-proportionality open)", "BPC", ["A1"], "M40,M43,M57"),
 "RTC":    ("(RTC): sup_a R_l0(s)/V_s < inf at fixed physical (s,l0); non-UV; c_V=1 is a relabelling", "OPEN", ["CRT","SRETmic"], "X9,X12,X27,M69"),
 "CRT":    ("(CR-T): O(a^2) suppression of the source's dim-6 part on low states", "C", ["W"], "X12,X15"),
 "W":      ("(W) Ward normalization: summable in the conserved channel (X34, C); open: Z_T bounded below at g^2~1, per-step theorem", "OPEN", [], "X31,X34"),
 "SRETmic":("Dot's microscopic source retention: Gaussian core V (Lane B), chart budget and constant-F checked (X31): C; extension past O(log beta) fails", "C", [], "M65,B24,X31"),
 "FLUX":   ("twisted-box tunnelling lower bound (only for thermal convergence; ratios use internal Delta_e)", "OPEN", [], "M64,X9,X12"),
 "A1":     ("UV RG while coupling small (Balaban)", "BPC", ["S1","TRAJ","U1","U3","U4"], "M36-M43,M57"),
 "S1":     ("one RG step, explicit norms", "V", [], "M36"),
 "TRAJ":   ("Lemma TRAJ: shooting removes the running-coupling hypothesis (V given T-a, T-b, T-0; read-off Q1-Q8)", "V", ["Ta","Tb"], "M62,M63,M86"),
 "Ta":     ("coupling recursion |r_k| <= C g_k^2 in Balaban Thm 1", "OPEN", [], "M62,M73"),
 "Tb":     ("continuity of g_k in the bare coupling", "OPEN", [], "M62,M73"),
 "U1":     ("twist inside the RG (locality reading)", "C", [], "M38.3"),
 "U3":     ("complex fine sources (Lemma O; V mod slack B6)", "V", ["A1B6"], "M38.2,M43"),
 "A1B6":   ("Balaban induction item B6 (slack for complex sources)", "BPC", [], "M43"),
 "U4":     ("1-form block floor at flat backgrounds (Lemma 1F)", "V", [], "M38.1,M44"),
 "A5":     ("Arrow 5 crossover: (H) + (A) + (P)", "OPEN", ["H","Aacc","P"], "X1,X2,M61,M81"),
 "H":      ("hand-over (H_min): restricted coarse clustering, rate uniform in a; <=> gap modulo (SCM-s),(U),(TL)", "OPEN", ["A1","TRAJ","P"], "M53,M57,M59,X10,X13,X29"),
 "Aacc":   ("acceptance class containing the actual RG output (V only for rho<=0.0047; C for rho<1/18)", "OPEN", [], "X1,X2,X3,X7,X19-X21,D17,M72b"),
 "P":      ("pull-back = one-step fiber mixing at every scale (Lemma T), under X2's hypotheses", "V", ["SCMsf","SCMw","X2hyp"], "X2,X5,M50"),
 "X2hyp":  ("X2 hypotheses: thermodynamic limit before t->inf; coarse action in Prop A' region", "C", [], "X2"),
 "SCMsf":  ("small coupling: Lemma WC (VS, product domains) + repaired hole gluing", "C", ["D1","D2"], "M74,M75,X28"),
 "D1":     ("(D1) geometry covariance: closed at huge beta by B26/B26-prime (annealed cluster expansion + stopping shells), given the chain", "C", [], "X28,X30,B26"),
 "D2":     ("(D2) uniform conditional large-field bound p", "BPC", ["A1"], "X28"),
 "SCMw":   ("(SCM-s) in the window beta~1.5-2.5 (abelian-blind; numerical support; route: certified finite-box DS)", "OPEN", [], "B25,C-B25,M81,D21"),
 "A6":     ("strong side: unrestricted normalized surface sum, registered stencil, source contact terms", "OPEN", [], "D10,D16,R7,R7-D,M51"),
 "GB":     ("Theorem G via Conditional Theorem B (M101-M104): registered ratio q<1, ordered limits", "C", ["TB"], "M101,M102,M104"),
 "TB":     ("Theorem B: (B1) + (EB_delta) => target with q = e^{-b log(500/473)/(L0+a0)} (V given inputs and DOT; setting C)", "V", ["B1p","EBd","DOTS","SETB"], "M101,M102,X46"),
 "DOTS":   ("Dot's purity-doubling seed theorem, re-proved end to end with interval-certified constants (M106)", "V", [], "M60,M106"),
 "SETB":   ("registered insertion = #64's h-smeared P_q as one Hermitian buffered slab operator X; consistent with #209/#210 as written (M105)", "C", [], "M101"),
 "B1p":    ("(B1) Dot's seed z_a(ceil(L/a)) <= 0.022 for all small a at ONE physical L (M107); the only gap-strength input", "V", ["UVz","IRz"], "M97,M102,M103"),
 "UVz":    ("(UVz) fixed-box continuum limit of the purity defect z_a(L), uniform on [L0,2L0]; at L*sqrt(sigma)~2 carries the crossover", "OPEN", [], "M103"),
 "IRz":    ("(IRz') sup over [L0,2L0] of continuum z(L) < 0.022 (purity at T=1/L on the side-2L torus >= 0.978); class (b)", "OPEN", [], "M103"),
 "EBd":    ("(EB_delta) heat-regularized excited-to-excited source bound (weakest form, X46); implied by (EB)+(VF) (M102)", "OPEN", [], "M102,X46,X47"),
}
def walk(n, seen):
    if n in seen: return
    seen.add(n)
    for d in G[n][2]: walk(d, seen)
if __name__ == "__main__":
    from collections import Counter
    seen=set(); walk("G", seen)
    print("status count (nodes under G):", dict(Counter(G[n][1] for n in seen)))
    print("unresolved leaves under G (status not V, no deps):")
    for n in sorted(seen):
        lab, st, dep, sec = G[n]
        if st != "V" and not dep: print(f"  {n:8s} [{st:4s}] {lab}  ({sec})")
    print("OPEN nodes under G:", ", ".join(sorted(n for n in seen if G[n][1]=="OPEN")))
    seenB=set(); walk("GB", seenB)
    print("ROUTE B (Conditional Theorem B):", dict(Counter(G[n][1] for n in seenB)))
    for n in sorted(seenB):
        lab, st, dep, sec = G[n]
        if st != "V" and not dep: print(f"  {n:8s} [{st:4s}] {lab}  ({sec})")
    print("not under G or GB (side results):", ", ".join(sorted(set(G)-seen-seenB)))
