# Test the cubic partition certificate on the actual Wilson transfer at strong coupling

17 December 2026. Finite 4D isotropic SU(2) Wilson action on a cubic spatial torus, side M even and at least 4. This tests the **first** certificate in #200 on the actual action, not on a Gaussian or finite-state stand-in. It is a strong-coupling result at fixed boxes, not a cutoff-uniform continuum bound or a test of the second (shear-inserted thermal) certificate.

## Gauge projection gives a four-edge start and a usable trace bound

Normalize the one-link temporal convolution to have trivial eigenvalue 1. The Wilson transfer on the gauge-invariant space is T=A K A, where K is the product of these convolutions restricted to that space and A is multiplication by exp(-beta V/2) with V=sum_(spatial p)(1-Tr U_p/2). This is the usual Wilson [positive transfer construction](https://doi.org/10.1007/BF01614090). Thus 0<A<=1, and since the constant is a unit eigenvector of K, T is bounded below by |A1><A1|. Product Haar makes each spatial plaquette trace have mean zero. With N_p=3M^3 spatial plaquettes, Jensen gives lambda0(T)>=||A1||²>=exp(-beta N_p).

The eigenvalue on a link carrying degree l (spin l/2) is I_(l+1)(beta)/I_1(beta), from the SU(2) sine-character integral. Comparing terms of the positive Bessel series gives I_(k+1)/I_k <= beta/[2(k+1)] for k>=1, so the degree-l eigenvalue is at most (beta/4)^l. In a gauge-invariant nontrivial spin network there is no vertex incident to just one nontrivial edge: a single nontrivial irreducible SU(2) factor has no invariant vectors. Every connected occupied support therefore contains a cycle, hence has at least four edges. The gauge-invariant multiplicity is bounded above by the dimension before projection, prod_e (l_e+1)^2.

Let q=(beta/4)^n, and b(q)=(1+q)/(1-q)^3-1 be the full positive-degree link sum. In the line graph of the cubic lattice each edge has at most 10 neighbors. At a specified root edge there are at most 10^(2(s-1)) connected supports of s edges: choose a deterministic spanning tree in each connected set and record its depth-first walk, which determines the visited set. With N_l=3M^3 and 100 b(q)<1, the sum of weights of connected supports of size at least four is bounded by

    H_n = N_l 10^6 b(q)^4 / (1-100 b(q)).

A whole support is a compatible set of components. Dropping all compatibility restrictions and summing as unordered components bounds Tr K^n by exp(H_n), including the vacuum 1. For the upper trace on a sector, singular-value comparison applied to K^(1/2) A gives lambda_i(T)<=lambda_i(K) in that sector, because A is a contraction and commutes with spatial symmetries. In the T1/T2 sum space it follows that Z_V(n)<=exp(H_n)-1 (the kinetic vacuum is not in that space). Likewise Z(m)<=exp(H_m), and Z(m+n)>=lambda0^(m+n). In particular the exact test in #200 obeys

    Z_V(n) Z(m) / [3 Z(m+n)]
       <= (exp(H_n)-1) exp[H_m+beta N_p(m+n)]/3.

At m=n=2 the checker certifies that this upper bound is below 10^-5 in each case: side 4 with beta=1/100; side 6 with beta=1/300; side 8 with beta=1/800. The approximations to the rigorous upper bounds are 6.90e-8, 9.87e-11 and 3.29e-14, respectively. Exponentials used in the certificate are upper-bounded rationally by (1-x/k)^(-k) and exp(x)-1<=x exp(x). The bounds are not claims of measured partition values.

## Exact first coefficient in the cubic trace

At fixed M, the kinetic total-degree-four subspace consists exactly of degree-one simple four-cycles, with one intertwiner at each degree-two vertex. Four-cycles are elementary plaquettes plus straight wrapping loops only when M=4. These loop traces are independent (different Peter-Weyl edge supports), and spatial rotations permute them with no orientation sign for SU(2) traces. Both inversion parities combined can be counted using only the proper rotation group: an isotypic dimension for a triplet is 3/24 times the sum of its character times the number of fixed four-cycles. Exact loop enumeration gives:

| spatial side M | dim T1 at degree four | dim T2 at degree four |
|---|---:|---:|
| 4 | 75 | 90 |
| 6 | 234 | 252 |
| 8 | 564 | 588 |

Each of these states has kinetic eigenvalue (I_2/I_1)^4. Higher total degrees have trace O_M,n(beta^(5n)) by the unprojected link generating function. Conversely A>=exp(-beta N_p), so the same singular-value comparison with A^-1 gives lambda_i(T)>=exp(-2 beta N_p) lambda_i(K) sectorwise. For fixed M,n this proves Z_V(n)=(dim T1+dim T2)(beta/4)^(4n)(1+O_M,n(beta)) as beta decreases to zero. Since Z(m) and Z(m+n) tend to 1, the normalized three-trace certificate has precisely one third of that leading coefficient. No series convergence uniform in growing M is asserted.

## What fails on the continuum route

The component bound requires small b(q), and the estimate includes exp(beta N_p(m+n)) because it compares different traces to a coarse vacuum estimate separately. The examples are in a regime of decreasing beta with increasing side, not the weak-coupling trajectory. Neither this separate-trace bound nor the beta->0 expansion controls the Wilson continuum scaling of the required normalized test. Next needs a relative cancellation of the bulk free energy *between* the three traces at weak coupling, plus the independent signed-shear thermal estimate of #200.
