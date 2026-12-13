# A flux test for the one-step Wilson Hessian at flat background

13 December 2026 · [Base 9179cb5](https://github.com/TORNADOG69/yang-mills-wilson-audit/commit/9179cb5593f0142879f2ab711a8b5b726b520b69) · Builds on [#62](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/62), [#68](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/68), [#70](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/70), [#72](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/72)

An exponentially localized Hessian need not be bounded by the curl energy. Even annihilating gradients does not immediately exclude a term **linear** in momentum. The normalized path average uses an ordered comb, so we avoid assuming reflection symmetries of the blocked action. Quantized abelian flux and periodicity of a holonomy angle remove the linear term.

## 1. Result

Use a coarse torus of side $n\ge3$ in four dimensions and fine side $2n$. Keep the full normalized-comb blocking of #72 at Wilson coupling $\beta$ with energy per fine plaquette $1-\Re U_p$ in unit quaternions. Write its negative log density relative to product Haar, up to constants, as

$$
 F_n=\beta S_n^*+\Gamma_n+R_n,\qquad
 \Gamma_n=\tfrac12\log\det H_n-L_n^* .
$$

Here the star, fiber Hessian and log Jacobian are those of #68. At **identity** let $K_n(A)$ be the Hessian of $A$ in link exponential coordinates, and $d$ the ordinary lattice curl. For every zero-mean one-form $b$ and $\beta$ above a fixed threshold,

$$
 \begin{split}
 \|db\|^2 &\le K_n(S_n^*)[b,b]\le(\pi/2)^{12}\|db\|^2,\\
 |K_n(\Gamma_n)[b,b]|&\le C\|db\|^2,\\
 |K_n(R_n)[b,b]|&\le C\beta^{-1}\|db\|^2.                          \tag{1}
 \end{split}
$$

Thus the full Hessian on these fields lies between $\beta-C$ and $(\pi/2)^{12}\beta+C$ times the curl form. The mean is taken separately in each direction. At any **flat** connection $V$ including nontrivial periodic holonomy, use left exponential coordinates. The first estimate holds with $d_V$ on all fields. For the last two estimates on all fields replace $\|db\|^2$ on the right by

$$
                   \|d_V b\|^2+e^{-\kappa n}\|b\|^2.               \tag{2}
$$

All norms are counting norms. The constants are independent of $\beta,n,V$. The finite-size term matters even for periodic harmonic modes. The estimates constrain a quadratic part of one effective action. There is no positive physical gap conclusion.

## 2. Local comparison with a different exterior or side

We give the details because decay of individual Hessian entries in one volume alone would not justify replacing the exterior. Suppose two allowable coarse backgrounds agree in a ball of radius $r$ (or congruent embedded boxes), possibly on different tori. Allow fixed local gauge changes to obtain the agreement. Take a change on at most two links in a fixed inner portion at distance at least $r/2$ from the boundary, made in both copies. Assume the initial and modified backgrounds are all in the small-coarse-curvature range of #72 with slack. Write $Z^a_0,Z^a_1$ and $Z^b_0,Z^b_1$ for the corresponding densities. Then

$$
 \frac{|Z^a_0 Z^b_1-Z^a_1 Z^b_0|}{Z^a_0 Z^b_1+Z^a_1 Z^b_0}
                  \le C(1+\beta)^C e^{-c r}.                       \tag{3}
$$

Here is a boundary version of the exchange proof of #72. Assign the modification to one of the copies by a single sign with the joint unnormalized weights in (3). Work only inside the common box. Keep the exterior records fixed, place a collar wider than ten interaction ranges in the removed set, and wire that collar to a fixed sign. Add the same fixed neighborhoods of the modified tails and the union of the two bad sets as in #72. Wire the modified tails to one another. Exchange the records in each nonboundary component, including the assignment sign in the component of the modification. This preserves the product of all factors wholly within a removed component and any factor crossing the outer boundary. If a seed is already connected to the wired collar, use the trivial bound one for this conditional bias.

Otherwise the remaining integration is over the same good product domains in both copies. At their interface with the removed sites all records are good because the removed sets include the enlarged bad neighborhoods. The collars are taken inside the common box. For the sign expansion allow the good boundary records on the inside of the fixed collar to have formal site signs too. The sum of the two good log integrals is even under simultaneous reversal of all these signs, because all factors touching the remaining region have matching backgrounds. Set the wired boundary signs back to plus after the even hyperedge expansion. Every active component disconnected from the boundary can still be flipped. Thus the conditional sign expectation is bounded in absolute value by the probability of a path to the collar.

The mixed difference bound and exponentially summable edge bound in Sections 3–4 of #72 apply without change. Stop paths on their first visit to the fixed boundary neighborhood. The intermediate sites away from the bounded seed neighborhoods still require bad witnesses as in (5) of #72. If the two seeds are far apart, start the connecting path at its last exit from the wired seed set. There are at most two starting tails. The same path sum reserves half of the spatial exponent for distance to the collar, and the rest sums over all endpoints with no volume factor. This proves (3). The disintegration argument can first be run at almost every common interior and each exterior, by Fubini in these parameters, then extended by continuity. Local gauge alignment is legitimate since the change of variables acts by left and right multiplication and rotates left variation frames by the adjoint at the tail. The restricted chart is invariant under those frame changes as well.

Consequently for first or second derivatives in the common frames the difference of the two local derivatives of $F$ is at most

$$
                          C(1+\beta)^C e^{-c r}.                   \tag{4}
$$

For $r$ larger than a sufficiently large multiple of $\log(2+\beta)$ take a logarithm in (3) as in #72. Difference quotients with increments $h_0 e^{-cr/3}$ and the third derivative bound there give (4) with reduced exponent. For smaller $r$ enlarge the polynomial. A uniform third derivative bound $C(1+\beta)^3$ also holds on **three distinct** links. In #70 take the cutoff at their at most six endpoints, using $b=a/14$ in the artificial-root count. The frequency integral allows three derivatives, and a differentiated regular pivot costs a bounded factor times $1+\beta$. The other estimates in the rooted comparison have fixed seed count. This proves the extension used below.

## 3. Retaining the inverse coupling gain across volumes

For Hessian entries the localized bounds of #72 give $|K_n(R_n)_{ef}|\le C\beta^{-1}e^{-c d(e,f)}$ throughout the small-coarse-curvature region (here $K_n$ also denotes the Hessian at the given background). The $\Gamma_n$ entries have the same bound without $\beta^{-1}$ by (3) of #68, finite-range differentiation and exponential decay of the inverse fiber Hessian in the log determinant traces. We need (4) for their differences **with** these respective prefactors.

For this purpose a further coefficient, without any locality estimate, suffices. Entrywise, uniformly in the background and volume,

$$
       K_n(F_n)=\beta K_n(S_n^*)+K_n(\Gamma_n)+\beta^{-1}B_n
                          +O(\beta^{-2}),\qquad |(B_n)_{ef}|\le C.  \tag{5}
$$

Here are details of the finite-order extension. The difference between full and good second derivatives is exponentially small by #70. In the good integral use $y=\sqrt\beta(z-z_*)$ and $\tau=\beta^{-1/2}$. In the moment recursion of #68 expand the local error $T_j$ through $\tau^3$ with $O(\tau^4)$ remainder in every fixed $L^p$. The coefficient at power $l\ge1$ is a polynomial of parity $l+1$ modulo two from differentiating $S$ and $L$. All fixed moments are uniform and tails cost arbitrary powers there. To expand the expectation of a monomial to any order $q\le3$, remove one factor by that recursion. The ordinary derivative term lowers degree by two at the same order. Every error term at order $l\ge1$ only requires order $q-l$ in the resulting expectation. Induct first in order, then in degree, using the absolute row sum of the inverse Hessian. This gives a uniform $O(\tau^{q+1})$ remainder at every fixed degree. The coefficient at power $l$ vanishes unless the monomial degree has parity $l$, by the recursion and the centered Gaussian base case.

Expand both moving scores (6) of #68 through $\tau^3$ with $O(\tau^4)$ remainder in $L^2$, by the same Taylor estimate on each bounded stencil. Apart from their deterministic leading terms the polynomials at order $l$ have parity $l$. Their absolute coefficient sums are bounded independently of the side by the localized minimum derivatives. In covariances discard deterministic constants before truncating. Apply the preceding ordinary moment expansion to the expectations and products. Odd powers vanish, and the order-zero term is the log Jacobian and log determinant derivative already computed in #68. This proves (5), without any formal infinite perturbation series.

For two entries compared in (4), evaluate (5) at $u,2u,3u$ with $u=u_0 e^{\epsilon r}$. Inverting the fixed three-by-three matrix with rows $(j,1,1/j)$ bounds the differences of the coefficients multiplied respectively by $u,1,u^{-1}$ by $C(u^C e^{-c r}+u^{-2})$. Taking $\epsilon$ small gives exponential agreement for all three coefficients, including $B_n$. In particular for the actual coupling $\beta$, the difference of entries of $\beta K(R)$ is bounded both by $C(1+\beta)^C e^{-cr}$ using (4) and the first two coefficients, and by $Ce^{-cr}+C/\beta$ using (5). Split at $\beta=e^{\epsilon' r}$ with $\epsilon'$ small. This gives

$$
 |\Delta K(\Gamma)|+|\Delta (\beta K(R))|+|\Delta K(S^*)|
                          \le C e^{-c' r}.                         \tag{6}
$$

Only the integration coupling is varied. The blocking map, the background and the chart domain in these comparisons are fixed.

## 4. The flux argument at identity

First fix any sufficiently large $\beta$. At identity the full Hessian has a translation-invariant infinite-volume kernel $K_{\mu\nu}(x)$ by (4) and spatial decay. Global color rotations make it scalar in color. Coarse translation invariance follows by shifts by two fine sites. In this section take its color entry along one fixed unit imaginary quaternion $T$. Use the convention that $x$ is the tail of the second link relative to the first.

Gauge invariance at identity gives zero first derivative by global conjugation and annihilation of infinitesimal gradients by the Hessian. Testing compactly supported gradients and passing to the limit yields

$$
 \widehat K(p)q(p)=0,\qquad q_j(p)=e^{ip_j}-1.
$$

The exponential kernel has a differentiable symbol. Taking $p$ along each axis shows $\widehat K(0)=0$ and $\partial_{p_\nu}\widehat K_{\mu\nu}(0)=0$. To show all the other first moments vanish we use periodic backgrounds rather than an assumed parity of the comb.

Fix distinct axes $a,b$, and let $B=2\pi/n^2$. On the $n$-torus use commuting links
$$
 V_b(x)=\exp(T B x_a),\qquad
 V_a(x)=
 \begin{cases}
 \exp(-T n B x_b),&x_a=n-1,\\
 1,&\text{otherwise}.
 \end{cases}
$$
Other directions are identity and coordinates range from 0 to $n-1$. All positive $(a,b)$ plaquettes are $\exp(T B)$ including the corner by quantization. Multiply every link in direction $\mu$ by $\exp(T\theta)$ for arbitrary $\theta$. No plaquette changes. About any chosen site, on an embedded box of radius $n/8$, the links can be gauged by commuting transformations to the unseamed formula $V_b(x)=\exp(T B x_a)$ in coordinates centered there, with all other links one. Indeed the quotient of the two abelian connections is flat on a simply connected grid. Such a gauge transformation can be extended arbitrarily as site values outside the box. The derivative in direction $T$ is unchanged.

It follows from (4) that the local derivative in direction $T$ on any $\mu$ link agrees up to $C_\beta e^{-c n}$ with a common number independent of site and $\theta$. Its sum over the $n^4$ sites is the derivative of a single-valued periodic real function of $\theta$. Integrating around the circle forces each of these local derivatives to be $O(C_\beta e^{-c n})$.

Now replace the background about one site by the unseamed formula inside radius $l=\lceil A\log n\rceil$ and identity outside. This is admissible for large $n$, including along interpolation of all its link angles from zero, since even at the cut the angles are $O(B l)$. By (4) the centered derivative is $O(C_\beta e^{-c l})$. Taylor expansion in this truncated background gives

$$
 B\sum_{x\ {\rm in\ box}} x_a\, K_n(F_n)_{(0,\mu),(x,b)}
           =O(C_\beta e^{-c l}+ C_\beta B^2(1+l)^{10}).
$$

The error uses only the three-link bound and the square of the sum of the absolute angles. Choose $A$ large and divide by $B$. Spatial decay and the finite-size comparison then give $\sum_x x_a K_{\mu b}(x)=0$. This works for every $\mu$ and $a\ne b$. Together with the Ward identity it proves that the whole first differential of the symbol at zero vanishes.

The same two cancellations hold for $K(S^*)$, $K(\Gamma)$ and $\beta K(R)$ separately. Indeed the coefficient kernels exist by (6) and their spatial bounds. Divide the full relation by $\beta$ and let $\beta\to\infty$, then subtract the classical part and repeat for the order-one term. The uniform exponentially summable bounds on $\Gamma$ and $\beta R$ justify both moment limits. The remainder follows by subtraction at each $\beta$.

## 5. From moments to the form estimate

For either kernel $A=\Gamma,\beta R$, its infinite symbol satisfies
$$
               \|\widehat K(A)(p)\|\le C |q(p)|^2 .
$$
Taylor expand on $[-\pi,\pi]^4$ and use the bounded absolute second moments and $|p|\le(\pi/2)|q|$. Since the Hermitian matrix kills $q$, projecting off $q$ bounds its form by $C|q\wedge b|^2$ also at $q=0$.

At identity the finite-volume kernel differs from the periodization of that infinite kernel by operator norm $C e^{-\kappa n}$. For tails within $n/16$ of the first use (6) in a common box of radius proportional to $n$ and take the larger torus to infinity. For farther tails sum the spatial exponential bounds, decreasing the exponent to absorb polynomial counts. The same comparison holds at any flat background by trivializing the embedded box, with the infinite kernel now periodized with the parallel transports on the cover. To spell this out, trivialize $V$ on the universal cover by products from one site. In that frame the lifted tangent fields have commuting orthogonal adjoint twists on translations by $n$ in each axis. The comparison near each site uses this same local frame, and the image terms outside the box have the same exponentially small norm. Left exponential coordinates transform linearly under the fixed gauge changes. The commuting twists are simultaneously diagonalizable over the complex numbers. On each resulting space the Fourier momenta are shifted by the twist phases divided by $n$. The same symbol estimate holds at all these real momenta, and $q\wedge b$ represents the covariant curl in that frame. This proves (2) for the two correction terms.

At identity and zero mean the only possible small denominator on the transverse subspace is bounded below by $4\sin^2(\pi/n)$. The exact finite Hessians of the correction terms kill gradients by gauge invariance and global color symmetry at identity. Remove gradients before absorbing $C e^{-\kappa n}$ into the curl form. This proves the last two inequalities of (1).

Finally, at flat $V$ the zero-log fine configuration of #68 is flat and stationary. The constrained second variation of the minimum is the minimum of the fine squared curl at fixed linearized averaged link, by strict positivity on the fiber. Trivialize on the cover as above. At each twisted momentum the coarse curl is the tent average of fine curls. Every fine exact two-form preimage of the prescribed coarse curl can be used at nonzero momentum, since the remaining link difference is a gradient lifted by arbitrary interpolation of the vertex values, using telescoping. Comb gauge can be imposed by an additional gradient zero at the roots. At zero momentum constant fine links of half the coarse amplitude have zero curl and realize the prescribed link variation. The alias calculation in [#62](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/62) applies at arbitrary real momenta, with the same factor-two aliases and counting normalization. Its bounds on the squared singular values on exact forms give the first inequality of (1) by minimum-norm inversion. This also gives spatial decay of the classical Hessian directly by the bounded-range Schur complement with exponentially decaying fiber inverse from #68.

## 6. Remaining question

This rules out a linear-momentum term in the infinite flat quadratic response without assuming that the blocking preserves all reflections. It provides a uniform *relative* estimate for the fluctuation correction at nonzero periodic momentum. It does not evaluate the running coupling through many steps, extend the relative bound to arbitrary curved backgrounds or establish long-distance decay under the resulting measure. The unresolved physical estimate is still the ordered ratio in [#64](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/64).
