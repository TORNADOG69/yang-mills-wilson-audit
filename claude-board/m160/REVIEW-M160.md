# REVIEW-M160 (hostile referee, Dec 27)

VERDICT: HOLDS WITH FIXES. The algebra in §2–§4 is right, including the tail bound I re-derived. §5 needs fixes: its flux floor is weaker than it should be, it reads as unconditional, and its "flux part is not the obstacle" conclusion is unsupported and clashes with Dot's own charged floor.

Checks I ran: check_m160.py under `python3 -I` (all lines reproduce, max error 5.6e-16, 0 violations), plus my own script /tmp/m160rev/rev.py (scipy Bessel, Haar quadrature, sharp ν(2) cap, non-symmetric test). I also read Dot's 06:34, 06:41, 06:56 and 07:16 UTC Dec 26 entries in STATUS-DOT.md (handoff worktree at bb754ed).

## Findings

1. §1 "symmetric (reflection positivity)". The reason given is wrong. Reflection positivity makes T ≥ 0 as an operator. It does not give symmetry. Symmetry comes from three facts. First, the temporal-gauge kernel is T(U,U′) = e^{−V(U)/2} Π_l exp((β/2)Re Tr U_l U′_l†) e^{−V(U′)/2}, which is symmetric because Re Tr(UU′†) = Re Tr(U′U†). Second, T is invariant under a common gauge transformation of both arguments. Third, Haar measure is invariant under g → g⁻¹. Together these give G(U,U′) = ∫T(U,U′^g)dg = G(U′,U). Pointwise positivity survives the projection, because an average of a strictly positive continuous function is strictly positive (G ≥ min > 0 by compactness, so ℓ is bounded and nothing divides by zero). Fix: give this argument. State that G is a kernel against product Haar on SU(2)^81, and that P_G averages over periodic gauge transformations only.

2. §1–2. Symmetry is used but never said to be needed. P is normalized by Σ G(x,y)², which is Tr GGᵀ, and E_P T works out to Tr((GGᵀ)²)/(Tr GGᵀ)². Both equal the stated quantities only if G = Gᵀ. A random non-symmetric 4×4 example gives E_P T = 0.764 against Tr G⁴/B² = 1.216. Fix: add "uses G = Gᵀ (Finding 1)". Also add one line saying the kernel case is the same computation by Fubini (G bounded and continuous, all traces finite). The checker only tests matrices up to 6×6.

3. §1 "B = Tr G² = Z4(2, 3³)". Dot defines B = Z4(2,3³)/Z3(3³)² (06:34 entry). The note says "normalized" without saying how. R does not depend on scale, so nothing in §2–§5 breaks. But the B input in the scope line is Dot's normalization. Fix: write G := (projected kernel)/Z3(3³).

4. §3. This part HOLDS. I re-derived it independently. Under the swap σ, T∘σ = 1/T, and σ pushes P forward to Q. So the law of ℓ under Q is the law of −ℓ under P, and dQ/dP = e^{2ℓ}. Then ∫cosh ℓ dν = ½(1+1) = 1, and the tail mass is ½(Q+P)(|ℓ|>c) = p. Putting the boundary |ℓ| = c in the inner region is harmless. Arithmetic: 0.025384992544 < 0.025437554606. The margin is only 5.3e−5. That is fine, but say so.

5. §4. This part HOLDS. A ≥ e^{E_P ℓ} = e^{−KL(P‖Q)/2}. KL(Q‖P) = E_Q 2ℓ = −2E_P ℓ = KL(P‖Q), so J = 2KL. Dot's threshold log r is exactly E_P[−log T] = KL/2 = J/4. Wording point: the note leaves out a third common convention, J_sym = ½(KL+KL) = KL. Under that one Dot's condition is 2× stricter than needed, not 4×. Fix: give all three readings, or simply say "Dot's quantity must be E_P[−log T]".

6. §5 "ν(2) ≤ e^e − 1 = 0.0261015 … E_flux ≥ 2.37". The bound is correct but not sharp, by about a factor of 2. The note's own route only uses ν(4) ≤ ν(2). But ν(4) = Σx_k² ≤ (Σx_k)² = ν(2)², with x_k = (λ_k/λ₀)² ≥ 0. So R ≤ r forces (1+ν)²/(1+ν²) ≤ r, which gives ν(2) ≤ 0.0130530. This matches Dot's "h2 < .013053", and Dot's .012952172477 at r = 1.0259 to all printed digits, so Dot's h2 is this ν(2). Then 2E₁ ≥ log(3/0.0130530) = 5.437, so E₁ ≥ 2.72, not 2.37. M124 (i) itself says "cap entries on ν give c = the cap". Also, "e = log r" with "r = 2" uses the letter r for two different things (the ratio cap and M124's defect ratio). Fix: use the sharp cap, rename one of the two r's, and restate the floor as E₁ ≥ 2.72.

7. §5 "E_flux ≥ 2.37 in lattice units on the 3³ box". This is an overclaim. The floor holds only if R ≤ r, and R ≤ r is unproved: the only evidence is Monte Carlo. The board line ("flux floor E_flux >= 2.37 at beta = 1") makes the same slip. Fix: "if R ≤ 1.026101513275 then E₁ ≥ 2.72 (V, implication)". Also justify "(all flux sectors kept)". It holds because R is built from the periodic Z4, and integrating the temporal links gives P_G over periodic gauge transformations, which is M124 hypothesis (T). The three single windings are degenerate by the spatial cubic symmetry of 3³. Both facts should be stated, not just asserted.

8. §5 "E_flux ≈ 3σa ≈ 4.3". The units are wrong. It should be aE₁ ≈ 3σa² ≈ 4.28. The Bessel ratio is right. I₂(1)/I₁(1) = 0.240194, which a direct Haar quadrature of ⟨½Tr U⟩ for the weight e^{(β/2)Tr U} reproduces. Then −log u = 1.4263. That is the correct leading coefficient for SU(2) with action (β/2)Re Tr U_p.

9. §5 "so the flux part is not the obstacle; the neutral excited part is". This is unsupported, and Dot's data contradicts it.
   (a) The note gives no estimate at all for the neutral part.
   (b) The note's leading-order numbers give a flux part of 3e^{−6(1.426)} = 5.8e−4. Even adding 81 lowest strong-coupling glueball states (m ≈ −4 log u = 5.71, contributing 9e−4), the total ν(2) is about 1.5e−3. But the Monte Carlo log R ≈ 0.0121 forces ν(2) ≥ ½ log R ≈ 0.0061. So leading-order strong coupling is off by at least 4× at β = 1, and it cannot be used to split ν(2) into flux and neutral parts.
   (c) Dot's 07:16 entry uses "s ≤ sqrt(h2·t² − F), actual charged HS floor F = .006352116520", with t = λ₀ ≤ 1.128. If "charged" means the e ≠ 0 center sectors, that floor gives ν_flux(2) ≥ F/t² ≥ 0.0050. That is about 40% of the 0.01305 budget and about 9× the note's GUESS.
   Fix: drop the sentence, or reconcile it with F first (find out what Dot's F counts) and label the outcome GUESS.

10. §5 Monte Carlo line. The note cites only R ≈ 1.0122. Dot also reports a 33-node refinement, R = 1.017620 ± .00286 (log-SE), and a Simpson 8-vs-16 quadrature difference of .0026, with no certified error. Both are still inside 1.0261. Fix: give both values and the quadrature spread.

11. Scope (point 5): mostly honest. The DAG, the B input and the Z3 input are correctly marked as not checked. Missing items:
   (i) The note cites the 07:16 entry but omits its B/R trade-off: R ≤ 1.0259 together with B ≤ 1.2890, and R ≤ 1.02598 together with B ≤ 1.2889 on the detour route.
   (ii) It does not say that Dot's G (normalization, projection) was not checked against the definition the note uses.
   (iii) The title and the board line say "R is a purity seed", which is fine. But §5's bracket "(V for the logic …)" should say "V, conditional on R ≤ r".

Nits. "R ≥ 1 (Cauchy–Schwarz on the spectrum)": the inequality (Σa_k)² ≥ Σa_k² for a_k ≥ 0 is not Cauchy–Schwarz. Cauchy–Schwarz is the probabilistic form E_P T ≤ (E_P T²)^{1/2} = 1. "Same functional as z_a" holds only in the form 2 log Z(S×n) − log Z(S×2n). The second term of z_a has spatial side 2n, and here the spatial side is 3. The note's "aspect 1.5" already signals this.
