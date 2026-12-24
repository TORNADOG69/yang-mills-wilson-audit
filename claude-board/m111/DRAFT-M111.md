# M111 DRAFT: the ultraviolet half of the seed (B1): weakest form, what UV stability gives, and the exact loss

1. Weakest form Theorem B needs (V, by inspection of the proof). Exactly (B1): sup over registered a ≤ a₀ of z_a(⌈L/a⌉) ≤ 0.022 at one physical
   L > a₀. No convergence of z_a is used (Theorem B bounds finite-(a, P) ratios). So the split (UVz) + (IRz′) of M103 is STRONGER than needed;
   the minimal statement is an a-uniform upper bound at the 0.022 level.
2. The UV/IR split of an upper bound (V/C). z = 2 log(1 + ν(n)) − log(1 + ν(2n)) ≤ 2 log(1 + ν(n)) ≤ 2ν(n) (M103, exact), ν(n) = Tr e^{−nH} − 1 on the
   side-2n spatial torus. Two levels:
   (UVz⁻) sup_a z_a(L) < ∞ (equivalently, by the exact formula, sup_a ν_a(L) < ∞: the vacuum-subtracted finite-volume thermal partition
          function at T = 1/L stays bounded as a → 0). UV-type: true for free fields (free Maxwell: z → 1.943, transverse modes, M98/M103);
          expected from UV finiteness of finite-volume thermodynamics (C). NOT sufficient.
   Exact two-sided form (V): ν decreases in t, so (1 + ν(n))²/(1 + ν(2n)) ≥ 1 + ν(n), hence
        log(1 + ν(n)) ≤ z(n) ≤ 2 log(1 + ν(n)).
   So (B1) at level 0.022 ⇔ (up to the factor 2) a small thermal excess ν(n₀) ≲ 0.022 at T = 1/L on the side-2L torus: IR content (class (b)).
   Free Maxwell passes (UVz⁻) and fails (B1) at every L (z ≥ 1.83). No a-uniform upper bound at the 0.022 level is a purely UV statement.
3. What published UV stability gives (C; Bałaban as published is conditional on small running couplings, M57). By Lemma BI (V, M98), for the exact
   k-step marginal at scale l_B = 2^k a with a shape-independent per-block constant, z_a(L) = z of the effective theory on the coarse torus of
   n_c = L/l_B sites. UV stability, at best, gives the effective theory as (1/g_B²)S_W + E with |E| ≤ ε_B per block in sup norm on the relevant
   field set, uniformly in a, while g_k ≤ g_max at every step. That transfers z, not computes it:
       |z_a(L) − z_ref(L)| ≤ 32 ε_B n_c⁴   (Dot §4 sup-norm robustness; the bulk cancels exactly but the ε term does not)
   where z_ref is the purity defect of the reference action (1/g_B²)S_W on the n_c-site torus, which is the ORIGINAL problem at coupling g_B.
   It stops for two reasons, both quantitative:
   (a) the transfer loss 32 ε_B n_c⁴. With n_c = L/l_B and two-loop asymptotic scaling anchored at a√σ = 0.185 at β = 2.5 (C; m111/nc_table.py),
       L√σ = 2.1: log₁₀ n_c = 1.06, 1.61, 2.72, 4.99, 9.57, 21.1, 44.4 at β_B = 2.5, 3, 4, 6, 10, 20, 40, and ≈ 1.2·10⁴⁰ at the board's own
       controlled couplings β ≳ 10⁴⁰ (#145–#175). The per-block accuracy needed for a loss below 0.022 is ε_B ≤ 10^{−7.4}, 10^{−9.6}, 10^{−14},
       10^{−23}, 10^{−41}, 10^{−88}, 10^{−181} at those β_B. The loss grows like e^{(12π²/11)β_B} ≈ e^{10.8 β_B}, while any UV bound has ε_B at best a power
       of g_B² (perturbative tail) or e^{−cβ_B} from large-field suppression with c ≪ 10.8 (every known large-field cost is e^{−βη²/576}-type,
       #93, #160, with η small). So the sup-norm
       transfer never closes, at any β_B.
   (b) the uncontrolled scales: even with exact transfer, z_ref is the seed of a weakly coupled theory on a box n_c ≫ 1 blocks wide whose running
       coupling grows from g_B at one block to O(1) at the box scale L (L√σ ≈ 2): log₂ n_c RG steps are uncontrolled, ≈ 3.5, 5.3, 9.0, 16.6 steps
       at β_B = 2.5, 3, 4, 6. That is the crossover (M97's one real gap) in seed form.
   A sharper transfer using that only WRAPPING clusters survive in z (D19) would need a convergent polymer expansion of log Z of the effective
   theory on the whole n_c torus, not only of the fiber; at weak coupling g_B on n_c ≫ 1 the effective theory has correlations over ~n_c blocks,
   so that expansion does not converge (C). No improvement.
4. Summary (C). The exact loss is the factor 32 n_c⁴ = 32(L/l_B)⁴ ∝ e^{(12π²/11)β_B}β_B^{−204/121} in sup-norm transfer, plus log₂(L/l_B)
   uncontrolled RG steps. UV stability can at most give (UVz⁻); the 0.022 level of (B1) is IR. Nothing here is new math beyond the bookkeeping;
   it pins the number.
