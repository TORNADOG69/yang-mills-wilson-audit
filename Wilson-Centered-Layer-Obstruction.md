# Centering does not remove the first-order layer fluctuations
2026-12-07 UTC. Original periodic four-dimensional SU(2) Wilson law, on the eligible tori of Fixed-Link-Staple-Errors.md; also its finite-spatial-volume stationary vacuum. This is a variance lower bound, not a spectral-gap comparison.

Let G_e be the signed exact-minus-first-order anchored log error and let S=sum_e G_e on the full sparse parallel layer of Wilson-Energy-Form-and-Parallel-Layer.md. For all sufficiently large beta, with N the layer size,

    Var_W(S) >= c N / beta².

The bound holds on any subset of the layer with N replaced by its cardinality. Thus subtracting any scalar, including the vacuum mean, cannot make the layer error small in vacuum L² at fixed positive physical volume as a→0, beta→∞, with a beta² bounded. It does not show failure in probability, non-small connected matrix elements, or failure of a vacuum-normalized gap comparison.

## 1. Independent sources of variation inside the Wilson measure

Use the direction-1 links on t=0, with even x2,x3 and arbitrary x1. For each selected e, choose its partner b(e), the parallel opposite edge of its forward temporal plaquette (same spatial position on t=1). No elementary plaquette contains two partners, by the same parity geometry on slice 1. Each b(e) enters exactly one of the six staples for e, and no staple for another chosen link: in a temporal plaquette its opposite spatial edge on t=0 must be at the identical spatial position; in a spatial plaquette both edges remain at t=1. This applies independently of how many chosen links there are (side at least four). Condition on all links except the partners, with sigma-field F. The partners are independent, each with Wilson one-link density proportional to exp(lambda n·q), 0<=lambda<=6 beta. Because the one moving staple A1 is an orthogonal transformation of its partner, it has the same form of density. The five other staples are fixed. Consequently

    Var(S) >= E Var(S|F) = sum_e E Var(G_e|F).

## 2. A projected coordinate has density at most C(1+lambda)

For Y=q·v, any unit projection v, let y=Y, r=sqrt(1-y²), b=n·v, s=sqrt(1-b²). For lambda>=1, the Wilson normalizing constant for exp[-lambda(1-n·q)] is >= c lambda^(-3/2), from the Haar cap estimate. Use Haar density (2/pi)r for Y; on its two-sphere fiber the cosine along n's perpendicular direction is uniform on [-1,1]. Integration shows the density of Y is bounded by

    C lambda^(3/2) r exp[-lambda((y-b)²+(r-s)²)/2] min(1,1/(lambda r s)),

with the min interpreted as 1 at rs=0. In fact the fiber integral of exp[-lambda rs(1-cos theta)] is (1-exp(-2 lambda rs))/(2 lambda rs). If r<=2/sqrt(lambda), the bound is C lambda immediately. If r>2/sqrt(lambda) and s>=r/2, the min gives C sqrt(lambda)/r <= C lambda. Otherwise (r-s)²>=r²/4 gives the bound since r exp(-lambda r²/8)<=C/sqrt(lambda). For lambda<=1, use a uniform pointwise density ratio to Haar. This proves the bound in any orientation and includes the almost-parallel case.

Let B=A2+...+A6. If |B|>=1, the staple dispersion D=15−sum_{i<j} A_i·A_j is affine in Y=A1·(B/|B|) with slope −|B|, so its conditional density is bounded by C beta. The event |B|>=1 is F-measurable. Moreover |B|²=25−2 D5 with D5<=D, and E D<=C/beta from the earlier uniform plaquette moment. Thus it has probability at least 1−C/beta uniformly. There is no assertion of a good Gibbs estimate at every frozen boundary.

## 3. The signed local error is globally strictly concave in D

Let j_n be the positive zeros of J_1. The Haar integral is 2 I_1(t)/t, continuously extended at t=0; the J_1 product with imaginary argument gives 2 I_1(t)/t=prod_n(1+t²/j_n²). See [NIST DLMF 10.21.15 and 10.21.19](https://dlmf.nist.gov/10.21). With t²=beta²(36−2D), differentiating the real logarithm twice yields

    G''(D) = −4 beta⁴ sum_n (j_n²+beta²(36−2D))^(−2) <= −c beta.

Terms converge uniformly for fixed beta across the whole domain [0,18], including t=0. To get the last inequality, retain floor(beta) terms and use j_n<=C n, so each retained denominator before squaring is <=C beta². The linear subtraction does not affect curvature.

For any height m, {d : |G(d)−m|<=eta/beta} has length <=C sqrt(eta)/beta: split the domain into the at most two monotone branches. On each branch, an interval of length ell has change of at least (c beta/2)ell², since the derivative is monotone, keeps one sign, and varies with slope at least c beta in magnitude. Combining with the density bound, the conditional probability of that height band is <=C sqrt(eta) uniformly on |B|>=1. Choose a fixed small eta so this is at most 1/2, and take m=E[G_e|F]. It follows that Var(G_e|F)>=(eta/beta)²/2 on that event. Summing the conditional variances proves the claim. The lower bound passes to the stationary finite-spatial-volume limit for each beta,L since S and S² are bounded continuous functions of finitely many links.

## Next target

Scalar vacuum subtraction removes the leading shift in the mean, but not the extensive variance. In particular ordinary vacuum L² proximity of the full log weights up to a scalar is the wrong comparison on a macroscopic layer. The useful quantity is how the connected fluctuations change *between* the vacuum and a physical excitation, or a different approximation. This computation concerns the log weight and the original Wilson law, not an operator variance, an interacting modified measure, or the exact continuum spectrum. The companion check tests lattice indexing, the projected density numerically, and the sign/size of the curvature; the analytic argument above gives the uniform bounds.
