# Local subtraction for an odd cubic Wilson Hessian

This is a quadratic-symbol construction. It does not certify the one-loop integral in #192 or prove an interacting mass gap.

Let q_a=2 sin(k_a/2) be the midpoint Ward vector, and B(q)_{ab,j}=q_a delta_{bj}-q_b delta_{aj} for a<b. Use q as local analytic coordinates at the origin. Suppose an analytic real-action midpoint Hessian obeys both Ward identities. If it starts at degree two, write its two lowest terms as H(q)+iJ(q), for H real symmetric of degree two and J real skew of degree three. Both annihilate q on both sides. The degree-one hypothesis is independent: Ward alone permits J_ij(q)=sum_l T_ijl q_l with T fully antisymmetric. A finite-grid residual tending to zero is not a proof of the absence of this term.

## Exact factorization

For any homogeneous doubly transverse matrix V, put

    D(V)_{ab,cd} = partial_a partial_c V_bd - partial_b partial_c V_ad
                  - partial_a partial_d V_bc + partial_b partial_d V_ac.

Extending D antisymmetrically in each index pair and contracting q_a q_c gives

    B^T D(V) B = [d(d+1)-1] V + V^T

for degree d. Indeed, the four terms contribute d(d-1)V, (d-1)V, (d-1)V, and V+V^T, respectively, by Euler's identity and derivatives of left and right transversality. Consequently H=B^T D(H)B/6 and J=B^T D(J)B/10. The cubic term is therefore a linear, skew tensor on plaquette pairs, not an intrinsically nonlocal term.

## Real-space stencil and common-base distinction

For a plaquette pair P,Q, let delta be the difference between their centers when both anchor sites are at zero. For every allowed relative displacement delta+n, with n integral, its negative is also allowed, since 2 delta is integral. Opposite-center displacement averages give an even Fourier multiplier cos(k.delta); opposite-center differences give i sin(k.delta). To realize an arbitrary odd-linear coefficient along coordinate l, pair the difference at delta+e_l with the difference at delta, giving i k_l + O(|k|^3). Using real skew coefficients on these differences yields a Hermitian plane symbol. Multiplication by B on both sides preserves the exact Ward identity. Subtracting these even and odd stencils matches the quadratic and cubic jets. The residual is O(|k|^4). If the unsubtracted kernel is continuous on the full Brillouin zone and obeys Ward globally, the residual is form-bounded by a finite constant times W^2, where W=B^T B: off the Ward line W acts by |q|^2, and compactness bounds the ratio away from the origin. This is only a one-kernel statement, not a cutoff-uniform constant across RG steps.

In contrast, a real symmetric plane tensor pairing plaquettes at the same basepoint is generally NOT even in midpoint momentum. Its symbol contains exp(i k.(center_Q-center_P)). In particular, with zero-index labels, for k=t(e0+e2), its contribution to the coefficient of Im Sigma_12 is

    (C_{01,02} - C_{12,02}) / 2.

This is an exact target to compare against the +0.0834 quadrature estimate of #192. An expressly inversion-even stencil instead contributes zero. The existing run does not measure these two degree-two coefficients and cannot decide whether the common-base stencil cancels the observed cubic in this direction. Nor would agreement on one ray establish cancellation on all rays.

The paired displacements have a gauge-invariant completion at quadratic order: pair the traceless anti-Hermitian parts of the corresponding plaquette holonomies after parallel transport to a common point. The transports are the identity at the flat background and their changes cannot affect the degree-two field Hessian there. This does not provide nonlinear estimates on the completed operators.

The companion checker exercises the double-curl identity on 60 skew-linear curvature-tensor generators and 21 symmetric constant generators, plus the exact common-base phase identity. The all-input identity follows from the algebra above, not from the checks.

## Minimal falsification test for the common-base candidate

Read C_{01,02} from the real off-diagonal entry 12 along k=t e0, divided by t^2 in the limit. Read C_{12,02} from the real off-diagonal entry 10 along k=t e2, divided by t^2; both corresponding plaquette curls have a minus sign there, so the two signs cancel. Real sum/difference polarizations isolate these Re entries without evaluating the mixed cubic again. On the numerical evidence in #192, the target difference would have to be about 0.16685. An interval separating this measured difference from twice the directly evaluated cubic would refute cancellation for this concrete stencil on this ray.
