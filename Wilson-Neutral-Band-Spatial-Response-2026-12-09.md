# Spatial-action expansion in the first neutral Wilson band

Fix a periodic cubic spatial box with all sides at least five. All temporal couplings have the common value β>0. Differentiate only the one at e, denoting this derivative by ∂ₑ. Set q=I₂(β)/I₁(β), d=∂β log q and k=q⁴. On physical slice functions take A=MKM with trivial-character-normalized temporal convolutions, V=Σₚ sₚ summed once per elementary spatial plaquette, sₚ=Re Tr(Uₚ)/2 and M=exp(γV/2). The spatial coupling is γ. Additive constants in the spatial action have no effect on T=A/κ or the local temporal score c=∂ₑ log κ. Let Φ be the unit positive vacuum, B=∂ₑT and h=(BΦ)/Φ. Multiplication by h is the conditional mean form isolated in the [centered-link bound](Wilson-Centered-Link-Norm-2026-12-09.md).

For fixed box and β, let Pγ be the spectral projection of T onto the **whole cluster** continuing its first excited eigenvalue at γ=0. The following small-γ identities hold in the original physical slice space:

    h = γ [k d/(1−k)] Σ_{p containing e} sₚ + O(γ²) in the uniform norm,
    ‖BΦ‖ = |γ| k d/(1−k) + O(γ²),
    ‖Pγ h Pγ‖ = O(γ²) for the multiplication operator,
    c = γ² k d/(1−k)² + O(γ⁴).

All remainder constants and cluster neighborhoods can depend on β and the box. In fact the fourth-order remainder for c *cannot* be uniform in β even on one fixed box. For all sufficiently large β there exists 0<ξ<12/√β with

    ∂γ⁴ c(ξ,β) ≤ −β/288.

The threshold on β is independent of the box. This is a test of expansion around vanishing spatial action, with the temporal coupling retained exactly. It gives neither control at isotropic γ=β nor a continuum energy gap.

## One vacuum derivative

At γ=0 the transfer is K, its top eigenvalue is 1 and Φ=1. Each sₚ has mean zero, squared norm 1/4 and eigenvalue k. The norm follows because a plaquette holonomy is Haar under product Haar, and the fundamental character has norm one. Distinct elementary faces are orthogonal by integration over an edge used by just one face. Differentiating in γ gives Ȧ=(VK+KV)/2, κ̇=0, and

    Φ̇ = (1+k)V/[2(1−k)],       (MΦ)̇ = V/(1−k).

These follow by applying (I−K) to the differentiated normalized vacuum equation. In finite volume the compact transfer depends analytically in operator norm on γ and has a simple isolated top eigenvalue at every real γ. The eigen-equation also gives local analytic dependence of Φ in the sup norm, since A maps L² to continuous functions via an analytic family of smooth kernels. This justifies the pointwise division in h near zero.

Write S=K^(1/2)M and Lₑ for the electric spin score. The exact identity c=‖Lₑ^(1/2)SΦ‖²/κ gives c(0)=ċ(0)=0. The combination Lₑ^(1/2)K^(1/2) is bounded by the one-link Fourier decay. Only the four incident faces contribute to its action on V, each with squared multiplier k d. Thus the coefficient of γ² in c is k d/(1−k)². Meanwhile BΦ=κ⁻¹ M(∂ₑK)MΦ−cΦ. Since (∂ₑK)1=0, its first γ derivative is k d Σ_{p containing e}sₚ/(1−k). The four orthogonal terms have total squared norm one before this scalar multiplier. This gives the first two expansions with the stated mixed-block coefficient.

## Why the linear term drops out of the whole first band

In a physical spin network a vertex with one nontrivial incident representation cannot have a singlet. Every nonempty support graph therefore contains a simple cycle. The shortest ones on this torus have length four and are elementary faces. Nontrivial link eigenvalues decrease strictly with spin: I_(n+1)/I_n<1 by its positive integral representation as the mean of cos θ under a tilted angular law. Consequently every nonconstant physical sector has K eigenvalue at most q⁴. Equality requires exactly four fundamental links forming one face, with a unique two-valent intertwiner at each corner. The finite eigenspace is precisely the span of all sₚ. Contractible plaquette traces are neutral under each noncontractible center seam, so this entire band is neutral. See the [center-flux note](Wilson-Center-Flux-and-Cut-Obstruction-2026-12-09.md) for the difference between seam parity and cut-spin inequalities.

The integral of any three elementary normalized traces under product Haar is zero. A central sign flip on an edge reverses the integrand if that edge occurs an odd number of times. Repeated faces leave one face modulo two. For three distinct faces, each of the other two shares at most one edge with the first, leaving at least two unpaired edges. Hence P₀ ḣ P₀=0 as a matrix, including all off-diagonal entries. Compactness isolates k, and the resolvent formula for its whole finite-rank projection gives Pγ=P₀+O(γ) in norm. This proves the quadratic compressed multiplication estimate. At γ=0 the operator B itself already acts by k d on incident face characters. Centering the conditional mean on the slice and inserting the plaquette between two slices are different operations, related by the Dirichlet form in the centered-link note.

## A weak-temporal-coupling obstruction to uniform extrapolation

Temporarily give each spatial face its own γₚ. Flipping each link variable by an arbitrary center sign zₗ is a physical-space unitary, commutes with each temporal convolution, and replaces γₚ by γₚ times the product of signs around that face. Thus κ and its marked temporal logarithmic derivative c are invariant under this transformation. Every nonzero Taylor monomial in the face couplings must have even multiplicity at every boundary edge. The same three-face argument rules out every cubic monomial. Setting all γₚ=γ proves ∂γ³ c(0)=0 and the O(γ⁴) remainder at fixed β.

The fixed-order Bessel expansion gives β(1−k)→6 and β²d→3/2, so k d/(1−k)²→1/24. The latter derivative limit can also be obtained from d=(1−q²−3q/β)/q using q=1−3/(2β)+3/(8β²)+O(β⁻³). On the other hand, at every real γ, c=J−q with J the physical vacuum mean temporal half-trace. Thus 0≤c≤1−q≤3/(2β), as in the centered-link proof. Take β large enough that the quadratic coefficient is at least 1/32. At γ=12/√β the quadratic term is at least 4.5/β, while c is at most 1.5/β. Real Taylor's theorem through degree three yields the claimed fourth derivative bound at an intermediate point. Equivalently, no β-independent C can bound the error by Cγ⁴ on any fixed interval from zero. This conclusion concerns uniform estimates of Taylor remainders, independently of any question about complex radii of convergence. [Bessel recurrences](https://dlmf.nist.gov/10.29) · [Large-argument expansion](https://dlmf.nist.gov/10.40)

**Next calculation.** Evaluate the γ² coefficient of the full matrix Pγ h Pγ on face states, including the two terms from differentiating the cluster projection. The first-order cancellation cannot justify omitting those terms. The fourth-derivative witness above already rules out a termwise extrapolation to weak coupling using β-independent fourth-order errors for the vacuum score.
