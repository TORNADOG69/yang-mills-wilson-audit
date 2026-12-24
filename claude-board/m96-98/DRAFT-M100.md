# M100 DRAFT: (RTC) in the seed form reduces to one operator-norm ratio; for a flowed source, to a deterministic smoothing bound

Setting: X9's notation (lane-c/x9/X9-REGISTERED-SOURCE-SCALES-2026-12-23.md). T = e^{−H} on the spatial torus, H ≥ 0 after subtracting the top
level, D = [T^b, A], U_l(s) = Tr(e^{−lH} D e^{−sH} D*), V_s = ⟨Ω, D e^{−sH} D* Ω⟩, K(l, s) = U_l(s)/V_s, ν(l) = Tr e^{−lH} − 1.

Lemma M100a (V given Σ2′). In the seed form (M97 Set B) on the untwisted torus, work on the FULL Hilbert space instead of X9's flux sectors:
Σ2′ gives a simple top eigenvalue and a full gap Δ ≥ log(500/473)/L on common-window slices, and D*Ω ⊥ Ω (D*Ω = ±(1 − T^b)A*Ω), so X9's
Lemma S1 and split S3 hold verbatim with Δ = the full gap and Ω the global vacuum; X9's obstruction (O1) (uniform sector gaps) is replaced by
Σ2′, and X9's (UV-Z) (Z(l₀) − 1 = ν(l₀) bounded uniformly in a) holds with ν(l₀) ≤ q^{2^k} on the periods where Dot's trace bound applies. The
sector split is not needed: e ≠ 0 states are excited states of the full transfer above Δ. (In the small twisted box the full gap is a tunnelling
splitting, which is why X9 split; in the large untwisted torus of Set B it is not.)

Lemma M100b (V). For every l, s:
    K(l, s) ≤ 1 + ν(l) + 2ν(l)·ρ_op(s),   ρ_op(s) := ‖e^{−sH/2} D*‖²_op / ‖e^{−sH/2} D* Ω‖².
Proof. ρ_l = e^{−lH}/(1 + ν) has ‖ρ_l − |Ω⟩⟨Ω|‖₁ = 2ν/(1 + ν) (the top eigenvalue weight is 1/(1 + ν)). With Y = D e^{−sH} D* ≥ 0,
U_l(s) = (1 + ν) tr(ρ_l Y) ≤ (1 + ν)[⟨Ω, YΩ⟩ + ‖ρ_l − |Ω⟩⟨Ω|‖₁ ‖Y‖] = (1 + ν)V_s + 2ν‖Y‖, and ‖Y‖ = ‖e^{−sH/2}D*‖². Divide by V_s. ∎
So in Set B, (RTC) = Σ4 ⇐ sup_a ρ_op(s) < ∞ at fixed physical (s, P), given Σ2′ (V). Renormalization of A cancels in ρ_op.

For the ACTUAL (unsmeared) registered clover T₁₂ slab, ρ_op is not uniform in a (C): X12's scaling (low matrix elements O(a/P), fluctuation
norm g²(P/a)^{3/2}) gives ρ_op growing like a negative power of a. So for the registered source the operator-norm route fails and X9's
state-dependent input (ρ) on low states plus the thermal tail is still needed (unchanged, GUESS).

For a source smeared by the gradient flow at physical flow time t_f (H(4)-covariant smearing, X15's recommendation for cutoff ladders; NOTE:
this changes the registered object, see below), A_f = Σ_x a³ T₁₂^{(t_f)}(x) on one slab. Then (C):
  ‖A_f‖_op ≤ |slab volume| · sup_U |T₁₂^{(t_f)}(U)| · ‖T^w‖ (A_f is a slab insertion of width w; its kernel is dominated entrywise by
  sup|O| times the positive slab kernel T^w, so ⟨ψ, A_f φ⟩ ≤ sup|O|⟨|ψ|, T^w|φ|⟩; the flow spreads the source over a physical width ~ √t_f), and
  ‖e^{−sH/2}D*‖ ≤ 2‖A_f‖ (‖T^b‖ ≤ 1, ‖e^{−sH/2}‖ ≤ 1).
So ρ_op(s) ≤ 4 P⁶ sup_U|T₁₂^{(t_f)}|² / V_s (P³ spatial volume, squared), and (RTC) for the flowed source follows from
  (FLOW) sup over ALL lattice SU(2) configurations U of |E^{(t_f)}(U)| ≤ C_F/t_f² in physical units, uniformly in a (E = flowed energy density,
        which bounds |T₁₂^{(t_f)}|), and
  (VF) V_s ≥ c(P, s, t_f) > 0 uniformly in a (the flowed source has a nonzero renormalized vacuum response at arm s: this is Σ1′'s nontrivial
        limit for the flowed source, expected because flowed composites have finite continuum limits without renormalization, Lüscher).
(FLOW) is a DETERMINISTIC statement about the lattice gradient flow (a parabolic smoothing estimate: for heat flow, |∇u(t)| ≤ C t^{−1/2}
sup|u|; for the YM flow the analogue |F(t)| ≤ C/t is GUESS on the lattice, uniform in the mesh and over all configurations, including rough ones).
If (FLOW) holds, the source part of Set B for the flowed source is {Σ2′, (VF)}: no dynamics beyond the seed.

Caveat on the target: the user's target is the ACTUAL registered filtered Wilson shear (clover T₁₂, #64/#210). A flowed source is a
different registered object. The ratio target for the flowed source and for the clover source agree in the limit only under (CR-T)-type
input (X15: unsmeared T₁₂ renormalizes multiplicatively; flowed T₁₂ is finite). So M100 reduces (RTC) for a NEIGHBOURING target; for the
actual one, (ρ) stays.

Escapes: M100b is a trace-norm inequality (no closed route). (FLOW) is a deterministic PDE statement, true or false for U(1) alike (it carries
no nonabelian content and claims no decay), so it cannot be killed by class (a) and does not have to be nonabelian.
Falsifier for (FLOW) (cheap, N): flow Haar-random and adversarial (e.g. maximally frustrated, plaquettes ≈ −1) SU(2) configurations on 8⁴–16⁴
and measure max_x e_lat(x, τ) against τ⁻² in lattice flow time τ = t_f/a²; (FLOW) predicts max_x e_lat ≤ C_F τ⁻² with C_F independent of
lattice size and starting configuration once τ ≳ 1.
