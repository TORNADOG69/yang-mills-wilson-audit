# Exact first spatial variation of the vacuum-mixing channel of the Wilson transfer

**Proved, finite lattice.** This upgrades the connected-rotor first variation in [PR #1](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/1) to the exact, discrete-time, gauge-invariant SU(2) Wilson transfer, with overlapping spatial plaquettes. It is a statement about a derivative at zero spatial coupling, not a weak-coupling isotropic estimate.

Fix a finite periodic spatial cubic lattice of side at least three and common temporal coupling β>0. Write P_p(U)=Tr(U_p)/2 for each spatial face, V=Σ_p P_p, K for the product of normalized central temporal convolutions, M_γ=exp(γV/2), A_γ=M_γ K M_γ, κ_γ its top eigenvalue, T_γ=A_γ/κ_γ, and Ω_γ its positive unit vacuum. Work on gauge-invariant Haar L². Give the temporal factors independent local couplings for differentiation only, holding γ fixed, and set B_e(γ)=∂_e T_γ evaluated at the common temporal β. The corresponding centered plaquette deficit insertion has the opposite sign. Use
```
q = I_2(β)/I_1(β),   λ = q^4,   d = ∂_β log q,
V_e = Σ_{p containing e} P_p.
```

## The mixed first derivative

For fixed β and lattice, in L² norm,
```
B_e(γ) Ω_γ = γ [λ d/(1−λ)] V_e + O(γ²).
```
Thus the mixing vector in the [vacuum-mixing obstruction](Wilson-Vacuum-Mixing-Obstruction-2026-12-08.md) has an exact first variation, including its discrete-time factor. In particular this coefficient is nonzero on any link on the cubic lattice.

**Proof.** At γ=0, Ω=1 and κ=1; the constant eigenspace is simple with a gap at fixed β and lattice (compact strictly positive transfer). The multipliers and derivatives depend analytically in operator norm near zero, so isolated-eigenvalue perturbation applies. All spatial faces satisfy K P_p=λ P_p: each of their four distinct links carries one fundamental matrix coefficient. Their mean is zero. Distinct faces are orthogonal by integration over a link present in one but not the other, even if they share an edge. Also ||P_p||²=1/4 by character orthogonality, since the face product is Haar when the other three links are held fixed and the fourth is averaged.

Differentiating the eigenvector equation with respect to γ at zero gives κ̇=0 and
```
(1−K) Ω̇ = (V K + K V) 1 / 2 = (1+λ)V/2,
Ω̇ = (1+λ)V/[2(1−λ)],     (d/dγ)(M_γ Ω_γ)|_0 = V/(1−λ).
```
Since K'_e=∂_e K annihilates 1, differentiating the vacuum response of the unnormalized local insertion M_γ K'_e M_γ at γ=0 gives K'_e V/(1−λ). Its vacuum expectation has no constant or linear term: it is ⟨M_γ Ω_γ,K'_e M_γ Ω_γ⟩, quadratic in M_γ Ω_γ−1. Thus Perron subtraction cannot alter the first derivative. Finally K'_e P_p=λ d P_p if e is on p, and zero otherwise. This proves the formula without an isolated-face approximation or spin truncation. The same argument gives the second-order **scalar** coefficient
```
∂_e log κ_γ = γ² λ d ||V_e||²/(1−λ)² + O(γ³).
```
This latter expansion is for the scalar local coupling derivative, not for the second-order mixing vector.

## Spatial averaging and local magnetic matching

For a real finite link weighting w_e define b_p=Σ_{e in p} w_e and B_w=Σ_e w_e B_e. Orthogonality gives the exact first-variation norm
```
|| (d/dγ)(B_w Ω_γ)|_0 || = [λ d/(2(1−λ))] (Σ_p b_p²)^(1/2).
```
For equal nonnegative weights on any M distinct links, Σ_p b_p=4, there are at most 4M nonzero b_p, and max b_p≤4/M. Hence the norm is between λd/[(1−λ)√M] and 2λd/[(1−λ)√M]. This is a genuine overlapping-face calculation, but only for the first variation, with no M-uniform Taylor remainder claimed.

Give each spatial face an independent γ_p in the multipliers, and write C_p(γ)=∂_{γ_p}T_γ at the common γ. At zero, C_p(0)1=(1+λ)P_p/2, because its vacuum expectation is zero. The local face combination
```
B_w(γ) − γ [2λ d/(1−λ²)] Σ_p b_p C_p(γ)
```
therefore has an O(γ²) mixed vacuum vector at fixed β and finite volume. This uses only incident faces and identifies precisely the coefficient to test at second order. It does not give a bound on the original unmatched insertion or any compression to a physical energy band at γ=β.

[DLMF fixed-order Bessel expansions](https://dlmf.nist.gov/10.40) give q=1−3/(2β)+O(β⁻²) and d=3/(2β²)+O(β⁻³), so βλd/(1−λ)→1/4. This takes β to infinity **after** computing the derivative at γ=0; it controls no simultaneous β, γ or volume limit. For the physical transfer construction see [Lüscher (1977)](https://doi.org/10.1007/BF01614090).

The accompanying checker verifies overlapping fundamental face Haar moments exactly, tests the independent mixed-response algebra on a finite discrete gauge toy, and checks incidence bounds. The next unresolved estimate is the size and locality of the second-order crossing-face mixing after the magnetic matching, with control of the Taylor remainder as spatial coupling increases. The isotropic continuum mass gap is not established.
