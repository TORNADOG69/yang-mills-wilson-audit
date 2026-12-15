# What is needed to exclude a spanning defect in the periodic shear ratio

December 15, 2026 (IST). Follow-up to [#121](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/121) and [#64, Eq. (6)](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/64). The Wilson statement below is a finite-period bound; the resulting cutoff-first exclusion is conditional. The finite-transfer example is a test of the inference, not a Wilson model.

## 1. Direct bound on the original periodic Wilson torus

Use the dyadic spatial size L and periodic time size M of #121. Let the event H mark a time-spanning bad-vertex path in one specified interior slab, with length ell>=4, placed in an empty part of the forward arc between the actual bare-shear smears. Write q=min(1,C exp[-3 beta(1-eta)]). A shortest witnessing path contains at least ell-1 vertices: each step changes time by at most one and the endpoint slices differ by ell-2. Its first ell-1 vertices admit at most L^3 8^(ell-2) choices. The joint bad-vertex bound of #121 on this same periodic torus implies

    P(H) <= L^3 8^(ell-2) q^((ell-1)/256).

No trace root, vacuum replacement, or ratio of partition functions at different periods is needed here. Define F_- and F_+ as the endpoint sums with the #64 weights and an additional a^4 at each site. Their sup norms have a common finite bound C_h, independent of sufficiently small a at fixed physical periods containing the compact supports: the local link polynomial is bounded on a fixed product of compact groups and a^4 times each compactly supported Riemann sum of |h| is bounded. Set D0=a^8 B_{N,p}(0)>0 and D_H(n)=E[F_- F_+ 1_H] with F_+ translated by n. Then

    |D_H(n)| / D0 <= C_h^2 L^3 8^(ell-2) q^((ell-1)/256) / D0.       (1)

For fixed physical spatial size and a slab with a*ell -> d>0, beta -> infinity, the bound on the unnormalized marked expectation has limsup of (a/beta) times its log at most -3(1-eta)d/256. If the dyadic lengths do not converge, use d=liminf a*ell. Thus any fixed-period lower bound D0 >= exp[-gamma beta/a] with gamma<3(1-eta)d/256 (eventually at that period) suffices to discard this class in the mesh limit. In particular log_+(1/D0)=o(beta/a) suffices simultaneously for every admissible positive slab length. The polynomial spatial factor does not affect this rate.

By #64 Eq. (4), D0 = a^8 t_N^4 |c_{N,p}|^(-2) A_{N,p}(0). For every late period where the registered denominator has a positive finite mesh limit, and on a trajectory with beta -> infinity, it therefore suffices to prove log_+(|c_{N,p}|/t_N^2)=o(beta/a). This is a concrete normalization target, not an assumed estimate. Only a single centrally spanning class is excluded even if it is proved.

## 2. Why the operator and absolute probability bounds do not remove D0

Here is an exact rational four-state control. Let mesh a=1/m, m>=2, lambda=1-1/m, q0=1/2, and e_m=2^(-m^2). Let P_m be the symmetric two-state stochastic matrix with diagonal (1+lambda)/2 and off-diagonal (1-lambda)/2. Take T=P_m direct-sum q0 P_m and A=diag(e_m,-e_m,1,-1). The parity swap within each block flips the bounded insertion A; T commutes with parity, the positive top eigenvalue is simple, and the physical transfer gap is -m log(lambda) >= 1. Write J for the projection onto the second block. Marking the slab midpoint in that block gives K=T^(m d/2) J T^(m d/2) for even integer m d. K is symmetric, PSD and pointwise dominated by T^(m d), with norm q0^(m d). The unconditioned periodic mark probability is q0^(m P)/(1+q0^(m P)); a joint mark in multiple disjoint slabs also requires the entire path to be in that block, and this is at most q0^(m d k) for k marked disjoint slabs. In particular both absolute finite-period rarity and the operator bound hold without entropy growth.

For fixed integer baseline separation t0, separation t=t0+n, 0<d<=n and physical period P>t, put W_P(t)=lambda^(mt)+lambda^(m(P-t)). In the eigenbasis of P_m the sign matrix interchanges the eigenvectors, so direct multiplication gives

    unmarked baseline trace = (e_m^2+q0^(m P)) W_P(t0),
    marked numerator trace  = q0^(m P) W_P(t).

Both normalized expectations have the same partition-function divisor. Their ratio tends in the mesh limit to [exp(-t)+exp(-(P-t))]/[exp(-t0)+exp(-(P-t0))], which then tends to exp(-n) as P goes to infinity. The marked part survives essentially in full relative to the unmarked correlation at t, even though both the mark probability and the marked operator norm vanish. The unmarked normalized two-point ratio *also* has the same ordered limit as the vacuum ratio, so agreement of the unmarked normalized correlators would not suffice to identify the marked contribution. To make T strictly positive, replace it by (1-delta)T+delta 11^T/4 with delta=2^(-m^3), and retain the same midpoint projection in K. It preserves parity and changes each fixed-physical-time power by O_P(m delta) in operator norm by telescoping contractions. The marked and unmarked traces have errors of that order, negligible relative to q0^(mP) at every fixed P; the top pair of eigenvalues shifts by O(delta). This strict positivity refinement preserves the one-slab operator bound and probability at exponential order; the explicit joint-bound formula above is for the block-diagonal witness.

Exact cross-check: 36 rational matrix-trace identities (m=4,6,10 and (t0,n,P)=(1,2,4),(1,2,6),(2,2,8), all with d=2). In addition to the two displayed traces, compare Tr(K T^(m(P-d)))/Tr(T^(mP)) to the mark probability and Tr(K^2) to q0^(2md)(1+lambda^(2md)). The finite model differs from the shifted-partition-function obstruction of [#25](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/25): no growing number of modes is needed, and the effect concerns a signed insertion and a rare event weighted by its two-point function.

**Open:** prove the sufficient Wilson bare-baseline rate in (1), or compare the mark directly under the endpoint-weighted Wilson measure. A bound for the complement and the physical exponential decay of the full ratio are still missing. No mass gap or priority claim.
