# The normalized shear still has an eighth-power tail with anisotropic Gaussian stiffness

17 December 2026. This is an infinite-volume continuum **Gaussian** computation for the exact shear and reflected bump geometry of #64. It extends the isotropic Gaussian control in #186. It is not a statement about interacting Wilson fields.

## Statement

For each of three independent colors consider the translation-invariant Abelian quadratic action
`(1/2) integral (E^T A E + B^T C B)`, with `E_i=F_{i0}`, `B=curl a` and arbitrary constant real symmetric positive definite 3-by-3 matrices A,C. Assume the electric/magnetic cross block is zero, as for this type of time-reflection-even leading quadratic action. Keep the **bare** shear `q=sum_c : (F^c_10 F^c_20+F^c_13 F^c_23) :`; colons remove the vacuum mean even if anisotropy breaks spatial reflection. Let the mass-one, nonnegative radial bump of radius 1/4 be the one used in #64. For the two reflected bumps with centers separated by `t=n+4`, let their reflected covariance be `N(t)`. Then
`lim_(t->infinity) t^8 N(t)=K(A,C)>0`.
In particular `N(4)>0`, and the normalized test `N(n+4)/N(4)` cannot have positive exponential rate.

## Positive spectral representation

In temporal gauge impose Gauss's law on the oscillator sector. For spatial momentum `p != 0`, the physical plane is `p^T A v=0`. In the A-inner product choose real orthonormal eigenvectors v_j(p) for the restrictions of `D(p)^T C D(p)` against A, where `D(p)v=p cross v`. The two oscillator frequencies satisfy `c|p| <= w_j(p) <= C_0|p|`. Indeed curl has trivial kernel on the physical plane and the unit-direction sphere is compact. Eigenspaces at opposite momentum are identical and the dispersion is homogeneous of degree one. These modes result directly by diagonalizing the two-dimensional kinetic and stiffness forms; the single-mode Euclidean covariance is `exp(-w|t|)/(2w)`.

For an annihilation wave `v_j exp(-w_j x_0+i p·x)`, the four factors in q have amplitudes, without the common oscillator normalizer,
`E_1=w_j v_{j1}`, `E_2=w_j v_{j2}`, `F_13=i(p_1 v_{j3}-p_3 v_{j1})`, `F_23=i(p_2 v_{j3}-p_3 v_{j2})`.
Call the symmetrized product for momenta p,k and branches i,j `M_ij(p,k)`: the sum of the two assignments for the electric product and the two assignments for the spatial product. Each reflected bump introduces the Laplace-Fourier factor
`L_b(W,P)=integral b(s,x) exp(-Ws+iP·x) ds dx`
with `W=w_i(p)+w_j(k)`, `P=p+k`. Both terms of q are reflection-even (the electric product contains two time-odd factors). Wick's rule or the two-oscillator vacuum expansion gives N(t) as the integral of
`sum_(i,j) exp(-t W_ij) |L_b(W_ij,P)|^2 |M_ij(p,k)|^2/[4 w_i(p) w_j(k)]`
with `W_ij=w_i(p)+w_j(k)`, times a fixed positive convention/color factor. Oscillator symmetrization only sets this overall factor; it cannot change the sign. Contacts have no support in this separated test.

## Nonvanishing at a fixed pair of opposite directions

At `p=e3, k=-e3` choose the **same** real basis at both momenta. For branch frequencies a_i,a_j, the two sectors contribute with the **same** sign, giving
`M_ij=(a_i a_j+1)(v_i1 v_j2+v_i2 v_j1)`.
The projected eigenvectors' first two components form an invertible matrix U: the projection from `e3^T A v=0` to these components is bijective since `A_33>0`. Thus `U^T [[0,1],[1,0]] U` is not zero. In fact if `A<=M I`, its Frobenius norm is at least `sqrt(2)/M`, since the Gram mass for the projection is the Schur complement `A_[12,12]-A_[12,3] A_33^-1 A_[3,12] <= M I` and U is orthonormal for it. No cancellation can remove all two-particle amplitudes.

The sum of squared amplitudes with positive frequency weights is continuous near this opposite pair: use any locally continuous frame of the two planes and the positive square root of the two stiffness matrices in that frame. For split frequencies the eigenspaces are continuous locally; at a crossing the coinciding frequencies have identical weights and the sum over the two bases is invariant under orthogonal rotation of the degenerate subspace. Consequently the massless two-particle amplitude is nonzero on an open set of momenta. By scaling and `L_b(0,0)=1`, a sufficiently small version of that set makes N(4) strictly positive.

## Physical-time asymptotic

Replace p,k by p/t,k/t. The volume element scales as `t^-6`, and `|M|^2/(w_i w_j)` scales as `t^-2`. The rescaled Laplace-Fourier factor tends to 1. A bound by a constant times `|p||k| exp[-c(|p|+|k|)/2]` works for all sufficiently large t, using the compact time support of the bump and the dispersion/normalization bounds. Dominated convergence proves the stated limit; the nonzero open set proves positivity. In the isotropic case this agrees with the power in #186 and the free-vector stress comparison cited there ([Osborn and Petkou](https://arxiv.org/abs/hep-th/9307010)).

This rules out a strictly quadratic, positive, time-reflection-even **anisotropic Gaussian** endpoint as a source of the decay in #64, not just an isotropic endpoint. In particular a corrected one-loop flow from #193–#195 cannot close (6) by quadratic control alone if all that control yields is an endpoint of this kind. It does not prove a Wilson-to-Gaussian limit, assess mixed electric/magnetic principal forms, or exclude a genuinely nonperturbative massive endpoint. The missing estimate remains the normalized interacting shear in physical units.

The companion checker tests the opposite-direction sign and the determinant identity in 768 exact rational frames and frequency choices. The uniform-in-direction and large-time steps are analytic, not inferred from those cases.
