# Signed single-link response at isotropic weak coupling

12 December 2026. This continues the [rotor checkpoint](Wilson-Hamiltonian-Rotor-Centered-Response-2026-12-10.md) and the [state-weighted curvature calculation](Wilson-Temporal-Pair-State-Weighted-2026-12-10.md). The estimate below uses the original isotropic four-dimensional Wilson action throughout. It gives a vanishing coefficient at the scale $1/\beta$ in a low-energy compression. The energy dependence still falls short of a relative form bound.

## Result

Take periodic spatial side $L$ a power of two, $L\ge16$ and $L\ge1+\log\beta$, with $\beta$ sufficiently large. Use probability Haar measure and deficit $x_p=1-\operatorname{ReTr}(U_p)/2$. Let $T=A/\kappa$ be the physical one-step transfer divided by its Perron eigenvalue. Vary only the temporal coupling of spatial edge $e$, keeping the spatial coupling and other temporal couplings fixed, and evaluate $B=\partial_eT$ at the isotropic point. For any unit physical vector $f$ write $h_f=\langle f,(I-T)f\rangle$. There is an absolute constant $C$ such that

$$
 \beta |\langle f,Bf\rangle|
 \le C\left[\sqrt{h_f}
 +\frac{(\log\beta)^{1/3}}{\beta^{1/12}}
 +\sqrt{\frac{\log\beta}{L}}\right]. \tag{1}
$$

In particular for $H=-a^{-1}\log T$ and $P=\mathbf1_{(0,\Lambda]}(H)$ in the neutral space, the same right side with $\sqrt{1-e^{-a\Lambda}}$ in place of $\sqrt{h_f}$ bounds $\beta\|PBP\|$. This also holds if the vacuum is included. No gap, spin cutoff, choice of eigenbasis or restriction on $a\beta^2$ is used. Thus $\|PBP\|=o(1/\beta)$ along these boxes if $a\Lambda\to0$, $\beta\to\infty$ and $L/\log\beta\to\infty$. The last size condition matters for this conclusion. The proof does not identify any of these auxiliary boxes with a particular construction's refinement sequence.

The idea is to disseminate a *signed* repeated line source. A comparison with a finite Gaussian integral bounds the curvature of an approximating pressure. A separate centering argument uses only the uniform error of that approximation. Differentiating an asymptotic remainder would be unjustified.

Section 4 gives a second estimate directly in periodic time. It bounds the covariance of two scaled temporal deficits by a term of order inverse slab separation plus a weak-coupling and finite-size error. The centering there uses the exact periodic mean.

## 1. One line and the reflected array

Use a time circle of dyadic length $m\ge\max(16,1+\log\beta)$, and put $V_4=L^3m$. A source $t$ multiplies the weights along the marked temporal plaquette line by $\exp(t\sum_{p\text{ on line}}\beta x_p)$. Denote its partition function by $Z_{\rm line}(t)$ and the unperturbed one by $Z(0)$. Take $|t|\le1/2$. Translate the spatial origin so the marked edge lies strictly inside a side-four cell. Reflect this line to all $N_s=(L/4)^3$ spatial cells, obtaining the set $\mathcal D$ of plaquettes and partition function

$$
 Z(t)=\int\exp\left[-\beta\sum_p w_p(t)x_p\right],\qquad
 w_p(t)=1-t\mathbf1_{\mathcal D}(p).
$$

The array is invariant under spatial reflections in every coordinate plane at a multiple of four, and under all time site reflections. The plaquette deficit is unchanged by orientation reversal. The spatial chessboard inequality applied in the original law gives

$$
 \frac1m\log\frac{Z_{\rm line}(t)}{Z(0)}
 \le 64[F(t)-F(0)],\qquad F(t)=V_4^{-1}\log Z(t). \tag{2}
$$

Indeed the test function is positive for either sign and involves all times. Successive reflection Cauchy–Schwarz doubles the occupied cells along one spatial axis at a time, starting with a single cell, until all are filled. At each doubling use a face of the occupied rectangle and its opposite torus plane, placing the occupied rectangle on one side. This gives the power $1/N_s$. The test factors have disjoint spatial interiors. At $t=0$ the slopes on both sides agree by translation and reflection invariance, or by equality at an interior contact point. Site reflection positivity here follows by conditioning on the links in the two planes. Boundary action is divided equally, and every other plaquette lies in one closed half with a reflected partner. The same argument applies to the array law at its reflection planes. [Chessboard estimate, Theorem 5.8](https://www.math.ucla.edu/~biskup/PDFs/papers/Biskup-Prague-notes.pdf#page=44)

**Moment bound in the array law.** Uniformly in the array, the torus and the plaquette,

$$
 \mathbb E_t e^{\beta x_p/4}\le C. \tag{3}
$$

For each coordinate choose side-eight cells with origin either 0 or 4 modulo 8 so the plaquette lies strictly inside a cell. This is possible since the vertices extend at most one unit in each direction. All reflecting planes used by these cells preserve the weights. Disseminate in all four directions in the *array* law. There are $V_4/8^4$ distinct copies. Since $1/2\le w_p\le3/2$, the log moment is bounded by

$$
 \frac{8^4}{V_4}\log\frac{Z_W(\beta/4)}{Z_W(3\beta/2)}
 \le C\left[1+(3/L+1/m)\log\beta\right]
$$

where $Z_W$ is homogeneous in the deficit convention. For the last inequality, put $z(s)=\int e^{-s x(U)}dU\asymp s^{-3/2}$ for $s\ge1$ by the Haar angle density. A full spanning tree and $x_p\le4\sum_{e\in p}x(U_e)$ give the lower bound $z(24s)^{3V_4+1}$. Dropping wrap faces and integrating the triangular open-box plaquettes gives the upper bound $z(s)^{3V_4+1-3L^2m-L^3}$. These estimates also explain the side restrictions. [Open-box triangular change of variables](Volume-Uniform-Staple-Alignment.md) · [Rectangular pressure estimate](Wilson-Defect-Pressure.md)

## 2. A common Gaussian comparison for both signs

Take a dyadic $b\le\min(L,m,\beta^{1/4})$, $b\ge2$. Partition the vertices into disjoint open boxes of $b^4$ vertices. In each box set to identity the tree edges in direction $i$ whose earlier local coordinates $1,\ldots,i-1$ are zero. This is a forest gauge fixing on the torus. Conditional on the tree variables under product Haar, the vertex rotations removing them preserve independent Haar on every remaining edge, including the edges between boxes. Gauge invariance removes the tree variables from the integral. Treat wrap edges as cuts even for a single box in a direction.

Write internal non-tree links as unit quaternions $\exp X_e$, $X_e\in\mathbb R^3$, $|X_e|<\pi$, with Haar density $c_0(\sin |X_e|/|X_e|)^2\,d^3X_e$, $c_0=1/(2\pi^2)$. Put $X_e=0$ on trees. Let $dX$ be the oriented linear plaquette sum and define

$$
 Q_t=\frac{\beta}{2}\sum_{p\ {\rm internal}}w_p(t)|(dX)_p|^2,\qquad
 F_b^G(t)=\frac1{V_4}\log\int_{\mathbb R^n} e^{-Q_t}\prod_{e\ {\rm internal,\ free}} c_0\,d^3X_e .
$$

Here $n$ counts real coordinates and $n\le12V_4$. In a box, for an edge $(x,i)$ off the tree choose the first $j<i$ with $x_j>0$. The two $j$ edges of the $(j,i)$ face based at $x-\hat j$ are tree edges. The face therefore gives the group difference of the two $i$ edges, or the linear difference for $dX$. Recurse down that coordinate and then the remaining earlier ones. Each edge is controlled by at most $3b$ face differences. In particular $Q_t$ is positive definite, and in the array law the geodesic triangle inequality and (3) give, for $k=2,4$,

$$
 \|X_e\|_{L^k}\le C b/\sqrt\beta .
$$

Here the group distance to identity is bounded by $C\sqrt{x(U)}$. Under the comparison Gaussian the same bounds hold since each scalar curl has variance at most $2/\beta$ by $Q_t\ge\beta |(dX)_p|^2/4$ and the linear recursion. These Gaussian estimates persist when a nonnegative quadratic form is added to $Q_t$.

We claim uniformly on $[-1/2,1/2]$ that

$$
 |F(t)-F_b^G(t)|\le C\epsilon_b,\qquad
 \epsilon_b=\frac{\log\beta}{b}+\frac{b^2}{\sqrt\beta}+\frac{b^4}{\beta}. \tag{4}
$$

This is a comparison within the given torus. No infinite-volume determinant limit is required. The small-box method is related to [Chatterjee's weak-coupling free-energy argument, §§8–10](https://arxiv.org/pdf/1602.01222). The details for the periodically weighted SU(2) comparison follow.

**Local error.** In the four-dimensional quaternion embedding let $z_p=U_p-1$ and regard $(dX)_p$ as imaginary. Taylor expansion of the four exponentials with the oriented signs, on the compact coordinate balls, gives

$$
 |z_p-(dX)_p|\le C\sum_{e\in p}|X_e|^2,\qquad x_p=|z_p|^2/2.
$$

The remainder has $L^2$ norm at most $Cb^2/\beta$. Use $z_p$ as the reference vector in the array law and $(dX)_p$ in the Gaussian law. Each reference has $L^2$ norm $O(\beta^{-1/2})$ in its respective law. Expanding the squared norms thus costs at most $C(b^2/\sqrt\beta+b^4/\beta)$ in mean absolute scaled action per internal face. For Gaussians restricted to the coordinate balls below, it suffices that each box event has probability at least $1/2$ in its own box, so the local moment bounds change by fixed factors.

**Upper comparison.** Write $S_t=\beta\sum w_p x_p$. With the array probability on the gauge-fixed links, Jensen gives

$$
 \log Z(t) \le V_4 F_b^G(t)+\mathbb E_t[Q_t-S_t].
$$

Indeed $Z(t)\mathbb E_t e^{S_t-Q_t}$ integrates $e^{-Q_t}$ against product Haar, bounded by the unrestricted Gaussian integral since the Jacobian is at most one after extracting $c_0$. Drop the subtracted cut-face action and apply the local error bound. This direction only needs moments under the exact weighted Wilson law.

**Lower comparison.** Add $R=(\beta/2)\sum_{e\in\partial}|X_e|^2$ to $Q_t$, where $\partial$ consists of free internal edges touching a box boundary vertex. Their count and the number of cut edges and cut faces are each at most $CV_4/b$. For Gaussian covariance $\Sigma$ before the addition, the loss in log integral equals

$$
 \tfrac12\log\det(I+\beta\Sigma_{\partial\partial})
 \le \tfrac12\sum_{j\in\partial_{\rm real}}\log(1+\beta\Sigma_{jj})
 \le C(V_4/b)\log(2b)
$$

by the diagonal variance bound and Hadamard's inequality. The penalized boundary coordinates now have variance at most $1/\beta$. In each independent box restrict to $|X_e|\le1$ on every free edge. A Gaussian tail and union bound give excluded probability at most $C b^4 e^{-c\beta/b^2}<1/2$ for all sufficiently large $\beta$ in the allowed range. The log cost is at most $(V_4/b^4)\log2$. Restrict each cut link independently to the Haar ball of radius $\beta^{-1/2}$, with total log cost at most $C(V_4/b)\log\beta$.

In the resulting normalized trial law every cut face consists of cut edges, tree edges or boundary edges. Thus $\mathbb E[\beta x_p]\le C$ there by the link triangle inequality. The expected loss from the internal Haar Jacobian is at most $C\sum_e\mathbb E|X_e|^2\le CV_4 b^2/\beta$ since the coordinates are at most one. Jensen on this restricted integral adds the expectation of $Q_t+R-S_t$ plus the log Jacobian to the log trial normalization. Drop the nonnegative $R$ in this expectation, use the internal error and the cut estimate, and obtain the lower half of (4). The probability cost was taken box by box. No simultaneous high-probability event over an arbitrarily large torus was assumed.

## 3. Center the pressure before testing states

Write $Q_t=\tfrac12 X^\top K_t X$ with $K_t=K_0-tD$, $0\le D\le K_0$. Then

$$
 0\le (F_b^G)''(t)
 =\frac{1}{2V_4}\operatorname{Tr}[(K_t^{-1/2}D K_t^{-1/2})^2]\le24.
$$

For the exact differentiable convex pressure $F$, the one-sided tangent remainder is nonnegative and at most the symmetric second difference. Consequently

$$
 0\le F(t)-F(0)-tF'(0)
 \le F(t)+F(-t)-2F(0)\le24t^2+C\epsilon_b. \tag{5}
$$

This is where the two signs are essential. Equations (2) and (5) control the centered line pressure. At fixed spatial size and fixed $\beta$ take $m\to\infty$ along powers of two, keeping $b$ fixed. The physical transfer for a repeated source has compact positive kernel and a simple top eigenvalue. The periodic partition functions are traces of its powers on gauge-invariant states by temporal gauge integration. Log ratios per step converge to log Perron ratios. The line slopes at zero converge too, by convex secant bounds and differentiability of the simple Perron eigenvalue. This infinite-time operation concerns the stationary finite-box transfer only.

Use the deficit convention for $A$, so the tilted one-step kernel $A_t$ contains the factor $e^{tq}$, $q=\beta x_p$ for the single marked temporal face. Let $\bar q$ be its vacuum mean at zero source and $U_t=e^{-t\bar q}A_t/\kappa$. Then

$$
 U_0=T,\qquad U'_0=-\beta B,\qquad
 0\le \log\|U_t\|\le C(t^2+\epsilon_b). \tag{6}
$$

Indeed $\partial_e\log\kappa=-\bar q/\beta$ in this convention. The scalar normalization of temporal convolution cancels in $T$. All couplings except the marked temporal one stay fixed. The norm equals the Perron root by positivity, and the mean in (6) is the derivative of the uncentered line pressure.

For clarity the Taylor error of the *one-step kernel* has an independent uniform bound. For $0\le u<1$ the temporal convolution with the factor $e^{u q}$ changes its trivial multiplier by $z((1-u)\beta)/z(\beta)$. Each normalized spin multiplier $I_{j+1}/I_1$ for integer label $j$ decreases when the coupling is lowered, by the positive derivative of each consecutive Bessel ratio. Tensoring, sandwiching by the unchanged spatial weight and projecting yields

$$
 0\le A_u/\kappa\le [z((1-u)\beta)/z(\beta)]\,T
$$

in form order. At $u=1/2$ the ratio is bounded by an absolute constant. Testing on the vacuum bounds $\bar q$ by Jensen. For $|t|\le1/4$, $|e^{t(q-\bar q)}-1-t(q-\bar q)|\le C t^2 e^{q/2}$. Test the kernel remainder on $|f|$ on both ends, which preserves gauge invariance, to get $\|U_t-T+t\beta B\|\le Ct^2$. This uses only the shifted marked link. [Single-link comparison and tail](Wilson-Centered-Link-Norm-2026-12-09.md)

For $\epsilon_b\le1$ the norm bound (6) gives $\|U_t\|\le1+C(t^2+\epsilon_b)$. Testing both signs on the same vector therefore yields

$$
 |t|\beta|\langle f,Bf\rangle|\le h_f+C(t^2+\epsilon_b).
$$

Take $|t|=\min(1/4,\sqrt{h_f+\epsilon_b})$. For larger $\epsilon_b$ the uniform one-step bound $\beta\|B\|\le3$ suffices. Choose $b$ the largest power of two at most $\min(L,\beta^{1/6}(\log\beta)^{1/3})$, taking $m$ sufficiently large. This satisfies $b\le\beta^{1/4}$ eventually. Substitution gives (1), including when $L$ is the limiting side. All constants in (1)–(6) are absolute for this group, dimension and cell geometry. Convergence in $m$ was needed only at fixed parameters.

## 4. A periodic-time consequence before taking a cylinder limit

Return to the actual periodic probability law used in (2), with both lengths finite. Let $q_{e,j}=\beta x_{e,j}$ be the scaled deficit of a temporal plaquette in slab $j$ and put $\mu_m=\mathbb E_{\rm per} q_{e,j}$. The mean here is the periodic mean, which may differ from the Perron mean. For any two spatial edges $e,e'$ and slab separation $1\le k\le m/2$ we obtain

$$
 \left|\operatorname{Cov}_{\rm per}(q_{e,0},q_{e',k})\right|
 \le C\left[\frac1k+\frac{(\log\beta)^{2/3}}{\beta^{1/6}}
                  +\frac{\log\beta}{\min(L,m)}\right]. \tag{7}
$$

To see this, take $b$ as in Section 3 with $m$ also in the minimum. For a dyadic interval length $n\le m$, let $Y_n=n^{-1}\sum_{j=0}^{n-1}(q_{e,j}-\mu_m)$. Time site reflections in the original law duplicate this interval until the full line is covered. The factor uses only the closed slab interval, including its boundary spatial links. Conditioning on the reflection planes permits this boundary dependence. The reflected sets of *faces* have no overlaps, since each temporal face spans one time edge. By (2) and (5), now subtracting the exact finite-$m$ slope,

$$
 \log \mathbb E_{\rm per}\exp(ntY_n)\le C n(t^2+\epsilon_b),\qquad |t|\le1/2.
$$

For a constant $K\ge1$ bounding the coefficient on the right, use $|t|=\min(u/(2K),1/2)$ with both signs. For $u\le K$ this gives tail bound $2\exp(nK\epsilon_b-nu^2/(4K))$ and for $u\ge K$ the bound $2\exp(nK\epsilon_b-nu/4)$. When $\epsilon_b\le1/8$, integrate $2u\,\mathbb P(|Y_n|\ge u)$ using probability one up to $u=\sqrt{8}K\sqrt{\epsilon_b}$ and these bounds thereafter. Hence $\mathbb E Y_n^2\le C(\epsilon_b+1/n)$. For larger $\epsilon_b$ use the one-face second moment (3) and Jensen.

Let $D_e$ here denote the one-step kernel $A$ with insertion $q_e-\mu_m$, with the same endpoint gauge projection as $A$. In an orthonormal eigenbasis of $A$ with eigenvalues $\lambda_i\ge0$, stationarity and the trace give, for $1\le j<m$,

$$
 C_e(j)=\operatorname{Cov}_{\rm per}(q_{e,0},q_{e,j})
 =\frac{\sum_{i,l}\lambda_i^{m-j-1}\lambda_l^{j-1}
                  |(D_e)_{il}|^2}{\operatorname{Tr} A^m}.
$$

The centered insertion is self-adjoint by slab reversal. The series converges by the Hilbert–Schmidt kernel bound at each finite lattice. Terms paired under $i\leftrightarrow l$ are decreasing up to the midpoint, as follows by factoring the smaller exponent or adding two reciprocal exponentials. Thus $C_e(j)\ge0$ and $C_e(j)\ge C_e(k)$ for $1\le j\le k\le m/2$. For $k\ge2$ choose the largest dyadic $n\le k$. The off-diagonal terms in the variance of $Y_n$ alone contribute at least $(1-1/n) C_e(k)$. For $k=1$ use (3). Cauchy–Schwarz in the same weighted matrix sum bounds the cross-edge covariance by $\sqrt{C_e(k)C_{e'}(k)}$, proving (7).

For fixed physical separation $r>0$ with $k\sim r/a\le m/2$, the first term is $O(a/r)$. This does give vanishing periodic covariance for these **bare scaled deficits** if both side lengths dominate $\log\beta$ and $\beta\to\infty$. It gives no rate sufficient for general renormalized field words. Even the displayed separation dependence is algebraic. No trace-to-vacuum substitution or phase identification occurs in (7).

## 5. Failed relative comparison and the first missing estimate

Even a perfect quadratic upper bound for centered pressure with no additive error can permit square-root response. For $0<d<1/2$ take the symmetric stochastic two-state transfer with diagonal $1-d/2$ and off-diagonal $d/2$. Tilt the two diagonal entries by $e^{\pm t\sqrt d}$, leaving the off-diagonals fixed. The slope in the vacuum is zero. With $c=1-d/2$, the top eigenvalue is

$$
 c\cosh(t\sqrt d)+\sqrt{d^2/4+c^2\sinh^2(t\sqrt d)}\le1+C t^2
$$

for $|t|\le1$, by the tangent bound for the square root. To test an entirely excited compression, tensor with an independent copy of the *untilted* transfer. The two vectors $v_+\otimes v_-$ and $v_-\otimes v_-$, with $v_\pm=(1,\pm1)/\sqrt2$, are orthogonal to the vacuum. Their energies for $I-T$ are $d$ and $2d-d^2$. The off-diagonal derivative is $c(1-d)\sqrt d$. Their equal superposition thus has absolute quotient $2c(1-d)\sqrt d/(3d-d^2)$, diverging as $d\downarrow0$. This is a reversible finite-state obstruction to the inference from pressure alone. It is not a Wilson counterexample. The second tensor factor ensures that merely discarding the vacuum transition does not repair that inference.

The first unresolved Wilson step is to replace the right side controlling $|\langle f,Bf\rangle|$ by $C_\Lambda h_f$ on the neutral excited window with a coefficient bounded along refinement and in spatial volume. Even eliminating $\epsilon_b$ leaves the square root. No expansion from $\gamma=0$ or large-$\tau$ extrapolation of a rotor was made. The derivation of (1) takes an infinite time cylinder first. Estimate (7) stays periodic and applies only to the indicated bare observables. The selected continuum problem instead needs centered periodic correlators for renormalized words at fixed physical separations through UV refinement at fixed physical period, then the specified IR subsequence, phase selection and a spectral bound on a dense family in physical units. Equation (1) supplies no such contraction. [Periodic trace and phase issue](Wilson-Periodic-Trace-Bridge-2026-12-09.md)

Run `python check_centered_line_pressure_20261212.py` with NumPy and SciPy. It checks the tree, reflected geometry, Gaussian determinant comparison, periodic trace identities on a three-state example, and two-state obstruction. These finite numerical and combinatorial controls do not approximate the interacting spectrum.
