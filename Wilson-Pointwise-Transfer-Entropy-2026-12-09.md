# A pointwise Wilson transfer bound before vacuum subtraction

2026-12-09 UTC. This is an exact finite-lattice estimate, not a continuum mass-gap proof. It complements the [coupling-averaged result](Wilson-Weak-Coupling-Susceptibility-Tail-2026-12-08.md) and its [pointwise obstruction](Wilson-Coupling-Average-Pointwise-Obstruction-2026-12-08.md) by using the exact Wilson character spectrum.

## Result

Normalize each temporal convolution by its trivial-character eigenvalue and the spatial half-step multiplier by its maximum, so both have operator norm at most one. Vary the same temporal coupling beta on any set of links, holding the other couplings fixed. For the resulting physical transfer A (still not divided by its Perron eigenvalue), and beta >= 2,

    0 <= A'(beta) <= (4/beta) [-A log A].

This is quadratic-form order. The coefficient is independent of the size of the lattice and the number of varied links. It does not assert a bound of this kind for the transfer after differentiation of its Perron normalization.

## One-link proof

The normalized eigenvalues are q_n = I_n(beta)/I_1(beta), n = 2j+1, with q_1 = 1. Write d_n = (log q_n)' and r_k = I_(k+1)/I_k. The Bessel recurrences give

    r_k' = 1 - r_k^2 - (2k+1) r_k/beta,
    d_n = (n-1)/beta + r_n-r_1.

As in the tail note, the ratios r_k increase with beta, so d_n >= 0 by the product formula for q_n. At small beta the Bessel series gives r_n < r_1 for n>1. At any equality with r_1 the derivative of r_n-r_1 would be -2(n-1)r_1/beta < 0, ruling out a first crossing upwards. Thus d_n <= (n-1)/beta.

The Bessel differential equation also gives, with Lambda = n^2-1,

    d_n' = Lambda/beta^2 - d_n^2 - (2r_1+3/beta)d_n.

For beta >= 2, F = Lambda/beta^2 is a supersolution: the residual is F[F+2r_1+1/beta-1], nonnegative since r_1 >= 1-3/(2beta) by the tail note. At beta=2 the previous bound gives d_n <= (n-1)/2 <= F. Scalar comparison proves d_n <= F throughout.

For a lower bound on -log q_n, the positive root of the ratio equation's right side is exp[-asinh((k+1/2)/beta)]. It increases with beta, while r_k ~ beta/(2k+2) starts strictly below it near zero. At a first equality r_k' would vanish, while the root's derivative is positive. Hence r_k stays below the root. Using asinh(t) >= t/(1+t) for t>=0 and summing k=1,...,n-1 gives

    -log q_n >= (n^2-1)/(2(beta+n)).

If n<=beta, the right side is at least Lambda/(4beta); if n>=beta it is at least (n-1)/4. Combining the two upper bounds on d_n therefore proves beta d_n <= 4(-log q_n). The trivial mode n=1 gives zero on both sides. The Bessel identities used here are in [DLMF 10.25](https://dlmf.nist.gov/10.25) and [10.29](https://dlmf.nist.gov/10.29).

## Tensor product, spatial weighting, and gauge projection

Let K be the product of normalized temporal convolutions. Its eigenvalues are products of q_n on all links (with the fixed link couplings in the corresponding factors). The logarithmic derivative sums only over the varied links; -log K's eigenvalue sums over all links, and each term is nonnegative. Thus 0 <= K' <= (4/beta) f(K), with f(x)=-x log x and f(0)=0. This is bounded even at infinite spin, since f(x)<=1/e on [0,1]; the smooth finite-lattice kernels justify differentiation on the entire Hilbert space.

Write A=B* K B, with B the fixed normalized spatial multiplier composed with the isometric inclusion of gauge-invariant states. It is a contraction. The function f is operator concave: its integral representation is the integral over t>0 of x/(x+t)-x/(1+t), and x/(x+t) is operator concave by operator convexity of inversion. Apply [operator Jensen](https://arxiv.org/abs/math/0204049) to B and the zero operator through the complementary contraction. This gives B* f(K) B <= f(A), yielding the claim. In particular the argument handles the spatial multiplier without assuming it commutes with K.

A numerical check (not used in the proof) evaluated the one-link inequalities with SciPy's exponentially scaled I_n on 160 logarithmic beta points from 2 to 100,000 and n=2,...,600, excluding pairs where either scaled Bessel value was below 1e-280. All 75,418 remaining comparisons passed with numerical tolerance 1e-10; the largest observed beta*d_n/(-log q_n) was 1.074822.

## Where it stops

Let kappa be the top eigenvalue of A and T=A/kappa=exp(-aH). Dividing the upper bound by kappa gives (4/beta) T[-log kappa + aH]. The scalar -log kappa is not controlled uniformly here and cannot just be erased by subtracting the vacuum expectation of A'/kappa. The estimate does not control pointwise vacuum susceptibility or a vacuum-centered local insertion on physical low-energy states. The next missing estimate is a local, vacuum-subtracted substitute for this scalar term, or direct control of the vacuum-to-low-energy block. No continuum gap follows.
