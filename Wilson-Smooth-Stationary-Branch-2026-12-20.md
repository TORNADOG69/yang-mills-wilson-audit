# A uniform domain for the smooth stationary Wilson comb

December 20, 2026. Base 9179cb5. This is a deterministic continuation argument using the estimates of [#219](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/219), [#222](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/222) and [#233](https://github.com/TORNADOG69/yang-mills-wilson-audit/blob/25a65c1ac76eb8457419010ee2c3ead5e89cc780/Wilson-Constrained-Comb-Hessian-2026-12-19.md). In particular the conclusion is conditional on those estimates. The two difficulties addressed here are the uniform smallness radius left open by the finite-dimensional implicit function theorem in #233 and the possible absence of a small-plaquette path from a given periodic field to the identity on its own torus.

## Claim

Use the four-dimensional periodic grids of #233, $L=2^n$ dividing each side, one orientation per plaquette, counting norms, and $S=\sum_p(1-\operatorname{Re}U_p)$. The map $C$ iterates the normalized sixteen-path comb $n$ times. On a link with base $x$ and direction $\mu$, a path at one step goes from $2x$ to $2x+r$ in coordinate order for $r\in\{0,1\}^4$, goes two steps along $\mu$, and reverses the translated first path. Average in quaternions and normalize. Write $J_U=dC_U$ in frames $\dot U=u U$. Gauge transformations act by $U_{xy}\mapsto g_x U_{xy}g_y^{-1}$. Pinned transformations are identity on all final sites.

There are constants $c,a,\epsilon_*,\delta_*>0$ independent of depth, periods and holonomy with the following property. For every final field $W$ with plaquette angles at most $\delta_*$ there is exactly one pinned orbit of solutions
$$
 C(U)=W,\qquad dS_U=J_U^*\lambda,\qquad
 L^2\sup_p\operatorname{dist}(U_p,1)\le\epsilon_* .                \tag{1}
$$
The orbit depends smoothly locally on $W$ and is a strict local minimum modulo pins. In fine coordinates, with plaquette basepoints $x,y$, it obeys
$$
 L^2\operatorname{dist}(U_p,1)
 \le c\sup_{q\ {\rm final}} e^{-a\,{\rm dist}(x,y_q)/L}
                       \operatorname{dist}(W_q,1).               \tag{2}
$$
Use graph distance and quaternion angle. The constants can depend on the local rule and the fixed auxiliary $1/4<\theta<1$ of #233. There is no assertion of absolute minimality or uniqueness outside (1). The case $L=1$ is immediate.

## 1. Frames and two comparisons

Work on the cover, where all local equations lift stencil by stencil. Also allow nonperiodic solutions of the local equations with bounded multipliers. Below $\epsilon$ is a small upper bound in (1). We use the following two cases.

* **Single field.** Compare to identity in each local axial chart. Fix a fine site $o$ and set $w(x)=\exp(-a\,{\rm dist}(o,x)/L)$. Put $Z=L^2\sup w|\operatorname{Im}U_p|$, $d_0=\sup w\,\operatorname{dist}(W_q,1)$, $D=Z$. In local coordinates take $V=1$ and its multiplier zero.
* **Equal final field.** Use $w=1$, $d_0=0$. Choose a pinned representative of the second solution $V$ minimizing $\eta=L\sup_e|U_e-V_e|$. Existence follows from compactness in the product topology and lower semicontinuity. Put $Z=L^2\sup|\operatorname{Im}(U_p-V_p)|$ and $D=Z+\eta$. Here the imaginary difference controls the whole plaquette difference by a fixed factor on the small cap. A common change of frame preserves these norms.

In the second case
$$
 \eta\le C\epsilon,\qquad \eta\le C Z .                           \tag{3}
$$
Here is the gauge matching argument. For each final site $X$ use coordinate tree transports from $X$ to put both fields separately in axial gauge on a cube of radius $kL$ with a fixed generous stencil buffer. The tree telescoping formula for each transformed link uses at most $C_k L$ conjugated plaquettes with conjugators of length at most $C_k L$ (move that edge across successive coordinate segments). Thus each transformed link is $O_k(\epsilon/L)$ from identity. Their difference is at most $C_k H/L$ with $H=\epsilon$, and also with $H=Z+\epsilon\eta$ for a minimizing pair. Indeed corresponding conjugators differ by at most $C_k\eta$ by telescoping, and the cost of changing a conjugator multiplies the plaquette distance from identity. Each factor therefore costs $C_k(Z+\epsilon\eta)/L^2$ in the second estimate.

Undo the first gauge on both. This gives a local transformation $g_X$ of $V$ with $g_X(X)=1$ and link error $C_k H/L$. On nearby final sites $Y$ one has $|g_X(Y)-1|\le C_k H$. In fact in the two axial frames the final links differ by $C_k H$ by the chart bound below, and their relative transformation intertwines the same $W$. Propagate from $X$ along a bounded number of final edges. Choose $k$ to include the buffers for paths within, say, four final spacings in sup distance. On overlaps of tents of radius $L$ about $X,Y$, including one extra fine edge, $|g_X-g_Y|\le C_k H$ by propagation from $Y$ over $O(L)$ edges, each costing at most twice the link error. Average the $g_X$ in quaternions with the cardinal tensor product tents (sum one, slopes $O(1/L)$) and normalize. At pins the result is identity. The error in the relation $g(x)V_{xy}=U_{xy}g(y)$ before normalization is $O(H/L)$ since the coefficient differences sum to zero. Normalization is Lipschitz near the unit sphere and commutes with unit multiplication. First use $H=\epsilon$, then apply the second estimate to the minimizing pair and absorb $C_k\epsilon\eta$. This proves (3).

Here and below use the following consequences of #222. In a ball of log links of sup radius $c/L$ about zero, for small fixed $c$, all prefix log fields at level $i$ have sup norm at most $C c\,2^{i-n}$. The same holds in the complex ball by the same proof (#222 §2), using the local analytic square root of the sum of squares without complex conjugation. Start at a fixed analytic radius $c_0/L$. Cauchy's estimate along lines on the ball of half that radius gives Lipschitz constant $C2^i$ and second derivative bound $CL^2$ for the final map (polarize the diagonal bound), with constants independent of smaller $c$. In particular writing $B$ for the one-step flat derivative including decimation, the final log map minus $B^n$ has Lipschitz constant $C c L$ there. For the final framed differential one also has
$$
 \|(J_U-J_V)v\|_2\le C L\|\log U-\log V\|_\infty N(v),\qquad
 N(v)=\|(d v,R_0 v,B^n v)\|_2 .                                 \tag{4}
$$
Here $d$ is flat exterior difference and $R_0$ stacks the flat weighted off-sublattice divergences of #233. Indeed #222 (3) bounds $J$ from this flat energy norm to counting norm throughout the complex ball since every one-step stencil perturbation is $O(c\,2^{i-n})$ and its proof uses absolute bounds. Apply the same line estimate to $J$. Restrict these statements to buffered charts by extending input log fields by zero. In sup norms the framed differential also has Lipschitz constant $CL^2$ as an operator on sup inputs, by the log derivative bound and the smooth frame changes at input and output.

For a center $x$ write $D_x=D/w(x)$. On a cube of fixed radius $m L$ about it take the axial gauge of $U$ and, for equal final field, apply the same gauge to $V$. Throughout use $am\le1$ so that weight ratios are bounded by an absolute constant in the cube. Both log fields are $O(m\epsilon/L)$, their difference $u$ is $O(m D_x/L)$, and
$$
 F=\operatorname{Im}(U_p-V_p)=du+O_m(\epsilon D_x/L^2).
                                                                    \tag{5}
$$
These assertions follow by the tree estimate, (3) and Taylor expansion of a plaquette. Constants denoted $C_m$ may depend on the fixed chart radius parameter. In bounds without $\epsilon$ losses the chart bounds above grow at most polynomially in $m$.

## 2. A force estimate in the difference norm

Write $\Delta\lambda$ for the difference of final multipliers, in common frames in the second case. We claim
$$
 \sup w|\Delta\lambda|\le C D,\qquad
 \sup w|dS_U-dS_V|\le C D/L^3.                                  \tag{6}
$$
The individual multipliers are $O(\epsilon)$ by #233 for periodic solutions. We give a local argument also working on the cover for bounded multipliers. First apply the single-field argument unweighted to obtain that individual bound.

Take a fixed buffered chart around a final link $e=(0,\mu)$, translating its fine basepoint $x$ to zero. Test the fine force on links of direction $\mu$ by a fixed unit color times $1/L$ times a product tent of radius $L/4$ centered at the integer point with coordinate $L-1$ along $\mu$ and $L/2$ transversely. Write $v$ for this test. Its curl is $O(L^{-2})$. The difference of Wilson derivatives on $v$ costs $C D_x$, since the plaquette differentials are $O(L^{-2})$ there and differ by $O(D_x/L^2)$, and there are $O(L^4)$ terms. Denote $M=\sup w|\Delta\lambda|$. Stationarity, the sup bounds after (4) and bounded output support give
$$
 |\langle\Delta\lambda,B^n v\rangle|
 \le C D_x+C\epsilon M/w(x).
$$
Indeed $(J_U-B^n)v=O(\epsilon)$ and $(J_U-J_V)v=O(D_x)$, the latter paired with the second multiplier, zero for the single field. Replace $B^n$ by its straight part $A^n$. By #222 (5) their difference is a final gradient of a scalar of bounded support and size $C\sum_{j<n}2^j/L\le C$. Final covariant divergence vanishes by gauge invariance, and the final connection in this chart is $O(\epsilon)$. In the second case it is the same connection for both. So the cost is at most $C\epsilon M/w(x)$.

In $A^n$, each supported point contributes to the central link with coefficient $(L-|s|)/L^4$ and to all others together with $|s|/L^4$, where $s$ is the displacement in the $\mu$ direction from the tent center. This counts two independent length-$L$ intervals along $\mu$ and one transverse cube. Hence the central coefficient after summing against the scalar test is bounded below by an absolute constant (the tent sum is at least $cL^4$), and all neighbors together cost at most one third as much. Take the color along the central difference. After weighting and taking the supremum,
$$
 M\le C D+(e^a/3+C\epsilon)M .
$$
This proves the first assertion for small $a,\epsilon$, without requiring an attained maximum.

For the fine estimate pull each multiplier back one step at a time. In the fixed chart of a fine link, enlarged to contain the adjoint dependence cone, write the step derivative as $A-\nabla_{i+1}h+E_i$ as in #233 §4. The gradient uses each field's own connection and drops out **before** subtraction. With $t_i=2^{i-n}$, the error entries are $O(\epsilon t_i)$ and their differences $O(D_x t_i)$ by the prefix bounds. Individual pulled multipliers are $O(\epsilon\,8^{i-n})$ by the same straight coefficient count as #233 (5). For the difference the recursion in local sup norm on successive dependency sets is
$$
 m_i\le (1/8+C\epsilon t_i)m_{i+1}
                  + C D_x t_i\epsilon\,8^{i+1-n}.
$$
After rescaling by $8^{n-i}$ the error coefficients sum since $\sum_{i<n}t_i<1$. This proves (6).

## 3. An interior estimate by flat duality

Let $E$ be the supremum over aligned $L$-blocks of the counting norm of $w F$ on that block, computed in the indicated frames (the norms are invariant). For all large integers $m$ and $a\le1/m$, with $\epsilon$ sufficiently small depending on $m$, we show
$$
 E\le C_m(d_0+\epsilon D)+C(1+m)^k e^{-c m}D                       \tag{7}
$$
for fixed $c>0,k<\infty$. This step avoids estimating the entire flat energy of a difference of two connections in axial gauge.

Use a chart centered at a block corner $x$, radius $mL$ in sup distance. Work on an auxiliary flat torus so large that this cube and all buffers embed without wrap. Set $K=(R_0,B^n)$, $D_f=(d,K)$. For an arbitrary unit plaquette test $X$ supported in the central block, solve
$$
 D_f^*D_f v+K^*(s,p)=d^* X,\qquad K v=0 .
$$
This is #233 §3 at identity. In particular, for $\varphi=\sigma\,{\rm dist}(\cdot,x)/L$ with small fixed $\sigma>0$,
$$
 N(e^\varphi v)+\|e^\varphi(s,p)\|_2\le C .
$$
Indeed the weighted right side is bounded in $N^*$ by the conjugated curl estimate of #222 (9) and bounded weight on $X$. Testing on gradients of potentials zero at final sites gives $s=0$ by the invertible descending Dirichlet problems of #233 §2. Testing on all other gradients gives $\nabla^*p=0$ on the final lattice. Thus for any fine input $z$,
$$
 \langle dz,X\rangle=\langle dz,dv\rangle+\langle B^n z,p\rangle . \tag{8}
$$

Take $z$ equal to $u$ cut off to one inside radius $2mL/3$ and zero beyond $3mL/4$, and $v'$ equal to $v$ cut off to one inside $mL/4$ and zero beyond $mL/3$. Use cutoffs with slopes $C/(mL)$. Then
$$
 N(v-v')\le C e^{-cm},\quad N(v')\le C,\quad
 \|dz\|_2+\|B^n z\|_2\le C(1+m)^k D_x .
$$
For the first inequality the multiplier $(1-\chi)e^{-\varphi}$, with $\chi$ the inner cutoff, has sup plus $L$ times Lipschitz seminorm $O(e^{-cm})$. A scalar multiplier of sup plus scaled seminorm one is bounded in $N$ by applying #222 (9) to $\log(1+c' f)$ with small fixed $c'$ and subtracting identity. The bound for $z$ follows from (5), the product difference rule, and $\|B^n\|_{\infty\to\infty}\le CL$ from #222. No divergence estimate on $z$ is used.

In the last pairing of (8), within radius $mL/2$, $B^n z$ differs from the difference of final logs by $C_m\epsilon D_x$ by §1. For equal final fields the logs coincide. In the single case the final log field is $O(m D_x)$ and its flat curl is $O_m(d_0/w(x)+\epsilon D_x)$ by the final plaquette formula. Integrate this log field along a coordinate tree on a slightly enlarged inner cube of final sites. Its difference from the resulting gradient is bounded by $C_m(d_0/w(x)+\epsilon D_x)$ there, by the ordinary sum over a staircase. Extend the potential by zero, with sup at most $C(1+m)^2 D_x$. The pairing with its full gradient is zero. Outside the inner cube use exponential decay of $p$ and polynomial bounds on $B^n z$ and this gradient. Hence the last pairing costs at most
$$
 C_m(d_0/w(x)+\epsilon D_x)+C(1+m)^k e^{-cm}D_x .                   \tag{9}
$$

In the first pairing of (8) replace $v$ by $v'$ at the same tail cost. Then $dz=du$ on the needed support. The Wilson derivative difference on $v'$ agrees with $\langle du,dv'\rangle$ up to $C_m\epsilon D_x$. To verify this, use $dS_U(v')=\langle P(U)-1,dP_U v'\rangle$ with $P$ the full quaternion array. On the buffered support,
$$
 \begin{aligned}
 \|P(U)-P(V)-du\|_2&\le C_m\epsilon D_x,\\
 \|(dP_U-d)v'\|_2&\le C_m(\epsilon/L)\|v'\|_2,\\
 \|(dP_U-dP_V)v'\|_2&\le C_m(D_x/L)\|v'\|_2 .
 \end{aligned}
$$
Use the imaginary embedding for $d$, the four-link product rule, $\|P(V)-1\|_2\le C_m\epsilon$ on this set, and $\|v'\|_2\le CL N(v')$. By stationarity the difference is
$$
 \langle\Delta\lambda,B^n v'\rangle+
 \langle\Delta\lambda,(J_U-B^n)v'\rangle+
 \langle\lambda_V,(J_U-J_V)v'\rangle .
$$
Use $B^n v=0$, (6) and the tail estimate for the first term on the support of $B^n v'$. Use (4), (6) and $\|\lambda_V\|_\infty\le C\epsilon$ for the other two. This gives (9) again. By (5) on the central block, duality against $X$ now gives (7) after multiplying by $w(x)$, allowing for bounded ratios on the block. Every tail term has at most polynomial loss from the chart bounds and the number of final links. The exponent $c$ comes from the fixed flat system and is independent of $m$.

## 4. Passing to the plaquette supremum

In a fixed chart of radius, say, $8L$ about a fine site $x$,
$$
 |d^* F|+|d F|\le C D_x/L^3
$$
in the inner region. For the first bound the exact force at a link is the oriented sum of imaginary plaquettes transported to that link's basepoint, by cyclically moving the varied factor to the front. Each local transport differs from identity by $O(\epsilon/L)$ and changes by $O(D_x/L)$, so (6) gives the assertion. For the second bound take the six paths across an elementary cube in coordinate orders
$$
 abc,\ bac,\ bca,\ cba,\ cab,\ acb,\ abc .
$$
Successive path ratios telescope when multiplied. Each ratio is an oriented face transported by its common prefix. Linearizing the product in face deviations gives the six signed imaginary parts with transport, the remainder in the difference costing $O(\epsilon D_x/L^4)$. Removing transport costs $O(\epsilon D_x/L^3)$ as above. The signs are exactly those of the exterior difference up to overall orientation.

Cut $F$ off to a compact array $f$ equal to it at $x$, supported in radius $3L$, with cutoff slope $C/L$. Thus $\|(d+d^*)f\|_\infty\le C D_x/L^3$ and $\|f\|_2\le C E/w(x)$. For the componentwise lattice Laplacian $\Delta=(d+d^*)^2$ on the full cover use
$$
 f=e^{-t\Delta} f+\int_0^t (d+d^*)e^{-s\Delta}(d+d^*)f\,ds .
$$
The heat kernel has counting two-norm at most $C/(1+t)$ by Plancherel and the lower quadratic bound on the Fourier symbol in the principal cube. Its first differences have one-norm at most $C/\sqrt{1+s}$. Indeed the kernel factors into four probability kernels. In one dimension it is even decreasing away from zero by the heat equation for consecutive differences on the half line (at zero the difference evolves as the next difference minus three times itself, preserving positivity). Hence the total variation is twice the value at zero, bounded by Fourier integration. Taking $t=\kappa L^2$, $0<\kappa<1$, gives
$$
 Z\le C\kappa^{-1} E+C\sqrt\kappa D .                              \tag{10}
$$
Here $C$ is independent of the large radius $m$.

Since $D\le C Z$ by (3) or definition, choose first $\kappa$ small, then $m$ large to absorb the exponential tail in (7), then $a>0$ small as required there and in §2. Finally choose $\epsilon_*$ small enough to absorb the remaining multiple of $\epsilon D$ and to meet the earlier chart and #233 hypotheses. Equations (7) and (10) give $Z\le C d_0$. In the equal-data case (3) gives identical links after matching. In the single case take $o$ at the desired plaquette and use comparability of sine and angle. This proves (2), with the torus version following by taking nearest copies.

## 5. Existence without deforming the given field on its torus

Choose $\delta_*$ so that the bound with $5\delta_*$ in (2) is strictly below $\epsilon_*/2$ in scaled units. On any finite torus and along any continuous final path from identity with plaquette angles at most $5\delta_*$, existence in (1) is open along the path by #233 §5 and this strict improvement. It is closed by compactness, continuity of the comb on the smooth cap and bounded multipliers (#233 or §2). The initial solution is identity. This argument is at fixed lattice size and depth, with a uniform smallness threshold.

For an arbitrary $W$ lift it periodically to the cover and restrict to a growing cube of final sites. On a larger final torus pull back the cube field by a fold in each coordinate, running from the lower face to the upper and back, periodically. Each new final period is twice the corresponding interval length in edges, with fine period $L$ times as large. A negatively traversed edge uses the inverse and a collapsed edge uses identity. Each plaquette is then a transported original face with possible orientation reversal, or trivial. The new field contains the original cube.

This folded field can be deformed to identity. Clip one coordinate range by one upper layer at a time. At the preimages of the current upper layer apply the gauge given by the forward normal transporter from the layer below in the original cube, identity elsewhere. All crossing normal links then become identity and collapsed normal links stay identity. Each tangential link there differs from its counterpart one layer down by at most $\delta_*$, by the original normal plaquette, including reversed and collapsed tangential steps. Join it to that counterpart by a shortest geodesic. Each face changes by at most $4\delta_*$ along this interpolation. The result is precisely the pullback by the clipped fold, so the starting bound resets at each stage. The gauge change itself can be joined to identity by a path of site transformations, preserving angles. Continue until all directions collapse. Reversing the path gives the required continuation for the folded torus. No translation symmetry of the blocking rule under reflections is used.

Lift the resulting fine solutions and multipliers to the cover and take a diagonal subsequence as the cubes exhaust it, at fixed $L$. Compactness on each finite set and bounded multipliers give (1) locally with the desired periodic $W$. All equations have finite range for this fixed depth. For each period vector $T$ the translate satisfies the same equations and bounds, so by (3) and (7)–(10)
$$
 U(\cdot+T)=g_T\cdot U
$$
for a pinned transformation. It is unique since a pinned stabilizer propagates identity along every edge. Therefore $g_{T+S}(x)=g_S(x+T)g_T(x)$. Choose $h=1$ on representatives of the period cells' vertex classes and extend by $h(x+T)=h(x)g_T(x)^{-1}$. The identity above makes this consistent and $h$ pinned. Then $h\cdot U$ is periodic and descends, with unchanged final multiplier under this pinned action. The multiplier is periodic as well: a translated multiplier differs by a bounded solution of $J^*\nu=0$ after matching. It is covariantly divergence free by testing compactly supported gauge variations. The tent argument of §2 with zero force and zero field difference gives $\nu=0$. For uniqueness on the original torus the matching transformation between periodic lifts is itself periodic by the same trivial stabilizer argument. Local smooth dependence and positive second variation on the slice now follow from #233.

## What remains unresolved

This constructs a smooth stationary representative. The integral conditioned on $C(U)=W$ still ranges over the full Wilson law. In particular [#224](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/224) warns against imposing (1) on raw configurations. Neither a uniform control of fluctuations about this representative nor a bound on their connected contribution to the two registered readings follows here. In the notation of [#237](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/237), a contracting forecast with factor $r$ would still need $c_{u+b}-r c_u\le(q-r)D(u)$ for a common $q<1$. Both estimates must hold at the same arbitrarily late physical watchpoints before the true midpoint in the ordered limits of [#210](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/210). There is no continuum mass estimate here.
