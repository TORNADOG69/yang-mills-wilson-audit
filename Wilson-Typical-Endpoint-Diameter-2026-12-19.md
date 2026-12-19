# Large short-slab diameter persists on typical Wilson endpoints

19 December 2026 · [Base 9179cb5](https://github.com/TORNADOG69/yang-mills-wilson-audit/commit/9179cb5593f0142879f2ab711a8b5b726b520b69) · Follows [#211](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/211), [#212](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/212) and [#213](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/213).

Deleting the near-flat boxes in #213 leaves a different obstruction. Many disjoint spatial averages of magnetic flux distinguish joint from independent endpoints. The resulting lower bound holds on **every** sufficiently probable set of endpoints, including after projection onto the spatial center-neutral sector. It uses the coupling in [#52, Sections 2–4](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/52), at commit bdc3bfda2e1028a9275139512f3017778062bcd9. No coupling statement for a renormalized observable is assumed.

## 1. Result and range

Take the periodic isotropic four-dimensional SU(2) Wilson measure with spatial side $L$, time side $T$ and coupling $\beta$ in the $1-\operatorname{ReTr}(U_p)/2$ convention. Count lengths in lattice steps. Write $A$ for the one-step gauge-projected transfer divided by its top eigenvalue, $\Pi_+$ for spatial center averaging, and $B_k$ for the positive kernel of $\Pi_+ A^k$ as in #212. Let $P$ be the original periodic law and $\pi$ its marginal on a slice. For a measurable set $S$ of gauge and center orbits let
$$
 \Delta_S=\sup_{x,x',y,y'\in S}
 \log\frac{B_k(x,y)B_k(x',y')}{B_k(x,y')B_k(x',y)} .
$$
One can also use essential supremum. Use the quotient of product Haar. Endpoint rescalings cancel.

Choose an integer $h\ge2$ with $3h\le\min(L,T)$, $\beta\ge C_0h^4$ as in #52. Set
$$
 \eta=\frac{\log(2h)}h+\frac{h^2}{\sqrt\beta}+\frac{h^4}{\beta}.
$$
There are numerical constants $c,c_0>0$, $C<\infty$ such that for $k\ge1$,
$$
 L\ge Ck,\quad T\ge3k,\quad k^2\sqrt\eta+k/h\le c_0,\quad
 \pi(S)\ge1-10^{-3}
 \quad\Longrightarrow\quad \Delta_S\ge c(L/k)^3.                 \tag{1}
$$
Here and below constants can be chosen without dependence on $T,L,\beta,h,k,S$. The same conclusion holds for the fixed-lattice vacuum marginal. In that case one also has the neutral heat trace lower bound
$$
                         \operatorname{Tr}(\Pi_+ A^{2k})
                              \ge \exp[c(L/k)^3].                 \tag{2}
$$
These results apply for example to $h=\lfloor\beta^{1/6}\rfloor$ and $k=o(\beta^{1/24}/(\log\beta)^{1/4})$ when the side conditions hold. They do not reach $k$ of order $1/a$ at logarithmic bare coupling. The method also gives a nonzero short-time correlation for a bounded spatial test of shear parity. That test differs from the fixed registered spacetime smear in #64.

## 2. A magnetic test in a cube

Use $M=\lfloor L/(4k)\rfloor^3$ centers on a grid of spacing $4k$ on a slice. For each center $c$ and plane $i3$, $i=1,2$, use weights at face centers $y$ given by
$$
                 w_c(y)=k^{-1}\prod_{l=1}^3(1-|y_l-c_l|/k)_+.
$$
Take local periodic coordinates. Only positive plaquette orientations are indexed. At each face take the imaginary quaternion part of its positively oriented holonomy, multiplied by $\sqrt\beta$, and transport it by the adjoint action to $c$. Average over the four starting vertices with cyclic ordering of the loop and over the six orders of the coordinate segments for a shortest coordinate path from $c$ to the chosen vertex. Denote the weighted **sum** by $Y_i(c)$. These two three-vectors transform in the same frame. Our endpoint observable at $c$ is
$$
        U_c=g(Y_1(c),Y_2(c)),\qquad
        g(x,y)=(x\cdot y)\exp[-(|x|^2+|y|^2)/2].
$$
It is bounded by one and globally Lipschitz. All center signs cancel. Reflecting direction 1 about $c$ changes its sign, since paths and cyclic starts are averaged as above, so its mean is zero. It is even under interchanging directions 1 and 2. This is a spatial test of the off-diagonal magnetic tensor.

For comparison use the common three-color Gaussian lattice curl $G$ from #52 with covariance the projection onto exact two-forms, independently by color. Set $Z_i(c)=\sum w_c G_{i3}$, with no transports, and $V_c=g(Z_1(c),Z_2(c))$. Use these definitions on the two slices $0,k$.

**Coupling claim.** Simultaneously for these centers and times there is a coupling satisfying
$$
          \mathbb E |U_c-V_c| \le C(k^2\sqrt\eta+k/h).             \tag{3}
$$
To see this one needs the signed construction inside #52. Its radius-only conclusion by itself would be insufficient. Use boxes of sides $[h,2h]$, their internal tree gauge, the transport coupling for $\sqrt\beta\,dA_{\rm log}$, and the Gaussian completion in #52. Before undoing the gauge and after common random translation of the partition and fields, for every face the expected squared **vector** error on the event that the face is internal is at most $C\eta$. Indeed Section 4 there bounds the expected sum of squared curl discrepancies by $CL^3T\eta$. The imaginary part of the quaternion minus the ordinary log curl has scaled second moment $O(h^4/\beta)$ by (5) there. Translation averages the sum over each orientation. Likewise a specified internal link log, set to zero outside the internal event, has fourth moment at most $C h^4/\beta^2$, and a scaled imaginary plaquette has bounded fourth moment by [#36](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/36).

The entire spatial cube and its paths are internal to a single box except with probability at most $C k/h$ by the random translation. On that event of containment, changing the based plaquette to a cyclic start and transporting to the center costs at most $C k h/\sqrt\beta$ in first moment per scaled face. Use the triangle inequality along the path including the extra face edges, $|\operatorname{Ad}_U-I|\le 2\theta(U)$ and Cauchy–Schwarz on each link times the scaled face. The common rotation at the center drops out of $g$. The weights sum to $k^2$ in each plane, by the one-dimensional tent sums on integer or half-integer grids. Since $k\le h$ and $h^2/\sqrt\beta\le\sqrt\eta$, Lipschitz continuity proves (3) on containment. Use boundedness on its complement. This avoids choosing different Gaussian couplings for different cubes.

## 3. Scale-independent signal and concentration in the Gaussian calculation

For one color and plane $i3$ let $p$ be a spatial grid frequency, $\lambda_l=4\sin^2(p_l/2)$ and $\lambda=\sum_l\lambda_l$. The spatial Fourier multiplier of the covariance at time difference $s$ is
$$
  (\lambda_i+\lambda_3)\frac1T
    \sum_{\omega}\frac{e^{i\omega s}}{\lambda+4\sin^2(\omega/2)},    \tag{4}
$$
set to zero at $\lambda=0$. This follows by taking the curl of the scalar inverse Laplacian times the identity on one-forms, since the longitudinal part drops out. For $\lambda>0$, write $\cosh\alpha=1+\lambda/2$. The sum including $1/T$ equals
$$
      \frac{1}{2\sinh\alpha}\sum_{l\in\mathbb Z} e^{-\alpha|s+lT|},
$$
by solving the scalar second-difference equation on the line and periodizing it. In particular all terms in (4) are nonnegative.

At $s=0$ the multiplier is bounded by $C(\sqrt\lambda+1/T)$ since $\alpha\asymp\sqrt\lambda$ on the bounded range of $\lambda$. For $w=\sum_c a_c w_c$ in one plane, disjoint supports and the tent slopes give
$$
       \|w\|_2^2\le Ck\sum |a_c|^2,\qquad
       \|\nabla w\|_2^2\le C k^{-1}\sum |a_c|^2 .
$$
The derivative estimate uses at most bounded overlap at edges of the supports. In Fourier space bound the $\sqrt\lambda$ form by $\|w\|_2\|\nabla w\|_2$. As $T\ge k$, the entire covariance of the list of all $Z$ on one slice has operator norm at most $C$. Adding the second slice and different orientations costs at most a constant by Cauchy–Schwarz. Using only the projection bound one would lose a factor of $k$ here.

At $s=k$ restrict the spatial sum for one center to $1/(8k)\le p_l\le1/(4k)$ in every direction. There are at least $c(L/k)^3$ such modes for $L/k$ large. The unnormalized Fourier transform of its tent has modulus at least $c k^2$, since relative phases from the center have magnitude at most $3/4$. Formula (4) is at least $c/k$ there using just $l=0$. With Fourier normalization $L^{-3}$ this gives covariance at least a positive constant between the two times for each component.

At one center, different planes have zero cross covariance at both times by reflection. In the Gaussian field the reflection permutes oriented faces with their orientation signs and preserves the curl subspace. Colors are independent, and variances and like-component covariances agree by interchange symmetry. The two six-vectors at times $0,k$ therefore have marginal covariance $\sigma^2 I$ and cross covariance $\rho\sigma^2 I$ with $c\le\sigma^2\le C$ and $c\le\rho\le1$. Thus
$$
                       \mathbb E V_c(0)V_c(k)\ge c_1>0 .
$$
For example condition on a common standard Gaussian six-vector $Z$, writing each standardized endpoint as $\sqrt\rho Z+\sqrt{1-\rho}\,Z_j$ with independent standard residuals. The expectation is the squared norm of the conditional mean. Its scalar product with $Z_1^{\rm coord} Z_4^{\rm coord}$ (first and fourth coordinates of the common vector) is $\rho\sigma^2 (1+\sigma^2)^{-5}$ by Gaussian integration, giving a uniform positive lower bound on the norm. By (3) the actual Wilson correlation is at least $c_1/2$ after decreasing $c_0$.

Set $H(v,w)=M^{-1}\sum_c v_c w_c$. For the two Gaussian readings, $H(V(0),V(k))$ has mean at least $c_1$, whereas for two independent copies of a single-slice list its mean is zero. In either case deviations by a fixed positive amount have probability at most $2e^{-cM}$. Indeed the function of the underlying $Z$ list is $C/\sqrt M$-Lipschitz and the covariance norm is bounded. To verify the concentration used here, represent by a linear map of a standard normal of bounded operator norm. Compare a function at two independent standard normals by integrating its derivative along their rotation through $\pi/2$. Jensen first on the second copy and then on the rotation parameter bounds the centered exponential moment by $\exp(\pi^2 s^2 \operatorname{Lip}^2/8)$ at argument $s$, since at each angle the velocity is an independent standard normal. Optimize the exponential bound.

## 4. Passing an exponentially rare independent test to the Wilson kernel

An additive coupling error cannot by itself transfer exponentially small probabilities. Instead keep the Wilson joint law and generate an auxiliary observation from each slice independently given that slice. Use the conditional law of the entire single-slice $V$ list given the single-slice $U$ list under (3). These are regular conditional probabilities on finite-dimensional spaces. Apply this same channel to independent or correlated Wilson endpoints, with fresh auxiliary randomness at each endpoint. One can use separate channels for the two positions if their couplings differ. They depend only on gauge and center invariants.

Denote the event that $H$ of the two auxiliary observations exceeds $c_1/2$ by $\mathcal E$. With independent Wilson slices the two outputs have exactly independent one-slice Gaussian-test laws, hence
$$
              (\pi\otimes\pi)(\mathcal E)\le 2e^{-cM}.
$$
Here and below probabilities include the channels. For the original joint periodic pair $P_{0,k}$,
$$
                         P_{0,k}(\mathcal E)\ge 3/4.               \tag{5}
$$
Indeed the original Wilson pair under (3) has $H$ within $c_1/4$ of the correlated Gaussian-test value except with probability bounded by $C(k^2\sqrt\eta+k/h)/c_1$ by Markov. The same comparison to the newly generated pair holds using only the single-slice errors. Take deviations smaller than $c_1/8$ in each of these comparisons and in Gaussian concentration, with $c_0$ small enough and $L/k$ large enough. This proves (5). One must resample the **whole list** at once to keep the independent reference exactly calibrated.

## 5. Swapping a single slice in two neutral replicas

Let $P_+$ be the three-cut probability on $x,y,z$ at times $0,k,2k$ with density proportional to
$$
                  B_k(x,y)B_k(y,z)B_{T-2k}(z,x).
$$
The normalizer is $\operatorname{Tr}(\Pi_+ A^T)$. This law on the quotient is also obtained by inserting the projector only in the last factor before pushing forward. To see this, test against products of invariant multipliers at the cuts. They commute with the projector, which can thus be inserted in every leg. In its last-leg average the identity term alone proves $P_+(\mathcal E)\ge P_{0,k}(\mathcal E)/8$ since the neutral trace is no larger than the full one. The full trace is at most eight times the neutral trace by the same nonnegative twist-kernel expansion without insertions. Each one-cut marginal $\pi_+$ satisfies $\pi_+\le8\pi$, by $\Pi_+ A^T\le A^T$ in operator order and the trace comparison tested with nonnegative invariant multipliers.

Take two independent triples with this neutral law. The probability of $\mathcal E$ on the first pair with **all six** configurations in $S$ is at least $3/32-48/1000>0$. Exchange $y$ and $y'$ between the two replicas. The density ratio changes by at most $e^{2\Delta_S}$ there, since exactly two pairs of short legs change and both long legs stay fixed. Exchange the auxiliary observation at the middle slice along with its configuration. The transformed test reads independent endpoints in different replicas, whose probability is at most $64\cdot 2 e^{-cM}$. Consequently
$$
                   3/32-48/1000\ \le\ 128 e^{2\Delta_S-cM}.
$$
This proves (1) for large enough $L/k$. In particular removal of the exceptional boxes of #213 cannot restore bounded projective diameter on these short slabs. This does not preclude a useful bound on a particular signed matrix element.

## 6. Vacuum trace and scope

At fixed spatial lattice and coupling, send $T$ to infinity. The ordinary periodic pair law tends in total variation to the stationary vacuum pair by compactness, positivity improving and trace-class transfer. Explicitly the long kernel converges in Hilbert–Schmidt norm to the rank-one projection, and multiplication by the fixed short kernel gives convergence in $L^1$. The neutral triple has the same limit on the quotient, using the simplicity and center invariance of the positive ground state. The proof of (1) for vacuum-probable $S$ also follows directly from the finite bound with slightly relaxed tolerance, e.g. $11/10000$.

For (2) take the center-neutral vacuum pair on the quotient. With positive unit ground function $\psi$ its density relative to the independent pair with marginals $\psi^2$ is $B_k(x,y)/(\psi(x)\psi(y))$. Its squared integral is exactly $\operatorname{Tr}(\Pi_+ A^{2k})$. To see that the event estimates suffice despite the dependence of the auxiliary channel on $T$, use the finite neutral pair and product of its marginals first. Their event probabilities are at least $3/32$ and at most $128e^{-cM}$, respectively. Pass to the vacuum laws with the same channels at each $T$ using the total variation errors, which are uniform over channels. Cauchy–Schwarz for the vacuum density then gives $(3/32-o(1))^2\le\operatorname{Tr}(\Pi_+ A^{2k})(128 e^{-cM}+o(1))$. Take $T\to\infty$ at fixed lattice and absorb constants.

This vacuum limit is a separate finite-cutoff result. It does not exchange the limit order of #64. The smoothed spatial probes above involve many ultraviolet degrees of freedom. A short-slab diameter or heat trace lower bound does not determine a spectral edge. The missing estimate in [#210](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/210) concerns the actual registered shear after a **fixed physical** interval, uniformly at arbitrarily late offsets.
