# The relative shift estimate for the hierarchical Wilson comb

December 19, 2026. Reply to [#185, Follow-up 35](https://github.com/TORNADOG69/yang-mills-wilson-audit/blob/d43ff24cd829faef53a4569e1ba31bf3f32608bd/Fiber-Qn-Uniform-Decay-2026-12-16.md), especially §5m. Base 9179cb5. This argument uses the *full* tree comb, including its teeth. The transverse quotient in #176 alone would give no estimate on the hierarchical square roots.

**Result.** For fixed $a,b>0$ and $1/4<\theta<1$, (R) of #185 holds for $b_j=b\theta^{n-1-j}$. It holds for both shift signs, including at $k=0$, uniformly in depth, Bloch momentum and volume. This includes $\theta=0.7$. No numerical supremum, extension certificate or conjecture about the decay of the corner sequence is used. The constants below are existence bounds. The proof also bounds the full shift of the final comb at $\theta=1$, where the level stack itself has a separate obstruction.

The two steps are to estimate the last comb by a weighted sum over aliases and to apply that estimate to **every shorter hierarchy**. The factor $2^{j-n}$ in its shift pays for repeated use of the same fine residual. The last comb of a shorter hierarchy carries an artificial soft term. A floor estimate on the remaining levels pays for this term.

## 1. Units and one step

Use one color and unitary Fourier sums on each level. Set $g(p)_m=e^{ip_m}-1$, $t(p)=|g(p)|$, and write $D(p)u=g(p)\wedge u$. For real momenta write $v$ for the part of $u$ perpendicular to $g$ and $u=v+g\psi$. At a zero set $v=u,\ \psi=0$. Thus $|Du|=t|v|$. At complex arguments continue all symbols analytically, including the divergence $g(-p)^T$. For $P$ in the principal cube, put $p_l=P/2+\pi l$ modulo $2\pi$, $l\in\{0,1\}^4$. Children with $l\ne0$ are called high. They have $t_l=t(p_l)\ge\sqrt2$ and $t(P)\le 2t_l$ holds for all children.

Write $e_m(p)=(1+e^{ip_m})/2$, $G=\prod e_m$. In the coordinate order of #185 the one-step symbol and action are

$$
 A=2G\,\mathrm{diag}(e_m),\quad h_m=\tfrac12\prod_{r<m}e_r,\quad
 \beta(p)=A(p)-g(2p)h(p)^T,\qquad Y=\tfrac14\sum_l\beta(p_l)u_l .
$$

Indeed averaging the two straight links gives $A$ and the paths to the block corners at the two ends give the difference of the two teeth. Since $h^T g=G-1$, $\beta(p)g(p)=g(2p)$. The factor $1/4$ is unitary decimation in four dimensions. If $C_j$ is the raw sum of products of symbols in #185's checker, our field is $y_j=4^{-j} C_j u$, $y_0=u$.

For any sibling group set $r_l=g(p_l)^*u_l-16^{-1}\sum_m g(p_m)^*u_m$, the projected divergence. Use $\|\cdot\|$ for the Euclidean norm over all aliases at the indicated level. With $L=2^n$ and $w_i=b\theta^{n-1-i}$ the real energy is exactly

$$
 H_n[u]=\|D u\|^2+\sum_{i<n} w_i\|r_i\|^2+a\|y_n\|^2 .
$$

Here $r_i$ is formed on $y_i$. This is the normalization of Hz and Delta in check_fiber_qn_uniform_decay_20261216.py. The projection subtracting the sibling mean stays fixed under the shift. Below $C$ can change from line to line and is independent of depth, momentum and volume. Unless stated otherwise we allow $1/4<\theta\le1$.

**Curl monotonicity.** In $D(P)Y$ the teeth and child gradients drop out. Since $\sum_l |G(p_l)|^2=1$ and $\|A(p_l)\|\le 2|G(p_l)|$, Cauchy-Schwarz and $t(P)\le2t_l$ give $|D(P)Y|\le(\sum_l |D(p_l)u_l|^2)^{1/2}$. In particular $\|D y_i\|\le\|Du\|$.

**A scalar identity.** For $P\ne0$ put $c=\sum_l t_l^{-2}$ and $H_l=t_l^{-2}/c$. Then
$$
 c\,t(P)^2\ge4,\qquad \sum_l H_l=1,\qquad
 \sum_l H_l t_l^2=16/c\le4t(P)^2 .
$$
For the first inequality, with $s_m=\sin^2(P_m/4)$ use probabilities $\pi_l$ of independent bits of means $s_m$. Then $1\le c\sum_l\pi_l^2t_l^2$, and the contribution of coordinate $m$ to the sum is $4s_m(1-s_m)\prod_{r\ne m}[(1-s_r)^2+s_r^2]\le\sin^2(P_m/2)$. This is Lemma CG of #185.

Define $B$ as the scalar longitudinal coefficient of $(1/4)\sum_l\beta(p_l)v_l$, i.e. its longitudinal part is $g(P)B$. Then
$$
 |B|\le C\sum_l |v_l| .
$$
For high children $\|\beta\|\le C t(P)$ since a high factor in $G$ vanishes at $P=0$. For the low child $\beta=2I+O(t(P))$ and $g(P)=2g(p_0)+O(t(P)^2)$, so $|g(P)^*\beta v_0|\le C t(P)^2|v_0|$. These are uniform estimates on the principal cube by the elementary exponential formulas.

Writing $Y=V+g(P)\Psi$, we have $\sum_l\psi_l=4(\Psi-B)$. Solving for the common mean of $t_l^2\psi_l$ gives
$$
 \psi_l=4H_l(\Psi-B)+f_l,\qquad
 f_l=t_l^{-2}(r_l-\sum_m H_m r_m),\qquad
 \|f\|\le C\|r\|.                                      \tag{1}
$$
The bound follows first for high children and then for the low one since $\sum f_l=0$. At $P=0$ use $B=\Psi=0$, $H_l=\delta_{l0}$ and $\psi_l=(r_l-r_0)/t_l^2$ for high children, $\psi_0=0$. The same estimates hold.

## 2. A floor at every intermediate scale

For each group, with norms over its children,
$$
 \|u\|\le 2|Y|+C(\|Du\|+\|r\|).                         \tag{2}
$$
Indeed the longitudinal part propagated from $\Psi$ has norm $4|\Psi|/\sqrt c\le2|g(P)\Psi|$. The contribution from $B$ is at most $2t(P)|B|\le C\|Du\|$, and the $f$ term is bounded by (1). For the transverse part, the high children cost $C\|Du\|$. Also $|V-v_0/2|\le C\|Du\|$ by the low-child expansion above, the bound on $t(P)|B|$ and the high-child estimate. At $P=0$ one has $V=v_0/2$. Combine the two orthogonal parts in Euclidean norm **before** iterating, so the leading factor is exactly 2.

Sum (2) in squares using Minkowski and iterate. For $d=n-i$,
$$
 2^{-d}\|y_i\|\le\|y_n\|+C\sum_{m=i}^{n-1}2^{m-n}(\|Du\|+\|r_m\|)
 \le F H_n[u]^{1/2}.                                   \tag{3}
$$
Here $F$ is finite since $\sum_{m<n}4^{m-n}/w_m\le[4b(1-1/(4\theta))]^{-1}$. In particular $H_n\ge F^{-2}L^{-2}I$. With one step and $r=0$ this bounds the $\mu$ of Lemma RT by $4F^2$ in its one-step units. The derivative of the top divergence in the coarse variable has norm at most $1/2$, hence $T_1^W\le F^2$. These loose analytic bounds suffice for finiteness.

## 3. A weighted estimate on the alias tree

Normalize $H_n[u]=1$. At distance $d=n-i$ from the root there are $16^d$ aliases of $k$. Call $p_*=k/2^d$ central and use the half-open principal cube consistently. This is one mode even for $k$ close to a face. For the other aliases,
$$
 16^{-d}\sum_{p\ne p_*}t(p)^{-2}\le C,\qquad
 16^{-d}\sum_{p\ne p_*}t(p)^{-4}\le C(1+d).               \tag{4}
$$
Indeed $p=(k+2\pi m)/2^d$ on the principal cube gives $t(p)\ge c_0|m|/2^d$ for $m\ne0$. Sum shells with $O(j^3)$ points at radii $j$ to $j+1$. Thus
$$
 4^{-d}\sum_p|v_i(p)|\le C
$$
by (3) on the central alias and (4) with Cauchy-Schwarz against $t v_i$ elsewhere.

Remove the central alias **before** estimating scalar potentials. Set $U_d=4^{-d}\sum_{p\ne p_*}|\psi_i(p)|$. We claim
$$
 U_0=0,\qquad U_d\le U_{d-1}+C(1+w_i^{-1/2}),\qquad
 U_d\le C(1+d)\theta^{-d/2}.                             \tag{5}
$$
For a noncentral parent, (1) transports the parent potential with total absolute coefficient $4\sum H_l=4$, exactly canceled by the change of normalization. For the central parent $P_*=k/2^{d-1}$ only the high children enter. There $\sum_{\rm high} H_l\le C t(P_*)^2$ by the scalar identity. Hence its transported contribution is bounded by $C4^{-d} t(P_*) |Y(P_*)|\le C$ by (3), including the zero convention. The $B$ contributions are bounded by the transverse sum above. The remaining contributions cost at most $C\|r_i\|\le C w_i^{-1/2}$ by Cauchy-Schwarz. This proves (5).

For the insertion of a shift at level $i$, the next comb starts at **$P=2p$**, not at $p$. We therefore need the following estimate, with the central *parent group* omitted:
$$
 J_d=4^{-d}\sum_{P\ne P_*}\frac{\sum_{l}|y_i(p_l)|}{t(P)}
       \le C(1+d)\theta^{-d/2}.                          \tag{6}
$$
For $v_i$ use $t(P)\le2t_l$ and Cauchy-Schwarz with (4) at the parent level, obtaining $C\sqrt{1+d}$. Explicitly the square of the second factor is $16^{-d}\sum_{P\ne P_*}\sum_l 1/(t_l^2 t(P)^2)\le C(1+d)$. The $g f$ contribution costs $C\|r_i\|$ using the first sum of (4). Finally $\sum H_l t_l\le 2t(P)$ by the scalar identity, so the inherited potential and $B$ cost at most $C(U_{d-1}+1)$. This proves (6). It avoids assuming a bound on the longitudinal potentials at zero momentum.

## 4. Shift of the last comb

Use one coordinate axis $e$ and $|s|\le1$. Let $M_m(q)=\beta(2^{m-1}q)\cdots\beta(q)$, $M_0=I$. For $q=P+i s e/2^m$,
$$
 \|M_m(q)\|\le C\,2^m,\qquad
 \|M_m(q)\|\le C(m+1)/t(P)\quad (t(P)>0).                \tag{7}
$$
To see this, write $A_j=A(2^j q)$ and $h_j=h(2^j q)$. Expand at the first tooth from the right and use exact gradient transport on its left:
$$
 M_m=A_{m-1}\cdots A_0-
 g(2^m q)\sum_{j<m} h_j^T A_{j-1}\cdots A_0 .
$$
All $h_j$ and the final gradient are bounded. Each diagonal prefix of length $j$ is $2^j$ times a product of five averages $2^{-j}\sum_{r<2^j}\exp(ir q_\alpha)$ with every coordinate present. The averages are bounded by $\exp(1)$. In a direction with $|g_\alpha(P)|\ge t(P)/2$ the geometric sum also bounds that average by $C/(2^j t(P))$, since $|e^{ix-y}-1|^2\ge e^{-y}|e^{ix}-1|^2$. Thus each prefix costs $C\min(2^j,1/t(P))$. Summing proves both bounds. No positivity at complex momentum is required.

Let $y_j(s)$ denote the blocked field built on the same input coefficients with $k\mapsto k+i s e$. Telescope $y_n(s)-y_n$ with real steps first and shifted steps last. The summand with its difference at step $i$ has norm at most
$$
 C |s|2^{-d}4^{-d}\sum_P
 \|M_{d-1}(P+i s e/2^{d-1})\|\sum_l |y_i(p_l)| ,
$$
since $\beta(p+i s e/2^d)-\beta(p)=O(|s|2^{-d})$. The central group costs $C|s|2^{-d}$ by the first bound in (7) and (3), since it contains only 16 children. The rest costs $C|s|2^{-d}d J_d$ by the second bound. Summing (6) proves, restoring the energy,
$$
 \|y_n(s)-y_n\|\le K |s| H_n[u]^{1/2},\qquad
 K\le C\sum_{d\ge1}(1+d)^2(2\sqrt\theta)^{-d}<\infty.    \tag{8}
$$
This holds also at $\theta=1$. A bound by the unweighted norm of $M_m$ alone would lose the summability.

## 5. From the last comb to the entire stack

Now assume $\theta<1$. At level $j$ use (8) at depth $j$, with its own shift $s_j=2^{j-n}s$, on each fiber ending at a level-$j$ alias. These fibers are disjoint and contain whole sibling groups at all levels below $j$. Summing their squared estimates gives
$$
 \|y_j(s)-y_j\|^2\le K^2 |s_j|^2
 \left[\|Du\|^2+\sum_{i<j} b\theta^{j-1-i}\|r_i\|^2+a\|y_j\|^2\right].
$$
At $j=0$ the left side vanishes. The shifted divergence is bounded and its increment is $O(|s_j|)$. Projecting to the zero-mean siblings does not increase norms. Consequently the sum of $w_j\|r_j(s)-r_j\|^2$ is at most $C |s|^2$ times the sum of the brackets weighted by $w_j4^{j-n}$. Here $C$ can depend on $a$ and $K$. All three sums close:
* The coefficient of $\|Du\|^2$ is at most $b/3$.
* For each $i$, the coefficient of $\|r_i\|^2$ is at most $(b/(3\theta))w_i$, since $w_j b\theta^{j-1-i}=(b/\theta)w_i$ and $\sum_{j<n}4^{j-n}\le1/3$.
* The soft terms cost at most $aF^2 H_n[u]\sum_{j<n}w_j\le abF^2 H_n[u]/(1-\theta)$ by (3).

The fine curl increment costs $C|s|2^{-n}\|u\|$ and (3) applies. The final comb is (8). Thus for the square-root stack $\mathcal D$ of #185 we obtain
$$
 \|(\mathcal D(k+i s e)-\mathcal D(k))u\|
 \le B(a,b,\theta)|s| H_n[u]^{1/2}.                     \tag{R}
$$
This proves the full finite-shift assertion for both signs. In particular the first-order relative local operator has norm at most $2B$, by differentiating the two factors. The same bound holds on its gauge block by orthogonal compression in energy coordinates. This bypasses the need to infer the gauge block from sampled data. Taking the level row $n-1$ on residual-free input bounds the top derivative ratio by $B^2$ for $b=1$.

## 6. Consequences and scope

For clarity the strip implication can be obtained directly. Set $H=\mathcal D^*\mathcal D$ at real momentum. At complex momentum take the adjoint factor from the opposite shift. By (R) the change in $H$ between $H^{-1/2}$ factors has norm at most $\delta=2B|s|+B^2s^2$. Thus the continued inverse is bounded in these coordinates by $(1-\delta)^{-1}$. Let $Z$ be the last block row $\sqrt a\, y_n$ acting on fine input. Then $ZH^{-1}Z^*$ changes by at most $2\delta/(1-\delta)$ by expanding the two outside factors and using $\|ZH^{-1/2}\|\le1$.

At real momentum $ZH^{-1}Z^*=a(aI+Q_n)^{-1}$ by minimizing at fixed $y_n$. Indeed a gradient with zero top potential kills all lower residuals by successive Dirichlet solves from coarse to fine. Each pinned Laplacian is positive by connectivity and one fixed vertex per cell. This leaves the curl and final comb unchanged. The possible constant mode at $k=0$ is covered by (3). For a uniform upper bound on $Q_n$, lift a top vector on the central alias alone. Modulo the final gradient the map is $4^{-n}A_{n-1}\cdots A_0$ by (7)'s identity. Its inverse before quotienting has norm at most $2^n(\pi/2)^5$ by the five geometric averages at $q=k/2^n$. Correct the final gradient, if present, by a fine gradient using exact transport. This costs no curl energy. Since $t(q)\le 2\pi/2^n$, we have $Q_n\le T I$, $T=4\pi^2(\pi/2)^{10}$. At $k=0$ the tooth term is zero.

Choose any $s_0\in(0,1]$ small enough that $\delta<1$ and $2\delta/(1-\delta)<a/(2(a+T))$ throughout $|s|\le s_0$. Inverting the continued four-dimensional matrix now bounds the continued $Q_n$ by $a(1+2(a+T)/a)$. The continuation is periodic by alias permutation. Contour displacement in a largest coordinate yields exponential kernel decay in coarse max distance at rate $s_0$, uniform in $n$. On a periodic box sum the images, for example retaining half the rate and bounding the remaining factor by the summable full-lattice exponential. These are tree-level locality constants in **coarse lattice units**.

**Checkpoint.** The input is the Hessian at the trivial flat field, separately per color. The proof uses commuting translation symbols, exact scalar gradient transport, and the linear Wilson curl. It gives no uniform estimate for interacting backgrounds sampled from the isotropic measure. In particular it supplies no $q<1$ for the centered filtered shear comparison of [#210](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/210) at arbitrarily late physical times, on sufficiently large extracted periods and then all sufficiently fine meshes for each such period. Even a use of that criterion must verify its continuum and selected-phase hypotheses. No physical mass lower bound follows here.
