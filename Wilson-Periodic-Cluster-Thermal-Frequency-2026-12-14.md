# Fixed-cluster control directly in the periodic Wilson trace

14 December 2026. A finite-temperature counterpart of [#108](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/108) that avoids replacing a periodic trace by a vacuum matrix element. It applies to bounded spatial-slice multiplication observables. It does not establish the physical shear bound in [#64](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/64/files).

## Statement

Let P=Na with N≥4 be the time period, μ_P the spatial-slice marginal under the periodic SU(2) Wilson law, and X,Y,W adjacent slices away from the temporal-gauge seam. Take S as in #108 (all four edges of an elementary spatial plaquette are allowed), m=|S|, Z=Y outside S and P_S=E_(μ_P)(·|Z). Let F be a real bounded gauge-invariant function of a single spatial slice, C_F(t)=E_P[F(X_0) F(X_t)] at lattice times, and D_F=E_P[|F(Y)|² 1_bad(Z)], using the good exterior from #108. Then for β≥1,

    ||(I−P_S)F||²_(μ_P) ≤ C_S β^(3m) exp(γ_S β) [C_F(0)−C_F(a)] + D_F.

Here γ_S is the exponent from #108, independent of the volume or period. The inequality is exact as a bound with the stated constant and retains the bad-exterior term explicitly. It assumes no thermal vacuum dominance and no finite-volume spectral gap.

## Why the lower bound survives the periodic closure

Fix temporal gauge except at the seam; the remaining gauge integral gives the physical gauge projection in the periodic trace. The conditional law of the middle spatial slice Y, once X and W are fixed away from the seam, is determined by the two adjacent kernels K(X,Y)K(Y,W). This follows by canceling all other factors in the periodic path weight, including any dependence on the seam. The same holds conditional on the exterior Z. The common-reference comparison in #108 gave a single measure ν_Z on the product chord balls, depending on Z only, and

    Law(Y_S | X,W,Z) ≥ p_β ν_Z,   p_β=c_S β^(−3m) exp(−γ_S β),

at every good Z, uniformly in both neighbors. Integration over the actual periodic conditional law of W given X,Z leaves exactly the same lower bound for Law(Y_S|X,Z). No conditional factorization of the marginal (X,Y) and no comparison of normalizing partition functions is used. The dominated measure yields forward Dobrushin coefficient ≤1−p_β. For the composed Y_S→X→Y_S conditional chain the reverse coefficient is at most one. The composed operator on the conditional Y_S marginal is nonnegative self-adjoint (a conditional expectation followed by its adjoint); the bounded positive finite-lattice kernel and the oscillation argument of #103 give mean-zero norm ≤1−p_β. Hence p_β E_P[1_good Var(F(Y)|Z)] ≤ E_P Var(F(Y)|X,Z). The last expression is bounded by E_P|F(Y)−F(X)|²=2[C_F(0)−C_F(a)], since F(X) is an allowed predictor and the identical marginals for the gauge-invariant observable follow from periodic time translation. The bad part of the variance is at most D_F. This is the displayed bound.

## What low thermal transition frequencies would give

Let H be the finite spatial gauge-invariant Hamiltonian with any fixed common energy shift, F_{ij} its spatial multiplication matrix elements, and Z_P=Tr(exp(−P H)). The physical thermal norm is C_F(0). A pair E_i≤E_j with δ=E_j−E_i>0 contributes the following to C_F(0)−C_F(a), pairing its two orientations:

    Z_P^(-1) exp(−P E_i) |F_{ij}|² (1−exp(−aδ))(1−exp(−(P−a)δ)).

The same pair contributes Z_P^(-1) exp(−P E_i)|F_{ij}|²(1+exp(−Pδ)) to C_F(0). Equal-energy terms give no increment. Thus if W_{>E} denotes the contribution to C_F(0) from |E_j−E_i|>E, the increment is at most aE·min(1,(P−a)E) C_F(0)+W_{>E}. For the full spatial plaquette on the stated scaling trajectory, the ratio of the deletion error squared to C_F(0)>0 tends to zero if β^(3m)exp(γ_Sβ) W_{>E}/C_F(0)→0 and D_F/C_F(0)→0 for some fixed E. This is a sufficient criterion, not an estimate on either ratio. In particular E_j−E_i is an energy difference sampled in the thermal trace, not an energy above the vacuum. Filtering a general operator by these differences does not preserve the spatial multiplication property, so we do not use such a filter to manufacture an eligible F.

## Scope

This removes the vacuum-limit assumption from the local deletion inequality. It leaves both the thermal high-frequency and bad-exterior ratios to control for actual insertions. The physical #64 shear uses prescribed lattice words and separated smears, not a generic equal-time spatial F; transferring this comparison to those words and bounding their normalized long-time decay are separate requirements. No spectral threshold or mass gap is claimed.
