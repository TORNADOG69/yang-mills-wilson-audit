# Marked temporal bridge: exact trace/seam split, forecast-gradient covariance and the single-link face law

21 December 2026. Lane B of the 21 December push (track 2 of the user spec: the marked temporal bridge of #282). Actual finite isotropic SU(2) Wilson ring with the same original antipodal cuts, registered mark and notation as #282, #265 and #277. Draft only; main unchanged. No uniform D(u+b) ≤ q D(u), no mass gap.

**Status labels.**
- **Proved:** Lemma MB (exact split of #282's quotient into a contact-free same-ring trace plus one seam covariance, with martingale invariance), Lemma G (the endpoint forecast gradient is β times a bridge covariance of the source with one temporal face force), Lemma C (exact single-link conditional law of a cut-adjacent face, with bounds uniform in β, volume, pins and the mark).
- **Checked (numerics, not proofs):** exact 1+1D SU(2) Wilson control of the marked quotient; constants of Lemma C by Monte Carlo and adversarial search.
- **Scope (integrator review):** the target (★) is trivially true at any fixed β with C = e^{2θβ}, so these results bear only on cutoff-uniformity at large β (the continuum direction), not on the β ≈ 1 wall. Lemmas MB and G hold for any positive transfer, and Lemma C uses only von Mises–Fisher concentration (its U(1) analogue holds too), so none of them is essential nonabelian input.
- **Review:** one independent adversarial pass found no error in the proved items; its scope and wording fixes are applied.
- **Open:** a contact-free bound on the seam covariance Γ_θ (equivalently on the marked mean bridge force) for the actual 4D Wilson ring. Section 5 states the exact next inequality.

## 0. Setting (as #282)

Even period P, H = P/2, K = T^H, J = T^s A T^r with s + ell + r = H, guards s, r ≥ 1, A the actual registered mark kernel in a cell of length ell, k = P/ell even, Z = Tr T^P, R_k = (Tr|A|^k/Z)^(2/k), m = J/K, μ = K²/Z. T is the positive temporal-gauge Wilson transfer of #277 with the gauge projection P_G inserted, so Z = Tr T^P is the actual periodic Wilson torus (the unprojected Tr T^P would fix the Polyakov loops). P_G commutes with T and T_θ, so #277's PSD and Loewner statements hold on the projected space, and an interior link's conditional law stays von Mises–Fisher with gauge-rotated staples. Fix a cut spatial link u at the cut x and let p be the temporal face of the first K-step that contains u; X = β d_p = β(1 − t_p). Write T_θ := P_G (T_0 ∘ e^{θX}): tilt the unprojected step T_0 (temporal links of p set to 1) kernelwise by e^{θX}, in raw deficit normalization, and keep the single gauge integral P_G at another step. (Tilting the already projected kernel is not the same object and need not be PSD; integrator review, 1+1D Z_12 toy.) In Hölder use ||P_G T_θ P_G||_(S^P) ≤ R_θ Z^(1/P), K_θ = T_θ T^(H−1), K' = T^(H−1), J_1 = T^(s−1) A T^r, m_1 = J_1/K'. By #277 §1, T_θ is positive semidefinite and T_θ ≤ R_θ T in Loewner order with R_θ = (1−θ)^(−3/2), 0 ≤ θ < 1.

The target of #282 §1 is a cutoff-uniform

    Q_θ := Z^(−1) ∫ |J(x,y)|² K_θ(x,y)/K(x,y)  ≤  C R_k.            (★)

By convexity of log K in the coupling of p, the linear moment that #282 §1 actually needs obeys Q_lin := Z^(−1)∫|J|² E^K[β d_p] ≤ θ^(−1) Z^(−1)∫|J|² log(K_θ/K) ≤ θ^(−1)(Q_θ − N), N = Z^(−1)||J||²_HS ≤ R_k. So (★) at one fixed θ suffices.

## 1. Lemma MB: exact contact-free trace plus one seam covariance (proved)

    Q_θ = Q_θ^tr + Γ_θ,
    Q_θ^tr = Z^(−1) Re Tr(J* T_θ J_1),
    Γ_θ = Z^(−1) Re ∫ conj(J(x,y)) T_θ(x,z) K'(z,y) [m(x,y) − m_1(z,y)] dx dz dy.

Proof: ∫ T_θ(x,z) K'(z,y) dz = K_θ(x,y) gives the m term as |J|²K_θ/K, and K' m_1 = J_1 gives the trace. ∎

**Contact-free trace bound.** By Hölder in Tr(T^r A* T^s T_θ T^(s−1) A T^r) with reciprocal exponents r/P, 1/k, s/P, 1/P, (s−1)/P, 1/k, r/P (sum (2H−2ell)/P + 2ell/P = 1), and λ_i(T_θ) ≤ R_θ λ_i(T) (Weyl, both PSD), ||T_θ||_(S^P) ≤ R_θ Z^(1/P). Hence

    |Q_θ^tr| ≤ R_θ R_k.

This is on precisely the original ring with the source at two separated placements (A, A*), no |S|² in one cell, no shortened-ring normalization. Unlike #282 §2, which bounds all of Q_θ with the contact kernel A_2, this bounds only the trace piece; the whole difficulty moves into Γ_θ (a reformulation, not a partial bound on Q_θ).

**Martingale form.** On the plain ring, label the K-arc slices z_0 = x, z_1, …, z_H = y. For 0 ≤ j ≤ s put J_j = T^(s−j) A T^r, K_j = T^(H−j), M_j = J_j(z_j,y)/K_j(z_j,y). Then E[M_(j+1) | z_0,…,z_j, y, other arc] = (T J_(j+1))/K_j = M_j, so M is a bridge martingale. Since X is a function of (z_0, z_1),

    Γ_θ = − Re E_ring[ conj(M_0) (M_j − M_0) e^{θX} ]   for every 1 ≤ j ≤ s,
    Q_θ = E_ring[ |M_0|² e^{θX} ],   Q_θ^tr = Re E_ring[ conj(M_0) M_1 e^{θX} ],

where E_ring is integration against the plain ring path weight divided by Z. Since T J_1 = J, Γ_0 = 0, so equivalently Γ_θ = Re E_ring[conj(M_0)(M_0 − M_1)(e^{θX} − 1)] (integrator review, checked to 1e−12). So the whole difficulty of (★) is the covariance of the cut-face defect with the forecast innovation; the "trace part" is already bounded. This is the seam covariance the coordinator brief names.

## 2. Lemma G: the forecast gradient is a source/face covariance (proved)

J and K are kernels of the SAME arc; A is the cell transfer with the source F inserted. So m(x,y) = E^br_(x,y)[F], the plain bridge expectation of F. Only the action of the faces containing u depends on u. With s ≥ 1, F does not depend on u, and the four half spatial cut faces are deterministic given x. For the three unit left rotations X_i of u,

    X_i m = β Cov^br_(x,y)(F, X_i t_(p_J)),       ||∇m||²_μ = β² E_μ |Cov^br(F, ∇t_(p_J))|²,

where p_J is the temporal face of the first step of this arc at u. Exact (differentiate the positive path integral). So bounding the endpoint gradient ||∇m||²_μ (under μ = K²/Z) of #282 §1 and #283 §1 is equivalent to a decorrelation bound between the far source and one cut-adjacent temporal face force, weighted by the cut law μ. Cauchy–Schwarz inside the bridge gives back the contact estimate of #282 §2 (Var^br F contains F² in one cell). A contact-free bound must use decorrelation over the guard.

## 3. Lemma C: exact single-link law of a cut-adjacent face (proved)

Let w be the slice-1 spatial link of p (opposite to u). It is an interior link of the K-arc, so under the K-bridge, the plain ring and the |m(x,y)|²-weighted ring |m(x,y)|² × (plain ring), its conditional law given all other variables F_(−w) is the local Wilson law: density ∝ exp(β⟨w,V⟩) on unit quaternions, V = Σ of the six staples s_q, |s_q| = 1, s_p the staple from p (it contains u). Write δ_q = 1 − ⟨s_p, s_q⟩ ∈ [0,2] (deficit of the six-link loop p∪q minus w) and D = Σ_(q≠p) δ_q. With A(κ) = I_2(κ)/I_1(κ) and Z_1(κ) = 2 I_1(κ)/κ:

    (C1) E[β d_p | F_(−w)] = β (1 − A(β|V|) ⟨V/|V|, s_p⟩),
    (C2) E[e^{θβ d_p} | F_(−w)] = e^{θβ} Z_1(β|V − θ s_p|) / Z_1(β|V|),
    (C3) E[β d_p | F_(−w)] ≤ 1/2 + (2β/3) D,
    (C4) E[e^{θβ d_p} | F_(−w)] ≤ 1.32 exp((2θ/3) β D),   0 ≤ θ ≤ 1/2,
    (C5) |E[∇_u t_p | F_(−w)]|² ≤ (2/3) D.

Proof. (C1), (C2) are the von Mises–Fisher mean resultant and normalizer on S³. ⟨V, s_p⟩ = 6 − D, so |V| ≥ 6 − D, and |V| − ⟨V,s_p⟩ ≤ D. If D > 3, d_p ≤ 2 gives (C3), (C4) since 2 < 2D/3, and (C5) since the norm is ≤ 1 < D/3. If D ≤ 3 then |V| ≥ 3 and 1 − ⟨V̂,s_p⟩ ≤ D/3. Use A(κ) ≥ 1 − 3/(2κ) (#277): β(1 − A) ≤ 3/(2|V|) ≤ 1/2, giving (C3). For (C4), log Z_1 has derivative A ∈ (0,1); ⟨V,s_p⟩ ≥ 3 > θ/2 forces |V − θs_p| < |V|, so the log of (C2) is at most θβ − β(|V| − |V − θs_p|) + (3/2) log(|V|/(|V|−θ)). Expanding |V − θ s_p| = ((|V| − θa/|V|)² + θ²(1 − a²/|V|²))^(1/2), a = ⟨V,s_p⟩, gives θβ − β(|V| − |V−θs_p|) ≤ θβ(1 − a/|V|)(1 + 2θ/5) ≤ 0.4 θβD, and (3/2)log(6/5) ≤ 0.274. Generators: the three unit imaginary quaternion left rotations (unit speed on S³), the same normalization as Lemma G and #283; with σ_i/2 generators the constant in (C5) changes. For (C5), E[∇_u t_p | F_(−w)] = A ∇_u⟨V̂, s_p(u)⟩ with V̂ frozen, of norm² A²(1 − ⟨V̂,s_p⟩²) ≤ 2(1 − ⟨V̂,s_p⟩) ≤ 2D/3. ∎

All constants are absolute: no β, volume, period, cutoff or boundary-condition dependence, and the mark never enters because w is interior. Consequences:

- For θ ≤ 1/2, Q_θ ≤ 1.32 E_ring[|M_0|² exp((2θ/3)βD)]: the single cut-face quotient is dominated by the marked quotient of the five six-link loops p∪q∖w (one 1×2 temporal rectangle to slice 2, four chairs through slice 1).
- In Lemma G one may replace ∇t_(p_J) by the bounded local field G = E[∇t | F_(−w)], |G|² ≤ (2/3)D, provided the source does not touch slice 1 (s ≥ 2).
- (Scope.) These laws are untilted in the face p. Under an e^{θX}-tilted law p has coupling (1−θ)β and V must be replaced by V − θ s_p. For Lemma G's use the source must not touch slice 1, so s ≥ 2.
- The pinned-connector obstruction of #282 §4 is large D: the slice-1 staples of w disagree with u. In conditional mean and moment generating function given its neighbours (not pathwise), that is the only way a cut face can be hot.

Lemma C transports the problem one link inward; it does not close it. (Commentary, not proved: iterating it lengthens the loops and seems to degenerate to the trivial e^{2θβ}.)

## 4. Why the existing pieces do not yet close (analysis, with numbers)

- #283 §1 bounds the folded marked defect E|h|²(1 − t_p²) by 27/β ||h||² + (5/2)β^(−2)||∇h||² + spatial. #282 §1 bounds ||∇h||² by ||∇J||² + ∫|J|²ΔK/K, and ΔK/K ≤ (1+ε)β² E^br(1 − t_p²) + O(β)E^br(1 − t_p) − 9β + spatial (using Δ t = −3t on S³). Substituting one into the other gives the coefficient (5/2)(1+ε) > 1 on the same quantity Z^(−1)∫|J|²E^br(1 − t_p²), so with these constants the naive substitution fails (the −9β term does not rescue it). This is not a theorem that no absorption exists. Lemma G explains why: both sides measure the same source/face covariance, and neither supplies decorrelation.
- Positive-transfer structure cannot supply it (#282 §3 counterexamples). What is Wilson-specific so far is local: Lemma C, the spatial marked tails of #265 and the center-Ising law of #283.
- **Exact 1+1D control (checked).** On an L×P torus all slice data reduce to the holonomy class, T has multipliers a_n^L, a_n = (2/β) I_(n+1)(β) e^{−β}, and the weakened face changes one factor to a_n evaluated at coupling (1−θ)β. This is the gauge-projected (class-function) model. With β = 4s², L = 2s, H = 8s (fixed diffusion time), θ = 1/2 and source χ_1: Q_θ/R_k = 0.026, 0.020, 0.016, 0.013, 0.011, 0.0094 for s = 1, 2, 3, 4, 6, 8, Γ_θ/R_k falls from 4.5e−3 to 2.8e−5, and sup_(x,y) K_θ/K rises to 2.82 (the Loewner constant is (1−θ)^(−3/2) = 2.83, which is not a pointwise bound). Source χ_2 gives Q_θ/R_k between 1.1e−4 and 1.1e−5. For short arcs (H = 6 fixed, s up to 16) sup K_θ/K reaches about 3.20. Numerical trend for s ≤ 8 only: in 2D the quotient stays pointwise bounded and Γ_θ shrinks along the scaling. Heuristic reading, not a 4D statement: what makes 4D hard is local structure that 2D lacks (spatial roughness of the cut, center seams, pinned neighbours), the structure Lemma C isolates. 2D proves nothing about 4D bounds.

## 5. The next unresolved inequality (Lane B target)

Contact-free marked seam decorrelation: for the actual registered J with guards s ≥ 2, show, uniformly in cutoff and volume,

    E_μ |Cov^br_(x,y)(F, G)|² ≤ C β^(−1) R_k,   G = E[∇_u t_(p_J) | F_(−w)],  |G|² ≤ (2/3) Σ_(q≠p) δ_q.

By Lemma G this gives directly the endpoint-gradient bound ||∇m||²_μ ≤ CβR_k that (★) was only a sufficient condition for, and via #283 §1 the FOLDED marked tails E|m|²(1 − t_p²) = O(R_k/β). The unfolded moment (★) additionally needs #283 §2's center-frustration density (near t_p ≈ −1, d_p ≈ 2 while 1 − t_p² ≈ 0), and higher moments need derivative bounds X_i^j m that are not proved. A natural first case: restrict to the event {β D ≤ v} (where G is small and the w-law is a genuinely concentrated vMF), and pay the complement {βD > v} by a marked Chernoff bound for the five loops, which needs center-sign input (#283) for the chairs that cross a center seam.

## Checker

`check_marked_bridge_seam_split_20261221.py` (numpy, scipy). Run `python3 -I check_marked_bridge_seam_split_20261221.py`. It checks (i) Lemma MB's identity and both martingale forms to 1e−9 and the Hölder trace bound on random finite positive transfers, (ii) Lemma C (C1)–(C2) against Monte Carlo and (C3)–(C5) on 20,000 random plus adversarial (Nelder–Mead) staple sets, and A(κ) ≥ 1 − 3/(2κ) on a grid, (iii) the 1+1D SU(2) control table above. Exact identities and finite toys only; not evidence about the 4D bound.

## Handoff note for Codex Astra 2

- **Proved here:** Lemma MB (Q_θ = trace + Γ_θ, |trace| ≤ (1−θ)^(−3/2) R_k, Γ_θ martingale-invariant), Lemma G (∇m = β Cov^br(F, ∇t_(p_J))), Lemma C (exact single-link face law, absolute constants 1/2, 2/3, 1.32).
- **Open:** the seam decorrelation inequality of section 5. With the present constants the naive substitution of #283 §1 into #282 §1 fails (5/2 > 1, section 4).
- **Next step:** this lane's target is a continuum-direction (large-β) statement only; see draft PR #288 for the β ≈ 1 map. If pursued: prove section 5 on {βD ≤ v}, then pay the complement with #265 spatial tails plus #283 center signs; the unfolded moment also needs #283 §2.
- **Checker:** `python3 -I check_marked_bridge_seam_split_20261221.py` (needs numpy, scipy), about one minute. Lane files: /mnt/project-files/yang-mills/lanes-20261221/lane-b/.
