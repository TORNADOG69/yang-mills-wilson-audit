# Wilson bridge interpolation bounds the entire raw cut-loop forecast

December 20, 2026. Base 9179cb5. We use the actual registered mark of [#64](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/64) and the two physical readings of [#210](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/210). The obstruction applies to **fixed finite collections of bare loops with long private portions**, including after fixed positive heat-kernel observation noise. Section 7 removes the noise, allows growing families and gives an exponential bound in the sup norm. It does not disprove the physical gap or address flowed loops.

## 1. Geometry and claim

Use the accepted-family hypotheses of #64 and its actual period extraction. Write $P$ for the integer physical side, $a=1/L$ for the mesh and $n=PL$ for the number of time steps. Let $S_t$ denote the registered radial smear translated to physical center time $t$, using the stencil of the chosen section on $q=B_{10}\cdot B_{20}+B_{13}\cdot B_{23}$, with the terminal calibration and mesh volume factor included. The bump radius is at most $1/4$. This uses the actual finite-image polynomial, without a formula for its coefficients. The mark is real, time-even about its center, and odd under spatial reflection 1, so its expectation is zero. Use the signed covariance, translation and fixed footprint in [Construction.lean](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Source/Construction.lean#L22-L119).

Fix a positive integer physical step $b$. For shifted reading $v$ put $t=4+v$ (the two reference centers are at $-2,2$). After a common translation define
$$
 F=S_0-S_b,\qquad R_v=S_{t+b}-S_t,\qquad D(v)=\mathbb E[F R_v].
$$
Thus $D(v)=B(v-b)+B(v+b)-2B(v)$ with $B(v)=\mathbb E S_0 S_{4+v}$. Test $v=u,u+b$ for fixed aligned $u\ge b$ on the decreasing side of the true midpoint with valid supports. The common denominator below is $D_0=D(u)$. All ratios of these filtered readings, and ratios of squared forecasts to $D_0$, are unchanged if both marks use the bare convention of #64, since the same nonzero scalar cancels.

At each reading take two spatial slice cuts in the blank intervals between and around the marks, for example at the nearest slice times to $(t+b)/2$ and $(t+b+P)/2$ modulo $P$. The marks then have positive physical buffers on each side for all sufficiently large $P$. Use the same prescription for both readings. On an exact slice reflection pair, reflection in the first cut sends $F$ to $R_v$. The estimates also work with rounding of the cuts and no exact slice reflection. The marks and their separations are never rounded.

On these cuts observe a fixed finite number of spatial loop holonomies. Each loop must have at least $s$ distinct links traversed exactly once, used by no other observed loop on that cut. Require a choice of these private links with no plaquette containing two chosen links. A bounded-degree greedy thinning suffices when each loop has a long disjoint arc separated from the other chosen arcs. Fixed physically separated simple rectangles with side lengths bounded below are examples with $s\ge c L$. Allow either traversal orientation. Multiply each holonomy independently by central SU(2) heat noise at fixed $\tau>0$, and denote all observations by $Y_v$. This is an artificial observation channel on the actual cuts. No evolution of the Wilson fields is introduced.

If $s/(1+\beta)\to\infty$ on refinement at fixed suitable $P$, then for both $v=u,u+b$,
$$
 \frac{\|\mathbb E[F\mid Y_v]\|_2^2+
        \|\mathbb E[R_v\mid Y_v]\|_2^2}{D_0}\longrightarrow0.       \tag{1}
$$
This holds in the full mesh limit at each sufficiently late extracted period for each fixed $u$, hence also in the subsequent period limit. The rate constants may depend on the fixed period and mark. There is no assertion uniform along a moving diagonal of cutoffs and periods.

The private-length condition holds for the rectangle example in the pinned schedule. Indeed [History.lean](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/RG/History.lean#L82-L119) gives exact side ratios $l_m$ and drift at most $\log l_m/J_{m+1}^2$, $J_{m+1}\ge4$. The [selected transfer recurrence and common start](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/RG/History.lean#L205-L240) therefore give
$$
 \beta\le\bar\beta+(|\mathrm{slopeConstant}|+1/16)\sum_{m<N}\log l_m
          =\bar\beta+(|\mathrm{slopeConstant}|+1/16)\log L.
$$
Use reference spacing one, the fixed physical side at each level and $C.\mathrm{Makes}$ in [the scale clauses](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/checks/AcceptanceSpec.lean#L33-L57). The band and delayed clock ensure positive coupling. Only the upper bound is needed for the length comparison.

## 2. Attenuation on a two-step Wilson bridge

Let $T$ be the one-step transfer with the spatial action split equally and normalized by its top eigenvalue, $p_j$ the nonnegative kernel of $T^j$, $Z=\operatorname{Tr}T^n$. Include all center sectors. On spatial product Haar space the temporal integrations project onto the gauge-invariant space. We may compress slice multiplications to that space between transfer factors. The physical transfer is positive and injective by the positive SU(2) character coefficients of the temporal convolution at $\beta>0$ and the strictly positive spatial multipliers. Equivalently the scalar convolution eigenvalues before normalization are positive multiples of $I_{m+1}(\beta)/\beta$ by radial integration. A non-invariant pilot is allowed, since the actual kernel sandwich integrates it in the original variables.

Let $G_y$ be the product of observation densities on one cut at fixed output $y$, relative to product probability Haar. Use $G_y=1$ on an empty cut. For a constant $C_{r,\tau}$ depending only on the number $r$ of loops and the heat time, and absolute $c>0$,
$$
 |[T(G_y-1)T](x,z)|\le \epsilon\,p_2(x,z),\qquad
 \epsilon=C_{r,\tau}\exp[-c s/(1+\beta)] .                        \tag{2}
$$
To prove this, fix both exterior slices and condition on every remaining bridge variable except the chosen links at the middle slice. They are conditionally independent since no plaquette contains two. All incident plaquettes are present with full weight, including the two halves of the middle spatial action. Each link has density proportional to $\exp(\xi\operatorname{Re}(gV))$ with $V$ unit and $0\le\xi\le6\beta$ by adding the six quaternion staples. For the centered density the angular law is proportional to $e^{\xi\cos\theta}\sin^2\theta$ on $[0,\pi]$. Its mass on $[1/(4\sqrt{1+\xi}),1/(2\sqrt{1+\xi})]$ is bounded below by an absolute constant. The integral there is at least $c_1 e^\xi(1+\xi)^{-3/2}$ by the elementary sine and cosine bounds, and the full integral is at most $C_1 e^\xi(1+\xi)^{-3/2}$ by $1-\cos\theta\ge2\theta^2/\pi^2$ for $\xi\ge1$, with bounded $\xi$ immediate.

In every spin $m/2$, $m\ge1$, the centered representation average is scalar. Its normalized character is the mean of the $m+1$ phases with angles $(m-2j)\theta$, $0\le j\le m$. Pair consecutive phases on the indicated interval. At least two thirds of the terms are paired, and the modulus of each pair mean is $\cos\theta$. Consequently the full expected matrix has operator norm at most $1-c/(1+\beta)$, also after translation or inversion. For each loop the intervening fixed matrices are unitary, so independence gives the $s$th power of this bound. The conditional averages for distinct loops factor.

In the SU(2) heat convention $\lambda_m=m(m+2)$, the kernel expansion has terms $(m+1)e^{-\tau\lambda_m}\chi_m(yX^{-1})$. Thus the conditional mean differs from 1 by at most
$$
 \exp[-c s/(1+\beta)]\sum_{m\ge1}(m+1)^2 e^{-\tau m(m+2)}
$$
per loop. Multiply the finitely many conditional means and integrate out the other variables to get (2). The same estimate with a different constant holds for any fixed nontrivial product of matrix entries of irreducibles on the loop coordinates, one representation per loop, with the constant term removed. In the latter statement no heat noise is needed. These tests may be averaged over gauge transformations and projected by a fixed finite symmetry group by linearity.

## 3. A normalized Schatten estimate for the actual mark

For a fixed integer width $d=b+2$, let $W$ be either registered signed mark in its own slab with first center at time 1 therein, so the second center is at $1+b$. Include all Perron scalars consistently with $T$. Let
$$
 m=\left\lfloor\frac{P-2}{2d}\right\rfloor,\quad
 h=\frac{P}{2m}-d,\quad
 M^{2m}= Z^{-1}\operatorname{Tr}\big[T^{n-2mdL}(W^*W)^m\big] .
$$
For sufficiently large fixed $P$ we have $m\ge1$, $0<h\le1$, and
$$
                 \|W T^{hL}\|_{2m}\le M Z^{1/(2m)}.              \tag{3}
$$
Here and below the operator subscripts denote Schatten norms. This is the [reflected moment estimate, §2](https://github.com/TORNADOG69/yang-mills-wilson-audit/blob/2ff674225bed7161920f195a6e1e0eb70f72d7ef/Wilson-Renormalized-Slab-Cutoff-2026-12-12.md). For clarity, put $X=W^*W$ and interpolate $X^{mz/2} T^{mhL z}$ on $0\le\operatorname{Re}z\le1$. Its operator norm on the first edge is at most 1 and its Hilbert–Schmidt norm on the second is $M^m\sqrt Z$. Imaginary powers on the support are isometries. At $z=1/m$ this yields (3) by polar decomposition. One can first use finite spectral compressions of $T$, compress $X$ and regularize it there, then take limits. Positive powers of the bounded compressed $X$ converge strongly and the fixed right-hand heat factors converge in the needed Schatten ideals since their corresponding trace powers are trace class.

Crucially $M$ stays bounded on refinement at this fixed $P$, without a bound on any bare coefficient. Indeed $2m$ reflected and translated copies fit in $[-md,md]$ strictly inside the centered chart with disjoint supports and positive margins. Expand the signs. Each term is a registered separated smear with a fixed finite arity at this $P$. The [full fixed-period convergence clause](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/PublicWilson.lean#L59-L92) applies to each such test. We do not take an infrared limit with this increasing number of marks.

## 4. Three lines on a reflected ring

First suppose there are two exactly opposite slice cuts on an even ring, $H=n/2$. Write the half kernel containing one signed mark as $N=T^A (W T^{hL})T^B$ with $A+B+(d+h)L=H$. Allow fractional $B$ in this factorization. Both blank margins after padding are positive with $B\ge1$ at fine mesh, since $h\to0$ for large $P$. Write $D_F=Z^{-1}\|N\|_2^2$ for the reflected reading. When the cuts reflect the first mark exactly onto the second this equals $D(v)$. For $G=G_y-1$ at the right endpoint and any bounded multiplication $J$ on the opposite cut, put
$$
 f(z)=Z^{-1}\operatorname{Tr}\big[
 T^A(W T^{hL})T^{B+z}G T^{H-z} J\big],\qquad -B\le\operatorname{Re}z\le1 .
$$
On the line $\operatorname{Re}z=1$, group $N$ against $T^{i\operatorname{Im}z}(T G T^{H-1})T^{-i\operatorname{Im}z}J$. By (2) and positivity the middle kernel is bounded absolutely by $\epsilon p_H$, hence its Hilbert–Schmidt norm is at most $\epsilon\sqrt Z$. This gives $|f|\le\sqrt{D_F}\epsilon\|J\|_\infty$. On $\operatorname{Re}z=-B$, apply (3) and Schatten Hölder assigning widths $A,(d+h)L,H+B$ to the three positive-width factors. Their widths sum to $n$, and $\|T^w\|_{n/w}=Z^{w/n}$. This gives $|f|\le M\|G\|_\infty\|J\|_\infty$. The function is bounded and analytic inside, continuous on the edges by strong continuity against trace-class factors, or use spectral truncation and pass to the limit. Three lines gives
$$
 |\mathbb E[F G J]|\le
 \|J\|_\infty (\sqrt{D_F}\epsilon)^{B/(B+1)}
                      (M\|G\|_\infty)^{1/(B+1)} .               \tag{4}
$$
Reverse the ring to treat the other endpoint with the reflected signed mark. This estimate uses the actual reflected norm in the short-edge bound.

## 5. All integer ring lengths, with no parity assumption

There is also a direct estimate that works for unequal arcs and does not require a half-step reflection. It uses the same three-lines argument as (3) on the **two-step pilot kernel** $K=T G T$. Put $j=\lfloor n/4\rfloor$ and $\ell=n/(2j)-2\ge0$. For sufficiently large $n$, $\ell\le1$. Then
$$
 \|K T^\ell\|_{2j}^{2j}
   \le \operatorname{Tr}\big[T^{n-4j}(K^*K)^j\big]
   \le \epsilon^{2j} Z.                                        \tag{5}
$$
The first inequality is (3)'s interpolation with width two in lattice units and $2j\ell=n-4j$. For $\ell=0$ it is equality. The second follows by absolute kernel domination (2) on each of the $2j$ factors and concatenating the positive kernels. When $n=4j$ just take the cyclic integral with no extra transfer.

In the actual trace, isolate $WT^{hL}$ and $K T^\ell$, leaving all other blank powers and the opposite multiplication $J$. There is at least one blank step before and $1+\ell$ steps after the pilot, disjoint from the marked slab and its padding. Indeed each nearest cut is at physical distance at least $2-O(a)$ from the closest mark center for these fixed readings and large $P$. The mark slab uses one unit beyond that center and $h<1/2$ eventually. No modified kernel or noninteger placement of the source occurs. The remaining blank powers have nonnegative widths, summing to $n-(d+h)L-(2+\ell)$. Apply Schatten Hölder with the width exponents of §4 to every factor. Equations (3) and (5) give
$$
                |\mathbb E[F G J]|\le M\epsilon\|J\|_\infty .     \tag{6}
$$
This also holds for $R_v$ with its own reflected moment bound and with either choice of cut for $G$. There is no hypothesis on the physical transfer gap.

## 6. The two readings and the failure of uniform capture

For each cut let $k_i$ be the product heat density of all its observations at a fixed output. Both densities are bounded above and below by strictly positive constants depending only on the counts and $\tau$, by compactness and strict heat kernel positivity. Given the two slices the combined density is $k_1 k_2$. Since the marks have zero mean, use
$$
                k_1 k_2-1=(k_1-1)k_2+(k_2-1).
$$
Apply (6) to each term. Division by $\mathbb E[k_1 k_2]$ bounds the conditional forecast of each mark uniformly in the observed variables by $C_{\tau,r}M\exp[-c s/(1+\beta)]$, enlarging constants for the two cuts. This is already a bound on the entire noisy observation, with no spectral cutoff. Taking any function of it, including gauge-invariant labels, can only decrease the captured squared norm.

For each fixed $u$ the registered denominator $D_0$ converges first at fixed suitable period and then along the extracted periods to a strictly positive number under [#64](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/64) and [#210](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/210). Indeed the limiting filtered moment divided by the positive raw reflected reference is the average of $\lambda^{u-b}(1-\lambda^b)^2$, positive by the finite positive-energy weight and full-support phase argument there. Hence at each sufficiently late fixed period the denominator has positive mesh limit. Equations (3) and (6) now give (1). In particular, no lower Gram bound by a positive multiple of the full reflected Gram can hold uniformly on the registered image for these observations, since its test on the selected vector fails. In the exact reflection geometry the relative squared error of the best prediction of the cut forecast from these observations tends to one by orthogonal projection.

In the [#237 split](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/237) put $\widehat D(v)=\mathbb E[\mathbb E(F\mid Y_v)\mathbb E(R_v\mid Y_v)]$ and $c_v=D(v)-\widehat D(v)$. Cauchy–Schwarz and (1) give, in the same order of limits,
$$
 \frac{c_u}{D_0}\longrightarrow1,\qquad
 \frac{c_{u+b}}{D_0}-\frac{D(u+b)}{D_0}\longrightarrow0 .
$$
Thus the first error alone already saturates the earlier reading. This is a Wilson counterexample to a uniform retention claim for this specified class of pilots. It does not test all retained variables. In particular it leaves open the effect of shared paths with surviving short subloops, general pilot families without long private portions, smeared or flowed loops, and forecasts using richer cut data. The missing estimate is still the uniform strict contraction of the **full** registered readings at arbitrarily late physical watchpoints. No selected continuum mass estimate follows.

## 7. Remove the heat noise and control the full conditional density

We can do more than test bounded separated products. Work directly with the **two-step kernel valued in measures on raw observations**. This gives a result even when a pilot uses arbitrarily complicated joint postprocessing across the two cuts. Allow $r$ to count all raw holonomies on both planes, each with $s$ chosen private links as in §1, jointly plaquette-independent on its plane. There is no upper bound on the total path length. In this section it is enough that
$$
             \eta=C r(1+\beta)^{3/2}\exp[-c(s-1)/(1+\beta)]\to0. \tag{7}
$$
Here $c,C$ are absolute for the fixed dimension and coupling convention. In particular $s\ge c_0/a$ and the logarithmic upper bound suffice even for a polynomial number of paths. This stronger hypothesis than mere divergence of $s/(1+\beta)$ pays for a simple unweighted density argument.

**One raw path.** In the conditional product in §2, the first chosen link has density with sup norm at most $C(1+\beta)^{3/2}$ by the same radial normalization bound. Translate or invert if needed. After subtracting Haar, its probability Haar $L^2$ norm is at most this bound. Each additional independent chosen link contracts that centered $L^2$ norm by §2. The new norm is at most $(1-c/(1+\beta))$ times the previous norm. Indeed on each nonconstant Peter–Weyl summand convolution multiplies by the corresponding average matrix, and the intervening fixed links are unitary. For the last link use Cauchy–Schwarz for convolution from $L^2\times L^2$ to $L^\infty$. The first and last density two-norms are each at most $C(1+\beta)^{3/4}$ by their mass and sup bounds. Thus for $s\ge2$ the final density differs from one in sup norm by at most
$$
 C(1+\beta)^{3/2}(1-c/(1+\beta))^{s-2}.
$$
Multiplying the independent densities and increasing the constant gives error at most $\eta$ for small (7). The argument conditions on all unselected variables including the two exterior slices. It is uniform in every one of those variables, and also works for long open arcs if their endpoint frames are retained in the original gauge.

**Both cuts at once.** For each cut $i=1,2$ and its raw output $x_i$, let $K_i(x_i)$ denote the transfer through two steps with that output recorded on the middle slice, as a density against product Haar. One can define it by integrating the conditional path densities just constructed against the marginal bridge law of the unselected links and multiplying by $p_2$. This gives a jointly measurable kernel and
$$
 K_i(x_i)=T^2+E_i(x_i),\qquad |E_i(x_i)(v,w)|\le\eta\,p_2(v,w).   \tag{8}
$$
A missing pilot on either cut gives $E_i=0$. There is no inverse density for the complete slice in this formula. The outer endpoints are gauge projected by the two temporal integrations, even when the middle outputs are recorded in coordinates. Ordinary Haar slice space also works for kernel domination. All integrals of the resulting densities against bounded test functions are the corresponding Wilson integrals by conditioning and Fubini at fixed lattice.

The raw joint density $A(x_1,x_2)$ satisfies $(1-\eta)^2\le A\le(1+\eta)^2$ by composing the two disjoint bridges with the remaining positive kernels around the ring and dividing the trace by $Z$. For the density $N_F$ carrying the signed insertion, use the actual marked slab $W$ on its own arc. Expand (8) on both cuts in the trace. The term with no $E_i$ vanishes by the mean of $F$. Each $E_i$ has the estimate (5) with $\epsilon=\eta$, using only its pointwise domination in (8). Each $T^2$ with the same right padding has this bound with constant one. The two paddings fit disjointly, since both cuts have blank space on both sides and are macroscopically separated. Assign the two exponents $2j,2j$ and the marked exponent $2m$ of (3), with remaining widths taken by the intervening powers of $T$. They sum reciprocally to one since all widths sum to $n$. Thus
$$
 |N_F(x_1,x_2)|\le M(2\eta+\eta^2),\qquad
 \|\mathbb E[F\mid X_1,X_2]\|_\infty
             \le M(2\eta+\eta^2)/(1-\eta)^2.                      \tag{9}
$$
The identical argument applies to $R_v$. This treats the entire joint output before any observation noise. Bound (9) survives arbitrary independent postprocessing by conditional Jensen. The moment $M$ involves only the fixed signed slab, independent of the number of pilots and of the position of the cuts in the stated geometry.

**Uniformity on the grid at a fixed period.** For $b\le v\le P/2-4$ both gaps between marks have length at least $4$ between the nearest centers once $P$ is sufficiently large for the fixed $b$. Indeed those distances are $4+v-b$ and $P-4-v-b$. The rounded midpoint cuts therefore have the buffers used above. All translates of the two fixed signed slabs have the same respective moment bounds. By #210 the registered $D(b),D(2b)$ have strictly positive ordered limits. Thus for all sufficiently late fixed periods, on sufficiently fine meshes $D(b)\ge d_*>0$ and $D(2b)/D(b)\ge r_*>0$ with $r_*\le1$. Log convexity gives $D(u)\ge d_*r_*^{\lceil P/b\rceil}$ throughout the aligned grid. Combining with (9), the left side of (1) is at most $C_P\eta^2$ for **both** readings, uniformly on the grid at that period if (7) holds uniformly there. This includes moving watchpoints in the specified order. No bound on the deterioration of $C_P$ as $P$ grows is used. In particular one can demand any given lateness first, then take all sufficiently late extracted periods, then fine enough meshes at each. The same earlier error saturation in §6 follows. Neither a bound on the second reading divided by the first strictly below one nor a statement about a simultaneous thermodynamic and mesh limit follows from this loss of pilot signal.
