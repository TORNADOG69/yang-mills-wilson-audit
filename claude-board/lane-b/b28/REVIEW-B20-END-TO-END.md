# Review: B20 end to end after B28 (adversarial, Dec 24)

Scope: B20 with its errata (1-8, 1b, 1c, 2b, 3b, 3c, 4b, 6b) applied, B28, B22, and Lane C's review (lane-c/b20-review/C-REVIEW-OF-B20-2026-12-23.md, which B28 does not mention).
Reviewer scripts are in /tmp/rev28 (not part of the repo). Labels: V = proved, C = checked numerically or cited, OPEN.

## Headline
- The conclusion survives at fixed K = 4, 8. Every repair below only shrinks g_K.
- But B28's inventory is too strong in three places:
  - the 2b radius 0.009 is wrong;
  - the outer-region BO of 1c is a sketch;
  - 4b covers only the potential part of ∂_C F.
- So the label "V given only 3c (V*)" is not honest yet.

## Normalization (V)
- From H = (g²/2)ΣE² + (2/g²)Σ(2 − tr U_p), I re-derived three things in rotation-vector links E(v) = exp(iv·σ/2):
  - the constant-mode Hamiltonian, −(g²/2)Δ_C + (1/2g²)Σ_{μ<ν}|C_μ×C_ν|² in P = 1 units, which becomes g^{2/3}h with h = −½Δ + ½Σ|x_μ×x_ν|²;
  - the nonconstant frequencies K·f(p);
  - the charged-constant zero-point 4·½|c| = 2|c|₂, which equals 2e(c/K) at leading order.
- All three are consistent with W, B_1 and the σ-bounds.
- Not rechecked here: that Dot's 0.128 is for this h. That stays C.

## 2b, chart uniqueness: HOLDS WITH FIX. It is V*, not V. The number 0.009 is wrong.
- The qualitative argument is fine at fixed K. The pieces are:
  - holonomies agree up to O(Kr);
  - log has inverse-Lipschitz constant 1.62 on |C_μ| ≤ π + 0.1 (geodesic non-convexity costs only O(δ²));
  - the global Stab bound modulo constants holds for every g;
  - the joint IFT then closes as r → 0.
- (a) The slab fails (new). B22 required the chart to cover |c_μ| ≤ π + 0.1. There, λ_FP = λ_Stab = 4 sin²((π − 0.1)/8) = 0.5509, and s_St = 4.001. The χ-only ball then needs r < 0.00857, so r = 0.009 FAILS (Arb, B28's own F_tot). At |c_μ| ≤ π it needs r < 0.009304.
- (b) δC is missing. Lane C already showed that 0.0100, and so 0.009, is only the χ-only ball. With C′ ≠ C, the Stab input gains ‖U_{C′} − U_C‖₂ ≈ √K|δC| ≈ 13r, so r ≲ 0.0015 at K = 4. The joint BCH remainder (the [C/K, δC/K] terms and the dexp block) is still not bounded. B28 does not address this.
- (c) K = 8 is never stated. The χ-only ball there is r < 0.00144 (0.00132 on the slab), and the joint ball is smaller. The certificates claim K = 8, so this radius is needed.
- (d) Minor: the Stab factors are rounded DOWN. They are 2.744 (not 2.7) and 3.8803 (not 3.88). This is harmless: r = 0.022 still closes (needs < 0.02302), and so does 0.009 at |c| ≤ π.
- Fix: write "r_K > 0, not evaluated" (≲ 0.001 at K = 4 once the joint remainder is bounded), and use one norm (ℓ²) throughout.
- Nothing downstream needs a numerical r: the tube radius is O_K(g^{1−η}), and K3.5 is O(r). So the radius change breaks no other step. The only other places the old radii appear are text: 0.0100 (B20 2b, BOARD l.4506) and 0.0132 (B20 body, BOARD l.4200). Both should be replaced.

## Erratum 8 (K3.4), submersion/coarea: HOLDS WITH FIX (V given 2b and the existence step)
- Yes, the argument needs G₀ to act freely and properly on the whole tube, and it does, on all of SU(2)^links:
  - g·U = U together with g(x₀) = 1 forces g ≡ 1 along a spanning tree;
  - G₀ is compact and acts by isometries.
- So T/G₀ is a smooth Riemannian manifold, π is a Riemannian submersion with no singular strata, and the coarea and horizontal-gradient steps are correct.
- The slice is transverse: a based χ with D_Uχ tangent to the slice forces the nonconstant part of χ to 0 (FP invertible), and then χ ≡ 0.
- The dimension count checks: 9 + (6K³ − 6) = 6K³ + 3 = dim T/G₀.
- SO(3) is handled by restricting to invariant functions, so no singular quotient is taken. That is correct.
- Fixes:
  1. The tube contains all 8 center images, so 𝒟 is a global slice only of the chart-0 part T₀, not of T.
  2. Injectivity rests on 2b's global uniqueness. Surjectivity (T_{2ε} ⊂ chart image, via a gauge-fixing step from small curvature to a Coulomb representative) is not written (Lane C (a)4). That step is V*.
  3. The Dirichlet boundary is π(∂T), not ∂𝒟.

## K3.5, Jacobian: HOLDS (V, qualitative)
- With erratum 8, J = vol(G₀-orbit)·√det G. This is smooth and positive on the chart closure, because the action is free and the slice transverse.
- That gives |log J(C,a) − log J(C,0)| = O_K(r) and C_K-bounded derivatives. No explicit constant is needed.

## 3b, tube IMS: HOLDS WITH FIX (V)
- The chain is right: IMS gives an error ≤ C_K g^{4η}·(potential); absorb it with T + (1 − δ)V ≥ (1 − δ)H; the outside part is ≥ 2g^{−2η}; then min-max plus Dirichlet monotonicity.
- No factor is lost at fixed K, but the stated rate g^{1/6} needs 4η − 2/3 ≥ 1/6, i.e. η ∈ [5/24, 1/3), not (1/6, 1/3). Lane C found this too.
- g_K is about 1e−8 at K = 4 because E_* = O(K⁴) ≈ 1828.

## 4b, moments: HOLDS for the potential part. The kinetic part is V*.
- The identity and the integration by parts are exact via the form domain (V′φ ∈ H¹₀). This also needs V′ := F − g^{−2}V_cl(C) − const, with V′ ≥ −Cg² from the J-transform.
- ∂_C F also has kinetic and frame parts, g²(∂_C G^{ij})∂_i∂_j and similar. These need ‖g²∇²φ‖ = O_K(1): H² regularity on a Dirichlet tube with corners, or a smooth fiber cutoff instead.
- ∂²P needs the resolvent version, not just the ground state. Lane C found both.
- 3c's "‖ξ∂_ξφ‖ = O(1) by 4b" does not follow from ‖|a|φ‖·‖∇φ‖. It does follow by pairing the eigen-equation with |ξ|²φ̄, which gives ‖|ξ|∇φ‖² = O(1). That is a one-line fix.

## 6b, K7 constants: HOLDS (V)
- Schur applies: R³_adj ⊗ R³_dir is absolutely irreducible under SO(3) × O_h. W is even and analytic on a compact near-valley chart.
- Restrict the chart to near-valley C, because the measured 1.44 and 22 come from far off-valley points. α_K = 0.233 at K = 4, not 0.27.
- K7's off-valley region is empty inside T_{2ε}. With the B_1 route, L_W is not needed.

## 1b, B_v certificate: HOLDS as computation (V). As a bound on the lattice slow operator, V*.
- I reran certify_bv_arb.py (n = 16, w = 0.1, κ = 0.3) for K = 4 and 8 in both modes: CERTIFIED, 0 failures. The K = 8 margins reproduce exactly: +0.00006 (KS), +0.00009 (transfer).
- Every decision is an Arb certain-comparison. min and max act only on exact (radius 0) endpoints. Box endpoints are balls and are used conservatively. The H bound and the endpoint-minimum of 4 sin² are correct.
- But B_v uses the continuum σ-bounds Σc and 2c_max. On the lattice these need K8's chord/curvature correction (V*).
- With K8's factor 0.95, κ drops to about 0.15, still > 0. Since 1c supersedes B_v in the outer region, B_v is no longer load-bearing.

## 1c, B_1 certificate: the certificate HOLDS (V). The outer-region BO it feeds is V*.
- I reran certify_b1_arb.py (κ = 0.5) for K = 4 and 8 in both modes: CERTIFIED. The margins reproduce: +0.00083, +0.00677, +0.00351, +0.00211.
- The k = 0 term is bounded monotonically at the lower corner. The small-c branch (factor 0.99, r0 < 0.1) is valid.
- B_1 is the exact lattice one-loop, so it needs no K8 correction. A float grid sanity check gives min B_1/c_max = 1.07 (K = 4) and 1.00 (K = 8). Small certified margins are expected, because the adaptive subdivision stops as soon as the margin is > 0.
- The reduction "L_outer ≥ B_1 − o(1)" puts the charged constants into the fiber. Their fiber gap is ≈ |c|, which falls to g^{1/6} at the inner/outer cut. K4, K5 and 4b were written for a uniform ω_min. The scalings work:
  - θ ~ K²ε/|c|²;
  - Temple error ~ g²/|c|²;
  - ‖∂P‖ ~ 1/|c|.
- But this version is not written. It is a missing V* item that B28 §3 does not list.

## K3.6, gluing: HOLDS WITH FIX (V given the items above)
- The slab bound B_1 ≥ 0.5(π − 0.1) = 1.52 ≫ g^{2/3} is certified on the extended cube.
- Define χ_j through Polyakov-loop traces (gauge invariant and smooth; sign of tr h_μ ↔ |c_μ| < π), so that the partition is well defined on chart overlaps.
- The symmetric-subspace min-max in e = 0 is correct.
- The chart must cover the slab, which brings back 2b(a).

## Overall label: NOT honest as stated
- An honest version: "V given the V* items 3c; 2b's joint (δC, χ) contraction with r_K unevaluated; the gauge-fixing existence T_{2ε} ⊂ chart; the outer-region charged-constant BO of 1c; 4b's kinetic/H² part; plus C: Dot's e₁ − e₀ > 0.128."
- All of these are standard and finite-dimensional, and none is likely to fail. The barrier certificates themselves are V (Arb, reproduced).
