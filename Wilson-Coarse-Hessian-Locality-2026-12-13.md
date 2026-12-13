# Spatial locality of the full one-step Wilson Hessian

13 December 2026 · [Base 9179cb5](https://github.com/TORNADOG69/yang-mills-wilson-audit/commit/9179cb5593f0142879f2ab711a8b5b726b520b69) · Builds on [#66](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/66), [#68](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/68), [#70](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/70)

The error in the comparison of full and restricted Hessians in #70 was only entrywise. There is a way to obtain exponential decay in distance as well. It uses the union of the bad sets of **two** conditional configurations and random exchanges between them. No Ising pair-interaction assumption or positivity of multispin couplings is needed.

## 1. Statement and prerequisites

Use the factor-two normalized comb average on even periodic sides $N\ge6$, product Haar density $Z(V)$ of the blocked Wilson weight and its restriction $Z_g(V)$ as in #70. Let $F=-\log Z$, $F_g=-\log Z_g$. Derivatives use local unit exponential coordinates on coarse links. For a sufficiently small fixed coarse plaquette bound, large enough $\beta$, and all coarse links $e,f$,

$$
 |\partial_e\partial_f(F-F_g)|\le C e^{-c\beta-\kappa d(e,f)} .       \tag{1}
$$

Here and below all positive constants can depend on the fixed block geometry and chart radius. They are independent of side, holonomy and $\beta$. Use coarse graph distance between tails. In particular (1) is summable in either index uniformly in the volume. Combining with #68 gives

$$
 \left|\partial_e\partial_f\left[
 F-\beta S^*+L^*-\tfrac12\log\det H\right]\right|
       \le C \beta^{-1} e^{-\kappa' d(e,f)}.                         \tag{2}
$$

$S^*$ is the minimized fine action on the good domain, $L^*$ the log Haar and projection Jacobian there, and $H$ the fiber Hessian at that minimum. This is a one-step result around small **coarse** plaquettes, including all fine configurations. The theorem gives no spectral bound on propagation of the coarse variables.

We use three specific estimates from the preceding notes.

1. In the good chart, the density has a product of balls as its coordinate domain. The logarithm is a sum of smooth bounded-range terms with derivatives $O(1+\beta)$ of the fixed orders used below. With arbitrary good boundary data, the conditional covariance estimate (4) of #68 holds uniformly for any subset of sites. Its proof applies on the restricted coordinates with the Hessian principal submatrix.
2. In the full conditional integral at fixed $V$, the probability of prescribed defects $g_Y\ge a$ at $k$ specified sites is at most $e^{-c\beta k}$ by (9) of #70, at any sufficiently small fixed $a>0$. The chart failure at a site implies one such defect there or at a nearest neighbor. Indeed its variables are the internal links, outgoing nonpivot crossings and outgoing sheet signs. A small defect at all those sites forces the plus branches and small logarithms.
3. For derivatives of order $j=1,2,3$ on at most two coarse links we have
$$
                      |\partial^j F|\le C(1+\beta)^j.               \tag{3}
$$
For clarity, the third order follows by exactly the local cutoff argument of #70. In its Fourier estimate the decay per four-vector frequency is $(1+|p|)^{-8}$, and $\int_{\mathbb R^4}|p|^3(1+|p|)^{-8}dp$ is finite. This gives a third derivative of the bad-density terms with the same exponential suppression in the repair comparison. On the good local cutoff, three derivatives of the pivot formula cost at most $C(1+\beta)^3$ relative to the density. Combine the normalized derivatives for the logarithm. This also proves continuity through third order. The restricted counterpart follows immediately by fixed-domain differentiation. Take the coarse bound with slack for the variations below.

## 2. A product of densities as an exchange experiment

Choose two values on each of $e$ and $f$, all four combined coarse configurations within the allowed neighborhood, with all other links common. Let $Z_{ij}$ be the four densities. We prove for $e,f$ far enough apart

$$
 \frac{|Z_{00} Z_{11}-Z_{01}Z_{10}|}{Z_{00} Z_{11}+Z_{01}Z_{10}}
               \le C(1+\beta)^C e^{-\kappa d(e,f)} .               \tag{4}
$$

Use two copies. At each of the two links a sign selects which copy takes value 0, the other copy taking value 1. Give the signs and the copies their joint unnormalized weights from the two fiber integrals with equal counting weights on the four choices. Then the signed ratio on the left before absolute values is the expectation of the product of the two signs. Conditional on the two signs the copies are independent full fibers.

We can first work at almost every choice of the common background and the four values using the pivot disintegration. In particular this avoids all exceptional sets of conditional measure. Since the final estimate is uniform and the densities continuous, it extends to every choice in the interior. The two copies use a common product reference in the following coordinates at each site.

* Keep internal nontree links in root frames. Write the outgoing nonpivot crossings as $Y_j V_e$ for independent Haar coordinates $Y_j$.
* Keep an outgoing sheet sign for each pivot with counting measure. Evaluate the two roots of #66, with zero weight for missing or nonpositive roots. Discard the null critical cases in the disintegration. The density includes the pivot Jacobians.
* A site is good if its stored group variables belong to the fixed log balls and all stored signs are plus. This local classification does not require the computed root to be regular when a neighbor is bad. Every formula involving only good data is regular and positive, as in #68.

Each factor of the joint weight has fixed finite range in these variables, including the output values on which it depends. Choose a fixed integer $r_0\ge2$ strictly greater than every factor diameter, including the tail sites of those output arguments. Gather the two distinguished link tails into a seed set $S_0$. Let $B$ consist of sites bad in at least one copy. Form

$$
                     D=N_{3r_0}(B\cup S_0),\qquad T=D^c.
$$

For any prescribed $U$ outside the fixed seed neighborhoods,

$$
                         \Pr(U\subset D)\le e^{-c\beta |U|}.         \tag{5}
$$

Indeed retain greedily a positive fraction with pairwise disjoint neighborhoods of radius $3r_0+1$. For each retained site choose a defect witness thereabouts and a copy. Conditional on the two signs the estimate of item 2 and independence give the exponential bound after summing the bounded choices per witness. Adjust $c$ and $\beta_0$ and average over signs. This bound is for the original experiment, before any auxiliary graph is sampled.

## 3. Exact law of exchanges given the removed region

Join sites in $D$ at distances at most $2r_0$. At a fixed $B$, integrate the coordinates on $T$ in each copy over their good product domains. Freeze the remaining pair of records on $D$ up to exchanging the copies independently on each connected component of $D$. Exchange the sign choices at seeds along with the records in their component. These operations preserve the union $B$, the reference measure and all validity tests on factors wholly in $D$. In fact for each such factor the product over the two copies stays unchanged, since its sites lie in a single component. One may formalize this conditioning simply by averaging over the finite group of component exchanges in both numerator and denominator. Stabilizers cause no multiplicity correction because each group element is counted once.

Every factor meeting $T$ sees only good sites and common coarse links. Its exterior arguments from $D$ are in a good collar. Thus after freezing the records, the relative weights of the exchange signs $\sigma$ are proportional to

$$
                   \exp \Phi(\sigma),
$$

where $\Phi$ is the sum of two log integrals over $T$ with the exchanged boundary data. The functions of the two seed signs in (4) become their fixed initial product times the two component signs. This conditional description holds for almost all records of positive weight, even if some factors deep inside $D$ are very large. If $T$ is empty the relative weights are constant.

Extend $\Phi$ to **independent site signs** on $D$ for the good boundary records alone, ignoring signs on sites that never enter a factor touching $T$. Restricting signs to be constant on each component recovers the needed function. It is even under simultaneous reversal. For distinct sites $i,j$ of $D$, uniformly in the remaining signs, the mixed difference satisfies

$$
                |\Delta_i\Delta_j\Phi|\le C(1+\beta)e^{-\kappa d(i,j)}. \tag{6}
$$

Indeed interpolate the two boundary records at $i$ and $j$ in their good log balls. The mixed derivative of each log integral is the expectation of a local second derivative plus the covariance of two first derivatives. The direct term vanishes beyond fixed range. Each first derivative has a fixed stencil and gradient $O(1+\beta)$. Apply item 1 to obtain (6) by integrating the interpolated derivatives. No interior sign or singular pivot is interpolated in this calculation.

## 4. A multispin expansion with explicit connection probabilities

For clarity we prove the needed expansion rather than assume any pair form of the effective interactions. Fix an ordering of the sites of $D$. Telescope $\Phi$ from all positive signs, setting each site $i$ to its target sign with all later sites still positive. In the increment for $i$, telescope the earlier signs again, starting at all positive and setting the earlier sites in order of increasing distance from $i$, breaking ties deterministically. This yields a constant, one-site terms and terms $h_{ij}$ with

$$
 \|h_{ij}\|_\infty\le C(1+\beta)e^{-\kappa d(i,j)},\qquad
 \operatorname{supp} h_{ij}\subset D\cap N_{d(i,j)}(\{i\}).
$$

Indeed the latter increment is a mixed sign difference, possibly zero, with the already set earlier signs inside that radius. Average every term with its value after simultaneous reversal. Their sum is unchanged by evenness, their norms do not increase and one-site terms become constant. Each remaining term is even on its support. Now identify the signs on each component as required.

For each such term introduce an active or inactive indicator by expanding

$$
            e^h=e^{\min h}\big[1+(e^{h-\min h}-1)\big].
$$

The terms are nonnegative. Given the signs, the indicators are independent, with activation probability at most $\min(1,2\|h\|_\infty)$. Draw an active hyperedge connecting the sites of its support, retaining the deterministic edges within components of $D$. Given the indicators, flipping an entire connected component of this graph preserves the weights because each active factor is even. The conditional expectation of the product of seed signs therefore vanishes unless the seeds connect. Its absolute value is at most the connection probability.

For two specified sites $x,y$ the sum of upper activation bounds of all candidate hyperedges containing both is at most

$$
                        C(1+\beta)e^{-\kappa_1 d(x,y)}.             \tag{7}
$$

Indeed the radius must be at least $d(x,y)/2$. For each integer radius $r$ the center is within $r$ of $x$ and the second index within $r$ of that center. At most $C(1+r)^8$ choices occur. Enlarge the constant to include deterministic edges of length at most $2r_0$. The bound also applies to any conditional record and any sign assignment.

## 5. Averaging the rare sites

A connection gives a path $x_0,\ldots,x_m$ of distinct sites of $D$ between the two tails, with each step using a deterministic edge or a **distinct** active hyperedge. Take a shortest path after making every hyperedge a clique. Repeated use could be shortened. Conditional independence given signs and the union bound over these distinct choices bound the probability for a fixed path by the product of (7), times the indicator that its sites lie in $D$. Averaging over the conditional experiment returns the original marginal of $D$. Use (5) on the path sites outside the two fixed seed neighborhoods. There are at least $(m+1-K)_+$ such sites for fixed $K$.

Summing over paths, reserve half of the exponential decay per step for the total endpoint distance and sum the other half over all sites using the uniform polynomial volume bound. This gives an upper bound

$$
 e^{-\kappa_1 d(e,f)/2}
 \sum_{m\ge1} [C(1+\beta)]^m e^{-c\beta(m+1-K)_+}.
$$

The sum is bounded by a fixed polynomial in $1+\beta$ for large enough $\beta$. This proves (4). The argument counts marked sites along a connecting path only. It has no volume penalty for isolated defects elsewhere.

## 6. Recovering the Hessian

Let $d=d(e,f)$. For $d\ge A\log(2+\beta)$ with $A$ sufficiently large the bound in (4) is below $1/2$. Since the ratio is the absolute hyperbolic tangent of half the mixed log difference, the difference of four values of $F$ is bounded by $C(1+\beta)^C e^{-\kappa d}$ uniformly in the size of the two variations inside the neighborhood. Take equal small increments $h=h_0 e^{-\kappa d/3}$ in the desired local coordinate directions. Divide by $h^2$ and use (3) to bound the finite difference error by $C h(1+\beta)^3$. Thus

$$
                   |\partial_e\partial_f F|
                      \le C(1+\beta)^C e^{-\kappa_2 d}.
$$

For shorter distances (3) suffices after enlarging the polynomial. For $F_g$ the same type of estimate follows directly by differentiating the restricted product integral at fixed logarithms and applying item 1 to the local scores. In particular this proof need not estimate any differentiated density through an inverse critical Jacobian.

Finally take the geometric mean of this polynomial-times-exponential bound on the difference and the entrywise $Ce^{-c\beta}$ estimate of #70. Absorb the polynomial into the $\beta$ exponential to obtain (1). This proves (2) with a possibly reduced spatial exponent.

## 7. Exact remaining issue

The full one-step comparison now has a spatially summable Hessian error on small coarse curvature. The initial Wilson action, its finite range and its particular defect cost were used. Iterating requires control of the generated interactions and defects with running scales. In particular exponential localization of **derivatives of an effective action** does not imply exponential decay of correlations under that action. The latter needs an infrared argument. The missing physical bound remains (6) of [#64](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/64).
