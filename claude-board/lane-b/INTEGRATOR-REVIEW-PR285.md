# Adversarial review: Wilson-Marked-Bridge-Seam-Split-2026-12-21.md (branch research/lane-b-marked-bridge-20261221, head 0770065)

Reviewer scripts: /tmp/rv285/work/{gauge.py, c4.py, mb.py}. Inputs read: #282 (codex/same-period-quotient-derivative-contact), #283 §1-2 (codex/marked-folded-temporal-center-ising). #277 not re-derived (taken as input).

## Checker
`python3 -I check_marked_bridge_seam_split_20261221.py`: ALL CHECKS PASSED (~1 min). Table in §4 reproduced exactly.
Checker caveats (not errors in the doc):
- (i) samples T_theta = T∘exp(theta X) with arbitrary symmetric X; in a matching sampler 226/300 such T_theta are NOT PSD, so the Hölder/Weyl trace bound is mostly tested outside its hypothesis, and with the exact toy Loewner constant, not (1−theta)^(−3/2). Also s is always 2, r = 1 (rng.integers(2, H−ell) with H=4, ell=1). My rerun (complex A, ell in {1,2}, s from 1, varied P): identity error 7e−16, trace bound holds (max ratio 0.24).
- (ii) C1/C2 checked by MC; I re-checked by independent S^3 quadrature to 1e−6 and re-ran C3–C5 margins: −0.25, −0.147 (log), −2.7e−6 (C5 is tight only as D→0).

## Claim-by-claim
1. §0 reduction Q_lin ≤ θ^(−1)(Q_θ − N), N ≤ R_k: **correct** (log-MGF convexity, log y ≤ y−1, Hölder with exponents 2s/P, 2r/P, 1/k, 1/k).
2. Lemma MB identity Q_θ = Q_θ^tr + Γ_θ: **correct** (purely algebraic: J = T J_1, K = T K'; holds for any kernel T_θ). Re-derived and re-checked with complex J.
3. MB contact-free trace bound |Q_θ^tr| ≤ R_θ R_k: **correct with caveat (definition of T_θ).** Exponents sum to 1 as stated. But the doc defines T_θ = T e^{θX} kernelwise with T ALREADY containing P_G. Read literally, (P_G T_0)∘e^{θX(x,z)} ≠ P_G(T_0∘e^{θX}): the tilt then ignores the gauge variable inside face p. Toy (1+1D U(1)→Z_12, 2 links, β=2, θ=1/2, gauge.py): the literal version is indefinite (min eig −1150) and its Loewner constant on the projected space is 3.44, versus 1.51 for P_G(T_0∘e^{θX}) (= the Fourier sup). So "P_G commutes with T_θ, so #277's PSD and Loewner statements hold" is false for the literal definition and true for the intended one.
   Fix (§0, sentence "Write T_θ = T e^{θX}"): define T_θ := P_G (T_0 ∘ e^{θX}), i.e. tilt the unprojected step (temporal links = 1 in p) and keep the single gauge integral at another step; in Hölder use ||P_G T_θ P_G||_P ≤ R_θ Z^(1/P). The §4 class-function numerics already use this correct version.
4. MB martingale form: **correct.** Ring weight K(y,x)T(x,z)K'(z,y)/Z needs K symmetric (true). Useful sharpening the doc misses: Γ_0 = 0 (since T J_1 = J), so Γ_θ = Re E_ring[conj(M_0)(M_0 − M_1)(e^{θX} − 1)] (checked to 1e−12). Wording caveat: "the bound #282 §2 obtains only with the contact kernel A_2" overstates the parallel. #282 §2 bounds all of Q_θ; MB bounds only the trace piece and moves the whole difficulty into Γ_θ (a reformulation, not a partial bound on Q_θ).
5. Lemma G (∇m = β Cov^br(F, ∇t_{p_J})): **correct.** The half spatial cut faces cancel in J/K; s ≥ 1 needed so F is u-independent. Exact.
6. Lemma C (C1)–(C2): **correct** (vMF on S^3: mean resultant I_2/I_1, normalizer ∝ I_1(κ)/κ). Six staples for a spatial link in 4D is right. Under the |m(x,y)|²-weighted ring the w-law is vMF for any s, because |m|² is endpoint-only.
7. (C3): **correct** (actually ≤ 1/2 + βD/3). (C4): **correct.** The elementary step θ − (n − |V−θs|) ≤ θ(1−a/n)(1+2θ/5) holds on 3 ≤ a ≤ n ≤ 6, θ ≤ 1/2 (4e5 samples, max excess −8e−13). (3/2)log(6/5) = 0.2735 and e^0.2735 = 1.315 ≤ 1.32. (C5): **correct** for unit-imaginary-quaternion generators (Σ_i⟨V̂,e_i s_p⟩² = 1 − c²). With σ_i/2 generators the constant changes. State the normalization, and keep it the same as in Lemma G and #283.
8. Consequence Q_θ ≤ 1.32 E_ring[|M_0|² e^{(2θ/3)βD}]: **correct** for θ ≤ 1/2 only. Add "θ ≤ 1/2" to the bullet. Replacing ∇t by G in Lemma G with s ≥ 2: **correct.**
9. "Constants absolute, no β/volume/cutoff dependence": **correct** for Lemma C.

## Overclaims / errors
- **§5 (and Handoff "Next step") overclaimed.** "By Lemma G this gives ||∇m||²_μ ≤ CβR_k, and then #282 §1 and #283 §1 give (★)." #283 §1 with this gradient bound gives only the FOLDED linear moment E|m|²(1−t_p²) = O(R_k/β). (★) needs the unfolded d_p (exponential moment). Near t_p ≈ −1, d_p ≈ 2 while 1 − t_p² ≈ 0: that is the center-frustration term U_min of #283 §2, which is uncontrolled. Higher moments need higher derivatives X_i^j m (#283 §1, not proved). Fix: "gives directly the endpoint-gradient bound that (★) was only a sufficient condition for, and via #283 §1 the folded marked tails; the unfolded moment additionally needs #283 §2's center-frustration density." No circularity found: §5 does not use (★) or ∇m on the right.
- **"Coupling range ... in particular at the β ≈ 1 wall" is vacuous.** K_θ/K ≤ e^{2θβ} pointwise, so (★) holds trivially at any fixed β with C = e^{2θβ}. At β ≈ 1 every Lemma C bound is no better than the trivial βd_p ≤ 2β. The content is cutoff-uniformity at large β only.
- **"Lemma C is the exact SU(2) (nonabelian) single-link law" overstates the nonabelian input.** The proof uses only vMF concentration. The U(1) analog (von Mises on S^1, I_1/I_0) holds with the same structure, and #232 FU 8-10 showed that U(1) Maxwell meets such structural inputs and is gapless. Lemma MB/G hold for any positive transfer (checker (i) uses random matrices). The only genuinely nonabelian ingredient in reach is #283's center sign, which this PR does not use.
- §4 −9β: checked, = −3β (temporal) − 6β (four half spatial faces); fine. §4 "(5/2)(1+ε) > 1" is correctly labeled analysis, not a theorem.

## Focus test (Dec 21)
- Does not bear on the β ≈ 1 wall: the lane target (★) is trivially true at fixed β.
- Bears on the continuum limit only as a reformulation: an exact split plus a local single-link estimate. It isolates the open seam covariance Γ_θ / Cov^br(F, G) but proves no decay of it.
- No essential nonabelian input. Not strong-coupling or Gaussian-only, but also not progress on the gap. Verdict: correct bookkeeping, not huge; safe as a draft after the three wording fixes above and the T_θ definition fix.
