# B11: Tomboulis's disputed step, stated exactly, and a one-sided version that suffices (Lane B, Dec 23)
Sources (C, read from the paper's own statements; arXiv 0707.2179, sections 3-5; Ito-Seiler arXiv 0803.3019, Problems 1-3).
"Claim 2.1(2)" is the board's label (M22). The paper has no item with that number. The step is (5.9) together with the
matching (3.24)/(4.19).

## 1. The structure, exactly
- Upper decimation (3.4): Z_{Λ^{(n-1)}}({c(n-1)}) <= F_0^U(n)^{|Λ^{(n)}|} Z_{Λ^{(n)}}({c^U(n,r)}), MK-type with 0 < r <= 1.
- Lower decimation (3.7): Z_{Λ^{(n)}}({c^L(n)}) <= Z_{Λ^{(n-1)}}, with c^L = c^6 and F^L = 1.
- Interpolation (3.12), (3.16): c̃(α) = (1-w(α))c^L + w(α)c^U and F̃_0 = (F_0^U)^{h_t(α)}, giving Z̃(α) increasing in α (III.3).
  The same holds for the symmetrized twisted Z^+ = (Z + Z^(-))/2 (4.17).
- Matching (3.24), (4.19): α_Z defined by Z̃(α_Z) = Z and α_+ by Z̃^+(α_+) = Z^+, for each (t, h).
- Disputed step (5.9) and Ito-Seiler Problems 1-2: choose t_m, t_m^+ so that the bulk factors agree,
  h(α_Z(t_m), t_m) = h(α_+(t_m^+), t_m^+). Then numerator and denominator carry the SAME bulk free energy and the ratio becomes a
  ratio at common coefficients. Existence of that common level is "not established" (Ito-Seiler 3.4), and the matching must
  hold to O(1/|Λ|), because any residual multiplies a bulk term ~|Λ|.
- Ratio representation (5.17)-(5.24): R := Z^(-)/Z = R̃(α*) with R̃(α) = Z^(-)(c̃(α))/Z(c̃(α)), which is decreasing in α
  (5.24). So R(c^U) <= R <= R(c^L) (5.22)-(5.23). α* is defined by the ratio and does not depend on h (V.2).

## 2. A one-sided version that suffices, and what it is equivalent to (V given III.3 and 5.24)
- Claim (OS): at every step there is a t (no cross-matching of t's) with α_+(t) >= α_Z(t).
- Sufficiency.
  - Z̃^+ is increasing in α, so α_+ >= α_Z gives Z^+ = Z̃^+(α_+) >= Z̃^+(α_Z).
  - Dividing by Z = Z̃(α_Z), where numerator and denominator now carry IDENTICAL coefficients and bulk factors (no matching
    error at all), gives (1 + R)/2 >= (1 + R̃(α_Z))/2, i.e. R >= R̃(α_Z).
  - Iterating over n steps: R_Λ >= R̃_n, the vortex ratio of an L₀ lattice with coefficients c̃_n between the c^L and c^U flows.
  - For SU(2) both flows go to strong coupling (c^U with r <= 1 by SS-flow; c^L = c^6 faster). So R̃_n -> 1 as n -> ∞, and
    ΔF(L = b^n L₀) -> 0. That is CONF.
  - (OS) removes Ito-Seiler Problems 1 and 2 entirely: there is no common t* and no O(1/|Λ|) bulk matching.
- Equivalence. By (5.24), R̃ is decreasing. Since R = R̃(α*), (OS) ⇔ R̃(α_Z) <= R ⇔ α_Z >= α*. So
      (OS)  ⇔  α_Z >= α* : the free-energy-matched interpolation is at least as ordered as the ratio-matched one,
  per step. Equivalently Z^(-) >= Z̃^(-)(α_Z): a LOWER bound on the twisted partition function at the coefficients where the
  untwisted one is exact.

## 3. Status of (OS)
- It is the right direction for available tools (it is expectation-level, unlike EC_0), but no tool gives it.
  - Bond moving gives an upper bound at α = 1 only. Jensen gives a lower bound at α = 0 only.
  - (OS) needs a lower bound on Z^(-) at the interior point α_Z, fixed by the untwisted free energy. Endpoint bounds plus the
    monotonicity of R̃ do not determine the sign of log R̃(α_Z) - log R (a counterexample function with the same endpoint data
    is trivial).
- It carries the nonabelian content, as it must.
  - For 4D U(1) in the Coulomb phase, or 3D Z2 above β_c, R -> 0 at large L.
  - If r < 1 is used to force c^U to strong coupling (Tomboulis's device, which Ito-Seiler note may stop c_j -> 0), R̃_n -> 1.
  - So (OS) must FAIL at some step for those theories. That is a genuine test of (OS), and it is why the original argument
    "seems to work for U(1)": the common-t* step hides exactly this failure.
  - (OS) for SU(2) is therefore a sharp nonabelian, expectation-level inequality. It is not the gap restated (it is about
    CONF, which says nothing about e = 0 decay; M22 scope).
- Next falsifiable step (for D6, which computes t* numerically):
  - compute α_Z (from the true free energy, e.g. the plaquette integral) and α* (from the true R, i.e. #318's Z(π)/Z(0))
    on the MK/decimation recursion at β = 1-2.5;
  - (OS) is refuted at a step if α_Z < α* beyond errors;
  - the U(1) and Z2-deconfined controls must show α_Z < α* somewhere if r < 1 is used.
- Proof attempt, smallest case (OPEN): (OS) at one step in d = 2, where decimation is exact (MK exact, c^U = c^L·correction).
  Check that it holds with equality, then perturb to d = 2 + ε-type anisotropic lattices. Not done.
