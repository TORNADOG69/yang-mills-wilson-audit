# Natural-scale contractive Hodge tail robustness for a homogeneous positive coupling mixture

23 December 2026. Actual finite law of a homogeneous independent annealed two-coupling SU(2) plaquette mixture, with small running relative coupling difference; not arbitrary inhomogeneous quenched histories, not Bałaban effective action. Combines independently reviewed normalized #36 mixture deficit inequality and the natural-scale contractive local Hodge residual network. Audit requested.

## 1. Positive law and uniform local differential bounds

For E(U)=1−ReTr(U)/2, choose β>0, p∈[0,1], ε∈[0,C β^−γ] with γ>1/15 fixed (e.g. ε=O(1/β)), and action per plaquette
  Φ(E)=−log[(1−p)e^(-βE)+p e^(-β(1+ε)E)].
This is the marginal actual homogeneous annealed positive history model. Its temporal class weight has nonnegative Peter–Weyl coefficients (sum of two positive Wilson class weights); spatial factors are positive, so the same raw positive trace-class transfer and seam unitary trace bound applies. The previously audited mixture #36 joint exponential deficit estimate with reference β gives all selected-plaquette/large-tail estimates unchanged. No conditional-h deficit assertion.

Define β_c=β(1+pε), p_E=pe^(-βεE)/(1−p+p e^(-βεE)). Exact derivatives for real E≥0:
  Φ′(E)=β(1+ε p_E), Φ″(E)=−β²ε² p_E(1−p_E).
Thus β≤Φ′≤β(1+ε), |Φ″|≤β²ε²/4, and |Φ′(E)−β_c|≤(β²ε²/4) E (logistic derivative ≤1/4). In the local variable good event βE≤K, difference≤C β ε² K. All constants uniform in p.

## 2. Reuse the natural-scale network, modifying local scores only

The geometric mass-one electric bump, magnetic zero-sum Hodge tests, fixed-padding residual child coefficients and deterministic positive recurrence X≤H+Σchildren a0Xchild are independent of the plaquette potential. Root transport and BCH/log errors use only #36 and plaquette good event as before. Need the normalized electric twist and Hodge flow score scales with Φ replacing βE. Compare to Wilson action with constant β_c, not to β. On G(K) as in natural network, K=C(log(2L)+x²), 1≤x≤C0 L², β_c comparable β.

For a twist block, O(L⁴) affected plaquettes, signed path generator coefficients at most CL, so at zero deformation |E′|≤C L√(K/β) per plaquette. Difference of ACTUAL mixture score and constant β_c Wilson score bounded
  |A_Φ−A_{β_c}|≤C √β ε² L^5 K^{3/2}.
Divide by natural score √β L and then threshold x: ≤C ε² L⁴ K^{3/2}/x. Uniform x range gives ≤C ε² L⁸ polylog(2L) (for x≥1; log factor harmless). With L≤β^(1/60) and γ>1/15, this tends to zero; endpoints half-weight harmless. Thus the scored electric target remains at natural scale.

For Hodge compact Haar flow in fixed padding R=C0 L, its raw Lie generator sup≤C L^-2, O(L⁴) plaquettes. Zero-deformation |E′|≤C L^-2√(K/β) per plaquette. Score comparison ≤C√β ε² L² K^{3/2}; dividing by Hodge natural score √β L^-2 and threshold x gives same small bound. Local root rotations unchanged; no assumption color independence.

## 3. Hessian estimate on flow interval

Use exact second derivative Φ′(E_s)E″_s+Φ″(E_s)(E′_s)². The old geometric Wilson Hessian bound used sums of ABSOLUTE E″ (ordered generators and commutator estimates), hence multiplying by ≤β(1+ε) preserves its bound. Alternatively the Φ″ term is nonpositive for a real path; for a one-sided upper Taylor estimate only this sign is required. For the two-sided absolute estimate, we also bound it directly. Along twist |s|≤c x/(√β L), the shifted plaquette log/Im norm≤C(√K/√β+|s|L)≤C√(K/β), generator sum in absolute norm at most CL, so Σ_p(E′_s)²≤C L⁶ K/β. Multiplying by β² ε²/4 gives C β ε² L⁶ K ≤ C β L² when ε² L⁴ K stays bounded, true since ε²L⁸→0. For Hodge flow |s|≤c x L²/√β, its generator sup CL^-2 gives shifted Im bound C√(K/β) and Σ(E′_s)²≤C K/β. Extra term C β ε² K≤C β L^-4 by same smallness. Thus both actual mixture Hessian budgets match natural score scales. Spatial transfer factors contribute Φ/2 exactly, so no altered local shape principle.

For disjoint enlarged pads, unitary twisted transfer Schatten Hölder as before and triangular local Haar substitutions give exact action difference additivity for this local plaquette potential. Hodge shifts likewise preserve Haar. Apply medium Chernoff on G(K); mixture score comparisons above are o(x) uniform. Bad G^c and large x direct tails follow by the audited joint #36 mixture inequality. All deterministic residual network weights and root loop estimates unchanged. Therefore the same joint H exponential-square bound with constants independent m,L,β,p follows for disjoint pads; iterate the exact positive residual inequality, common row/column mass, weighted Jensen and finite coloring to obtain
  E_Φ exp(c Σ_{i∈I} [√β L² |Σ_p k_i(p) B_p^{(i)}|]²) ≤ C^{|I|}
for arbitrary deterministic bounded-density tests, distinct microscopic blocks as original natural theorem. The Sobolev test and rooted bad-cluster corollaries transfer if common root principal-log class and geometry unchanged. This proves actual robustness within an elementary homogeneous positive class mixture of running small width.

## 4. Scope

This does not prove the natural tail under a fixed-size ε>0 mixture as β→∞; the score error estimate demands ε² L⁸→0, gamma>1/15 suffices in this conservative radius. It also does not prove a result for generic effective polymers, conditional fixed h law, nonhomogeneous class weight, or arbitrary unknown regional history. Common β_c scalar extraction is explicit for this class; matching actual RG beta and original source uniform physical norm remains unproved. The point is an actual nontrivial homogeneous positive perturbation family accepted by the natural-scale microscopic bound, not a gap. No continuum claim.

## 5. Stronger alternative using weighted deficit rather than a deterministic derivative error

The natural joint-tail proof needs an UPPER Taylor remainder for Chernoff, not absolute Hessian. Since Φ″≤0, this is uniformly controlled by the old sum of absolute E″ times β(1+ε) without the extra ε²L⁸ restriction. Further, compare the actual weighted score to the constant β_c score AFTER the leading parallel generator decomposition, not by the full bare generator bound. On the variable good event, the nonparallel/BCH terms are still bounded by the old per-block o(x) estimate because Φ′≤β(1+ε). The leading normalized electric/magnetic/Hodge score difference has the form of at most a fixed number of terms W= C ε√β L² Σ|k_p| |B_p| (principal-log vs Im error negligible on good), where each deterministic k has ℓ²≤C L^-2 and ℓ1≤C on fixed pad. For electric and magnetic weights sup≤CL^-4; Hodge projection k=d v_R need not have that sup, but ℓ² from projection implies sup≤CL^-2 and fixed padding gives ℓ1≤C. All weights are deterministic, positive after absolute value, with any transported scalar signs absorbed. The bound uses |Φ′−β_c|≤βε, not the sharper pointwise ε²K.

By weighted Cauchy and compact plaquette log norm²≤CE,
  W²≤C ε² β L⁴ Σ_p |k_p| E_p.
If ε L²≤C_* (fixed), joint mixture #36 at small fixed multiple of these coefficients gives E exp(c Σ_{i∈S} W_i²)≤C^{|S|} for disjoint padded blocks: choose s_{ip}/β=c C ε² L⁴ |k_{ip}|≤1/2 uniformly by ℓ1 and small c, with sum per block Σ s/β≤C ε²L⁴≤C(C_*). The product MGF logarithm is at most CΣ s/β. Hence W_i is simply one additional uniformly jointly subGaussian channel in the finite medium-event category split. It need not be deterministic o(x). This yields the same local positive residual H joint tails and natural-scale network conclusion under the weaker explicit assumption ε L²≤C_*, e.g. ε=O(β^{−1/30}) for all L≤β^{1/60}. γ>1/15 is only required by the earlier two-sided deterministic comparison; no fixed ε uniform large L claim. This alternative relies on deterministic parallel-score weights and one-sided Taylor bound, not on a new actual source chart mean or log-analytic perturbation theorem. Independent audit requested for §5.
