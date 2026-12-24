# Neutral projected physical-block information–score interface and hidden-suffix caution
2026-12-24. Conditional identity/estimate; no new uniform physical mixing. Actual Wilson positive neutral kernel K_m^0 and t=2ma as in neutral spin-guard note; J(x,z)=K_m^0(x,z)^2/Z0(t), μ(x)=K_{2m}^0(x,x)/Z0(t). No vacuum wave function. Projected seam average halves represented by independently summed center signs, hence conditional on antipodal z the two half interiors and seam signs are iid by symmetry. X10 §7 local score identity survives neutral projection: one endpoint link quaternion generator D_e has first temporal plaquette score J_e=β D_e(w_temp sign). D_e²(w_p sign)=−w_p sign, deterministic endpoint spatial half-weight cancels in normalized conditional midpoint amplitude. With a_e(x,z)=E[J_e|half bridge x,z],
 D_e log ρ_x(z)=2[a_e(x,z)−E_{Z|x}a_e(x,Z)],
 E_μ I_e≤1.5β, I_e(x)=Var_{Z|x} a_e(x,Z).
The latter follows exactly from Haar integration by parts in the positive projected thermal mixture, now with signed plaquette energies inside the expectation bounded by 1. It is a crude local mean bound, NOT small with physical time.

## Physical-block chain-rule caution
Partition near cut into disjoint fixed physical blocks, total O(P³), no a^-3 block count. Chain rule I(X;Z)=Σ_B I(X_B;Z|X_<B). Let Y=(prefix,block), ρ_Y(z)=E_μ[ρ_X(z)|Y]. Even when coordinates are raw Haar links, differentiation of normalized marginal yields exact
 D_B log ρ_Y(z)= E_J[D_B log ρ_X(z)+D_B log μ(X)|Y,z] − E_μ[D_B log μ(X)|Y].
Thus cannot simply apply Jensen to full-row midpoint score to bound the chain-rule block conditional score: hidden suffix's marginal score creates an extra term. This is a specific obstruction to a tempting use of microscopic score budget as physical-block MI bound.

## A conditional alternate route with complement conditioning
For full near-cut marginal μ assume an independently justified approximate tensorization of entropy across the physical blocks:
 Ent_μ(f)≤C_AT Σ_B E_μ Ent_{μ_B(.|X_-B)}(f) for nonnegative f.
Assume each conditional μ_B has LSI with constant C_B in convention Ent(v²)≤2 C_B E||∇_B v||², uniformly on needed complements or a controlled averaged variant. These are nontrivial near-cut thermal-law hypotheses, not the transfer gap assumed. Apply entropy factorization to density f_z(x)=ρ_x(z)/μ(z) and integrate μ(z): exact
 I_J(X;Z)≤C_AT Σ_B I_J(X_B;Z|X_-B).
For each term use conditional LSI on density ρ_x(z)/E_{μ_B(.|complement)}ρ_x(z); denominator independent of x_B so derivative exactly full-row score. LSI density form gives
 I_J(X_B;Z|X_-B) ≤ (C_B/2) E_J||∇_B logρ_X(Z)||²
 =2 C_B E_μ Σ_{e∈B, generators} I_e(X).
Combining with projected Gram information bound,
 1−purity_0 ≤ 2 I_J ≤4 C_AT Σ_B C_B E_μ Σ_e I_e.
Thus if actual block-weighted time-smoothed midpoint-score budgets are exponentially small on physical rows (after accounting C_AT, C_B and O(P³) blocks), neutral purity follows. This targets conditional local response to a far cut, not a whole-source spectral gap, and explicitly avoids hidden suffix. It is not presently established: raw score upper 1.5β per generator gives divergent fine-volume sums; physical-block LSI, entropy factorization and time-smoothed score decay require proof. In particular no global near-cut dynamics gap or uniform decay assumed as established. Distinguish this conditional bridge from merely invoking a global Poincaré gap. No continuum claim.

Independent audit PASS within finite-cutoff/conditional scope. No continuum proof.

Independent audit PASS score/reversal/Haar identities, hidden-suffix correction and conditional entropy factorization + LSI inequalities only under explicit inputs. Actual physical conditional LSI, AT and time-decaying score sums OPEN.

