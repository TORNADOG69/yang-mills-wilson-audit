# Audit of PROOF-SKELETON.md and dependency_graph.py against BOARD.md (independent auditor, 2026-12-24)

Files audited (read only, nothing edited): /mnt/project-files/yang-mills/board-20261223/PROOF-SKELETON.md (header "updated 14:57 UTC",
file time 20:54 UTC Dec 23), dependency_graph.py (file time 00:32 UTC Dec 24), BOARD.md (last entry M82, 00:32 UTC Dec 24).
"Sk Lnn" = skeleton line, "G Lnn" = graph line. Each item: what the file says, the newest board entry that contradicts it, the fix.
Total: 36 items (A: overstated labels 1-10; B: stale or withdrawn content 11-23; C: graph structure and skeleton/graph contradictions 24-31;
D: open items the chain needs that the skeleton omits 32-36).

## A. Overstated labels

1. Sk L40: "(A) acceptance: V for a crude class (Prop. A′, ρ < 1/18)". Board Result X2: "Prop. A′ (C, Dobrushin; V influence bound)". The V
   result is X1's Prop. A, ρ ≤ ρ* = 0.0047 (Wilson β ≤ 0.0047). The CHAIN v2 text ("Prop. A/A′: ρ < 1/18", V) merged the two.
   Fix: "V for ρ ≤ 0.0047 (Prop. A, X1); C for ρ < 1/18 (Prop. A′, X2)". Add X3: ρ < 1/18 means blocked plaquette ≈ 0.014, l√σ ≈ 4.7–5.6 (GUESS).

2. Sk L16-17: "(7′) is absorbed under M46's full-support reading (X22, V given #64's continuity of moments)". G L7 labels the same node A7p "C".
   Board Result X22: the V lemma is only the direction q-bound on the averaged G ⇒ gap at EVERY character. "(7′) remains only as 'selected
   character gapped ⇒ all characters gapped'; continuity cannot supply it". M46: for gap ⇒ q the uniformity "must be stated as part of
   whatever gap theorem is proved". M80's "7′ is not a separate input" goes further than X22.
   Fix: skeleton: "q ⇒ gap at every character: V given #64 (X22). Gap ⇒ q needs a gap uniform over characters (M46); 'selected ⇒ all' (7′)
   stays OPEN". Graph: split A7p into the converse lemma (V given #64) and the uniformity input (OPEN, or C "expected free for expansion
   proofs"). Resolve the V-versus-C contradiction between the two files.

3. Sk L8-10 (target): "G(n + b) ≤ q·G(n) with q < 1 uniform, equivalently the selected continuum phase has a spectral gap m > 0".
   Board M44 (Arrow 7 is one-sided), Result X22 (q ⇔ uniform-over-characters SHEAR gap), Result X24 ("'Equivalent up to factor 2' holds only
   for (T∞)"; the period-uniform target (T_P) needs (A8b) for its converse), the board's own Target chain ("G ⇐ T", one way).
   Fix: "q < 1 for the ordered-limit G ⇔ shear-channel gap uniform over #64's characters (C, X22/X24); ⇒ neutral gap m ≥ −log q/(2b) under the
   standing inputs; period-uniform q needs (A8b) as well". Drop "equivalently the selected phase".

4. Sk L9: "ordered limits as in #64/#210 (mesh, then period, then volume)", Sk L18 Step 3 at a fixed box, G L9 A3 "ordered limits at fixed
   box". Board Result X27 / M82: "#64's torus is hypercubic (PublicWilson.lean: one side p·N), so period → ∞ is also the volume limit".
   M51: "Fixed-box temporal order does not replace simultaneous spatial/time period growth".
   Fix: state the target order as "mesh, then period (= volume, hypercubic torus)". Mark Step 3 / A3 as a fixed-box device whose output
   does not feed #64's limit unless its constants are uniform in P (C₀(P) may grow with P, M51). Do not list A3 as a direct input of G as it is.

5. Sk L19: trace bound "B-pub". G L10 has TR = "BPC". Board M57 §1: every Arrow-1 "B-pub" now reads "B-pub-COND" (two-sided UV stability is
   Bałaban's conditional theorem). M43 B4: "volume-proportionality of the constant is the extra point to check". M51: C₀(P) may grow with P.
   Fix: "B-pub-COND", and name the B4 volume-proportionality check as an open sub-item. This also removes the skeleton/graph contradiction.

6. G L22: U3 "complex fine sources (slack)" = V. Board M38.2 heading: "(u3) complex fine sources (V modulo routine slack)", "routine but not
   written"; the slack is checklist item B6 of Bałaban's induction (M43), i.e. inside the B-pub-COND input.
   Fix: label "V mod slack", with a dependency on A1 (or a B6 node, BPC). The skeleton's "Lemma O, V" (Sk L29) is fine for Lemma O itself.

7. Sk L54 Step 8 "C" and G L15 A8 = "C". Board Result X23 and M80: Arrow 8 is now "a list of named inputs": (A8a) pointwise P → ∞ convergence
   and (A8b) period-uniform q. Nobody argues for either; only Lemma P∞ is V, and "(A8b) at late n is the gap in disguise (C)".
   Fix: A8 = OPEN, with children A8a (OPEN), A8b (OPEN, depends on the gap, i.e. on A5/A6) and LemmaPinf (V).

8. G L6 A7 = "V" and G L9 A3 = "V" are composite nodes. A7's text includes the converse "m ≥ −log q/(2b)", which is C under STD (X24). A3's lemma
   R9′ is V, but the node's statement "ordered limits at fixed box" carries OPEN inputs (SRET, FLUX) and an unrepresented gap hypothesis.
   The status count printed by the script ("V: 5") overstates.
   Fix: label each node by the claim it makes (forward lemma V; converse C), or by its weakest dependency, and add the gap hypothesis of R9′
   as an explicit dependency.

9. Sk L52-53: D10 "V logic via the 4D Z₂ series". Board M51 (D10 scope qualification): "self-duality alone does not prove the Z₂ transition's
   location/uniqueness ... label C". The threshold β ≈ 1.89 is V logic plus a C input.
   Fix: "V logic, given the Z₂ transition at t_c = √2 − 1 (C)".

10. Sk L44-45: "B25 Prop U: Gaussian 4D U(1) satisfies it at every β". Board Result C-B25: "Prop U V for one step only (compression/floor gap;
    j ≥ 2 nonlocal, C/GUESS; noncompact U(1) outside X2's compact setting; compact Coulomb U(1) awaits §4b)".
    Fix: add "(one step, noncompact U(1); C-B25)". The conclusion "abelian-blind" stands (C-B25 agrees).

## B. Stale content, or withdrawn results still used

11. Sk L35: "Cartan barrier certified at K = 4 by interval arithmetic (Lane B)". Board log, Lane B B22: the B(c) certificates "certified the
    wrong object, and they are WITHDRAWN" (the "sharpened σ-bound" h ≥ 2x_max + x_2nd is false). Recertified: B_v = max(Σc, 2c_max) + W ≥ 0.3·c_max
    (KS and transfer, K = 4, 8, Arb; K = 8 margins ~1e-4); then B20 K6‴: B_1 ≥ 0.5·c_max on [0, π + 0.1]³ (KS and Wilson transfer, K = 4, 8, Arb),
    which also resolves (T-σ).
    Fix: cite the B22 recertification or the K6‴ certificate, not the withdrawn one.

12. Sk L35-36 (BO): "OPEN (H-local) ...; Dot's form decomposition (i)–(iii) partly done (Lane B B20)". Board log, B20/B21/B22 and the "B20 now
    nearly closed" entry: the fixed-K KS e = 0 gap E₁ − E₀ ≥ g^{2/3}(e₁ − e₀ − C_K g^{1/6}) is V given the Christ–Lee/Weyl reduction (C + V*) and
    M48's BCH factor (V-sketch). T-BO_K (the Wilson transfer at L = K) is the same plus a transfer-Feshbach write-up (V*); it works on the exact
    transfer matrix, so it needs no Markov coarse variables (B21). The remaining OPEN item is the continuum link (H-sp) + (GAP-MEM′), PARKED
    (B21 §5: in general it is the small-box continuum problem). C-B20 repairs: η ∈ [5/24, 1/3); untwisted chart r ≲ 0.0015 with δC included;
    g_K ≲ 1e−8 at K = 4; α_K = 0.2333.
    Fix: rewrite the BO bullet with these labels. Name (H-sp)/(GAP-MEM′) as the BO blocker, and keep H-local only for the RG-action route.

13. Sk L34 (CT): "OPEN items (B15-KP) normalized single-phase polymer gas; HS/BL on convex domains (C, citation)". Board log: "M56 CHECKED:
    HOLDS" (Lane B), folded into #320 "as the route for (B15-KP), labelled a V-sketch", given CT's single-phase small-field gas. The list
    also leaves out the #320 hypotheses that M63 item 1 and B19 name: (I1-H) analytic-tube norm, (I1-S) dense original fine-slice sources,
    and an explicit P₁. M42's remaining obligation, uniformity of Lemma LG's chart along the time direction, is not closed anywhere later
    on the board.
    Fix: "(B15-KP): V-sketch (M56, Lane B checked), conditional on the single-phase gas"; add (I1-H), (I1-S), P₁ and LG time-uniformity.

14. Sk L28-29: "Lemma TRAJ ... if Theorem 1 gives a coupling recursion ... (asked of Dot, who has the scans)". Board M63: "the question to Dot is
    withdrawn (Dot is out)"; (T-a), (T-b) OPEN. M73 and its addendum: no open source (Dybalski–Stottmeister–Tanimoto arXiv 2612.00046, Tanimoto's
    slides, Chatterjee's survey, zbMATH review of CMP 109) states (T-a) or (T-b). zbMATH says the coupling comes from a forward recursion, so
    obstacle (2) "looks less likely (C)".
    Fix: replace the parenthesis with "OPEN; open sources checked (M73), primary text not readable here".

15. Sk L22-23: "Source retention (S-ret) is claimed by Dot at microscopic scales (... pending our audit, M65)". G L13: SRETmic = "DOT".
    Board log, Lane B's audit of Dot's far-coarse shear witness: the Gaussian core HOLDS (kernel ∓4/(4π²t⁴) re-derived and lattice-checked;
    β⁻²L⁻⁸; exponent arithmetic; contraction 0.193 < 0.21). NOT audited: the temporal pinned-cube chart and the Lean constant read. The extension
    is valid for n = O(log β) early blocks and FAILS at §4 (errors polynomial in A, while A_phys ≈ e^{2.69β}). The witness holds verbatim for
    free U(1), so it carries no nonabelian input.
    Fix: "audited (Lane B): Gaussian core V, chart inputs unaudited, extension fails beyond O(log β) blocks"; same in the graph label.

16. Sk L20-21: "ratio ≤ e^{−bΔ} + e^{−Δ(l−b−l₀)}U_{l₀}/V_s, so the RG must also supply a common source scale S (U_{l₀} ≤ C_U S, V_s ≥ c_V S)".
    G L11: SRET = "calibrated source retention c_V, common scale S". Board Result X9 (Lane B review: HOLDS) and M69: refined bound
    F(u+b)/F(u) ≤ e^{−bΔ} + e^{−Δ(l−b−s)} + e^{−Δ(l−b−l₀)}R_{l₀}(s)/V_s. "S := V_s gives c_V = 1, but that is a relabelling: the content is C_U",
    i.e. (RTC). M57 §6 withdrew "C_U comes with the trace bound". The skeleton never names (RTC); the graph does (G L12).
    Fix: use X9's bound in Step 3, name (RTC) (OPEN, non-UV), and relabel SRET as "(RTC)/C_U; c_V trivial with S = V_s".

17. Sk L22: "R9′ needs Δ_full = min(e = 0 gap, flux-sector ground gaps) (M64)". G L14: FLUX = "flux-sector ground gaps in the box used".
    Board M64 CORRECTION: in the twisted box Δ_full is a tunnelling splitting, exponentially small, and its lower bound is OPEN and hard.
    X9 and X12 (V): split by sector, the sector weights cancel in each sector's ratio, and the gap that enters the registered ratio is each
    sector's INTERNAL gap Δ_e. Toron soft modes do enter in untwisted small boxes.
    Fix: restate FLUX as "per-sector internal gaps Δ_e (X9/X12)". Keep Δ_full only for the thermal-convergence use of R9′, with its OPEN
    tunnelling bound named.

18. Sk L47-48: "computer-assisted RG at O(1) coupling (infeasible in 4D, a 3D testbed assigned to Lane C)". Board ROUND 4 SPLIT: the testbed was
    "withdrawn". Result X11, done later as a method check: NEGATIVE at the first nontrivial step (single-site Dobrushin influence ≥ 0.859 per
    neighbour, row sum ≥ 17.2; "Recommend closing candidate (ii)", on a GUESS cost estimate). X21: the first blocker is certifying ANY
    O(1)-coupling step in d = 4.
    Fix: "(ii) closed: infeasible in 4D (X4), 3D method check negative (X11)".

19. Sk L70: "line ending near β_F ≈ 1.3, β_A ≈ 1.15" (M71's figure). Board M79: "read both as β_F ≈ 1.3–1.4, β_A ≈ 1.0–1.2"; D22 puts the
    endpoint near (1.4, 1.0–1.1).
    Fix: quote M79's range.

20. Sk L72-73: "Blocked actions carry O(1) adjoint-type couplings (D17)". Board Result D17: O(1) RELATIVE multi-plaquette (link-sharing,
    chair/rectangle, 6-link) couplings. M72b: the adjoint projection is |β_A| ≤ 0.06, and "D17's link-sharing excess lives in directions
    outside this two-term span". The phrase comes from M71, which M72b superseded.
    Fix: "Blocked actions carry O(1) relative 6-link (chair/rectangle) couplings (D17), while their adjoint projection is small (M72b)".

21. Sk L15: "q gives a selected gap ≥ −log q/(2b) (#210)", against Sk L56: "infinite-volume shear gap ≥ −log q/b". Board X22 (asymptotic q < 1 ⇔
    uniform-over-characters shear gap Δ = −log q/b) and X24 ("The shear-channel edge is −log q/b; #210's 1/2 is #64's edge comparison, not an
    extra factor"). The skeleton contradicts itself, and the factor 2 belongs only to the neutral gap m ≥ Δ/2.
    Fix: "q ⇒ shear-channel gap ≥ −log q/b at every character; ⇒ neutral gap m ≥ −log q/(2b) under STD".

22. Sk L1 header: "updated 14:57 UTC", but the text cites M79–M81 (20:51–20:54 UTC). It also predates M82 (00:32 UTC Dec 24: X27, X28), which the
    graph already has.
    Fix: re-stamp the skeleton and fold in M82 (see items 23 and 32).

23. Sk L41-43 (P) at small coupling: "gluing through large-field holes is C via the reviewer's repaired route". Board Result X28 / M82: "C WITH
    DEFECTS". It gives (SCMsf) only "CONDITIONAL on the hole geometry"; (D1), the geometry covariance term Cov(E[f|geom], E[g|geom]), is OPEN;
    (D2), the uniform conditional large-field bound p, is B-pub-COND; and the route is U(1)-blind. G L28 has D1 and D2; the skeleton does not.
    Fix: add "(X28: C with defects D1 OPEN, D2 B-pub-COND)".

## C. Graph structure, and contradictions between skeleton and graph

24. G L27: P = C with deps ["SCMsf"] only (small coupling). Sk L41/L44-45 and board M81: (P) needs (SCM-s) at EVERY scale. In the window that is
    only numerically plausible: typical boundary data, and frustrated V decays more weakly at β 2.5, rate ≈ 1.3 (C-B25). The named proof route
    (certified finite-box DS in gauge-fixed coordinates) is GUESS-level. Theorem X2 also assumes "the thermodynamic limit before t → ∞" and "the
    coarse action in Prop. A′'s region" (C). None of this is a node, so leaves() never reports the window part.
    Fix: add node SCMs-window (OPEN, N support; sections X2, B25, C-B25, M81, D21) and an X2-hypotheses node, both as deps of P. P's status
    then becomes OPEN.

25. G L28: SCMsf = C hides an OPEN and a BPC sub-item: (D1) OPEN and (D2) B-pub-COND (X28). So the script lists SCMsf [C] and no OPEN leaf
    for it, and the BPC dependency on Arrow 1 is invisible.
    Fix: separate nodes D1 (OPEN) and D2 (BPC, deps A1) under SCMsf.

26. The graph has no node for skeleton Step 2 (small box, CT/BO) or Step 4 (R8), although the skeleton presents both under "The chain".
    Board M64: "CT enters the CHAIN only as a small-box device (R8 already separates it from the target)". So the skeleton and the graph
    disagree on scope.
    Fix: either mark Step 2 in the skeleton "off the path to G (supports Arrow 3 only at P ≤ P₁)", or add an A2 node with its open leaves:
    B15-KP V-sketch, I1-H, I1-S, P₁, H-sp, GAP-MEM′, and the twisted-box tunnelling bound.

27. G L18: TRAJ = "C". Board M62/M63: "Lemma TRAJ (V given (T-a), (T-b))", "stays a conditional lemma (V given them)". Since Ta and Tb are its
    modelled dependencies, the label is understated.
    Fix: TRAJ = V (conditional on Ta, Tb). Minor.

28. G L8: STD has no dependency on Arrow 8, and Sk L15-16 omits it too. Board X16: the converse "attaches to infinite volume, so it rests on
    Arrow 8". X17 lists "Arrow 8 (ν_L → ν)" among the standing inputs.
    Fix: add A8 to STD's deps and to the skeleton's list of standing inputs.

29. G L25: H has no deps. Board M57 §2: (H) ⇐ (H*′) assumes Arrow 1, the pull-back, "a converging a_B in physical units (needs Bałaban's
    deferred bare trajectory)" and "a β-band of width ≈ 0.26 per L = 2 step or tuned bare couplings".
    Fix: H deps A1, TRAJ, P. Add the β-band condition to the skeleton's "missing idea" paragraph. Minor.

30. G L26: Aacc = C with sections "X1,X7"; Sk L40 has nothing past Prop. A′. Board X7: Dot's neighbourhood (2) "contains NO adjoint deformation
    ... as stated it accepts no RG output". X19–X21: Dot's 1e−4 tolerance against blocked-action deviations of ~1e−2–0.16; "a 10–100× gap",
    and "the board's RG certifies nothing at O(1) coupling". The C that exists covers a crude class (Prop. A′) far from where the RG output
    lands (X3).
    Fix: add X2, X3, X19–X21 to the sections. Say in both files that no argued acceptance class contains the actual RG output, and consider
    OPEN for the class the chain needs.

31. G L12: RTC has no deps. Board X12: the closing input for (RTC) in the small box is (CR), composite renormalization of the registered source,
    "Not in B-pub-COND". X15 refines it to (CR-T), O(a²) suppression of the dimension-6 part on low states (C). X27: neither P₀ nor T = κP removes
    "(RTC)'s finite-mesh uniformity". The skeleton mentions (CR-T + W) only for the Arrow 7 converse.
    Fix: add a CRT node (C) as a dep of RTC, and mention it in Step 3.

## D. Open items on the board that the chain needs and the skeleton omits

32. X27's conditions on the registered target (Result X27, M82): at period κ = 1, the late thermal term is subdominant only if Δ_sel < 2m
    strictly (a T₂ level below threshold; 2⁺⁺ ≈ 1.4–1.5 m, N). The zero-flux projector P₀ and T = κP (κ ≥ 2) both change the registered object,
    and give the same limit only under (A8a_κ), torus-shape independence (U) and mesh limits on κ-tori (C). D23/X26: on a T = P ring the late q
    measures X9's thermal R term. Neither the skeleton nor the graph has these.
    Fix: add a node "registered-target conditions (X27)" under G or A8, and a sentence in Step 3 or 8.

33. Sk L52-53 Step 6 has no overall status and leaves out the open items M51 names for Arrow 6: Dot's restricted results cover neither "the
    unrestricted effective 'Wilson + remainder' ensemble" nor "the registered signed #64 stencil"; "RG source derivatives produce contact terms
    Cov_eff(∂_J L, ∂_J L) + E_eff ∂_J²L that must be calibrated to the near Gram". D16: Dot's strongest restricted results sit at β ≤ 1.12, and
    t′ ∝ r(β) gives ≈ 1.29 > 1 at β 1.9. G L29 has A6 OPEN.
    Fix: label Step 6 OPEN, and list the unrestricted sum, the registered stencil and the source contact terms.

34. Sk L46-49 candidates and L68-69: no mention of X13/X14. M80: "(F3-single) ... is the one intermediate candidate found: implied by the gap,
    fails for 4D U(1) and the R10 product, converse UNKNOWN". X13: (F1) and (F3) ⇔ gap; the first draft's "no form weaker than the gap" was
    withdrawn. This also qualifies Sk L59 ("NOT reducible to anything easier"), which is M57's statement about (H*′).
    Fix: add (F3-single) as the live intermediate candidate, with converse OPEN.

35. Sk L19: "untwisted box via the valley trace (C)". Board M46: (R9′-BO) "reduces to Dot's form decomposition (open, Lane B) plus B-pub". The
    form decomposition is now fixed-K V* (B20), but its continuum link (H-sp)/(GAP-MEM′) is OPEN (item 12), and the UV input is B-pub-COND.
    Fix: "C, given (H-sp)/(GAP-MEM′) (OPEN) and B-pub-COND UV stability".

36. Sk L3-4 legend lists V, N, C (argued), B-pub, DOT and OPEN, but the skeleton uses B-pub-COND (L28) and V-sketch without defining them. The
    board's own legend (BOARD.md lines 8-10) defines C as "claimed in a PR/handoff, not re-verified" and also uses F, X and O.
    Fix: add B-pub-COND and V-sketch to the skeleton legend, and use one definition of C across the board, skeleton and graph. Minor.
