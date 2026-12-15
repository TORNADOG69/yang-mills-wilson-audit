# Polynomial interface response from a genuinely linkwise Wilson budget

Follow-up to [draft PR #139](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/139). This proves an actual *restricted* 4D Wilson estimate with compatible fixed holonomies, fixed ends and fixed product link caps. It neither controls the unrestricted interface law nor shows a continuum mass gap.

## Operator hypotheses

Let H≥2 be the number of time bonds, j=1,...,H−1 the interior layers. Denote the scalar Dirichlet time difference by D, tensored throughout with the common layer Hilbert space. In right-invariant frames for the link directions, divide the weighted Neumann one-form operator by β and call it A. The product-face Neumann weak form is as in PR #139. Its unbounded diffusion and Ricci contributions are block diagonal in the one-form component's time index; the nearest-layer Hessian blocks have norm ≤1 by the quaternion dot-product mixed derivative. Assume A≥ρD as forms, 0<ρ≤1, with no hypothesis requiring a spatial maximum at every layer before summation. The linkwise budget in the preceding calculation implies precisely this, for ρ=1−η−max_e Σ_j [j(H−j)/H]w_{j,e}; the index e runs over spatial links. Diagonal blocks may mix those links and the whole link field. Boundary frame identification is the right-invariant one used in that form inequality. The layer norm is the L² norm over the *same* conditional Wilson law.

Then for any 0<2p<√ρ, with C depending only on p and ρ, not H or spatial volume,

    ||(A^(-1))_(H−1,1)|| ≤ C H^(−2p).

If F,G depend only on the first and last interior layers respectively, the covariance bound is C H^(−2p)/β times their L² gradient norms. A bound for the first-layer mean's derivative in a far-end interface direction follows as in #139, with C H^(−2p) in place of C/H. This is weaker than 1/H but needs only the linkwise criterion rather than the previous maximum over every spatial link at every layer.

## Proof: a shifted two-end Hardy weight

Choose L≥2, fixed and sufficiently large depending on p,ρ. Set
    s_j=1/(j+L)+1/(H−j+L),
    g_j=sqrt((j+L)(H−j+L)),
    w_j=[(j+L)/(H−j+L)]^p.
They are positive even at the Dirichlet endpoints. Ground-state summation by parts, with vector endpoints x_0=x_H=0, gives
    <x,Dx>=Σ_{j=1}^{H−1} (Dg)_j/g_j ||x_j||²
          + Σ_{j=0}^{H−1} g_j g_{j+1} ||x_j/g_j−x_{j+1}/g_{j+1}||²,
where (Dg)_j=2g_j−g_{j−1}−g_{j+1}. For the smooth interpolation g(t),
    −g''(t)/g(t)=(1/(t+L)+1/(H−t+L))²/4.
On [j−1,j+1], all individual denominators change by a factor 1+O(1/L), so g(t)/g(j) and s(t)/s(j) do also with absolute constants. Integrating −g'' against the unit triangular kernel proves
    D ≥ (1−O(1/L)) diag(s_j²)/4
as forms, uniformly in H.

Let W multiply layer j by w_j. Adjacent log-weight difference δ_j satisfies
    |δ_j|≤p(1+O(1/L))s_j,
and the same bound in terms of s_(j+1). Hermitian-part computation for W A W^(-1) shows unchanged diagonal terms; its off-diagonal symmetric pair is multiplied by cosh δ_j. Since ||A_(j,j+1)||≤1, the loss on that pair is at most
    (cosh δ_j−1)(||x_j||²+||x_(j+1)||²).
Uniformly |δ_j|=O(p/L), so summing at each vertex bounds the loss by
    (1+O(1/L))p² Σ s_j²||x_j||² ≤ (4+O(1/L))p² <x,Dx>.
Choose sufficiently large L so ρ−(4+O(1/L))p²≥c(p,ρ)>0. This argument is a form calculation: time weights commute with block-diagonal unbounded operators and are bounded and invertible for each finite H.

For g supported on layer 1 solve A u=g and put v=Wu/w_1. Then
    c <v,Dv> ≤ Re<v,g> ≤ ||g|| sqrt(<v,Dv>),
because layer 1 is bounded by the end bond. Likewise ||v_(H−1)||≤sqrt(<v,Dv>). Therefore ||u_(H−1)||≤(w_1/w_(H−1))||g||/c; the ratio is
    ((1+L)/(H−1+L))^(2p) ≤ (1+L)^(2p) H^(−2p).
The differentiated Neumann equation gives the claimed covariance. Only the signed source's gradient enters this local estimate, not a sign assumption.

## Interface integration with a separate variance hypothesis

The covariance of conditional first-layer means for the scaled temporal score is ≤C H^(1−4p) if the far interface law independently satisfies a Poincaré constant O(H/β) on a common chart. Indeed the per-direction response is C H^(−2p) times the first-source gradient norm, which is O(√β) for a unit linear combination of scores. Applying Poincaré gives the stated power. If ρ>1/4 there exists p>1/4 with 2p<√ρ, so this part actually tends to zero. This criterion remains conditional on an interface variance bound and fixed caps. It does not remove spatial defects from the original law, control the normalized signed shear baseline, or span fixed physical time as the lattice is refined.
