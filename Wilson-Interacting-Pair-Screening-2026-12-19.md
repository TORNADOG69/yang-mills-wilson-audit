# Conditional screening for interacting Wilson link pairs

Follow-up to [draft #229](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/229). This note gives an endpoint comparison for sparse interacting pairs in the actual conditional Wilson law. It is not a statement about full Wilson shear decay or the mass gap.

## Setting and claim

Choose pairs of opposite parallel spatial links in one plaquette, continued through time. Separate the pairs so no spatial plaquette meets distinct pairs. Freeze all temporal links and the other spatial links. In unit quaternion coordinates each pair is a two-track ladder: three frozen spatial staples give a unary field $h_i n_i$ at every vertex, the common plaquette is a rung, and temporal plaquettes link consecutive vertices on each track. Every interaction is of the form $\beta q_i\cdot R_{ij} q_j$ for a fixed orthogonal map $R_{ij}$. Distinct ladders are independent given the spectator history.

On a good run, $h_i\ge 2.98$, and the angle between $n_i$ and $R_{ij}n_j$ on each internal rung and temporal bond is at most $0.02$. The exterior endpoint link values are arbitrary. For the unrestricted positive bridge partition $K_\ell(x,y)$ through $\ell$ layers, the log cross-odds obey

$$
\sup_{x,x',y,y'}\left|\log\frac{K_\ell(x,y)K_\ell(x',y')}{K_\ell(x,y')K_\ell(x',y)}\right|
\le C\beta\theta^\ell+C\ell e^{-c\beta},\qquad \theta<1.
$$

Here $\beta$ is sufficiently large, $\ell$ exceeds fixed endpoint padding, and the cap-removal error $C\ell e^{-c\beta}$ is small. In particular, sufficiently long $O(\log\beta)$ good runs give strict projective contraction, uniformly in endpoint values and common positive endpoint weights.

## Proof

**Temporary cap and uniform escape.** Use caps of radius $0.55$ about the unary axes. A connected component of $m\ge2$ links outside these caps has at most $m+2\le2m$ outgoing edges, by degree three and connectivity. Compare every tuple in the bad component with every tuple of replacement spins in radius-$\beta^{-1/2}$ caps. The increase in the unary exponent divided by $\beta$ is at least $[2.98(1-\cos 0.55)-o(1)]m$. The loss on edges to cap-good vertices is at most $2[1-\cos(0.57+o(1))]m$; these constants are approximately $0.4395$ and $0.3162$ per vertex respectively. The internal loss is at most $\tfrac32[1-\cos(0.02+o(1))]m$, leaving a fixed positive margin. At most four arbitrary fixed outer temporal edges can cost another $8$, absorbed for component size above a fixed constant.

For an isolated interior bad site, all three neighbors are cap-good. Its conditional tilt angle from its axis is at most

$$
 \arctan\frac{3\sin 0.57}{2.98+3\cos 0.57}<0.30,
$$

and the tilt strength is at least a positive multiple of $\beta$. The probability of falling outside radius $0.55$ is exponentially small. For a fixed larger component shape and fixed outside values with cap-good boundary, the replacement integral gives an upper probability bound $(C\beta^{3/2})^m e^{-c\beta m}$, accounting for the thermal cap Haar volume. The exponential count of connected shapes is absorbed by this bound. Small components touching an outer endpoint cannot enter the middle once a fixed number of layers is set aside. Summing over middle vertices gives a uniform probability $O(\ell e^{-c\beta})$ that any middle spin falls outside its cap. No cap is imposed on the short end strips.

**Capped middle.** At each interior vertex, the intrinsic Hessian of the one-site negative log density is bounded below by $\beta[2.98\cos 0.55+3\cos(1.12)]>3.84\beta$. At a boundary vertex with one arbitrary outside value it is at least $\beta[2.98\cos 0.55+2\cos(1.12)-1]>2.41\beta$ with only two updated neighbors. The same lower bounds hold under interpolation of fixed boundary fields through the unit ball. On a convex cap the Neumann Poincaré inequality from this Hessian bound controls variances of Lipschitz tests. Differentiating in one neighbor gives the covariance with a linear score of Lipschitz norm at most $\beta$ times the neighbor speed, so the $W_1$ influence coefficient is at most $\beta$ divided by the Hessian bound. The row sums are strictly below one. Iterating the influence comparison makes the left internal mean vary by $O(\theta^\ell)$ under arbitrary right endpoint changes; fixed padding is absorbed in the constant.

Differentiate the log capped partition along a straight interpolation of left endpoint fields. Its derivative is $\beta$ times the corresponding neighboring rotor mean paired with the endpoint increment, including the fixed transport. Comparing two right endpoints and integrating gives the log cross-odds bound $C\beta\theta^\ell$. The two short end strips compose as positive kernels and cannot increase projective diameter. The uniform escape bound changes each log partition by $O(\ell e^{-c\beta})$ when the cap restriction is removed. This proves the stated unrestricted estimate.

## Use and remaining problem

Good blocks compose by positive-kernel projective contraction. A fixed-threshold plaquette-defect witness controls each failure of the good-run condition: low-defect pure spatial staples are close to the actual link, and the shared rung and temporal plaquettes enforce transport alignment. The good event itself depends only on frozen links. Applying the buffer estimate to typical histories requires a joint defect-count bound, not just a marginal one-plaquette probability.

For separated signed insertions, conditional screening estimates the first term in

$$
\operatorname{Cov}(F,G)
=\mathbb E\operatorname{Cov}(F,G\mid\mathcal E)
+\operatorname{Cov}(\mathbb E[F\mid\mathcal E],\mathbb E[G\mid\mathcal E]),
$$

where $\mathcal E$ is the spectator history. The second term may still carry slow shear. Integrating out a pair creates spectator interactions and does not restore the original ladder factorization for a subsequent elimination. The full fixed-physical-distance Wilson shear bound remains open.
