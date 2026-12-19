# Soft Wilson caps and exact comb conditioning are different

19 December 2026. Related to [#219](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/219), [#222](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/222), and the signed comparison in [#227](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/227).

**Scope.** These are a relative estimate for a single soft conditional law and a fixed-exterior counterexample for exact blocking. Neither controls the late signed shear in the original Wilson law or proves a mass gap.

## Relative screening under independent cap labels

Use compact supported product per-link observation likelihoods, with each link supported on a bi-invariant SU(2) cap of radius r=c/√β around its observed center. Work in the original product link coordinates. Given centers, subtract from each plaquette exponent its constant and its separate one-link increments at the centers, absorbing the increments into the product one-link reference laws. A mixed Taylor estimate on the compact group bounds each residual interaction by Cβr², uniformly in the centers. The finite stencil gives Dobrushin row sum θ<1 when c is sufficiently small. Single-link densities relative to the resulting product bases are uniformly bounded above and below; changing one neighbor changes the density pointwise by at most Cβr².

To compare the conditional marginal of a link given two assignments on a remote block B, couple the other links under those assignments, with the same additional conditioned links. The Dobrushin path bound gives neighbor mismatch probabilities decaying as θ^distance from B, without a factor |B|. Integrating the conditional one-link density against the coupling, then dividing by its positive lower bound relative to the one-link base, makes this a pointwise density-ratio estimate. Reveal the links of A in sequence with the same revealed values on both sides. If d is the link-stencil distance between A and B, this gives

    exp(−C min(|A|,|B|) θ^d) ≤ dμ_Y^(A,B)/d(μ_Y^A⊗μ_Y^B) ≤ exp(C min(|A|,|B|) θ^d).

Thus for signed square-integrable endpoint observables the conditional connected term is at most (exp(C min(|A|,|B|) θ^d)−1) times the product of their conditional standard deviations. The same ratio bounds the connected log partition error for positive local tilts by C min(|A|,|B|) θ^d. It does not estimate covariance of the posterior means after averaging centers, and cannot be applied to the exact comb fiber.

## Exact normalized comb induces a mixed term

In one edge of the 16-path normalized comb, choose two m-links U,V at odd longitudinal coordinate and transverse offsets differing in at least two bits. They occur in precisely two straight middle paths each of this edge and in no tooth or other edge. They share no plaquette. Freeze all other fine links to I on a nondegenerate torus. With a six-staple Wilson conditional law, U,V are independent tilted Haar quaternions with weight exp(κ Re U) and κ=6β. The only varying coarse link is W=normalize(12I+2U+2V). The real parts of U,V are the respective normalized incident plaquette traces for this exterior.

Let Σ=U+V. Its density in the four quaternion coordinates is proportional to exp(κ Re Σ) sqrt(1−|Σ|²/4)/|Σ| for |Σ|<2. Indeed, U·V for independent Haar points has density proportional to sqrt(1−t²); radial change of variables gives the stated density, and the tilt depends only on Σ. Given Σ, write U=Σ/2+n, V=Σ/2−n with n uniform on the sphere of radius sqrt(1−|Σ|²/4) in Σ-perpendicular space.

For an exact output W=w, write Σ=bw−6I. The radial conditional density in b is proportional to b³ exp[κ(b Re w−6)] sqrt(1−|Σ|²/4)/|Σ|. Put z=√κ Im w in a fixed small annulus bounded away from zero and u=κ(b_max−b), where b_max=6 Re w+sqrt(4−36|Im w|²)=8−12|z|²/κ+O(κ^-2). Uniformly on the annulus, u tends in moments to Gamma(3/2, scale 1). To bound the integrands, for u≤κ use |Σ| bounded away from zero and the factorization of 4−|Σ|² between the two roots in b, giving C sqrt(u) exp(−u/2) after rescaling. For u≥κ use |Σ|≥6|Im w| and a bound C u exp(−u/2); the same domination with polynomial factors controls the needed moments. In this limit κ(1−Re Σ/2) tends to 8|z|²+u/2. Also κn_0 has conditional mean zero and variance tending to 16|z|²u/3, by spherical symmetry of n in Σ-perpendicular space. Consequently

    κ² Cov(Re U,Re V | W=w) → 3/8 − 8|z|².

A sufficiently small fixed annulus has a strictly positive limit and positive limiting coarse probability (√κ Im W tends to N(0,I/32)). This is not a claim on the possibly singular fiber W=I.

## Persistence and what it excludes

For any finite dyadic depth n on a compatible sufficiently large torus choose the first varying coarse edge at longitudinal coordinate 2^(n−1)−1 relative to the aligned block origin. At each remaining stage its coordinate is odd before bisection, so it stays a unique private middle link and the only nonidentity output advances by W↦normalize(14I+2W). Its quaternion axis is preserved, and the angular map atan(sinθ/(7+cosθ)) is strictly increasing for the reached θ≤atan(1/2). The final exact output therefore recovers the initial W on this fixed exterior. This inverse becomes ill-conditioned with depth; no noisy recovery or typical-exterior assertion is made.

The example rules out discarding an exact-comb mixed term solely from fine-link independence or from soft-cap estimates. It does not identify the normalized shear with these two traces. **Open:** control the signed covariance of the effective conditional means (and, for exact blocking, the mixed conditional term) at the actual shear scale.
