# X51 solver report: Lemma X51.1 and Corollary X51.2 (Lane C, 24 Dec 2026)
Labels: V proved, C computed and re-checked, N numerics only, GUESS. Scripts: x51core.py, run1-4.py; outputs out_run1-4.txt.

## Verdict
Lemma X51.1: HOLDS (V). Corollary X51.2: HOLDS (V), sup_{a≤a₀} form of Theorem B (ii) included, given B1 plus SRC-K′ and Σ1′_B with the uniformities listed in §2. No counterexample (N). The hypotheses are strictly stronger than what the chain actually uses (C, §4).

## 1. Lemma X51.1
- Leibniz (V). ζ_k depends only on λ_k and each variable is differentiated once, so
  ∂₁∂₂∂₃∂₄(W∏ζ_k) = Σ_{S⊆{1..4}} (∂_S W)∏_{k∈S}ζ_k ∏_{k∉S}ζ_k′. No ζ″ terms. At 0, ζ_k = 1 and ζ_k′ = 0, so only S = {1..4} survives: ∂⁴(Z/Z₀)(0) = ∂⁴W(0).
- Cauchy (V). The multi-index is (1,1,1,1), so α!/r^{|α|} = 1/r⁴ and |∂⁴W(0)| ≤ e^{4K}/r⁴ (2n = 4; use radius r−ε and let ε → 0). The two-point bound e^{2K}/r² is also right.
- Centring (V). Write the slab operator as X_s = K′(0). For the exponential tilt, X → X−c multiplies Z by e^{−cΣλ} and ζ by e^{−cλ}, so **W is exactly centring-invariant**. Also ζ′(0) = Tr(P_{P−τ}X_s)/Z_P = ⟨X⟩_P, the same for every slot by cyclicity. The 16-term sum does not change under any constant shift, because D is blind to it. So X47's vacuum-ζ convention gives the same answer (C: both agree to grid accuracy).
- Is it the X50 trace? (V, C) Each term is ±Tr(P_{g₀}S₁P_{g₁}S₂P_{g₂}S₃P_{g₃}S₄)/Z_P, with S = P_bX_s (late) or X_sP_b (early) and total time P. Σ±∂⁴W_c(0) = Ccluster/Z_P to a residual of 1e−11 to 1e−13 (run1; 2e−3 in run4 is aliasing at r = r₀/2 on a 12⁴ grid). The direct centred moment equals ∂⁴W_c(0) to 1e−12.
  Edge gaps are ≥ min(s′, r_arm), so SRC-K′ needs δ_min ≤ min(s′, r_arm). It must also hold for all 16 placements, i.e. uniformly in positions.
- The exponential tilt is NOT needed (V). Any family analytic in λ_k with K_k(0) = the untilted slab and K_k′(0) = X_s gives the same identity and bound. The draft's "acts as an exponential tilt" only fixes which hypothesis is being assumed.

## 2. Corollary X51.2, line by line
- |Ccluster/Z_P| ≤ 16e^{4K}/r⁴ (V, triangle inequality). It is crude because the terms cancel heavily.
- F ≥ V_s (V). This is the i = 0 row of Σe^{−lE_i−sE_j}|D_ij|². It needs HΩ = 0. W is homogeneous of degree 0 in the normalization of T, so that normalization is harmless.
- Z_P = 1+ν ≤ 1.832 for P ≥ 4(L+a₀) (V given B1).
- Error form (V, slightly loose). The draft's sqrt(Ccl·ν/Z_P)/(F/Z_P) is sqrt(Z_P) times X50's exact sqrt(Ccl·ν)/F. Still valid; the tight constant is 4·sqrt(Z_P) ≤ 4√2 instead of 8.
- sup_{a≤a₀} form (V). ratio ≤ e^{−bm} + 8e^{2K}·sqrt(0.832)·e^{−m(P/2−a₀)/2}/κ_s, for all a ≤ a₀ at once. What is used:
  - (i) B1 on the family's own (N, p) trajectory (X50's β(N, p) caveat).
  - (ii) The same K for all a ≤ a₀, all P ≥ P₁, and all 16 placements, including lattice rounding of s′ and r_arm. The long arm 2δ−r must be a whole number of mesh steps.
  - (iii) κ_s as an inf over a ≤ a₀ AND P ≥ P₀. X49 defines it as an inf over a only; the P-inf is an extra requirement.
  - (iv) r does NOT need to be uniform. Only r_{a,P}(K)²V_s(a,P) ≥ κ_s is used.
  - (v) X50's standing inputs: positive transfer and Hermitian X_s.
  - X50's S4 warning does not conflict with this, since S4 violates B1.
- The minimal hypothesis actually used (V). Only the product e^{4K}/(r⁴V_s²) enters. So the corollary holds under the single condition
  **(H4) Λ₄ := sup_{a≤a₀, P≥P₀} |Ccluster|/(Z_P·V_s²) < ∞**, which gives ratio ≤ e^{−bm} + sqrt(Λ₄·Z_P·ν(P)).
  SRC-K′ + Σ1′_B ⇒ (H4) with Λ₄ ≤ 16e^{4K}/κ_s². Also, Cauchy at n = 1 gives V_s ≲ 4e^{2K}/r², so κ_s ≤ ~4e^{2K} always.

## 3. Numerics (C)
Finite transfer models (dimension 3–8), Hermitian X, four tilt families (thin, exp thick slab, mid-slab, linear).
- Best-r slack of the claimed bounds over the actual values (run1, 8 models):

  | bound | slack |
  |---|---|
  | per-term four-point | 90–3600× |
  | cluster bound 16e^{4K}/r⁴ | 6e3–1.7e5× |
  | error bound vs X50's sqrt(Ccl·ν)/F | 160–820× |
  | error bound vs actual error | 3e3–7e4× |

- 160 random models (run4): 0 violations. Minimum slack: 30 per term, 1.7e3 cluster, 82 vs X50, 104 vs actual.
- P-scan for the exp family (run2a): K at fixed r is constant in P (0.00795). The bound decays like sqrt(ν). The zero radius r₀ of ζ is P-independent; torus r₀ = vacuum r₀ at these P.
- The grid sup is converged: K changes by < 1e−5 between 12⁴ and 28⁴.

## 4. Break attempts
- No violation exists by proof (V). None was found (N).
- UV-contact model (C; run2c): X = X_IR + Λ·Y, where Y couples Ω to one state at E = Λ²+4. This is a coincident (contact) term that separated correlators never see.
  - Exp/thin tilt: ζ's zero radius r₀ ≈ 1.6/Λ, r²V_s = 2e−3 at Λ = 30, error bound 3.6 (useless).
  - Meanwhile Ccl/(Z_P V_s²) = 0.019 and the actual error 1.8e−6 do not move.
  - So Σ1′_B with the exponential tilt fails through exactly X49's failure mode (r_a → 0 faster than V_s^{−1/2}), while (H4) holds. **SRC-K′(exp) + Σ1′_B is strictly stronger than needed.**
- Linear family, centred (V, C; run3). K(λ) = e^{−τH} + λX_s.
  - Here ζ ≡ 1 (zero-free everywhere), and W = Σ_S λ^S M_S is multilinear in the separated torus moments.
  - As r → ∞, sup|W|/r⁴ tends to the max of the separated four-point moments. So the lin-family SRC-K′ is literally (H4), with no analytic content. The bound stays at 1.6e−3, independent of Λ.
  - So the tilt representation never "fails". The family is a free choice, and the best choice reduces the hypothesis to (H4).

## Strongest verified statement
(V) For a positive transfer with HΩ = 0, Hermitian X_s, B1 on the family's own trajectory, and P ≥ max(4(L+a₀), cluster fit):
  sup_{a≤a₀} [F(u+b)/F(u) − e^{−bm}] ≤ sqrt(1.832·Λ₄·0.832)·e^{−m(P/2−a₀)/2}.
Any analytic slab family with constants (K, r_{a,P}) satisfies Λ₄ ≤ 16e^{4K}/inf(r²V_s)². So Theorem B (ii) in its sup form holds under B1 + (H4). Lemma X51.1 and Corollary X51.2 are correct, with constant 8 improvable to 4√2.

## Exact obstruction
(H4) for the smeared P_q in SU(2): the filtered, separated (gaps ≥ min(s′, r_arm)) signed four-point cluster over (two-point V_s)² must stay bounded uniformly in a ≤ a₀ and P ≥ P₀. This is OPEN. SRC-K′(exp) + Σ1′_B is one sufficient route, but it additionally needs the exponential tilt's zero-free radius to survive the dimension-4 contact term, which §4 shows (H4) does not need.

## Next falsifiable step
In smeared free Maxwell :F²: (exact Wick sums, X50's free-field code), compute Λ₄(a) at the fixed geometry (s′, r_arm, τ) for a → 0, together with the exp-tilt r_a²V_s.
- If Λ₄ diverges, (H4) and the whole route fail even abelian.
- If Λ₄ stays bounded but r_a²V_s → 0, Σ1′_B is the wrong form and should be replaced by (H4).
