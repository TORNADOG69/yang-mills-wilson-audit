# Coordinate-anchored all-order corridor bound (2026-12-16)

**Scope.** A conditional Gaussian input for the one-step fiber route in [#150, Lemma SC](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/150). This gives the landing-weight sum directly, even for corridors of unbounded size. It is not NG2 for the interacting gas, does not establish that a second RG step preserves the required hypotheses in [#155](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/155), and is not the relative physical shear estimate in [#64, §4, (6)](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/64).

## Inputs

On a finite block lattice (possibly periodic), with bounded fiber dimension per block, let A be a positive finite-range Gaussian precision with volume-uniform bounded row sums and assume every Dirichlet inverse has the bound |(A_QQ)^(-1)(x,y)| <= c exp(-gamma d(x,y)). Coordinates in the same block may have distance zero. This is the Dirichlet decay input of the existing one-step route, not an assertion for the full Wilson measure. Use the lattice metric with its uniform polynomial volume growth. Fix 0 < eta < mu < gamma. Write ||B||_v = sup_x sum_y |B(x,y)| exp(v d(x,y)), a submultiplicative norm by the triangle inequality. Let J_v = ||A||_v and B_v be a common upper bound on ||(A_QQ)^(-1)||_v for all Q, including the full covariance C. Both are finite uniformly for v <= mu. This is the usual role of the [weighted resolvent bound](https://pmc.ncbi.nlm.nih.gov/articles/PMC10917870/#Sec19).

Let R_j be arbitrary disjoint corridors, pairwise distance at least D. X is the common exterior of their union. For T a subset of corridor labels let C_T and m_T on X denote the covariance and mean when conditioning on R_T, at consistent prescribed values b (unconditioned mean zero). Define Delta_P by Boolean Möbius inversion over T. Let L(x,y;P) be the shortest metric itinerary connecting x to y and visiting at least one coordinate of each corridor in P, and use L(x;P) if the endpoint is free.

## Proved bounds

Put K_v=J_v+J_v^2 B_v. For any h>=1, set p=h K_eta B_mu exp[-(mu-eta) D]. If p<1, then

    sup_x sum_y sum_{|P|>=2} h^|P| exp(eta L(x,y;P)) |Delta_P C(x,y)|
        <= B_eta^2 h K_eta p/(1-p),
    sup_x sum_{|P|>=2} h^|P| exp(eta L(x;P)) |Delta_P m(x)|
        <= ||b||_infty B_eta h K_eta p/(1-p).

No bound on corridor diameter or number, or counting of nearby unit labels, is necessary. Both inequalities still hold if every Delta is based at a fixed additional conditioned region: first take its Dirichlet precision and center the common Gaussian, using the residual boundary values for b. For based mixed derivatives of the Boolean multi-affine extension, fix h>1. At any z in [0,1], the sum over |P|>=2 of (h-1)^|P| times the weighted derivative is at most the same right hand side. Indeed d_P is the sum over Q containing P of Delta_Q times products of z; L for P is <= L for Q and sum over P subsets of Q of (h-1)^|P| is h^|Q|. For based conditioning the constants stay uniform but the residual b bound must be supplied.

## Proof

1. Set D_j=C(R_j,R_j) and O_jk=C(R_j,R_k) for j!=k, zero otherwise. Controlling D_j inverse in the ordinary Hilbert norm alone loses the landing point inside a long corridor. Instead use the exact Schur identity D_j^(-1)=A_Rj,Rj−A_Rj,Q (A_QQ)^(-1) A_Q,Rj with Q the complement in the reference domain. Weighted row submultiplicativity gives ||D_j^(-1)||_eta <= K_eta. The direct sum has the same bound. The off-diagonal O satisfies ||O||_eta <= B_mu exp[-(mu-eta)D], since each entry belongs to different corridors and all coordinates are counted once.
2. The conditional covariance correction is −C_X,R_T (D_T+O_T)^(-1) C_R_T,X; for the conditional mean replace the rightmost covariance by b. Expand the inverse in D_T^(-1)(−O_T D_T^(-1))^n. Absolute row convergence follows from p<1. With all coordinates written out, each term has n cross-corridor jumps and visits at most n+1 distinct corridor labels. It is present exactly for T containing its visited labels; hence Möbius inversion selects paths whose visited set is P, including paths that revisit a label.
3. For such a path the sum of metric lengths of its elementary coordinate legs bounds L. Taking absolute values, allocate exp(eta d) to each leg and h^(n+1) for the label weight. Sum each coordinate in order, bounding C by B_eta, D^(-1) by K_eta, and each O by its weighted row bound. For |P|>=2 use n>=1; the resulting geometric series is p/(1-p). The same argument ends with ||b||_infty for the mean. This counts all orders without a factorial, and does not require replacing a long corridor by a point.

## Check and next target

As a numerical algebra check, 40 scalar Dirichlet chains (length 43 to 50, positive random diagonals 3 to 4, off-diagonals between −0.70 and −0.15) with corridor sets {3,4,5}, {18,19}, {33,34,35} were inverted on all eight subsets. Using eta=0.15, h=2 and the directly computed ||O||_eta upper bound from the covariance tail at the corridor gap, 238,000 coefficient evaluations gave a largest ratio of the unstrengthened weighted sum (weight exp(eta |x−y|)) to its geometric upper bound below 0.0053. The stronger itinerary inequality is analytic, not inferred from this check. This was not a four-dimensional Wilson simulation.

Feed these anchored coefficients into #150's complex-Gaussian perturbation for sources with two fixed supports. A sum for a single covariance or mean coefficient is not a bound for the full log activity: one still needs a cluster estimate preserving the weights of the two endpoints, and control of the signed normalization after summing actual Wilson large-field weights. No new beta threshold is claimed.
