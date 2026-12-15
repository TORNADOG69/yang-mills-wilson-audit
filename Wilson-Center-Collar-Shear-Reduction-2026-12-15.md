# Localizing the normalized Wilson shear correlation to thin collars

December 15, 2026. Analytic corollary of the exact soft-cap center action in [#140](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/140). The conditional law of a block of center labels can ignore label changes beyond a fixed collar, with an explicit likelihood-ratio error. Applying this at both shear insertions preserves the normalized two-point numerator up to a vanishing error at fixed physical volume. This is not decay of the remaining correlation or a mass-gap proof.

## Conditional comparison

Use the SU(2) Wilson law with independent central soft-cap observations C, and beta*r^2 small enough for #140's absolute polymer expansion. Let B be any link set, H_B its exterior collar of graph width L (distance measured using links sharing a plaquette), and A_B the number of plaquettes within a fixed number of steps of B. Let mu_b be the conditional law of C_B given all exterior labels b. If b,b' agree on H_B then for universal constants K,c>0 and for L larger than a fixed padding distance,

    exp(-delta_B) <= d mu_b / d mu_b' <= exp(delta_B),
    delta_B = K A_B exp(-c L).

For the proof write Phi(x,b) for the log of the unnormalized center density, with x the interior labels. Bound the mixed difference Phi(x,b)-Phi(x,b')-Phi(x',b)+Phi(x',b') uniformly in x,x'. The bare plaquette action and local single-link normalizers in #140 have fixed support diameter; they cancel because no term can depend on both sets of changes. A connected cluster can contribute only if its padded support meets B and the region beyond H_B. It must contain a face near B and have size (counting multiplicities) at least c_0 L-O(1); bounded support padding accounts for the local tilted priors. Use the #140 absolute cluster estimate rooted at a face, sum over the A_B possible roots, and bound the mixed difference by four times the tail. This gives delta_B uniformly, without assuming that C_B or the collar is a small-field configuration. Now Phi(x,b)-Phi(x,b') oscillates by at most delta_B. Normalizing subtracts a value between its infimum and supremum; this is the likelihood-ratio inequality. All conditional versions can use the positive density supplied by the exact representation.

Averaging over b' at fixed collar preserves the same likelihood-ratio bounds against the law conditioned on the collar alone. Thus for any (possibly signed) bounded F supported in B,

    |E[F|C_outside B]-E[F|C_H_B]| <= (exp(delta_B)-1) ||F||_infty.

One can also use the conditional mean absolute deviation from E[F|C_H_B] instead of the sup norm, by centering under the collar law before comparing densities. None of this compares two different collar values. In particular the winding boundary conditions in [#142](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/142) need not agree on a collar.

## Two collars at the shear insertions

For disjoint blocks B,D with each collar disjoint from the other block, let F,G be bounded center observables supported in B,D respectively. Set f=E[F|C_H_B], g=E[G|C_H_D]. First replace F by f against G using the full-exterior conditional estimate at B; then replace G by g against f using the estimate at D, since f is outside D. Means are preserved, so the same estimate works for covariances:

    |Cov(F,G)-Cov(f,g)|
      <= ||F||_infty ||G||_infty [exp(delta_B)+exp(delta_D)-2].

This includes signed and reflection-odd observables; for reflection-related blocks choose reflection-related collars, so conditional expectation respects the reflection. For the fixed-degree, bounded bare insertions at disjoint supports, choose F,G to be their center deconvolutions from #140. Central convolution on the fixed finitely many representations approaches the identity as r goes to zero, so inverting on the fixed stencil preserves bounded sup norm uniformly for sufficiently small r. B,D can contain these stencils and be chosen with disjoint collars at fixed positive physical separation. By the exact deconvolution identity the original separated Wilson two-point function equals the F,G center two-point function. Taking L=ceil(K0 log(1/a)) makes this replacement error o(a^q) for any prescribed fixed q by choosing K0 large enough: use A_B,A_D <= O_P(a^-4) at fixed physical period P. The collar has vanishing physical width aL. Therefore the replacement survives division by the polynomial bare baseline in [#127](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/127) at the fixed periods and separations used in [#64](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/64), with that baseline's hypotheses. This does not claim a bound uniform in physical period before taking the prescribed limits, or exponential decay in the distance between collars.

## Audit check and next target

Checked the mixed-difference cancellation on 72 exact rational comparison chains of length d=2 through 10 with product spin priors and interaction factors 1+t*s_i*s_(i+1). Change the two endpoint means separately and take the mixed difference of log E product(1+t*s_i*s_(i+1)). Enumerate selected edge sets to compute partition coefficients, then obtain log coefficients from Z'=Z(log Z)'. All coefficients below d cancel. The coefficient at d equals the product of the endpoint mean differences and the interior variances, nonzero in the checks. This checks connected-support bookkeeping, not Wilson correlation decay.

**Unresolved:** prove physical-time decay of the covariance of the two collar conditional means after normalization. Fixing a collar screens remote changes to the conditional law; allowing the collars to fluctuate can still transmit the entire long-distance signal. No continuum gap, priority, or publication claim.
