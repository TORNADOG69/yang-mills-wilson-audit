# Untwisted fixed small box: Born–Oppenheimer gap for the fixed-K Kogut–Susskind Hamiltonian (companion to the twisted file, Dec 24 2026)

**Scope, read first.**
- This is a statement about a FIXED small lattice box (K³ spatial sites, K = 4 or 8) at very small coupling: g ≤ g_K for some g_K > 0 that is NOT evaluated (heuristic scale ~1e−8 at K = 4); C_K is likewise
  not evaluated.
  It is NOT the continuum mass gap, and it is not uniform in K.
- Two links stay OPEN:
  - (H-local): that the Wilson transfer matrix or the RG gives this Hamiltonian;
  - the Wilson-transfer version T-BO_K, which still needs a transfer-Feshbach write-up.
- It is the untwisted counterpart of Twisted-Small-Box-Conditional-Gap-2026-12-23.md on this branch.

**Statement.** For the SU(2) Kogut–Susskind Hamiltonian H_g = (g²/2)Σ_ℓ E_ℓ² + g⁻²Σ_p(2 − tr U_p) on the untwisted K³ torus, in the
electric-flux sector e = 0, at K = 4 and K = 8:
    E₁ − E₀ ≥ g^{2/3}(e₁ − e₀ − C_K g^{1/6})   for g ≤ g_K,
where e₁ − e₀ is the gap of the reduced 9-coordinate constant-mode operator h (Lüscher's small-volume Hamiltonian).

**Labels.** PROVED (V) given two cited inputs (C):
- (C1) the normalization link from Dot's certified reduced-problem gap e₁ − e₀ > 0.128 (branch research/dot-ct-bo-audit-20261223, Arb Airy
  intervals) to the h used here;
- (C2) the textbook global W^{2,2} estimate for uniformly elliptic operators with Lipschitz coefficients on R^n.
The Cartan barrier B_1 ≥ 0.5·c_max is a computer-assisted Arb certificate at K = 4 and 8 only. Every step was adversarially reviewed
(B22, Lane C's review, the B28 end-to-end re-read, and two Dec 24 reviews of the appendices) and the fixes are applied. Labels inside: V = proved; V* = was sketched (all V* items are closed by Appendices
A–C); N = numerics; C = literature.

**Proof map.**
- K1–K2: large fields and remote wells.
- K3 with Appendix A (B32: soft joint chart; tube lemma in Appendix C(iii)) and erratum 8 (Christ–Lee/Weyl reduction).
- K4 with Appendix B §2: fiber gap and energy, with H² obtained by a smooth fiber extension.
- K5 with Appendix C(i): cross terms in a Q-energy-norm version of Dot's (iii).
- K6–K7 with Appendix B §1 (the outer region by a one-sided Schur-complement bound and the Arb B_1 certificate) and Appendix C(ii) (exact
  sinc factors relating the lattice constant-mode operator to h).
- Dot's §6 min-max.

**How to check.** `checkers/untwisted_small_box/`:
- `python3 -I certify_b1_arb.py K MODE 0.5 16 0.1` for K ∈ {4, 8}, MODE ∈ {H, T} (python-flint): CERTIFIED, worst margins +0.00083 / +0.00677 (K = 4)
  and +0.00351 / +0.00211 (K = 8; several minutes each), rerun Dec 24;
- `python3 -I exact_checks.py`: the SU(2) plaquette and dexp identities, error 1.6e−15 and 1.8e−7 (finite difference);
- `python3 -I chart_jac.py 2`: chart Jacobian at K = 4, smallest singular value about 0.9 (numerical sanity check only);
- `python3 -I b28_bch.py`: the SU(2) BCH constants and chart radii.
Files cited as b20/…, b26/…, lane-b/… are in the project's lane folders, not on this branch; only certify_b1_arb.py is load-bearing for
the KS statement. Internal references (B19–B36, M-numbers, X-numbers) are to the project's research board, mirrored on research/claude-board-20261223.

---

# Main text (B20, with errata 1–11 at the top)

> **ERRATA after the independent review B22 (lane-b/B22-ADVERSARIAL-REVIEW-B20-B21.md). These override the text below.**
> 1. FALSE: the "sharpened σ-bound" h >= 2x_max + x_2nd in K6′/K6″. A non-injective σ uses V_{1j} twice. Counterexample: at c = R(1,1,0) the transverse zero-point energy is 2√2R < 3R.
>    The valid bounds are h >= Σ|x_i| (σ a 3-cycle) and h >= 2|x|_max (σ(2) = σ(3) = 1, dropping T₁ + V₂₃), patched by angular IMS at cost O(g²/|C|²).
>    The barrier is now B_v(c) = max(Σc, 2c_max) + W(c). It is RECERTIFIED in Arb (b20/certify_bv_arb.py, bv_*.txt) at κ = 0.3 on the EXTENDED cube [0, π + 0.1]³, which covers the gluing
>    slabs. All float decisions are removed. Results are in the status section. All B(c) certificates below concern the false object and are superseded.
> 2. K3.3: the uniqueness radius is r < 0.0100 at K = 4, not 0.0132. The untwisted Stab floor modulo constants is 4 sin²(π/2K), so the factor is 3.88, not 2.7.
>    Added gap (OPEN, V*): comparing two chart points with non-conjugate C ≠ C′ needs a joint contraction in (δC, χ) modulo the stabilizer.
> 3. K4: the tube-localization IMS cost is g^{2η}, polynomial and not exponential. It is supported where g^{-2}V >= g^{-2η}, and it must be absorbed there by a relative potential shift
>    plus Agmon again (written as V*). The Coulomb fiber space depends on C for non-abelian C, which needs a Christ-Lee moving frame (V*).
> 4. K5: ‖(∂_C F)φ‖ = O(1) needs interacting moment bounds ⟨φ, |a|⁴φ⟩ = O(g⁴). These follow from (1 - θ)F_q <= F′ plus an Agmon bound in a (V*). "Polynomial in C" should read
>    "analytic with C_K-bounded derivatives".
> 5. K7: the IMS cost in V uses the UPPER bound |∇V|² <= 4|C|²V. It is O(g^{4/3-ζ}), better than stated. The near-valley constant is κ|C|/√3 with the recertified κ, not 0.4.
> 6. Units: E_q(0) = 1828 at K = 4 is O(K⁴) in P = 1 units. The displayed Hamiltonian should read H = (g²/2)ΣE² + (2/g²)Σ(2 - tr U_p) (β = 4/g²), which is what the numerics use.
> 1b. RECERTIFIED (Arb, κ = 0.3, cube [0, π + 0.1]³, symmetric fundamental domain, no float decisions): B_v >= 0.3·c_max for KS at K = 4 (7099 leaves, margin +0.024) and K = 8 (7680 leaves,
>    margin +0.00006). For the transfer version, K = 4 (margin +0.00035) and K = 8 (margin +0.00009). The K = 8 margins are thin but rigorous. The scan suggests κ -> about 0.38 as K -> ∞
>    (B22 grid: 0.426 at K = 8, 0.389 at 16, 0.378 at 48), so K >= 16 needs κ <= 0.35 and a rerun. Downstream, K3.6's slab bound becomes 0.3(π - 0.1) = 0.91 >> g^{2/3}, and K7's constant becomes 0.3|C|/√3.
> 1c. BETTER ROUTE (K6‴, replaces the σ-bound in the OUTER region). For |C| >= g^{1/6}, put the charged CONSTANT modes into the fast fiber. Their frequency is ≈ |c| >= g^{1/6}, far above
>    the slow window, and their adiabatic parameter is (g^{2/3}/|c|)^{3/2} <= g^{3/4}. The slow variables are then only the valley coordinates (c, R). The singlet restriction makes R
>    trivial, and the Weyl-Jacobian transform costs O(g²/|c|²) <= g^{5/3}. The outer slow potential is the EXACT quadratic one-loop zero-point
>        B_1(c) = Σ_{q=±1} Σ_{ALL k} [e(k + qc/K) - e(k)] = W(c) + 2e(c/K),   with e = K f (KS) or 2K asinh(f/2) (Wilson transfer),
>    the lattice van Baal potential. It is EXACTLY center-periodic (B_1(2π e_μ) = 0) and equals 3.455 at (π,0,0), K = 4 (continuum van Baal 3.21).
>    CERTIFIED (Arb, checkers/untwisted_small_box/certify_b1_arb.py, b1_*.txt): B_1 >= 0.5·c_max on [0, π + 0.1]³ for KS and for the transfer at K = 4 and 8 (margins +0.0008 to +0.0068). The k = 0 cone term is bounded
>    at the lower corner, with no Taylor through the cone, and the small-c branch is made rigorous with the 0.99 factor. This route is sharper than B_v (κ 0.5 vs 0.3) and needs no
>    σ-bound in the outer region. The inner region |C| <= g^{1/6} keeps h + W, using only Lemma V and W >= -½H₉|C|².
>    For the TRANSFER this also resolves B21's (T-σ) objection: outer charged constants are exact Gaussian Trotter modes (energy 2 asinh), and inner constant modes have lattice frequency
>    <= √3 g^{1/6}/K, so they are Trotter-short (BCH error relative O(g^{1/3}/K²)).
> 4b. K5's moment bound PROVED (V), elementary, with no Feynman-Kac. Let F′ = T + V′ on the Dirichlet tube, with T = -(g²/2)∇·G∇ (G the bounded Christ-Lee metric), V′ >= (1-θ)ω_min²|a|²/(2g²),
>     and |∇V′| <= C|a|/g². For the exact fiber ground state φ (F′φ = Eφ, φ = 0 on the tube boundary):
>       E² = ‖F′φ‖² = ‖Tφ‖² + ‖V′φ‖² + 2Re⟨Tφ, V′φ⟩,  and  2Re⟨Tφ, V′φ⟩ = g²∫V′∇φ̄·G∇φ + g²Re∫φ̄ ∇V′·G∇φ >= -C‖|a|φ‖‖∇φ‖/1 >= -C E.
>     The boundary terms vanish because φ = 0 there. Here ‖|a|φ‖ <= g(2E/((1-θ)ω²))^{1/2} and ‖∇φ‖ <= (2E/g²)^{1/2}·‖G^{-1}‖^{1/2}.
>     So ‖V′φ‖ <= (E² + CE)^{1/2}, hence ‖|a|²φ‖ <= 2g²(E + C)/((1-θ)ω_min²) = O_K(g²). On the tube |a|³ <= 2C_Kε|a|², so ‖(∂_C F)φ‖ <= g^{-2}(c₂‖|a|²φ‖ + c₃‖|a|³φ‖) = O_K(1).
>     The same argument with the next derivative gives ∂²P = O_K(1).
> 2b. K3's non-conjugate comparison PROVED (V). Wrapping holonomies are gauge invariants up to conjugation at the base point. For U = e^{C/K}e^{a} with |a|_∞ <= r and a ⟂ constants,
>     h_μ = e^{C_μ}(1 + O(K r)) by BCH along the line. If (C,a) ~ (C′,a′), the triples (e^{C_μ}) and (e^{C′_μ}) are simultaneously conjugate up to O(Kr). exp is injective with inverse Lipschitz
>     constant <= (π+w)/(2 sin((π+w)/2)) ≈ 1.6 on |C_μ| <= π + w < 2π. So C′ = Ad(g₀)C + O(Kr). After the constant rotation g₀, the joint linearization (δC, χ) -> (constant part, Coulomb
>     condition) is block-diagonal: the identity on δC and FP on χ. Its floor is min(1, λ_FP), and M48's background-free BCH remainder closes the same contraction with r < min(1, λ_FP)/(3.88·12) - ...,
>     i.e. r < 0.0100 at K = 4 as in erratum 2. So uniqueness holds modulo constant gauge transformations, which is the singlet restriction of K3.4.
> 3b. Tube IMS absorption PROVED (V), and Agmon is not even needed.
>     - Take χ_in² + χ_out² = 1, with χ_in = 1 on T_ε and 0 off T_{2ε}, and |∇χ|² <= C/ε² in the link metric (a plaquette moves by <= 4× its links).
>     - IMS gives H >= Σ_j χ_j H χ_j - (g²/2)(C/ε²)1_shell with 1_shell <= 1_{T_ε^c} <= g^{-2}V/(g^{-2}ε²). So the error is <= g^{4η}·g^{-2}V
>       (ε = g^{1-η}), and χ_in(...)χ_in >= (1 - g^{4η})χ_in H_tube χ_in.
>     - On supp χ_out the potential is >= g^{-2η} >> E_* + 1, so that part has no spectrum in the window.
>     - Min-max: λ₁ - λ₀ >= (λ₁ - λ₀)(tube) - g^{4η}λ₁(tube) - e^{-c/g}. This needs g^{4η}E_* << g^{2/3}, i.e. η > 1/6 at fixed K.
>       Together with K4's need for εK⁴ -> 0, choose η ∈ (1/6, 1/3). [Erratum 11: the stated rate g^{1/6} needs 4η − 2/3 ≥ 1/6, so η ∈ [5/24, 1/3).]
> 3c. Moving frame (V*, the reasons written out).
>     - Inner region: |C| <= g^{1/6} is a ball, so the fiber subspace {a ⟂ constants, D_C*a = 0} has a smooth orthonormal frame E(C), a = E(C)ξ. The kinetic term gains cross terms
>       g²Γ(C)ξ∂_ξ·∂_C with ‖Γ‖ <= C_K. On φ, ‖ξ∂_ξφ‖ = O(1) by 4b, so these enter Dot's (iii) as C_K g²‖∇u‖, within K5's exponents.
>     - Outer region: first reduce by the global SO(3) (the singlet sector) to Weyl-chamber coordinates c. The residual U(1) stabilizer acts on the fiber, and the frame is chosen
>       U(1)-equivariantly. This is standard Weyl integration (C), with a Jacobian transform cost O(g²/|c|²) <= g^{5/3} as in 1c.
> 6b. K7's two "N constants" are only needed as FINITE C_K (V).
>     - W is real-analytic on the chart, because every fast frequency stays >= the certified abelian floor minus O(d) > 0 near the valley.
>     - In the inner ball, W''(0) = -2α_K·I. Global SO(3) acts on color and the cubic group acts irreducibly on directions (Schur), so Σ_μ|C_μ|² is the only invariant quadratic form.
>       α_K is exact from the closed form on the abelian line. W is even (C -> -C), so W(C) >= -(α_K + C_K g^{1/3})|C|² for |C| <= g^{1/6}.
>     - L_W = sup|∇W| over the chart is finite by analyticity.
>     The measured values (1.44, 22 at K = 4) only affect g_K.
> 7. (historical; final label in 11) Label: B20's conclusion for KS (E₁ - E₀ >= g^{2/3}(e₁ - e₀ - C_K g^{1/6}) in e = 0, fixed K, g <= g_K) is "V given the Christ-Lee/Weyl reduction (item 3c: C + V*) and main's M48 BCH factor (V-sketch)". Items 2b, 3b, 4b and 6b are V.
> 8. (Dec 24, 05:53 UTC) K3.4 upgraded from C to V, given 2b's chart. The proof:
>    - Groups. G = all lattice gauge transformations on the K³ torus, G₀ = {g : g(x₀) = 1}. G₀ acts FREELY on all of SU(2)^links: if g fixes U
>      then g(x+μ) = U(x,μ)g(x)U(x,μ)⁻¹, so g is fixed by g(x₀) = 1 along a spanning tree, i.e. g ≡ 1. The action is by isometries of the
>      bi-invariant metric and is proper (compact group). G/G₀ ≅ SU(2) acts by conjugation at x₀, and the center acts trivially, so SO(3).
>    - Quotient. The tube T is G-invariant. By 2b (existence and uniqueness of the Coulomb representative in the chart, via M48's contraction),
>      the chart (C, a) ↦ e^{C/K}e^{a} is a diffeomorphism from 𝒟 onto a global slice of T/G₀. So π : T → T/G₀ ≅ 𝒟 is a Riemannian
>      submersion for the quotient metric. The quotient metric pulled back to 𝒟 is the Christ–Lee metric G_{ij}(C, a).
>    - Forms. Let f ∈ C_c^∞(T) be G₀-invariant, f = f̃∘π. Then ∇f is horizontal and |∇f| = |∇_{𝒟}f̃|_G. The coarea formula for the submersion gives
>      ∫_T F∘π dHaar = ∫_𝒟 F · vol(G₀-orbit) dvol_G. So
>      ⟨f, H_KS f⟩ = ∫_𝒟 [(g²/2) G^{ij}∂_i f̃ ∂_j f̃ + V f̃²] J dC da and ‖f‖² = ∫_𝒟 f̃² J dC da,
>      with J = vol(orbit)·√det G in chart coordinates. This is K3.5's J = det FP · det dexp · metric factor: the G₀-orbit volume density at a
>      slice point is |det FP| up to a constant.
>    - Conclusion. f ↦ f̃ is unitary from L²(T)^{G₀} onto L²(𝒟, J dC da), and it intertwines the closed quadratic forms (Dirichlet on ∂T,
>      which is G-invariant). The SU(2) constants act on 𝒟 by simultaneous conjugation, since the Coulomb condition is conjugation-covariant.
>      So L²(T)^{G} ≅ L²(𝒟, J dC da)^{SO(3)}, and the KS form restricted to the tube is the weighted Christ–Lee form T = −(g²/2)J⁻¹∂_i(J G^{ij}∂_j) + V.
>      That is exactly the operator 4b and K4–K7 use. ∎
>    - So B20's conclusion is now "V given main's M48 BCH factor (V-sketch), which enters through 2b's contraction". The Christ–Lee/Weyl
>      reduction is no longer a separate input, for the inner region. The outer region (|C| ≥ g^{1/6}) additionally uses Weyl-chamber
>      coordinates (1c, 3c). That is the same submersion argument for the residual SO(3) → U(1) action on the regular set, where the stabilizer
>      is a constant U(1): Weyl integration, V by the same coarea step, with the Jacobian transform cost as in 1c.
>    T-BO_K (the Wilson transfer at L = K) has the same label, plus the transfer-Feshbach write-up (V*).
> 9. (historical; final label in 11) (Dec 24) After B28 and an independent end-to-end re-read (b28/REVIEW-B20-END-TO-END.md):
>    - M48's BCH factor is now V (B28 Lemma BCH2).
>    - 2b's radius: "r < 0.0100" (and B28's 0.009) is only a χ-only ball, and it fails on the gluing slabs (needs r < 0.00857 at K = 4).
>      The joint (δC, χ) remainder is unbounded. Read 2b as V* with r_K > 0 unevaluated.
>    - Erratum 8 holds (G₀ acts freely and properly on all of SU(2)^links), but 𝒟 is a slice of the chart-0 part of the tube, and the
>      gauge-fixing existence step is V*.
>    - 3b needs η ∈ [5/24, 1/3). 6b: α_K = 0.233, restricted to a near-valley chart. 4b's kinetic part needs an H² bound (V*).
>    - 3c's ‖ξ∂_ξφ‖ = O(1) follows by pairing the eigen-equation with |ξ|²φ̄.
>    - Overall: V given five V* items (2b joint contraction, gauge-fixing existence, 1c outer BO, 4b kinetic part, 3c inner frame) and C for
>      the normalization of Dot's 0.128.
Labels: V = proved here; V* = proof sketched with every step standard and finite-dimensional, constants not evaluated; N = numerics
(b20/eq_constant.py, b20/cartan_cube.py; raw eq_K4.txt, cube_K4.txt); OPEN.

> 10. (historical; final label in 11) (Dec 24, B32) The joint chart is proved by a soft argument (lane-b B32, Lemma CH, V): the differential of (C, a, g) -> g·U(C, a) at a = 0 is invertible
>     (FP floor plus translation invariance), the map is injective modulo constant SU(2) on the valley (holonomies plus the stabilizer computation), and a local
>     homeomorphism injective on a compact set is injective on a neighbourhood. This gives existence and uniqueness on a tube of radius r_K > 0, with C_K-bounded
>     derivatives. Items "2b joint contraction" and "gauge-fixing existence" are now V. Overall label: V given three V* items (1c outer BO, 4b kinetic part, 3c inner
>     frame) and C for the normalization of Dot's 0.128.

> 11. (Dec 24, B33 + B34, both adversarially reviewed, HOLD WITH FIXES applied) The last V* items are closed:
>     - 1c outer region: B20 needs only a lower bound there; Lemma SC (Schur complement) + charged constants in the fiber + the Arb B_1 certificate (B33 §1);
>     - 4b kinetic part: smooth fiber extension on R^n + textbook W^{2,2} + moments of every order (B33 §2);
>     - 3c inner frame (B33 §3); K5's Christ–Lee cross terms in a Q-energy-norm version of Dot's (iii) (B34 (i));
>     - K8's kinetic comparison: exact sinc factors for the SU(2) constant-mode plaquette and dexp metric (B34 (ii));
>     - B32's tube lemma (B34 (iii)).
>     The recorded fixes are now written into the text (3b's η range, 6b's α_K, K3.6's Polyakov partition, K7's RESULT line).
>     LABEL: for the fixed-K Kogut–Susskind Hamiltonian, e = 0, E₁ − E₀ ≥ g^{2/3}(e₁ − e₀ − C_K g^{1/6}) for g ≤ g_K is V given C, at K = 4 and 8 (where the Cartan
>     barrier certificates B_1 ≥ 0.5 c_max exist). The C items: the normalization link from Dot's certified reduced-problem gap e₁ − e₀ > 0.128 to our h, and the
>     textbook global W^{2,2} estimate. The Wilson-transfer version T-BO_K keeps one V* item (the transfer-Feshbach write-up). (H-local) stays OPEN. This is a
>     fixed small box (g_K ≈ 1e−8 at K = 4), not the continuum gap.

## Why the Kogut-Susskind (KS) model
Dot's audit shows that (I1)'s T-local polymer action does not give an equal-time Hamiltonian (the non-Markov U = X + εY), so (H-local) is a separate
hypothesis. This file proves what can be proved ONCE a Hamiltonian is given. It takes the KS Hamiltonian on the K³ spatial torus (lattice
spacing P/K, untwisted, fixed K):
    H_g = (g²/2) Σ_ℓ E_ℓ² + g^{-2} V_cl,   V_cl = Σ_p (2 - tr U_p) = Σ_p |U_p - 1|²,
on gauge-invariant L²(SU(2)^{3K³}). The target is Dot's §6 hypotheses (i)-(iii), then the gap. The link to the Wilson transfer and the RG is
(H-local), which stays OPEN.

## K1. No remote wells (V)
- V_cl = 0 iff U is flat. On the untwisted T³, flat connections are classified by commuting holonomy triples mod conjugation (π₁ is abelian).
  So the zero set is exactly the valley: commuting constant modes and their center images. There is no second family of minima.
- This answers Dot's F1 counterexample (½y²(1 - gy)² has a second zero). Here the potential's zero set is computed exactly, so no remote well exists.
- Quantitative: V_cl <= ε² implies every |U_p - 1| <= ε. Then (B15 holonomy lemma, untwisted) |[h_i,h_j]| <= K²ε. Then (SU(2), Dot's singular-value
  bound) the constant part is within O((K²ε)^{1/2}) of a commuting triple. This is the quartic valley degeneracy, which h treats exactly.

## K2. Exile of large fields (V)
Let ε := g^{1-η} with 0 < η < 1/3, and the tube T_ε := {all |U_p - 1| <= ε}. Outside T_ε, g^{-2}V_cl >= g^{-2η}.
- Every eigenfunction with energy <= E_* + 1 (E_* = O(K³) is the fast zero-point energy) satisfies ‖ψ 1_{T_{2ε}^c}‖ <= C_K exp(-c g^{-2η})‖ψ‖, for g <= g_K.
- Proof: Agmon estimate on the compact Riemannian manifold SU(2)^{3K³} with kinetic g²Δ. Changing one plaquette by ε requires moving its links by
  >= ε/4, so dist(∂T_ε, ∂T_{2ε}) >= ε/4. On T_ε^c, g^{-2}V - E >= g^{-2η}/2 once g^{-2η} >= 2(E_* + 1), which holds for small g at fixed K.
  The Agmon metric density is √(2(V - g²E))/g² >= ε/g² on T_ε^c (for small g). Over the distance ε/4 the weight drops by e^{-(ε/4)(ε/g²)} = e^{-g^{-2η}/4}. ∎
- So all low-energy analysis can be done on T_{2ε} with IMS errors O(e^{-cg^{-2η}}). That is the "localization first" order Dot requires.

## K3. Chart on the tube (V*) [superseded: V, see erratum 11, Appendix A and Appendix C(iii)]
On T_{2ε} near the center image C = 0, use Lüscher's coordinates: U_ℓ = exp((C_μ + a_ℓ)/K), with C constant (9 real coordinates) and a non-constant in
lattice Coulomb gauge relative to C. This is a smooth finite-dimensional chart for |C_μ| <= π + margin and |a| <= 2C_K ε. The Faddeev-Popov
operator is invertible there: its free part is >= |k|²/2 on the hypercube (Dot §4), and it is a Lipschitz perturbation on the tube.
Chart gluing across |c_μ| = π to the neighbouring center image is by the exact Z₂³ symmetry. These are standard and OPEN only as written-out estimates.

## K4. F1 on the tube: fiber gap and fiber energy (V*, exponents explicit) [superseded: V, see Appendix B §2]
Fiber F(C) = (g²/2)Π_a² + g^{-2}[⟨a, M(C)a⟩ + W₃ + W₄] + (Coulomb/Christ-Lee terms), restricted to |a| <= 2C_Kε (Dirichlet; the cutoff costs e^{-cε²/g²}).
- On the tube |W₃| <= C_K|a|³ <= C_K ε|a|² and |W₄| <= C_K ε²|a|². With M(C) >= ω_min(C)² >= (3.06)² on |c| <= π at K = 4 (main's fibergap table), this gives
  (1 - C_Kε)F_q(C) <= F(C) <= (1 + C_Kε)F_q(C) as forms. This is a RELATIVE bound on the tube, which is legitimate because K2 removed the region where
  Dot's unboundedness objection applies.
- Gap: λ₂(F) - λ₁(F) >= ω_min(C) - C_Kε E_q(C) >= ω_min(C)/2 for g <= g_K, since εK³ -> 0.
- Fiber energy (Temple + Rayleigh, with the exact interacting ground state φ(C)): ⟨φ_q, W₃φ_q⟩ = 0 (odd), ‖g^{-2}W₃φ_q‖ <= C_K g, ⟨g^{-2}W₄⟩ <= C_K g².
  So |E_fib(C) - E_q(C)| <= C_K g² uniformly on the chart, with E_q(C) = ½ tr √M(C).
- With P(C) the projector on the EXACT interacting fiber ground state (Dot's §5 option), QF(C)P = 0. So no cubic term is double counted, and the pure-fast
  O(g) cubic only enters E_fib, at O(g²).

## K5. F2/F3 in form version (V*: Dot's (iii) with exponent g, not g^{4/3}) [superseded: V, see Appendix C(i)]
F(C) is a POLYNOMIAL in C on the tube, with C_K-bounded coefficients. So the following hold:
- ‖∂_C P‖ <= 2‖(∂_C F)φ‖/ω_min <= C_K, since (∂_C F)φ = g^{-2}O(|a|²)φ = O(1).
- ‖∂²_C P‖ <= C_K, from (∂²F)φ and (∂F)R_Q(∂F)φ, both O(1)/ω_min.
- Dot's two-level example (θ = ε³ sin(C/ε²)) needs C-oscillation at scale ε², which a fixed polynomial on a fixed chart cannot have.
Cross terms on u ∈ Ran P, v ∈ Ran Q:
- nonadiabatic g²(∂P)·∂u + (g²/2)(ΔP)u;
- Christ-Lee g²Π_C·(fast bilinear), whose amplitude on φ is O(g²);
- no cubic term, since the exact fiber ground state is used.
So |H(v,u)| <= C_K(g²‖∇u‖ + g²‖u‖)‖v‖. This is Dot's (iii) with a BETTER second exponent (g² instead of g^{4/3}). (i) holds with δ_K = ω_min/2, by K4.
(ii) holds with the reference E_* = E_fib(0): L = PHP - E_* >= c_K g²‖∇u‖² + [W(C)-dependent term] - C_K g²‖u‖². That is K6's job.

## K6. F4: the slow operator and a NEW sign fact (N), which changes the barrier argument
The slow operator is L = (g²/2)(-Δ_C)_metric + g^{-2}V(C) + W(C) + O(g²), with W(C) := E_q(C) - E_q(0) the fast zero-point energy.
- FINDING (N, K = 4): W < 0 everywhere tested.
  - Abelian valley: W(c) = -0.059, -0.24, -1.01, -2.67 at c = 0.5, 1, 2, π, i.e. W ≈ -0.27|c|². It is monotone down to -10.4 at c = 6 → 2π, because a charged
    non-constant mode becomes a constant-mode copy there.
  - Random non-commuting C: W ≈ -(0.2 to 0.7)|C|².
  - So the fast zero-point energy ALONE does not confine. Main's R-c, which takes the one-loop barrier from E_fib, needs the charged CONSTANT modes'
    zero-point energy too. That energy is inside h, not inside E_fib.
- Repair (V given the numerics): Lemma V's form bound, scaled, gives (g²/2)(-Δ_C) + g^{-2}V(C) >= Σ_i |C_i| (continuum constant-mode operator). Hence
  L >= Σ_i|C_i| + W(C) - O(g²). On the Cartan cube |c_μ| <= π (N, K = 4), Σ|c_μ| + W(c) >= +0.47, attained at c = (π, 0, 0). Other values: +1.93 at (π,π,0), +3.73 at (π,π,π),
  +2.32 at (1,1,1).
  So the slow potential has a POSITIVE barrier on the whole fundamental chart, even with Lemma V's crude factor (the true charged zero-point is about 2Σ|c|).
  Off the valley, ½g^{-2}V(C) (with Lemma V applied to half the potential, costing a factor 2^{-1/3}) dominates W, since V(C) >= s₂⁴ (Dot) and W >= -0.7|C|².
- Near the center image, W(C) = -α_K|C|² + O(|C|⁴) with α_K ≈ 0.27 (K = 4) [Erratum 11: α_K = 0.233 exactly, from 6b's closed form on a near-valley chart]. In x-units, L = g^{2/3}[h(x) - α_K g^{2/3}|x|² + O(g^{4/3}|x|⁴)]. The quadratic term is NOT
  h-form-bounded globally (h confines only linearly along the valley). So F4 is done with a two-region IMS:
  - on |x| <= X := g^{-2/3+κ}, |x|² <= X|x|, so α_K g^{2/3}|x|² <= α_K g^{κ}|x| <= √3 α_K g^{κ} h, using h >= Σ|x_i| >= |x|/√3. So the quadratic term is a relative
    form perturbation of size O(g^κ) there;
  - on |x| >= g^{-2/3+κ}, the barrier bound above gives L >= Σ|C_i| + W >= c g^{κ}.
  This gives λ₁ - λ₀ >= g^{2/3}(e₁ - e₀ - C_K g^{δ}) for some δ = δ(η, κ) > 0. Here e₁ - e₀ > 0.128 is Dot's elementary bound, re-derived in B19.

## K6′. K-dependence and a sharper barrier (N + V)
- K = 6 on the abelian line (b20/valley_K6.txt): W = -0.279, -1.144, -2.915 at c = 1, 2, π (K = 4: -0.239, -1.008, -2.668). So W grows slowly with K. The crude barrier
  c + W at c = π drops to +0.23 at K = 6, and it will likely turn negative at larger K. Lemma V's crude factor is NOT enough uniformly in K.
- Sharper bound (V): for any map σ with σ(j) ≠ j, h >= Σ_j (T_j + V_{σ(j)j}) >= Σ_j |x_{σ(j)}|. Choosing σ by which column is longest (an IMS partition in x, with
  localization cost O(R^{-2}) at |x| ~ R) gives h >= 2 max_i |x_i| + (others) - O(R^{-2}) at large |x|. This is the exact asymptotic (two transverse columns,
  two directions each, frequency |x_max|). In absolute units the barrier at c = (π, 0, 0) becomes about 2π + W(π) ≈ +3.4 (K = 6), robustly positive.
  Certifying it chart-wide still needs (a) and (b) below.

## K6″. Closed form and a K-uniform barrier (V for the formula; N for the scan)
- On the abelian valley (links e^{iσ₃c_μ/(2K)}), the non-constant quadratic modes decouple by momentum and charge q ∈ {0, ±1}. Charged colors see p = k + qc/K, with 2 transverse
  modes per (k, q) and ω(p) = K√(Σ 4 sin²(p_μ/2)). The charged k = 0 modes are constant (slow) and excluded. So
      W(c) = Σ_{q=±1} Σ_{k≠0} [ω(k + qc/K) - ω(k)]   (b20/w_closed.py).
  This matches the brute-force Hessian to 4 digits at K = 4, 6 (V as a computation).
- W converges as K → ∞: W(π,0,0) = -2.668, -2.989, -3.053, -3.071, -3.072 at K = 4, 8, 16, 48, 96. It is finite in the continuum, as van Baal's potential is.
- Sharpened barrier B(c) := 2c_max + c_2nd + W(c) (the σ-bound of K6′ plus the fast zero-point energy). On the Cartan chart |c_μ| <= π (grid π/24, b20/barrier_ratio.py):
      min B(c)/c_max = 1.151 (K = 4), 0.920 (K = 8), 0.868 (K = 16), 0.853 (K = 48),
  attained at c = (π,π,π) for K >= 8. So B(c) >= 0.85 c_max, K-UNIFORMLY. This is the global slow barrier, with linear growth away from the center image, that the
  two-region IMS of K6 needs. The crude Σ|c| + W stays positive but tends to about 0.07 at c = (π,0,0), which is why the sharpened σ-bound matters.
- CERTIFIED (b20/certify_barrier.py, results b20/certify_results.txt; double precision, not interval arithmetic): B(c) >= 0.5·c_max on the whole Cartan chart for K = 4, 8, 16.
  Method:
  - per-mode Hessian bound ‖∇²_p f‖ <= 2/f (V, since sin²p <= 4 sin²(p/2)), so ‖∇²_c W‖ <= H := Σ_{q,k} 2/(K f_min(k)) with f_min an exact interval minimum
    (H = 41.9, 146.5, 526.2);
  - small c: W >= -H|c|²/2, using W(0) = 0 and ∇W(0) = 0 by c -> -c;
  - elsewhere, adaptive boxes with a second-order Taylor bound, about 7-18k leaves, worst margin > 0.
  Re-verified in INTERVAL ARITHMETIC (Arb via python-flint, 80 bits; b20/certify_barrier_arb.py, certify_arb_results.txt) at K = 4: 7097 leaves, 0 failures, worst rigorous
  margin +0.0083; K = 8: 7262 leaves, 0 failures, margin +0.0038. So B(c) >= 0.5 c_max on the Cartan chart is PROVED at K = 4 and K = 8 (computer-assisted). The off-valley extension is in K7.

## K7. Off the valley, and the F4 IMS made precise (V as logic; N for the two constants)
Scales in absolute units (P = 1). The center-image chart is split three ways.
- INNER |C| <= g^{1/6}, i.e. |x| <= g^{-1/2}. Here L = g^{2/3}[h(x) + g^{-2/3}W(g^{2/3}x)] + O(g²).
  - Input (b) [superseded: a finite C_K by erratum 6b]: W(C) >= -½H₉|C|² for ALL C ∈ su(2)³ on the chart (a 9-dim Hessian bound; N: max -W/|C|² = 1.44 at K = 4 over 10 random directions with |C| <= 5.4, b20/w9_constants.txt).
  - Then g^{-2/3}|W| <= ½H₉ g^{2/3}|x|² <= ½H₉ g^{2/3}·g^{-1/2}|x| <= (√3/2)H₉ g^{1/6} h.
  - So L = g^{2/3}h(1 + O(g^{1/6})) in form sense there, and min-max gives the levels g^{2/3}(e_n + O(g^{1/6})).
- OUTER, near the valley: |C| >= g^{1/6} and V(C) <= 2v, with v := g^{2/3+ζ}, 0 < ζ < 1/4.
  - Dot's singular-value bound puts C within d <= √2(4v)^{1/4} = O(g^{1/6+ζ/4}) of a commuting C′.
  - Input (a): W is L_W-Lipschitz on the chart (N: max ray slope 21.6 at K = 4; only the constant C_K changes).
  - The σ-bound holds for all C. So L >= b(C′) - O(d) + W(C′) - L_W d >= 0.5 c_max(C′) - O(g^{1/6+ζ/4}) >= 0.4 g^{1/6}, by the certified barrier.
- OUTER, off the valley: V(C) >= v. Then L >= g^{-2}v + W >= g^{-4/3+ζ} - 10, which is huge.
- IMS cost: the partition in V has width v/|∇V| with |∇V| ~ |C|³ >= g^{1/2}, so the cost is g²(|∇V|/v)² <= g^{2/3-2ζ}. This is << g^{1/6} because ζ < 1/4.
  The inner/outer cut at |C| = g^{1/6} costs g²·g^{-1/3} = g^{5/3}.
- RESULT (V given (a), (b), the certified Cartan barrier, K2-K5 and (H-local)) [Erratum 11: after B32–B34 the outer region is done by B33 §1, so (a) and the σ-bound are
  no longer used; (b) is a finite C_K by 6b; (H-local) concerns the RG/transfer link and is NOT needed for this KS statement. Label: see erratum 11]: in e = 0, for the fixed-K KS Hamiltonian,
      E₁ - E₀ >= g^{2/3}(e₁ - e₀ - C_K g^{1/6}) >= 0.12 g^{2/3}/P   for g <= g_K,
  using Dot's e₁ - e₀ > 0.128. The localized states in the 8 center-image charts are combined by Z₂³ symmetry. The e-sector splitting is O(e^{-c/g}), and in e = 0 one
  combination per local level survives.

## K8. Lattice correction to the σ-bound (V for the potential; V* for the kinetic comparison) [superseded: B_v and the σ-bound are not load-bearing after
Appendix B §1; the kinetic comparison is Appendix C(ii)]
- Exact: for constant links A = e^{C_μ/K}, B = e^{C_ν/K}, 2 - tr(ABA^{-1}B^{-1}) = |AB - BA|² = 4|a × b|², with a = sin(|C_μ|/2K) n̂_μ. So the lattice constant-mode potential is
  EXACTLY the continuum quartic in chord variables X_μ := 2K sin(|C_μ|/2K) n̂_μ: V = (1/4K) Σ|X_μ × X_ν|².
- In the σ-bound T_j + V_{ij} >= |X_i|, only the transverse column X_j fluctuates. Its oscillator width is |X_i|^{-1/2} ≈ 0.56 at |X_i| = π. So the curvature of SU(2) (the kinetic metric
  in chord coordinates) costs a relative O(|X_j|²/K²) ≈ 2% at K = 4 on its support, plus an Agmon tail.
- The chord factor is |X_i| >= |C_i|(1 - |C_i|²/(24K²)), which is 0.974 at |C| = π, K = 4. Both corrections are far inside the certified margin (B >= 0.5 c_max against the
  exact 2c_max + c_2nd). So the lattice σ-bound holds with b(C) replaced by 0.95·b(C) for K >= 4 (V*).

## K3 written out: the valley chart, its Jacobian, and gluing between center images (V, except where marked C)
Units: lattice spacing 1 inside the K³ box, links U_ℓ = exp(A_ℓ) with A_ℓ ∈ su(2) ≅ R³ (rotation-vector convention as in main's M48).
K3.1 Coordinates. The constant modes are C = (C_μ) ∈ su(2)³, scaled so that U_ℓ = exp(C_μ/K)·exp(a_ℓ). The fluctuation a is in the Hilbert complement of constants and
     satisfies the background Coulomb condition D_C*·a = 0, with D_C the covariant lattice difference in the constant background.
     The domain is 𝒟 = {C in the near-valley region of K7, |a|_∞ <= r}.
K3.2 Faddeev-Popov floor (V, closed form). At a = 0 and C abelian (C_μ = c_μ T₃, |c_μ| <= π), the FP operator D_C*D_C on non-constant adjoint scalars is diagonal.
     The charge-q modes have eigenvalue f(k + qc/K)² = Σ_μ 4 sin²((k_μ + qc_μ/K)/2), k ≠ 0. Some component has |k_μ| >= 2π/K and |qc_μ/K| <= π/K, so
         λ_FP(C) >= 4 sin²(π/2K)   (= 0.586, 0.152, 0.038 at K = 4, 8, 16; attained at the chart faces).
     Near-valley non-commuting C is within d = O(g^{1/6+ζ/4}) of a commuting C′ (K7). There λ_FP(C) >= 4 sin²(π/2K) - 8√3·d/K, by ‖D_C - D_{C′}‖ <= |C - C′|/K and ‖D‖ <= 2√3 (d = 3).
     Inner |C| <= g^{1/6}: λ_FP(C) >= λ_FP(0) - 8√3|C|/K = 4 sin²(π/K) - O(g^{1/6}), which is >= 4 sin²(π/2K). Both are positive for g <= g_K.
K3.3 Existence and uniqueness of the representative (reusing main's M45/M48, background-independent constants). [Superseded by Appendix A; the
     radius below is only quantitative.] Write the gauge condition's nonlinear remainder as N(χ; a).
     M48's BCH bound ‖N‖₂ <= 4d(‖a‖‖χ‖ + ‖χ‖²) uses only link-wise BCH and the incidence count, so it holds at ANY background (d = 3: constant 12).
     Then FP·χ = -N forces χ = 0 once ‖χ‖ < λ_FP/12 - r.
     At K = 4 that is 0.586/12 = 0.0488 - r. With M48's χ-vs-r estimate ‖χ‖ <= 2.7r (Lemma Stab applies to the NON-CONSTANT gauge part; the constant gauge
     transformations are not fixed by the chart, see K3.4), the closing inequality is 2.7r < 0.0488 - r, i.e. r < 0.0132.
     The tube needs r = 2C_Kε = O(g^{1-η}), so this holds for g <= g_K. Existence follows by the same contraction (Banach fixed point on the ball ‖χ‖ <= 2.7r). (V, given M48's
     V-sketch BCH cubic factor (1 + O(ρ)).)
     COMPARISON with main's chart: main's twisted radius 0.0244 uses λ_FP = 8 sin²(π/2K) = 1.17. The untwisted valley chart has HALF the FP floor at its faces, so a
     smaller radius (0.0132 at K = 4). That is consistent, with no conflict, since the tube radius is O(g^{1-η}) -> 0.
K3.4 Residual symmetry and the Hilbert space (C: Christ-Lee 1980; Lüscher 1983). Constant gauge transformations act on (C, a) by simultaneous conjugation and are not
     fixed. The gauge-invariant KS Hilbert space restricted to the tube is unitarily L²(𝒟, J dC da)^{SO(3)}, the singlet sector. This matches h's singlet sector, and that is
     where e₁ - e₀ > 0.128 is proved.
K3.5 Jacobian (V). J(C,a) = det FP(C,a) · det(dexp)(C,a) · (metric factor). On 𝒟:
     |log J(C,a) - log J(C,0)| <= n·‖FP(C)^{-1}‖·‖∂_a FP‖·|a| + n·O(|a|²) <= (3K³)(1/λ_FP)·c_FP·r, with c_FP <= 2d·2√d from the bilinear dependence of FP on a.
     At fixed K this is O(r) = O(g^{1-η}). Derivatives of J^{1/2} in a are bounded by C_K, which is what K4 step 1 uses.
K3.6 Gluing between center images (V given the certified barrier).
     - The center group Z₂³ acts exactly on the lattice: flip the sign of all μ-links crossing a fixed plane.
     - In the outer near-valley region (|C| >= g^{1/6}), use coordinates (c ∈ Cartan, R ∈ SO(3)/U(1), transverse charged constants y). These are smooth because c ≠ 0 there.
       The center element acts as c_μ -> c_μ + 2π (the Weyl reflection c -> -c is a constant gauge transformation).
     - Partition the Cartan cube by smooth χ_j(c), with transitions in the slabs π - w <= |c_μ| <= π + w, w = 0.1 [Erratum 11: define χ_j through the Polyakov-loop
       traces tr h_μ (gauge invariant, smooth; sign of tr h_μ ↔ |c_μ| < π), so the partition is well defined on chart overlaps]. Kinetic IMS cost: g²Σ|∇χ_j|² = O(g²/w²).
     - On those slabs the certified barrier gives L >= 0.5·c_max >= 0.5(π - w) > 1.5 ≫ g^{2/3}. So the gluing changes the low spectrum by O(g²) plus the tunnelling overlap e^{-c/g}.
     - Each center image carries one copy of the K4-K7 analysis. The Z₂³ action permutes the copies, so in e = 0 exactly one symmetric combination of each local level survives
       (min-max on the e = 0 subspace with the symmetrized trial states; lower bound by IMS).
[historical; see erratum 11] Status of K3: V except K3.4 (C, standard). With that, every step of F1-F4 for the fixed-K KS Hamiltonian is written out. The remaining inputs are main's M48 BCH factor (V-sketch),
the two measured W constants of K7 (½H₉ <= 1.44, L_W <= 22 at K = 4, N), and (H-local).

## K4 written out (the inequality chain; V given the chart K3)
Fix C in the chart and write the fiber variables a ∈ R^n (n = 9K³ - 9 - gauge, Coulomb), with the fiber measure J(C,a)da, where J is the FP/Christ-Lee Jacobian. J is smooth and positive
on the tube, and J(C,a) = J(C,0)(1 + O(|a|)).
1. Ground-state transform by J^{1/2}. This changes the potential by g²·(bounded smooth function) on the tube (V, since J ∈ C² there). That is O(g²), absorbed in E_fib.
2. Taylor on the compact tube: V_cl(C + a) = V_cl(C) + ℓ_C(a) + ½⟨a, M(C)a⟩ + R_C(a), with |R_C(a)| <= c₃|a|³, where c₃ is the max third derivative of the plaquette sum over the chart (finite).
   ℓ_C(a) = 0 for non-constant a, because the background gradient is constant along each direction (momentum conservation, main's R-a). This holds also for non-commuting C.
3. Relative bound: |a| <= 2C_Kε on the tube and M(C) >= ω_min(C)², so |R_C| <= (2c₃C_Kε/ω_min²)⟨a, Ma⟩ =: θ⟨a, Ma⟩, and
   (1 - θ)F_q <= F - g^{-2}V_cl(C) <= (1 + θ)F_q, with F_q = (g²/2)Π² + (1/2g²)⟨a, Ma⟩.
   (F_q's kinetic term is untouched, so the bound is on the potential only. Then (1-θ)F_q <= F' <= (1+θ)F_q holds as forms, because the kinetic term is positive.)
4. Fiber gap: by min-max, λ₂(F) - λ₁(F) >= (1-θ)(E_q + ω_min) - (1+θ)E_q = (1-θ)ω_min - 2θE_q >= ω_min/2 once θ <= ω_min/(2ω_min + 4E_q). With E_q = O(K³), this needs
   ε <= c ω_min³/(c₃C_K K³), which holds for g <= g_K.
5. Fiber energy to O(g²): Rayleigh with the Gaussian φ_q gives E_fib <= E_q + ⟨R⟩/g² = E_q + O(g²), since ⟨R⟩ = O(g⁴) (odd cubic averages vanish, and the quartic is ~ g⁴).
   Temple with gap >= ω_min/2 gives E_fib >= E_q + ⟨R⟩/g² - ‖(R - ⟨R⟩)φ_q‖²/(g⁴ ω_min/2) >= E_q - C g². Here ‖Rφ_q‖ <= c₃‖|a|³φ_q‖ = O(g³), so ‖(R - ⟨R⟩)φ_q‖²/g⁴ = O(g²).
   So |E_fib(C) - E_q(C) - V_cl(C)/g²| <= C_K g².
Only K3 (the chart, the Jacobian smoothness, and the gluing) is left as V*.

## Status of BO after B20 [historical; the final label is erratum 11]
- PROVED (V): K1 no remote wells; K2 exile of large fields.
- V* (standard, finite-dimensional, constants not evaluated): the chart K3, the fiber gap and energy K4, the cross-form bounds K5 (Dot's (i)-(iii)).
- N + V: the K6 barrier at K = 4, 6 (crude: +0.47, +0.23; sharpened via K6′: about +3.4). A rigorous version needs either (a) a certified evaluation of min over the chart of [Σ|C_i| + W(C)] with a Lipschitz bound on W
  (finite-dimensional, doable), or (b) the lattice correction to Lemma V (V_lattice vs the continuum quartic at |C| ~ π is O(|C|²/K²)), plus K = 6, 8 checks.
- OPEN, unchanged: (H-local), i.e. that the Wilson transfer and RG give this Hamiltonian. Also the ordered thermal-limit issue (B19 item 12) and large P.
- So BO for the fixed-K KS Hamiltonian is reduced to one certified finite-dimensional barrier evaluation plus written-out standard estimates.
  This is a fixed-K lattice statement, not a continuum one.


---

## Appendix A (B32): the joint chart by a soft argument

B28 v2 and the B20 re-read left 2b ("joint (δC, χ) contraction") and "gauge-fixing existence" as V*: the explicit contraction bounds only
the χ-only ball, the joint BCH/dexp remainder was not bounded, and r_K was never evaluated. B28 also noted that nothing downstream needs a
NUMERIC radius, only some r_K > 0 at fixed K with the tube radius O(g^{1−η}) → 0. So a compactness argument is enough. Labels V, C, N.

## Setting (B20 K3)
- Box K³, d = 3 spatial links U_{x,μ} ∈ SU(2), rotation-vector exponential E(v) = exp(i v·σ/2) (injective on |v| < 2π).
- Gauge group G = SU(2)^{sites}, compact. Action (g·U)_{x,μ} = g_x U_{x,μ} g_{x+μ}⁻¹.
- Valley data: Q₁ = {C ∈ su(2)³ : |C_μ| < π + w, ‖[C_μ, C_ν]‖ < δ₀} with w < π, and a compact Q₀ ⊂ Q₁ that contains K7's near-valley
  region for all g ≤ g_K. δ₀ is chosen so that the FP operator D_C*D_C is invertible on non-constant adjoint scalars for C ∈ Q₁
  (K3.2: floor ≥ 4 sin²((π − w)/2K) − 8√3 d/K > 0, where d is the distance to the commuting set; d can be of order δ₀^{1/2}, so δ₀ is
  taken small enough, not a fixed number like 0.1. Qualitatively, D_C has no non-constant kernel for |C_μ| < 2π).
- Slice: S_C = {a ⟂ constant link fields, D_C* a = 0}. It is a smooth rank-(6K³ − 6) vector bundle over Q₁, because D_C* is onto the
  non-constant scalars.
- Chart map: Ψ(C, a, g) = g·U(C, a), with U(C, a)_{x,μ} = E(C_μ/K) E(a_{x,μ}), on Q₁ × S × G.
- Constant SU(2) acts freely on the domain by (C, a, g)·c = (Ad_c C, Ad_c a, g c⁻¹), and Ψ is invariant under it. Let X be the quotient (a
  manifold, Hausdorff since the group is compact) and Ψ̄ : X → (SU(2))^{links} the induced map.

## Lemma CH (V)
Fix compacts Q₀ ⊂ int Q₀′ ⊂ Q₀′ ⊂ Q₁ and run the argument on Q₀′. There is r_K > 0, and then ρ_K > 0, such that:
- (uniqueness) on {C ∈ Q₀′, |a|_∞ ≤ r_K}, two points with the same Ψ̄-image are related by a constant SU(2) rotation;
- (existence) every configuration within link distance ρ_K of the orbit set G·{U(C, 0) : C ∈ Q₀} has a representative (C, a, g) with
  C ∈ Q₀′, |a|_∞ ≤ C_K·dist;
- all derivatives of the chart and of its inverse are bounded by constants C_K on this set.

## Proof
1. **Differential at a = 0 is invertible (V).** By gauge equivariance, take g = 1. In the left trivialization at U(C, 0), the differential
   sends (δC, δa, χ) (χ non-constant: the constant part of χ is the SU(2) quotient direction) to
   dexp_{C/K}(δC/K) + δa − D_C χ.
   - The first term is a CONSTANT link field. D_C is translation invariant (constant background), so D_Cχ has no constant Fourier
     component when χ has none. δa ⟂ constants.
   - Suppose the image is zero. Apply D_C*: D_C* of a constant field is a constant scalar, D_C*δa = 0, and D_C*D_C maps k ≠ 0 modes to
     k ≠ 0 modes. The k ≠ 0 part gives FP·χ = 0, so χ = 0 (FP floor > 0 on Q₁).
   - Projecting onto constants then gives dexp_{C/K}(δC/K) = 0, so δC = 0 (dexp is invertible for |C_μ/K| < 2π), and then δa = 0.
   - Dimensions: 9 + (6K³ − 6) + 3(K³ − 1) = 9K³ = dim of the link tangent. So the differential is an isomorphism.
   - Numerical check (N, checkers/untwisted_small_box/chart_jac.py, K = 4): the 576 × 576 Jacobian at four random C ∈ Q₁ (|c| up to π + 0.1, non-commuting part
     0.05) has smallest singular value 0.83–1.0 and condition number 3.5–4.2.
2. **Injective on the compact set K₀ = {(C, 0, g) : C ∈ Q₀} modulo SU(2) (V).** Suppose g·U(C, 0) = g′·U(C′, 0) and put h = g′⁻¹g.
   - The holonomy of U(C, 0) around the μ-cycle based at x is E(C_μ) exactly, and the gauge transformation conjugates it by h_x. So
     E(C′_μ) = h_x E(C_μ) h_x⁻¹ for all μ with the same h_x. Injectivity of E on |v| < 2π then gives C′ = Ad_k C, with k = h_{x₀}.
   - Then h̃ = k⁻¹h stabilizes U(C, 0), so h̃_{x+μ} = E(C_μ/K)⁻¹ h̃_x E(C_μ/K). Going around the cycle, h̃_x commutes with E(C_μ). For
     |C_μ| < 2π the centralizer of E(C_μ) equals that of E(C_μ/K), so h̃_{x+μ} = h̃_x and h̃ is constant.
   - Hence h = k h̃ is constant, and the two points differ by the constant SU(2) action.
   - The center images c_μ → c_μ + 2π are NOT gauge (they flip the holonomy sign). They are the exact Z₂³ symmetry, handled by K3.6's
     gluing, and with |C_μ| ≤ π + w < 2π they never identify two points of Q₀.
3. **Soft step (standard topology).** A local homeomorphism between Hausdorff spaces that is injective on a compact set K is injective on
   a neighbourhood of K. Proof: otherwise there are x_n ≠ y_n with Ψ̄(x_n) = Ψ̄(y_n) tending to K; pass to limits x, y ∈ K with
   Ψ̄(x) = Ψ̄(y), so x = y by step 2. Then x_n, y_n eventually lie in one neighbourhood where Ψ̄ is injective, a contradiction.
   - Apply it to Ψ̄ on X near K₀/SU(2), which is compact, using steps 1 and 2 and the inverse function theorem.
   - A neighbourhood of a compact set in the a-direction contains {|a|_∞ ≤ r_K} for some r_K > 0. This is uniqueness.
4. **Existence.** Ψ̄ is open near K₀ and Ψ̄(K₀) = G·U(Q₀, 0) is compact, so the image of the neighbourhood contains a ρ_K-neighbourhood of
   it. The bounds |a| ≤ C_K·dist and the derivative bounds follow from the inverse function theorem with constants uniform on the compact
   closure. ∎

## Consequences for B20 (V)
- Tube lemma (needed, review fix 4; V*, short). K1 only gives distance O((K²ε)^{1/2}) to the COMMUTING valley, so "|a| ≤ C_K·dist" alone
  does not give |a| ≤ C_K ε. The missing step: in maximal-tree gauge every U ∈ T_{2ε} is within C_K ε of G·U(Q₀′, 0). The constant part
  may be non-commuting, with commutator O(K²ε), so it lies in Q₀′. Given this, for g ≤ g_K the tube lies inside the ρ_K-neighbourhood and
  its points have |a|_∞ ≤ C_K ε ≤ r_K. So K3.3's
  existence and uniqueness, and K3.4's quotient (erratum 8), hold with no numeric radius. The derivative bounds are the "C_K" that
  K3.5 and K4 step 1 use.
- B20's two V* items "2b joint contraction" and "gauge-fixing existence (surjectivity)" are now V, given the short tube lemma above.
- Adversarial review (fork, Dec 24): steps 1–4 HOLD WITH the four fixes now in the text (δ₀ small, floor with π − w, Q₀′, tube lemma).
- The explicit radii (twisted r ≤ 0.022 from B28, untwisted χ-only 0.009) remain useful as quantitative statements, but nothing in B20
  depends on them.
- B20's overall label becomes: V given three V* items (1c outer-region BO, 4b kinetic part, 3c inner frame), plus C for the normalization of
  Dot's 0.128.
- The same soft argument applies to the twisted chart of #320 (isolated vacua, no moduli: an even simpler case, since the stabilizer is the
  center). Not huge.


---

## Appendix B (B33): outer region, H², inner frame

After B32, B20 (fixed-K Kogut–Susskind BO: E₁ − E₀ ≥ g^{2/3}(e₁ − e₀ − C_K g^{1/6}) in e = 0, g ≤ g_K) rested on three V* items:
1c outer-region BO, 4b's kinetic (H²) part, and 3c's inner frame (b28/REVIEW-B20-END-TO-END.md). Labels V, C, N. Notation as in B20 K3–K7.
Scales: slow window g^{2/3}; tube radius ε = g^{1−η}, η ∈ [5/24, 1/3) (fix 3b); inner/outer cut |C| = g^{1/6}.

## 1. The outer region needs only a LOWER bound (V)
- Where the low states live. The slow potential near C = 0 is quadratic-plus-one-loop with kinetic g²∂²_C, so the window states sit at
  |C| ~ g^{2/3} ≪ g^{1/6}: inside the inner ball. The outer region (|C| ≥ g^{1/6}) and the gluing slabs (|c_μ| ≈ π, K3.6) enter B20 only
  through "no spectrum below E_ref + (e₁ − e₀ + 1)g^{2/3} there". K3.6's symmetric-subspace min-max uses the inner copies at each center
  image for the upper bound and needs only this lower bound elsewhere. So the full adiabatic machinery (∂P, Dot's (iii)) is not needed outside.
- **Lemma SC (Schur-complement lower bound, V).** In any chart with slow variables s and fast variables f, the Christ–Lee kinetic density
  satisfies ∇ψᵀG⁻¹∇ψ ≥ ∂_fψᵀ(G_ff)⁻¹∂_fψ pointwise, since for M = G⁻¹ positive definite, ξᵀMξ ≥ ξ_fᵀ(M_ff − M_fs M_ss⁻¹ M_sf)ξ_f and
  that Schur complement equals (G_ff)⁻¹. Hence, with F̂_s the fiber operator with kinetic metric (G_ff)⁻¹ in L²(df J(s, f)),
  ⟨ψ, Hψ⟩ ≥ ∫ ds ⟨ψ_s, F̂_s ψ_s⟩ ≥ ∫ ds λ₀(F̂_s)‖ψ_s‖². The slow kinetic energy is dropped exactly. No ∂P and no adiabatic parameter enter.
- **Outer coordinates.** For |c| ≥ g^{1/6} use Weyl coordinates: slow s = (c, R), with c Cartan and R ∈ SO(3)/U(1). Fast f = (y, a), where
  y are the charged CONSTANT modes (B20 1c) and a is the Coulomb-slice fluctuation. These are smooth on the regular set c ≠ 0, by the same
  submersion argument as erratum 8 (B32 supplies the chart).
- **Fiber energy in the outer region (V).**
  - The quadratic part of F̂_s has zero-point energy E_ref + B_1(c) EXACTLY. B_1 is the lattice one-loop (B20 1c), and B_1 contains the
    y-cone term 2e(c/K). The neutral modes do not depend on c.
  - Define y orthogonal to the rotation orbit, Σ_μ c_μ·y_μ = 0 (the orbit direction y_μ = c_μ w is the slow R coordinate; without this
    the bound below is false, since y_μ = c_μ w has zero commutator). Then the Lagrange identity gives Σ_{μ<ν}|c_μy_ν − c_νy_μ|² = |c|²|y|²
    exactly. K2's tube is per plaquette (|U_p − 1| ≤ ε), and a group-commutator lower bound (K-dependent constants, |C/K| ≤ 0.8) turns it
    into |y| ≤ C_Kε/|c|. The cubic terms (c·y³, y·a²,
    c·y·a) and quartic terms are then ≤ C_K(ε/|c|²)×(quadratic part), with fast frequencies ≥ min(ω_min, c_K|c|). So the relative bound
    (1 − θ)F̂_q ≤ F̂ holds with θ ≤ C_K ε/|c|² ≤ C_K g^{2/3−η} → 0. (The near-valley tolerance d of K7 is not what bounds y in the tube; V_cl is.)
  - The difference between (G_ff)⁻¹ and the fiber block of G⁻¹ is O(|f|²), because G is block-diagonal at f = 0 (constants ⟂ slice).
    It is absorbed in θ.
  - The weight J(s, ·): the ground-state transform to flat measure costs g²|∂_f log J|² ≤ C_K g²/|c|² ≤ C_K g^{5/3}. This is 1c's
    "Jacobian transform cost".
  - The Dirichlet cutoff of the tube costs a polynomially small amount by §2's moment bounds.
  - Hence λ₀(F̂_s) ≥ (1 − θ)(E_ref + B_1(c)) − C_K g^{5/3} ≥ E_ref + 0.5(1 − θ)c_max − θE_ref − C_K g^{5/3}. This uses the Arb
    certificate B_1 ≥ 0.5·c_max on [0, π + 0.1]³ (KS and transfer, K = 4, 8; rerun in the review). E_ref = O(K³), so
    θE_ref ≤ C_K g^{2/3−η} = o(g^{1/6}) because η < 1/2. The inner low levels sit at E_ref + O(g^{2/3}) with absolute accuracy C_K g² (K4,
    Temple + Rayleigh), so the comparison is with the same E_ref.
- So on the outer region and on the slabs, H ≥ E_ref + 0.4 g^{1/6} ≫ E_ref + (e₁ − e₀ + 1)g^{2/3}. IMS between inner and outer costs
  g²/g^{1/3} = g^{5/3}. **1c's outer-region BO is V in the one-sided form B20 uses.**

## 2. 4b's kinetic part: replace the Dirichlet tube by a smooth extension (V given standard elliptic regularity, C)
- **Extended fiber operator.** Let θ_ε(a) = θ(|a|/ε) be a smooth cutoff, 1 on [0, 2C_K] and 0 beyond 3C_K. Put
  F̃ = −(g²/2)J⁻¹∂(J G̃ ∂) + g⁻²[⟨a, Ma⟩ + θ_ε(W₃ + W₄)] on all of R^n_a (n = 6K³ − 6), with G̃ = θ_εG + (1 − θ_ε)G(C, 0) and J likewise.
  - F̃ equals F on the tube.
  - The relative bound (1 ± C_Kε)F_q holds GLOBALLY.
  - G̃ is uniformly elliptic and Lipschitz with Lip(G̃) = O_K(1): ∂θ_ε = O(1/ε), but G − G(C, 0) = O(|a|) = O(ε) on its support.
- **H² (V given C).** The global W^{2,2} estimate for uniformly elliptic operators with uniformly continuous bounded coefficients on R^n
  (Gilbarg–Trudinger §9.5, on R^n by freezing coefficients at scale δ with Lip·δ small) gives ‖∇²u‖ ≤ C_K(‖∇·G̃∇u‖ + ‖∇u‖). Multiply by g²:
  ‖g²∇²u‖ ≤ 2C_K‖Tu‖ + C_K g²‖∇u‖.
  - Relative boundedness: as in 4b, ‖Tu‖² + ‖V′u‖² ≤ ‖F̃u‖² + C⟨u, F̃u⟩, because the cross term 2Re⟨Tu, V′u⟩ ≥ −C‖|a|u‖‖∇u‖ ≥ −C⟨u, F̃u⟩.
    On R^n the boundary terms vanish by the moment decay below.
  - So ‖g²∇²φ‖ = O_K(1) for the fiber ground state. ‖(∂_C F̃)u‖ ≤ C_K(‖F̃u‖ + ‖u‖), since ∂_C F̃ = g²(∂_C G̃)∂∂ + g⁻²∂_C V′ and
    |∂_C V′| ≤ C_K V′ + C_K on the support.
  - Then ‖(∂F)R_Q‖ ≤ C_K(1 + E/gap) = O_K(1). This is the resolvent version that ∂²P needs (review item).
- **Moments of every order (V).** Pairing F̃φ = Eφ with |a|^{2m}φ̄, induction gives ‖|a|^m φ‖ ≤ C_{K,m} g^m and ‖|a|^m∇φ‖ ≤ C_{K,m}g^{m−1}.
  So the mass outside the tube is ≤ C_{K,m}(g/ε)^{2m} = C_{K,m}g^{2mη}. This is any power of g, with no Agmon estimate.
- **Comparison with the physical H (V).**
  - Lower bound: IMS with χ_in supported in the tube, where χ_in H χ_in = χ_in H̃ χ_in, and the standard counting lemma
    N(Σ J_k*B_kJ_k < λ) ≤ Σ N(B_k < λ). The IMS cost g²/ε² is NOT small against g^{2/3}; it is absorbed into the potential exactly as in
    3b (it lives where V ≥ g⁻²ε²).
  - Upper bound: trial states χ_in φ̃_j. Their error is g²‖∇χ_in φ̃‖² plus the outside mass, polynomially small by the moments.
  - So K4–K7 run verbatim for F̃, and the Dirichlet boundary disappears. **4b's kinetic part is V given the textbook W^{2,2} estimate (C).**

## 3. 3c's inner frame (V)
- Over the inner ball |C| ≤ g^{1/6}, which is contractible, the slice bundle S_C (B32) is trivial. Gram–Schmidt applied to the projections
  onto S_C of a fixed basis of S_0 gives a smooth orthonormal frame E(C), with ‖∂_C E‖ ≤ C_K, since the projections are smooth in C and
  invertible near C = 0.
- In (C, ξ) coordinates, a = E(C)ξ and ∂_C|_a = ∂_C|_ξ − (Eᵀ∂_C E ξ)·∂_ξ. So the cross terms are g²Γ(C)ξ∂_ξ·∂_C with
  Γ = Eᵀ∂_C E and ‖Γ‖ ≤ C_K.
- The needed bound ‖|ξ|∇_ξφ‖ = O_K(1) is the review's one-line fix: pair the fiber equation with |ξ|²φ̄ to get
  (g²/2)‖|ξ|∇φ‖²_G ≤ E‖|ξ|φ‖² + g²‖|ξ|φ‖‖∇φ‖ = O(g²), i.e. ‖|ξ|∇φ‖² = O_K(1). It also follows from §2's moments.
- The cross terms then enter Dot's (iii) as C_K g²‖∇_C u‖, inside K5's exponents as B20 states. **3c (inner) is V.**

## 4. B20's label after B32 and B33 (corrected after an adversarial review, Dec 24)
- Review verdicts (fork reviewer): B32 HOLDS WITH 4 fixes; §1 HOLDS WITH the y-orthogonality fix; §2 HOLDS (IMS absorption made explicit);
  §3 HOLDS. All fixes are in the text.
- KS, fixed K, e = 0: E₁ − E₀ ≥ g^{2/3}(e₁ − e₀ − C_K g^{1/6}) for g ≤ g_K is **V given C, except three short V* items**:
  - (i) K5: the Christ–Lee g²Π_C·(fast bilinear) cross-term amplitude on φ is asserted O(g²), not derived (likely a short derivation from
    §2's moments);
  - (ii) K7/K8: the comparison of the lattice constant-mode operator (lattice V(C), dexp metric) with the continuum h at |C| ≤ g^{1/6},
    relative error O(g^{1/3}), is not written;
  - (iii) B32's tube lemma (maximal-tree gauge, distance C_Kε to G·U(Q₀′, 0)).
- The C items: the normalization of Dot's e₁ − e₀ > 0.128, and the textbook W^{2,2} estimate.
- Fixes already recorded must be applied: 3b with η ∈ [5/24, 1/3); K3.6's Polyakov-loop partition; 6b's α_K = 0.233 on a near-valley
  chart. K7's RESULT line lists (H-local), which is irrelevant for the KS statement.
- The Wilson-transfer version T-BO_K keeps its extra V* item (the transfer-Feshbach write-up).
- Scope: a FIXED small box (g ≤ g_K ≈ 1e−8 at K = 4), not the continuum gap. On the board it is a UV-side input: (UVz) at small physical L,
  and #320's untwisted counterpart. Not huge.


---

## Appendix C (B34): cross terms, lattice-to-h comparison, tube lemma

After B32/B33 (both reviewed), B20's fixed-K Kogut–Susskind BO statement rested on three short V* items (B33 §4). Labels V, C, N.

## (i) K5's Christ–Lee cross terms in Dot's (iii) (V)
- Dot's (iii) (dot-ct-bo-audit §6): |H(v, u)| ≤ C_K(g²‖∇u‖ + g^{4/3}‖u‖)‖v‖ for u ∈ Ran P (u(C)φ(C)) and v ∈ Ran Q. Dot's text allows a version in the
  Q-energy norm when a term needs ∇v. We prove
  (iii′) |H(v, u)| ≤ C_K(g²‖∇u‖ + g²‖u‖)(‖v‖ + g‖∇_C v‖).
- **Absorption of the ∇v factor (V).** On Ran Q, ⟨v, (H − E_*)v⟩ ≥ δ_K‖v‖² by (i). Also ⟨v, (H − E_*)v⟩ ≥ c_K g²‖∇_C v‖² − E_*‖v‖², because
  G⁻¹ ≥ c_K > 0 on the chart and V ≥ 0. A convex combination gives ≥ c′_K(‖v‖² + g²‖∇_C v‖²), so Dot's Young step goes through unchanged.
- **The terms.** With M = G⁻¹ in blocks (C, a): M_Ca = O(|a|), and M_CC(C, a) − M_CC(C, 0) = O(|a|), since G is block-diagonal at a = 0
  (constants ⟂ slice, B33).
  - Slow–slow block. Write it as a form. The part M_CC(C, 0)φ∂²u is killed by v ⟂ φ fiberwise. The remainder is
    g²|⟨∂_C v, ΔM_CC φ ∂_C u⟩| ≤ (g‖∇_C v‖)·g·C‖|a|φ‖·‖∇u‖ = O(g²)(g‖∇v‖)‖∇u‖. The nonadiabatic pieces give g²‖∂_Cφ‖‖∇u‖ and g²‖∂²_Cφ‖‖u‖
    (the standard ∂P and ΔP terms), and the a-dependent part of ∂_C log J gives g²‖|a|φ‖.
  - Mixed block −(g²/2)J⁻¹[∂_C(J M_Ca ∂_a ·) + ∂_a(J M_aC ∂_C ·)] applied to uφ. The pieces and their norms:
    - ∂_C u·M_Ca∂_aφ and ∂_a(M_aCφ)∂_C u: ≤ C(‖φ‖ + ‖|a|∇_aφ‖)‖∇u‖ = O_K(1)‖∇u‖;
    - u·∂_C(M_Ca∂_aφ) and u·∂_a(M_aC∂_Cφ): ≤ C(‖|a|∇φ‖ + ‖|a|∇_a∂_Cφ‖ + ‖∂_Cφ‖)‖u‖.
    Each carries a factor g².
- **The needed fiber bounds (V, from B33 §2).** ‖|a|∇φ‖, ‖∂_Cφ‖, ‖∂²_Cφ‖ and ‖|a|∇_a w‖ for w = ∂_Cφ = −R_Q(∂_C F̃)φ are all O_K(1).
  - The last one is a weighted pairing: (g²/2)‖|a|∇w‖²_G ≤ |⟨|a|²w, F̃w⟩| + |⟨|a|²w, V′w⟩| + g²‖|a|w‖‖∇w‖.
  - Here ‖|a|²w‖ ≤ C_K g²‖V′w‖ ≤ C_K g²(‖F̃w‖ + ‖w‖), using V′ ≥ c|a|²/g² and relative boundedness, and
    ‖F̃R_Q‖ ≤ 1 + E/gap = O_K(1).
- Two points made explicit (review fix): ∂_C F̃ is taken in frame coordinates (C, ξ), so it contains the Γξ∂_ξ kinetic pieces, which are
  F̃-bounded since |a||∇_a| ≲ F̃ + 1; and ∂_Cφ also has a component along φ (normalization/Berry term), which is O_K(1) and pure gauge for
  real φ.
- So (iii′) holds, with the second exponent g² (better than Dot's g^{4/3}). **K5 is V.**

## (ii) The lattice constant-mode operator against h (V, exact inequalities)
- **Potential.** For constant links E(X_μ), X_μ = C_μ/K, every plaquette is the group commutator. For SU(2), with unit quaternions
  p = cos α + sin α n̂ and q = cos β + sin β m̂, Re(pqp⁻¹q⁻¹) = 1 − 2 sin²α sin²β |n̂ × m̂|² (exact). With α = |X|/2, β = |Y|/2:
  1 − ½tr U_p = (1/8)|X × Y|² · sinc²(|X|/2) sinc²(|Y|/2)   (checked to 1.6e−15 on 2000 random pairs, checkers/untwisted_small_box/exact_checks.py; the dexp
  singular values below are checked there too).
  So V_lat(C) = s(C)·V_cont(C), with V_cont the continuum constant-mode quartic and s ∈ [1 − |C|²/(12K²), 1] pointwise.
- **Metric.** In rotation vectors, dexp_X = (1 − e^{−ad_X})/ad_X with ad_X Y = X × Y. It has singular value 1 along X and |sinc(|X|/2)| on X⊥.
  So the constant-mode metric is G_CC = K·diag(1, sinc², sinc²) per direction, and the inverse metric satisfies
  M_CC ∈ [M_cont, (1 − |C|²/(12K²))⁻¹M_cont]. Averaging over φ shifts it by a relative O(g²).
- **Jacobian.** J(C, 0) = J(0)(1 + O(|C|²)). The ground-state transform costs O(g²).
- Hence on the inner ball |C| ≤ g^{1/6}, as forms, (1 − C_K g^{1/3})g^{2/3}h_g ≤ L ≤ (1 + C_K g^{1/3})g^{2/3}h_g + O(g²). Here x = C/g^{2/3}
  (K-normalized) and h_g = h − α_K g^{2/3}|x|² + O(g^{4/3}|x|⁴), with W from 6b. Both relative bounds are pointwise, with no Taylor
  expansion that is non-uniform in x (this answers Dot's §6 F4 remark).
- With K6/K7's two-region IMS for the −α_K g^{2/3}|x|² term, min-max gives the window eigenvalues of L to relative O(g^{1/3}). That is
  inside the stated C_K g^{1/6}. **The K8 kinetic item is V.**

## (iii) Tube lemma for B32 (V)
- Claim: if every plaquette of U on the K³ torus has |U_p − 1| ≤ 2ε (K2's tube), then U is within C_K ε, link by link, of G·U(C, 0) for
  some C ∈ Q₀′ in the chart of the relevant center image.
- Proof.
  1. Fix a maximal tree with root x₀ and gauge-fix to tree gauge. Each non-tree link equals the holonomy of its fundamental cycle.
  2. By the non-abelian Stokes formula, a holonomy is a word in the three based generator holonomies h_μ, times an ordered product of at
     most A_K conjugated plaquettes. By bi-invariance |Π g_i p_i g_i⁻¹ − 1| ≤ Σ|p_i − 1|, so each non-tree link is within 2A_Kε of the
     same word in the h_μ.
  3. Choose C_μ with E(C_μ) = h_μ and |C_μ| ≤ π + w. The principal logarithm gives |C_μ| ≤ 2π. If |C_μ| > π + w, pass to the center image,
     which replaces h_μ by −h_μ (a symmetry, not a gauge transformation), so that |C_μ| ≤ π − w. This is K3.6's chart choice.
  4. U′ = U(C, 0) has the same based holonomies. Its plaquettes are the group commutators of the K-th roots, and by the exact formula in
     (ii) they equal sin²(|C_μ|/2K)sin²(|C_ν|/2K)/(sin²(|C_μ|/2)sin²(|C_ν|/2)) times those of the h_μ. That ratio is ≤ C_K for
     |C| ≤ π + w < 2π.
  5. The commutator of h_μ and h_ν is the boundary of a K × K face, hence ≤ 2K²ε. So U′'s plaquettes are ≤ C_Kε, and in tree gauge U′
     obeys step 2 too.
  6. Both fields are within C_Kε of the same words on every non-tree link, and they agree (= 1) on the tree. The commutators
     |[C_μ, C_ν]| ≤ C_K ε → 0, so C ∈ Q₀′ for g ≤ g_K. ∎
- **B32's tube lemma is V.**

## B20's label after B32–B34 (adversarially reviewed: (i) HOLDS WITH FIX, now applied; (ii), (iii) HOLD; label honest at K = 4, 8)
- Fixed-K Kogut–Susskind, e = 0: E₁ − E₀ ≥ g^{2/3}(e₁ − e₀ − C_K g^{1/6}) for g ≤ g_K is **V given C**, at K = 4 and 8 (the K with Arb Cartan-barrier certificates). The C items are:
  - the normalization link from Dot's certified reduced-problem gap e₁ − e₀ > 0.128 to our h;
  - the textbook global W^{2,2} estimate.
- The recorded fixes must be applied: 3b with η ∈ [5/24, 1/3); K3.6's Polyakov-loop partition; 6b's α_K = 0.233 on a near-valley chart;
  K7's RESULT line without (H-local), which concerns the RG/transfer link, not KS.
- The Wilson-transfer version T-BO_K keeps one V* item (the transfer-Feshbach write-up). (H-local), i.e. that RG/transfer gives this
  Hamiltonian, stays OPEN, as before.
- Scope: a fixed small box (g ≤ g_K ≈ 1e−8 at K = 4), the untwisted counterpart of #320's twisted box. It is not the continuum gap. Not huge.
