# Thin macroscopic cut loops lose the registered shear

December 20, 2026. Base 9179cb5. Follow-up to [#239](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/239) and [#240](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/240). This obstruction uses the **actual Wilson conditional law**, with the public separated smear convergence and positivity inputs of [#64](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/64) and [#210](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/210). It concerns raw macroscopic loops on either or both cuts. It gives no obstruction to suitably smoothed physical pilots or to a mass gap.

## Result

Write $a$ for the mesh and $\beta$ for the coefficient of $\operatorname{ReTr}(U_p)/2$ in the log density. Use the actual registered $P_q$ of [#236](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/236), with the same radial smearing, fixed positive integer physical step $b$ and reflected separation offset 4 as in #64. Put
$$
 D(t)=B(t-b)+B(t+b)-2B(t).
$$
On an exact site-reflection pair take the signed slab difference $F$ in one half with reflected partner $\Theta F$ in the other, so that $\mathbb E[F\Theta F]=D(t)$. One half contains two placements a step apart, and the reflected placements reverse their order. The equal-sign products have separations $4+t\pm b$ and the opposite-sign products have separation $4+t$. The full cut $\mathcal C$ consists of the spatial slice fields on **both** fixed planes. Require the slab stencils to lie in the respective open halves. Conditional independence of the interiors and equality by reflection give
$$
 h=\mathbb E[F\mid\mathcal C],\qquad \mathbb E h=0,\qquad
                            \|h\|_2^2=D(t).
$$
We do not move the two cuts inward and identify a shorter bridge with an equal-half norm. Use an aligned grid giving site reflections at both readings, e.g. $b=2$ and $t$ even in physical units with integral inverse mesh. No half-site assertion is required.

Let $X$ be the vector of raw oriented holonomies of $m$ deterministic paths in these planes. There are at most $S$ distinct unoriented links in their union. Each path has at least $\ell$ links occurring exactly once on that path and absent from the others. Let $Y$ be **any** observation of $X$ with independent auxiliary randomness, including any joint gauge-invariant function, any symmetry projection measurable from this collection (include all extra paths in the geometry) or independent SU(2) heat noise. Write $M$ for the spatial side in sites, $M\asymp_p 1/a$ at fixed period index $p$. For fixed $m$ and $\ell/(1+\beta)$ sufficiently large we show
$$
 \frac{\|\mathbb E[F\mid Y]\|_2^2}{D(t)}
 \le C_p\left(\frac{S^2}{\ell M^3}
                  +m e^{-c\ell/(1+\beta)}\right).                 \tag{1}
$$
In fact this holds for growing $m$ with $m=o(\ell)$ and the exponential term tending to zero. The constants are independent of the path shapes, labels, mesh and watchpoint. $C_p$ can depend on the period, family and fixed smear and step. The exponent constant is absolute in the stated Wilson convention. The estimate holds uniformly over the allowed aligned grid $t=b,2b,\ldots$ up to the true midpoint, for each sufficiently late extracted period and every sufficiently fine mesh at that period.

In particular for $S\le C m/a$, $\ell\ge c_0/a$, $m=o(1/a)$ and the logarithmic tuning below, the squared share is $O_p(m^2 a^2)$, tending to zero. Ordinary fixed physical rectangles on each cut with separated private sides satisfy the geometry. Networks of long arcs work too, with arbitrary words formed **after** retaining the arc holonomies. Short residual arcs retained separately would need their own argument. No coefficient bound on $P_q$ or control of a bare equal-time variance enters. A mixed-response lower Gram bound with positive uniform constant fails already on the selected shear line for these pilots.

## 1. Decorrelation of two sparse collections

Condition on every link except a set sharing no plaquette. The remaining links are independent. Each has density proportional to $\exp(\lambda\cos\theta)$ around a center in SU(2), with $0\le\lambda\le6\beta$ by the six staples. For spin $n/2$ the operator norm of the Fourier average is
$$
 \frac{I_{n+1}(\lambda)}{I_1(\lambda)}
 \le q^n,\qquad q=\frac{4\beta}{1+4\beta}.                       \tag{2}
$$
At $\lambda=0$ interpret the nontrivial coefficients as zero. Use the central character $\sin((n+1)\theta)/\sin\theta$, divide its mean by $n+1$, and integrate by parts with the Haar radial weight $\sin^2\theta$. This gives the ratio with $I_j=\pi^{-1}\int_0^\pi e^{\lambda\cos\theta}\cos(j\theta)\,d\theta$. To check the bound, $I_{\nu+1}/I_\nu$ equals the expectation of $\cos\theta$ under $\sin^{2\nu}\theta\, e^{\lambda\cos\theta}d\theta$ for integers $\nu\ge1$. Indeed the integral of this density is proportional to $\lambda^{-\nu}I_\nu$. Expand in even powers of $\lambda$ and integrate by parts for the beta integrals, obtaining coefficients proportional to $1/(4^j j!(j+\nu)!)$ at order $2j$, also obtained by expanding $\exp(\lambda(e^{i\theta}+e^{-i\theta})/2)$. Log differentiation gives the ratio. Integrating the derivative of $\sin^{2\nu+1}\theta\,e^{\lambda\cos\theta}$ gives
$$
 (2\nu+1)\mathbb E\cos\theta=\lambda\mathbb E\sin^2\theta
                         \le2\lambda(1-\mathbb E\cos\theta).
$$
The expectation is nonnegative by pairing supplementary angles. Each ratio is thus at most $q$ and the product telescopes. Translations of the group law and inversion preserve these norms.

Take a spatial translate $X_z$ of the entire collection on both planes. Call $z$ exceptional if the original and translated supports share more than $\ell/2$ links. Summing their overlap counts over the $M^3$ translations costs at most $S^2$ because any ordered pair of links matches under at most one shift. Thus at most $2 S^2/\ell$ shifts are exceptional. Otherwise each of the $2m$ paths still has at least $\ell/2$ private links. Select at least $r=\lfloor c'\ell\rfloor$ per path jointly sharing no plaquette. To see existence, give all remaining private links independent continuous uniform priorities and keep strict local minima in the graph of common plaquettes, of degree at most 18. On each path greedily choose a test subset of size at least $\ell/(2\cdot19^2)$ with disjoint closed neighborhoods, removing a radius-two ball at each choice. Retention indicators there are independent with means at least $1/19$. Chebyshev gives failure probability $O(1/\ell)$ per path for $c'=1/(4\cdot19^3)$. Sum over $2m$ paths. Fix any successful choice independently of the Wilson sample.

Condition on the unselected links. Each path now has independent random factors interspersed with fixed elements and the products are conditionally independent across paths. From (2) their nontrivial spin coefficients have norms at most $q^{rn}$. Peter–Weyl inversion gives a density differing from normalized Haar by at most
$$
 \sum_{n\ge1}(n+1)^2 q^{rn}=\frac{1+q^r}{(1-q^r)^3}-1 .
$$
The series is uniformly convergent for $r\ge1$. The product density, hence the unconditional joint density of $(X,X_z)$, differs from product Haar by at most $\varepsilon=C m e^{-c\ell/(1+\beta)}$ for the stated small error regime, using $(1+x)^{2m}\le e^{2mx}$. The marginal satisfies the same bound by the single-collection argument. In particular ordinary fixed Haar-positive bins have asymptotically their Haar probabilities in this geometry.

For any centered $f(X)$ with unit second moment, the joint density differs from the product of its true marginals by $O(\varepsilon)$ in sup norm and the marginal density is at least $1/2$. Thus $|\langle f,\tau_z f\rangle|\le C\varepsilon$ at nonexceptional shifts by Cauchy–Schwarz against Haar, even for unbounded $f$. At exceptional shifts use one. Here $\tau_z$ translates all spatial coordinates. For the orthogonal spatial Fourier projections $P_k$ in the Wilson probability space we get
$$
 \sup_k\|P_k f\|_2^2
 =\sup_k\langle f,P_k f\rangle
 \le 2S^2/(\ell M^3)+C\varepsilon,                                \tag{3}
$$
by the finite group average. This holds for **every** centered pilot, without a dimension penalty for nonlinear label spaces.

## 2. Translation regularity of the actual cut forecast

Here is the precise continuum input. We work under the same accepted-family hypotheses as #64. In the pinned submission the [public test space and convergence clause](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/PublicWilson.lean#L73-L90) use smooth compactly supported tests off the diagonals, with full mesh convergence at each suitable fixed period, as required by the [acceptance specification](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/checks/AcceptanceSpec.lean#L43-L50). For the tuning, [Source/Construction](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Source/Construction.lean#L34-L46) takes the path value at step $N$. [Selected.represents](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/RG/History.lean#L234-L240) and the [band condition](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/RG/History.lean#L211-L218) give the upper bound twice [hatBeta](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/RG/History.lean#L79), hence $O(1+\log(1/a))$ by [Lattice/Scale](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/YM/Lattice/Scale.lean#L99-L118) in fixed coupling conventions. These are inputs from the pinned interfaces, without a re-verification of the upstream construction.

Multiply the bare readings by the common positive registration factor $t_N^{-4}c_{N,p}^2$ of #64 and denote them by a superscript reg. By #210 the ordered limits of $D^{\rm reg}(b),D^{\rm reg}(2b)$ are strictly positive: the averaged measure has finite positive-energy weight and the filter is positive there. Thus for every sufficiently late fixed extracted period and all sufficiently fine meshes there,
$$
 D^{\rm reg}(b)\ge d>0,\qquad
 D^{\rm reg}(2b)/D^{\rm reg}(b)\ge r_0>0 .
$$
Take $r_0\le1$. By finite-ring log convexity every later valid $D^{\rm reg}(t)$ is bounded below by $d\,r_0^{J_p}$ where $J_p$ is an upper bound on the number of grid steps in this physical period. This lower bound can deteriorate with the period.

For each spatial axis $j$ put $\Delta_j=\tau_{e_j}-1$ for a single mesh step. Translation commutes with conditioning on the full cuts. Thus $\|\Delta_j^4 h\|_2^2$ is the filtered reflected norm for the slab with fourth spatial difference applied to it. The new slab is still real and time-reflection even. By the positive exponential pair formula of [#209](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/209), this filtered norm is nonincreasing up to the true midpoint. Its registered value is therefore bounded by its value at the **fixed early** time $b$.

At that early time the registered value is $O_p(a^8)$. In detail, choose one compact subset $K$ of the separated two-point domain containing all the early smear supports and a small buffer, inside the physical box for all the late periods considered. At fixed $p$ the registered arity-two functionals for $(q,q)$ on $C^\infty_K$ are continuous linear maps by their finite evaluation formulas. They converge pointwise by the public convergence clause. Uniform boundedness on this Fréchet space bounds them by $C_p$ times a fixed finite derivative seminorm (order allowed to depend on $p$). Equivalently the closed sets where their common absolute supremum is at most an integer cover the space. Baire gives one with interior and subtraction and rescaling give the stated seminorm bound. In each of the three early terms, translation invariance and the registered placement formula put the fourth spatial differences on **both** smear factors. Each costs $O(a^4)$ in every fixed smooth seminorm by four integrations of a derivative over intervals of length $a$. This proves the assertion even though the differenced test varies with the mesh. Dividing by the registered lower bound cancels the common factor exactly and yields
$$
                  \|\Delta_j^4 h\|_2\le C_p a^4\sqrt{D(t)}.        \tag{4}
$$

Take signed frequency representatives $|k_j|\le M/2$. For nonzero $k$ choose a largest component and use $|e^{2\pi i k_j/M}-1|\ge4|k_j|/M$ in (4). With the trivial zero-mode bound this gives
$$
 \|P_k h\|_2\le C_p(1+|k|_\infty)^{-4}\sqrt{D(t)},\qquad
 \sum_k\|P_k h\|_2\le C'_p\sqrt{D(t)} .
$$
The power four is chosen for summability in three dimensions. It has no relation to the degree of the local section.

## 3. Projection, heat observations and the two readings

Since $X$ is cut measurable, for every centered unit $f(X)$,
$$
 |\mathbb E[F\overline f]|=|\langle f,h\rangle|
 \le \sup_k\|P_k f\|_2\sum_k\|P_k h\|_2 .
$$
Use (3) and take the supremum. Conditional expectation through any independent observation channel contracts this norm. This proves (1). In particular it bounds the full pilot projection even before projecting to a shear character. It cannot be evaded by selecting a linear combination in a nearly singular coefficient basis.

For comparison, take central heat noise of time $\tau>0$ on each of a fixed number of paths with convention $e^{-\tau\lambda}$ for Casimir $\lambda$. Write $A$ for the density of $Y$ against product Haar, $N$ for its mark-weighted density, and $\kappa_\pm$ for product heat kernel extrema. They are finite and strictly positive at fixed time. Then $\kappa_-\le A\le\kappa_+$, $g=N/A=\mathbb E[F\mid Y]$ and $\|g\|_\infty\le(\kappa_+/\kappa_-)\sqrt D$ by conditioning first on the cut. In a product Peter–Weyl orthonormal basis the coefficients of $N$ are $e^{-\tau\lambda_j}c_j$ with $c_j=\mathbb E[F\overline{\phi_j(X)}]$. For an eigenspace of dimension $d_\lambda$, $\sum_{\lambda_j=\lambda}|\phi_j(X)|^2=d_\lambda$ by translation invariance. Cauchy–Schwarz with $h$ gives $\sum_{\lambda_j=\lambda}|c_j|^2\le Dd_\lambda$. Hence for the truncation $N_\Lambda$,
$$
 \|g-N_\Lambda/A\|_{L^2(Y)}^2
 \le D\,\kappa_-^{-1}\sum_{\lambda>\Lambda} d_\lambda e^{-2\tau\lambda},
 \qquad
 \sum_j e^{-2\tau\lambda_j}|c_j|^2
 \le \kappa_+\|g\|_{L^2(Y)}^2 .
$$
The last inequality uses $\int |N|^2/A$ for the squared projected norm. Thus even the entire weighted mixed response is $o_p(D)$ in the thin-loop regime. The heat tail estimate alone could not decide this.

Finally apply (1) separately at $u,u+b$, each with its own valid reflection geometry but on the same torus. Let $\xi_p(a)$ be a common right side tending to zero for fixed $p$. Since $D(u+b)\le D(u)$, the squared forecasts at **both** readings are at most $\xi_p(a)D(u)$. For a common observation channel per reflected pair the two conditional forecasts of the mirror marks coincide. Consequently their connected error is $c_t=D(t)-\|g_t\|_2^2$. In particular
$$
  1-\xi_p(a)\le c_u/D(u)\le1,\qquad
  |c_{u+b}/D(u)-D(u+b)/D(u)|\le\xi_p(a).
$$
These particular pilots leave essentially the full problem in the conditional covariance. The estimates hold even for moving aligned watchpoints because all bounds were uniform on the grid of each fixed period. The order is mesh first, then the extracted periods. No uniformity for simultaneous limits is asserted.

**Exact open step.** The result rules out obtaining the desired lower singular value or relative shifted-source approximation from these sparse raw paths. It does not rule out collective cut observables, flowed or thickened paths, small loops outside the private-length regime, or a direct estimate on the full cut response. A fixed physical contraction $D(u+b)\le qD(u)$ with one $q<1$ at arbitrarily late watchpoints is unproved. There is no inference here of a continuum mass or its absence.
