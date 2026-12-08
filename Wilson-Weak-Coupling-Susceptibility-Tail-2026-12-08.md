# A weak-coupling tail bound for Wilson vacuum mixing

2026-12-08. This sharpens [the earlier coupling-averaged estimate](Wilson-Averaged-Vacuum-Susceptibility-2026-12-08.md) for a single temporal-plaquette coupling repeated on every transfer step of the finite 4D SU(2) Wilson theory. The other couplings are held fixed. The bound is uniform in the spatial volume and those fixed couplings.

Let S(β) = ⟨b,(I−T|Q)⁻¹b⟩, with notation as in the earlier note. For every B > 0,

    ∫_B^∞ S(β) dβ ≤ [1 − I₂(B)/I₁(B)]/2 ≤ 3/(4B).

Consequently, for R_E = 1_(0,E](H),

    ∫_B^∞ ||R_E(β)b(β)||² dβ ≤ 3[1−exp(−aE)]/(4B) ≤ 3aE/(4B).

Unlike the previous estimate, this gives a vanishing bound even for the total susceptibility on the entire weak-coupling tail. It uses the SU(2) spectrum, not just the positivity and bounded score of an abstract transfer operator.

## Proof

Before gauge projection, write the unnormalized transfer as M [C_β ⊗ K] M, where M is multiplication by the spatial half-step Boltzmann factor and K is the product of the other positive temporal convolutions. The normalized-Haar convolution C_β on the varied link has kernel exp(β Tr(UV⁻¹)/2). On the spin-j sector its scalar eigenvalue is c_j(β) = 2I_(2j+1)(β)/β. Indeed, with class angle θ, Haar density (2/π) sin²θ and spin character sin((2j+1)θ)/sinθ, the Fourier scalar is [I_(2j)(β)−I_(2j+2)(β)]/(2j+1), giving the displayed formula by the [Bessel recurrence](https://dlmf.nist.gov/10.29).

For each integer ν≥1 the ratio r_ν(β)=I_(ν+1)(β)/I_ν(β) is increasing. The same recurrences yield r_ν′ = 1−r_ν²−(2ν+1)r_ν/β. The defining series gives r_ν′>0 near zero. At any first zero of r_ν′, differentiating the differential equation gives r_ν″=(2ν+1)r_ν/β²>0, which is incompatible with r_ν′ reaching zero from positive values. Since c_j/c_0 is the product of these positive increasing ratios for ν=1,…,2j (empty product for j=0), c_j′≥(c_0′/c_0)c_j. This gives C_β′≥r_1(β) C_β in quadratic-form order, using c_0′/c_0=r_1. Tensoring with K≥0, conjugating by M, and compressing to gauge-invariant functions all preserve the inequality. In particular the unnormalized physical transfer obeys A′≥r_1 A. This argument does not require the vacuum to live in any particular single-link spin sector.

Hellmann–Feynman then gives J=(log κ)′≥r_1. From the earlier identity J′=Var(s)+2S and J≤1, integrate on [B,L] and let L→∞ to get ∫_B^∞ S≤(1−r_1(B))/2. The nonnegative integrand justifies this limit. The result for R_E follows from the same spectral inequality as before.

For the elementary upper bound, r_1>0 makes r_1≥1−3/(2β) automatic for β≤3/2. For β>3/2 compare to f=1−3/(2β): at any crossing r_1=f the differential equation gives (r_1−f)′=3/(4β²)>0. It therefore cannot cross downward from its strictly larger value at β=3/2. This proves the 3/(4B) bound at every B. As a check, the fixed-order [large-argument expansion](https://dlmf.nist.gov/10.40) gives 1−r_1(B)=3/(2B)+O(B⁻²), agreeing with the leading coefficient of the upper bound. This does not claim that the actual susceptibility saturates it.

## What this does not establish

Averages over [B,2B] now give a mean susceptibility at most 3/(4B²), but the value at β=B itself can still be larger. The integration changes one link coupling on a fixed lattice, not the whole Wilson action along a continuum trajectory. To use this for the gap program we still need a cutoff- and volume-uniform estimate at the physical coupling, or direct control of the insertion between excited states. No four-dimensional continuum gap follows from this bound.
