# Transported block averages and a linear curvature bound for one-forms

12 December 2026 · [Base 9179cb5](https://github.com/TORNADOG69/yang-mills-wilson-audit/commit/9179cb5593f0142879f2ab711a8b5b726b520b69) · Response to the handoffs in [#24](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/24) and [#26](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/26)

For the straight transports below, the one-form floor loses at most a constant times **the first power** of the maximum fine adjoint plaquette error. The constant is independent of the torus, block length and number of compositions. The estimate also covers one step. It uses covariant directional differences in the original gauge. There is no auxiliary localization length.

The claim concerns a quadratic fluctuation operator on a fixed background. It does not control the probability of such backgrounds under the Wilson measure, integrate out the other fluctuations, or prove a physical gap.

## Definitions and result

Take a periodic unit lattice of side $N$ in dimension $d\ge2$. Write $R_\mu(x)=\operatorname{Ad}U_\mu(x)$, acting from the fiber at $x+e_\mu$ to the fiber at $x$, and set

$$
 S_\mu f(x)=R_\mu(x) f(x+e_\mu),\quad D_\mu=S_\mu-I,\quad
 \epsilon=\max_p\|\operatorname{Ad}U_p-I\|_{\rm op}.
$$

Use counting norms on all lattices. The curl on $\mu<\nu$ is $D_\mu a_\nu-D_\nu a_\mu$ and the divergence is $\sum_\mu D_\mu^* a_\mu$. These are the operators of [P4c](https://github.com/TORNADOG69/yang-mills-wilson-audit/blob/81b6f7f15e2db02f2ea7c17458ede4d56a60d032/Balaban-One-Form-Coercivity-Small-Field-2026-12-12.md).

Fix integer $L\ge2$, $k\ge1$, $H=L^k$ dividing $N$. The links at scale $L^i$ are **straight products** of $L^i$ fine links between successive corners. At each step apply the P4c average of size $L$ on that scale. For component $\mu$ the summands start at a block corner, follow the coordinate-ordered path to a block site, then go $j$ steps in direction $\mu$, $0\le j<L$. Bring the value at the endpoint back by the path product. The normalization is $L^{-d/2-1}$. Let $Q^{[k]}$ denote the composition, finest map applied first. Define

$$
 \begin{aligned}
 c&=4\sin^2(\pi/(2H)),\qquad
 s=\min\left(1,\frac{H^2+2}{3H^2}+\frac4{cH^2}\right),\qquad
 \lambda=\min(c,\alpha s),\\
 J_d&=\sum_{j=0}^{d-1} j^2,\quad A_d=(d-1)(d+2),\\
 K_H&=\sqrt{J_d(H-1)^2+\frac{\lambda}{s} A_d^2 (H-1)^4}.
 \end{aligned}
$$

For $\alpha\ge0$ the following holds on the whole one-form space:

$$
 \boxed{\displaystyle
 \|d_Ua\|^2+\|\delta_Ua\|^2+\alpha\|Q^{[k]}a\|^2
 \ \ge\ \big[(\sqrt{\lambda}-K_H\epsilon)_+^2-(d-1)\epsilon\big]\|a\|^2 .} \tag{1}
$$

The same proof covers the single direct average at size $H$. More generally it covers any fixed positive-coordinate path for each indicated displacement. The paths must transport to the same endpoints with the stated weights. There is no assumption of small link matrices in a global gauge.

Since $\lambda\le\pi^2/H^2$ and $s\ge1/3$, (1) gives a floor at least

$$
 \lambda-C_d\epsilon,\qquad
 C_d=d-1+2\pi\sqrt{J_d+3\pi^2 A_d^2}.
$$

In coarse kinetic units the loss is at most $C_d H^2\epsilon$. In particular for $\alpha\ge c/s$ the free part in these units is $H^2 c\ge8$. For $d=4$, $H=2$, $\alpha=1$ the sharper (1) gives $(1-\sqrt{338}\epsilon)_+^2-3\epsilon$, positive for example at $\epsilon=0.03$. This bound concerns the curl, divergence and average in (1). Control of a Wilson action Hessian also requires its separate remainder estimate, which can depend on fundamental plaquettes. The adjoint norm does not distinguish the two central signs.

## 1. The endpoint identity and two different error scales

Expand the composition. From the output corner, read scales in **decreasing** order $i=k-1,\ldots,0$. At each scale walk the digits $r_{i,1},\ldots,r_{i,d}$ in coordinate order followed by the extra digit $j_i$ along $\mu$, in units of $L^i$. The endpoint is

$$
 Hy+r+j e_\mu,\qquad r=\sum_i L^i r_i,\qquad j=\sum_i L^i j_i.
$$

Every pair $r\in\{0,\ldots,H-1\}^d$, $0\le j<H$, occurs once, with weight $H^{-d/2-1}$. This is exact also with wrapping. It is the noncommutative version of the digit count in [P1](https://github.com/TORNADOG69/yang-mills-wilson-audit/blob/f3e2f75c3a2d7fbf29562a8096d518ff80f650e1/Balaban-Free-Block-Averaging-Coercivity-2026-12-10.md). Only the path ordering can change.

Each adjacent exchange of two orthogonal unit steps costs at most $\epsilon$ in operator norm by a plaquette, also for signed steps by translating or reversing the plaquette. Products outside the exchange are isometries. In comparing two positive paths of this displacement, the number of exchanges is at most

$$
 \left[\binom{d-1}{2}+2(d-1)\right](H-1)^2=A_d(H-1)^2/2 ,
$$

by matching steps of each direction in order and counting pairs in different directions. A uniform per-path error $b$ gives operator error at most $b$. Indeed after taking pointwise norms the error is dominated by $b$ times the free nonnegative average, whose row and column sums are $H^{d/2}$ and $H^{-d/2}$. This proves an $O_d(H^2\epsilon)$ comparison to the one-step $Q_H$.

For a finer result let $\epsilon_i$ bound the adjoint plaquettes of side $L^i$ at **all translated fine origins** in all coordinate planes. When sorting digit runs into the direct order, each inverted pair of digits at scales $i<j$ crosses a rectangle tiled by at most $(L-1)^2 L^{j-i}$ squares of side $L^i$. This is also seen by commuting steps of that size one at a time. At most $\binom{d+1}{2}$ digit pairs per two scales are inverted, treating the final line as a separate digit type. Equal physical directions commute in the sense that their concatenated straight path is unchanged. Thus

$$
 \|Q^{[k]}-Q_H\|\le
 \binom{d+1}{2}(L-1)^2
 \sum_{i<j<k} L^{j-i}\epsilon_i
 \ \le\ \binom{d+1}{2}L H\max_{0\le i<k}\epsilon_i . \tag{2}
$$

Here the last inequality sums two geometric series. With $L$ fixed this recovers linear growth in $H$ under the **multiscale** hypothesis. A bound just at aligned coarse corners does not justify the tiling at translated origins. Fine curvature alone allows $\epsilon_i$ up to $L^{2i}\epsilon$ by tiling. Examples in the separate transport obstruction show why these qualifications matter.

## 2. A one-dimensional estimate with arbitrary holonomy

For a transverse coordinate $\nu$ let $P_\nu$ be orthogonal projection onto fields covariantly constant on each length-$H$ block segment in that direction. It averages each segment with the unique transport along the segment. Flatten that segment by a line gauge. The Neumann eigenvalues are $4\sin^2(j\pi/(2H))$ for $0\le j<H$, by the discrete cosine basis. Dropping boundary bonds gives

$$
 \|D_\nu f\|^2\ge c\|(I-P_\nu)f\|^2. \tag{3}
$$

In the longitudinal coordinate $\mu$ define $R$ on each whole line by

$$
 R f(b)=H^{-3/2}\sum_{i,j=0}^{H-1}
             T(bH,bH+i+j) f(bH+i+j),
$$

where $T$ is straight transport and transverse coordinates are fixed. Then

$$
 \|D_\mu f\|^2+(c/s)\|R f\|^2\ge c\|f\|^2. \tag{4}
$$

To verify this, flatten a cut line, keeping its total holonomy in the boundary condition. Complexify and diagonalize that orthogonal holonomy. For each eigenphase, the fine plane waves satisfy a twisted boundary condition. Group them by the eigenphase $\xi$ of translation through $H$ fine sites. In the group the momenta are $p_m=(\xi+2\pi m)/H$ for $0\le m<H$. On normalized plane waves $R$ has one row $w_m=g(p_m)^2$, $g(p)=H^{-1}\sum_{i=0}^{H-1}e^{ipi}$, by the two sums and the coarse counting norm. The kinetic entries are $D_m=4\sin^2(p_m/2)$. This includes blocks crossing the cut via the same twisted extension.

For $0<\xi<\pi$ exactly one $D_m-c$ is negative. The determinant lemma shows positivity after adding the rank-one form $(c/s)w^*w$ if

$$
 1+(c/s)\sum_m |w_m|^2/(D_m-c)\le0
$$

because the other $H-1$ eigenvalues stay positive. Set $b=4\sin^2(\xi/2)/H^2$. Then $|g(p_m)|^2=b/D_m$, $\sum|g|^2=1$, and $\sum_m(D_m-c)^{-1}=0$ by logarithmic differentiation of the polynomial with roots $\cos p_m$, proportional to $\cos(H\arccos x)-\cos\xi$, at $x=\cos(\pi/H)$. The sign of the denominator conversion is immaterial at its zero. Hence

$$
 -c\sum_m |w_m|^2/(D_m-c)=\sum_m|w_m|^2+b/c.
$$

Indeed $\sum |w_m|^2D_m/(D_m-c)=b^2\sum[D_m(D_m-c)]^{-1}=-b/c$. Counting the triangular weights of $i+j$ modulo $H$ gives

$$
 \sum_m|w_m|^2
 =H^{-3}\sum_{j=1}^H |j+(H-j)e^{i\xi}|^2
 =1-\frac{2(H^2-1)}{3H^2}\sin^2(\xi/2).
$$

Adding $b/c$ and minimizing the affine function of $\sin^2(\xi/2)$ gives $s$ as claimed. Conjugation and continuity give the remaining phases. Multiplying (4) by $\lambda/c$ and keeping the nonnegative extra kinetic term gives (4) with $c$ replaced by $\lambda$ in both places outside $s$.

## 3. Successive projections without a localization cube

Fix one component $\mu$. List the other directions as $\nu_1,\ldots,\nu_{d-1}$ and put $\nu_d=\mu$. Set $f_0=f$, $f_j=P_{\nu_j} f_{j-1}$ for $j<d$. By (3), orthogonality and (4),

$$
 \sum_{j=1}^d\|D_{\nu_j} f_{j-1}\|^2+
 (\lambda/s)\|R f_{d-1}\|^2\ge \lambda\|f\|^2 . \tag{5}
$$

Indeed the first $d-1$ terms pay for the telescoping losses of squared norm. No commutativity of the projections is used.

For $\nu\ne\eta$, $\|[D_\nu,P_\eta]\|\le (H-1)\epsilon$. In the segment average, moving a unit step through the path to another segment site sweeps at most $H-1$ plaquettes. The segment labels in the two products match since the shift is transverse. The remaining scalar average has norm one. Telescoping the commutator through the $j-1$ contractions gives

$$
 \|D_{\nu_j} f_{j-1}-P_{\nu_{j-1}}\cdots P_{\nu_1}D_{\nu_j}f\|
 \le (j-1)(H-1)\epsilon\|f\| .
$$

For the last row of (5), define an isometry $E$ from the fully coarse fields to the fields coarse only along $\mu$. Replicate each value at the $H^{d-1}$ transverse sites of the block, transporting from its corner along the transverse coordinate path in order $\nu_{d-1},\ldots,\nu_1$ and multiplying by $H^{-(d-1)/2}$. Then

$$
 \|R P_{\nu_{d-1}}\cdots P_{\nu_1}-E Q^{[k]}_\mu\|
 \le A_d(H-1)^2\epsilon . \tag{6}
$$

Here $Q^{[k]}_\mu$ acts on a single component. To compare rows, transport a replicated row back to its coarse corner. In the first operator one now walks from the corner to the replica's transverse position $z$, then up to $2(H-1)$ longitudinal steps, then from $z$ to a transverse position $v$ in the same block in the same transverse order as the initial walk. Every $v$ and pair of longitudinal digits occurs once. Move the longitudinal part to the front at cost at most $2(d-1)(H-1)^2$ swaps. Interleave each signed displacement $v_i-z_i$ immediately after the corresponding $z_i$ run, at cost at most $\binom{d-1}{2}(H-1)^2$. Cancel retraced steps. The path is now positive, so comparison with the digit path costs at most another $A_d(H-1)^2/2$ swaps. Both rows have weight $H^{-(d-1)-3/2}$ per summand. The scalar majorant is the free average followed by normalized replication, of norm at most one. This proves (6).

The stacked vector in (5) is therefore within $K_H\epsilon\|f\|$ of the vector with the projected derivatives of $f$ and last component $\sqrt{\lambda/s}\,E Q^{[k]}_\mu f$. Its norm after replacement is at most $(\sum_\nu\|D_\nu f\|^2+\alpha\|Q^{[k]}_\mu f\|^2)^{1/2}$ since the projections are contractions and $\lambda/s\le\alpha$. The triangle inequality gives the squared positive part in (1) for the componentwise kinetic energy.

## 4. Return to the curl and divergence

Expanding the squares, the diagonal terms are exactly $\sum_{\nu,\mu}\|D_\nu a_\mu\|^2$ since $D_\mu$ is normal. For each unordered pair $\mu<\nu$ the remaining term is

$$
 2\operatorname{Re}\langle a_\mu,(D_\mu D_\nu^*-D_\nu^*D_\mu)a_\nu\rangle .
$$

The commutator of the shifts in directions $\mu,-\nu$ has norm at most $\epsilon$ by a single plaquette. Summing $2\|a_\mu\|\|a_\nu\|\le\|a_\mu\|^2+\|a_\nu\|^2$ gives the loss $(d-1)\epsilon$. This proves (1).

**Scope and checkpoint.** The result uses the concrete paths of P4c and straight coarse links. An independently chosen coarse background or an average of group-valued paths followed by nonlinear projection requires a new transport comparison. The displayed floor is useful when $H^2\epsilon$ is small. The multiscale estimate (2) alone cannot replace the fine derivative commutators by small coarse errors. For the actual Wilson construction one would still need control of the effective backgrounds, interactions and large-field regions through the iterations and an infrared estimate on the full physical sector. No such uniform probabilistic or infrared bound is derived here.
