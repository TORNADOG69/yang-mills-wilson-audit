# Coupling-averaged control of temporal-plaquette vacuum mixing

2026-12-08. Follow-up to [the vacuum-mixing obstruction](Wilson-Vacuum-Mixing-Obstruction-2026-12-08.md), in the same finite periodic 4D SU(2) Wilson theory. This is an exact integral estimate, not a pointwise estimate at the physical coupling.

**Result.** Keep every coupling fixed except the temporal plaquette coupling β on one spatial link, repeated on every transfer step. Write T for the vacuum-normalized transfer, Φ for its normalized vacuum, H = −log(T)/a and b = (∂βT)Φ. Let Q project off Φ. Then for any interval [β₁,β₂] of positive couplings,

    ∫[β₁,β₂] ⟨b,(I−T|Q)⁻¹ b⟩ dβ ≤ 1.
    ∫[β₁,β₂] ||1_(0,E](H) b||² dβ ≤ 1−exp(−aE).

The constants are independent of the spatial volume and all fixed couplings. In the second line, the nonzero energies and spectral projector are evaluated at the running β. In particular, at fixed physical E the integral is at most aE. This does not say that the mixing vanishes: the earlier note proves it is nonzero at every strictly positive set of couplings in its setting.

**Proof.** Use the unnormalized transfer A(β) on the gauge-invariant subspace. In temporal gauge its product kernel has β dependence exp(β s), with s = Tr(U_e V_e⁻¹)/2 in [−1,1]. Any conventional β-dependent scalar factor can be removed first: it cancels in A/κ. Here κ is the top eigenvalue of A. Compactness, the strictly positive kernel, and positivity of the convolution spectrum give a simple isolated κ, a strictly positive Φ and 0 ≤ T|Q < I in norm at each fixed finite lattice and coupling. These are the same transfer properties as in the preceding note; see also [Lüscher's transfer-matrix construction](https://bib-pubdb1.desy.de/record/396349). The compact kernel is twice differentiable in operator norm (s is bounded). Take a real normalized differentiable Φ locally with ⟨Φ,Φ′⟩=0.

Define J = (log κ)′. The density Φ(U)A(U,V)Φ(V)/κ relative to product Haar is a probability measure μ; using this kernel on gauge-invariant functions does not require assigning s to a gauge orbit. Hellmann–Feynman gives J = Eμ[s], and ⟨Φ,A″Φ⟩/κ = Eμ[s²]. Differentiate TΦ=Φ to get Φ′ = (I−T|Q)⁻¹ b. Differentiating κ′ = ⟨Φ,A′Φ⟩ again and using A′Φ/κ = JΦ + b yields the exact identity

    J′ = Var_μ(s) + 2 ⟨b,(I−T|Q)⁻¹ b⟩.

Both terms are nonnegative. Integration bounds the susceptibility integral by (J(β₂)−J(β₁))/2 ≤ 1, since −1 ≤ J ≤ 1. The spectral theorem gives ||1_(0,E](H)b||² ≤ (1−exp(−aE))⟨b,(I−T|Q)⁻¹ b⟩. Combining proves the two claims. Equivalently the susceptibility is the sum over k≥0 of ⟨b,T^k b⟩; the integrated bound controls the total over time, not just k=0.

**Check.** For the two-state test matrix A = [[exp(β),1],[1,1]], the two eigenvalues are (exp(β)+1 ± sqrt((exp(β)−1)²+4))/2. At β=0.7 the identity gives J′ = 0.520579969; a centered difference of J at β±0.001 gives 0.520579736. This checks the sign and factor of two only; the Wilson estimate is the analytic argument above.

**Remaining issue.** The integral changes one repeated plaquette coupling, not all couplings along a uniform Wilson trajectory. It permits concentration near the physical value. For a fixed E and δ>0 the measure of couplings with low-energy mixing norm at least δ is at most (1−exp(−aE))/δ², but the physical coupling could lie in that set. A volume- and cutoff-uniform pointwise susceptibility estimate there, or a bound on the compression of the insertion to the excited sector, remains open. Neither existence of a continuum gap nor its value follows.
