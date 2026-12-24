# X51 draft lemma (Lane C, to be checked)
Setting: period-P torus, transfer P_t positive, vacuum Ω, gap m. X = smeared #64 insertion as a slab operator that acts as an
exponential tilt: Z(λ_1..λ_n) = Tr of the transfer product with slab kernels tilted by e^{λ_k X_k}; Z(0) = Z_P = Tr P_P.
Centre X -> X - <X>_P (D = [P_b, X] unchanged). ζ(λ) = single-insertion generating function Z(λ)/Z(0) for one slab.
(SRC-K′) (from X47): ζ has no zeros on |λ| ≤ r, and W := Z(λ)/(Z(0) ∏_k ζ(λ_k)) satisfies |W| ≤ e^{2nK} on the polydisc |λ_k| ≤ r,
for 2n insertions with supports pairwise ≥ δ_min apart; r, K uniform in a and P.
(Σ1′_B) (from X49): κ_s(K) := inf_{a ≤ a₀, P ≥ P₀} r_a(K)² V_s(a, P) > 0.

Lemma X51.1 (claimed V given SRC-K′). For four centred insertions with supports pairwise ≥ δ_min apart,
  |<X_1 X_2 X_3 X_4>_P| = |∂_1∂_2∂_3∂_4 W(0)| ≤ e^{4K}/r⁴, and |<X_1X_2>_P| ≤ e^{2K}/r².
Proof idea: Z/Z(0) = W ∏ ζ(λ_k); each ∂_k on ζ_k at 0 gives <X_k> = 0, and ζ_k(0) = 1, so the mixed derivative at 0 equals ∂⁴W(0);
Cauchy on the polydisc of radius r gives the bound.

Corollary X51.2 (claimed V given B1 + SRC-K′ + Σ1′_B). In X50's exact inequality
  U_{l'}(s')/F ≤ e^{-bm} + sqrt(Ccluster ν(P)/Z_P)/(F/Z_P),
Ccluster/Z_P is a signed sum of 16 separated four-point functions (gaps ≥ min(s', r_arm) ≥ δ_min), so Ccluster/Z_P ≤ 16 e^{4K}/r⁴;
F ≥ V_s (vacuum row of the trace), Z_P = 1 + ν ≤ 2, so F/Z_P ≥ V_s/2. Hence
  error ≤ 8 e^{2K} sqrt(ν(P)) / (r² V_s) ≤ 8 e^{2K} sqrt(ν(P)) / κ_s,
and with B1's ν(P) ≤ 0.832 e^{-m(P/2 - a)} (P ≥ 4(L + a₀)) this tends to 0 UNIFORMLY in a ≤ a₀. So Theorem B (ii) in its
sup_{a≤a₀} form holds under B1 + (SRC-K′) + (Σ1′_B), with no (EB_δ), and without the accepted-family convergence premise.
