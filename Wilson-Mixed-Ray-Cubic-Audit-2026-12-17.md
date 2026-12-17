# What an axial one-loop calculation cannot certify

Dec 17, 2026. A follow-up to [#187](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/187) and the quartic relative remainder required by [#184](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/184).

## Exact obstruction to the axial check

The absence of imaginary off-diagonal entries along a coordinate ray in #187 cannot rule out a cubic Taylor term. In fact, even *all four* coordinate rays can miss one in a real, finite-range, translation-invariant Hessian satisfying the exact lattice Ward identity.

Use forward differences D_j, central difference S_3=(T_3-T_3^(-1))/2, and linearized lattice flux F_ij=D_i A_j-D_j A_i. In this note indices are 1 through 4. Consider the real quadratic action

    E(A) = sum_x F_12(x) S_3 F_13(x).

It is invariant under A -> A+D phi since D_i commute. Its Hessian is self-adjoint and finite-range. Writing d_j=exp(i k_j)-1, a=(-d_2,d_1,0,0) and b=(-d_3,0,d_1,0), its Hessian symbol is i sin(k_3)(a* b-b* a), where * denotes conjugate transpose. It annihilates d exactly and obeys H(-k)=conjugate(H(k)). Along e_1 and e_2 the sine vanishes, along e_3 the row a vanishes, and along e_4 both vanish. But along v=e_1+e_3, H_23=i sin(t) |exp(it)-1|²=i t³+O(t⁵). Link-midpoint phases preserve this leading homogeneous term. The symbol has zero degree-two term in *every* direction, so constant plane-tensor subtraction that cancels the quadratic jet leaves this example untouched. Adding a sufficiently small multiple to the Wilson Hessian also preserves positivity of the sum, since the displayed symbol is bounded in form by a constant times the transverse Wilson quadratic form.

Thus an O(|k|³) residual is possible under these assumptions and cannot satisfy the O(|k|⁴) bound of #184. This is not evidence of a nonzero cubic term in the actual comb. It is an exact demonstration that the axial numerical check is not sufficient evidence of its absence.

## A complete directional test for the cubic term

In midpoint coordinates let q_i=2 sin(k_i/2), so the Ward vector is q up to i. Provided the subtraction removes the homogeneous degree-two term and the lower terms vanish, the small-momentum quartic form bound holds if and only if the cubic homogeneous term of the residual vanishes, assuming analytic locality and exact transversality. Indeed the transverse W² is |q|⁴ I and the residual is Hermitian and zero on q; Taylor proves sufficiency and the form bound implies the necessary operator estimate. Uniform constants additionally need uniform Taylor control. Exact inversion covariance of the midpoint Hessian is sufficient but not necessary.

For an entry of the cubic jet, use third derivatives at t=0 along 20 directions:

  * Four coordinate vectors e_i.
  * Twelve rays e_i+e_j and e_i-e_j for i<j.
  * Four rays e_i+e_j+e_l for i<j<l.

To prove completeness, evaluate the homogeneous polynomial on these directions. The first four values fix the pure cubes. With those removed, the pair directions give the sum and difference of the coefficients of x_i² x_j and x_i x_j², up to the order of those two coefficients. Remove those terms as well; each triple direction then gives the coefficient of its unique square-free cubic monomial. Consequently the same 20 directions resolve the entire matrix-valued cubic jet, including invisible axial terms. One direct diagnostic for #187 is Im H_23 along e_1+e_3 in this note's indexing, but a zero there is also insufficient.

The companion test checks the rank of the ray evaluation map over exact rationals and checks the lattice stencil's Ward, reality, Hermiticity, and axial-null identities using exact Fourier phases. It does not certify a derivative of Claude's numerical implementation. The next step for the comb is to certify all cubic coefficients or prove an exact symmetry that forces them to vanish. Even success would give only the one-loop remainder bound when the other stated hypotheses are established, not the physical decay required by [#64](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/64).
