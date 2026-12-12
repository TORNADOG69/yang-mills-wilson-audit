# An averaged Green kernel estimate for covariant one-forms in the Wilson law

12 December 2026 · [Base 9179cb5](https://github.com/TORNADOG69/yang-mills-wilson-audit/commit/9179cb5593f0142879f2ab711a8b5b726b520b69) · Follow-up to [#24](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/24), [#26](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/26) and [#27](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/27)

The operator here is the positive curl and divergence form from the block estimates. It is possible to control its inverse under the original Wilson probability even with **no block penalty** and no conditioning on a uniform small-field event. The estimate below uses the noise remaining in two orthogonal plaquettes. A nearly parallel field requires nearly compatible color axes in many places.

This inverse is an auxiliary random Green kernel. The second variation of the Wilson action has an additional signed term. The kernel here is also distinct from the physical transfer or the covariance of the interacting fields. The estimates do not imply a mass gap.

## 1. Statement

Use the periodic four-dimensional lattice of side $N$ in mesh units. The measure is normalized product Haar tilted by

$$
 \exp\left(-\beta\sum_p (1-\tfrac12\operatorname{ReTr}U_p)\right),\qquad \beta\ge0 .
$$

For adjoint color fields write $S_j f(x)=\operatorname{Ad}(U_{x,j}) f(x+e_j)$ and $D_j=S_j-I$. The shifts are unitary. For a one-form $a=(a_j)_{j=1}^4$ put

$$
 (d_Ua)_{ij}=D_i a_j-D_j a_i\quad(i<j),\qquad
 \delta_U a=\sum_j D_j^*a_j,\qquad
 F=d_U^*d_U+\delta_U^*\delta_U+\alpha Q^*Q.
$$

All norms use counting measure. The last term is optional. When present, $\alpha\ge0$ and $Q$ may be the direct or composed transported average of [#27](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/27) with total block length $H\mid N$. We use only that $Q^*Q$ has range at most $2H$ in sup distance and row sums of color block norms at most one. These follow from the paths and the free row and column sums $H^2,H^{-2}$. For $\alpha=0$ set $H=1$.

**Result.** For each fixed $p\ge1$ there are $C_p,c_p>0$ and $N_p$ such that for $N\ge N_p$, every $\beta\ge0$, every $\alpha\ge0$ and every allowed $H$,

$$
 \boxed{\displaystyle
 \left(\mathbb E\|F^{-1}(x,y)\|_{\rm op}^{p}\right)^{1/p}
 \le C_p b^2
 \exp\left(-\frac{c_p\,\mathrm{dist}_\infty(x,y)}
                     {b(1+H\sqrt\alpha)}\right),
 \qquad b=1+\beta+H.} \tag{1}
$$

Here $x,y$ index sites with all four components and three colors. The distance is the periodic one. The unpenalized bound has length $O_p(1+\beta)$ in mesh units. The statement concerns fixed entries, not the expected norm of the full inverse. We also give a bound for the expected fraction of small eigenvalues. All estimates in this note are on finite lattices.

## 2. An exact first-order identity

Set $\mathcal D a=(d_Ua,\delta_Ua)$ and $Ja=(\mathbf e\wedge a,\sum_j a_j)$ where $\mathbf e=(1,1,1,1)$. Pointwise $|Ja|=2|a|$. Expanding the wedge and integrating by parts gives

$$
 2\operatorname{Re}\langle Ja,\mathcal Da\rangle
 =2\operatorname{Re}\sum_{i,j}\langle a_j,D_i a_j\rangle
 =-\sum_{i,j}\|D_i a_j\|^2=-\|\nabla_Ua\|^2. \tag{2}
$$

Indeed the mixed terms $-\sum_{i,j}\langle a_j,D_j a_i\rangle$ cancel the divergence pairing in real part. The last equality uses $D_i+D_i^*=-D_i^*D_i$. In particular

$$
 \|\nabla_U a\|^2\le4\|a\|\,\|\mathcal Da\|.
$$

This uses the forward curl and its specified backward divergence. It does not assume the shifts commute.

For a positive site weight $w$ define $E_w=\sum_{x,i,j} w(x)|D_i a_j(x)|^2$. Suppose $|\log w(x)-\log w(y)|\le 1/S$ on each bond, $S\ge1$, and $G$ contains both ends of every bond where $w$ varies. Then

$$
 E_w\le 4\|w a\|\,\|\mathcal Da\|
       +\frac{64}{S}\sum_{x\in G} w(x)|a(x)|^2 . \tag{3}
$$

To check this, pair with $wJa$ in (2). The shift in the squared-norm identity has error bounded by $\sum_{x,i}|w(x+e_i)-w(x)|\,|a(x+e_i)|^2$. Integration by parts has error at most

$$
 2\sum_{x,i}|w(x+e_i)-w(x)|\,|a_i(x)|\,\left|\sum_j a_j(x+e_i)\right|.
$$

Use $|w(y)-w(x)|\le(2/S)\min(w(x),w(y))$ and $2uv\le u^2+v^2$. The two errors cost at most $(8+2+32)/S$ times the indicated weighted mass.

## 3. Two plaquettes and a uniform conditional estimate

At each $x$ use only the positive $12$ and $34$ plaquettes anchored there. With $R_p=\operatorname{Ad} U_p$ put

$$
 V(x)=\lambda_{\min}\sum_{p=12,34}(R_p-I)^*(R_p-I).
$$

Following a field around each square and using Cauchy–Schwarz on the four differences gives

$$
 \sum_x w(x)V(x)|a(x)|^2\le 8e\,E_w . \tag{4}
$$

Every positive link occurs twice in this pair of plaquette families and its tail is at most one step from the anchor. For constant weight the factor $e$ can be omitted.

For an absolute $C$ and every prescribed set of sites $I$,

$$
 \mathbb P\{V(x)\le t\ \forall x\in I\}
 \le \min(1,C(1+\beta)t)^{|I|/81}\qquad(t>0). \tag{5}
$$

Here is the proof, including the uniformity in the other links. Write each plaquette quaternion as $(u_0,u)$ or $(v_0,v)$. On real unit axes $n$, the criterion is that $4(|u\times n|^2+|v\times n|^2)\le t$ for some $n$. Equivalently the smaller singular value of the three-by-two matrix with columns $u,v$ is at most $\sqrt t/2$. Thus one column is within $\sqrt{t/2}$ of the line of the other, by using the larger coefficient in a unit minimizing pair. If the other column is zero one can use a fixed line for the zero column case, or discard the zero-probability exact degeneracy.

Freeze all links except one in the plaquette of that column. The other plaquette is unaffected. Each of the two possible choices is estimated separately before taking the union bound. By the six staples and Haar invariance the conditional quaternion of the varying plaquette has density proportional to $\exp(\kappa m\cdot u^{(4)})$ on $S^3$, with $|m|=1$ and $0\le\kappa\le6\beta$. The event is in a tube of radius $r=\sqrt{t/2}$ about a fixed two-plane through zero in $\mathbb R^4$.

For $r\le1/4$, the conditional mass of that tube is at most $C(1+\kappa)r^2$. Indeed the perpendicular two coordinates of uniform Haar are uniform on the unit disk, with the remaining angle uniform conditional on the disk coordinate $z$. If the length of the projection of $m$ into the plane is at least $1/2$, the angle integral at fixed $z$ is at most $C e^\kappa/\sqrt{1+\kappa}$ by $1-\cos\theta\ge2\theta^2/\pi^2$ on $[-\pi,\pi]$. Otherwise the integrand is at most $e^{3\kappa/4}$ in the tube. The normalizing integral is at least $c e^\kappa/(1+\kappa)^{3/2}$ by taking a cap of angular radius $(1+\kappa)^{-1/2}$. These estimates prove the claim, enlarging $C$ for larger $r$.

The two-square link supports at sites separated by periodic sup distance at least two are disjoint. The single-site conditional estimate can therefore be iterated on any such subset by conditioning one link at a time. Greedy selection removes at most $3^4$ sites per choice. This proves (5) without independence and also implies almost sure positivity of $V$ at each site. Equations (2) and (4) thus imply almost sure invertibility of $F$.

## 4. Local certificates and the spectral count

For a rectangular set $C$ with side lengths between $\ell$ and $2\ell$ and internal nearest-neighbor bonds, let $u(x)=|a(x)|$. If at least half its sites have $V(x)\ge v>0$, then

$$
 \sum_C |a|^2\le 5\ell^2\sum_{\rm internal}|\nabla_Ua|^2
             +4v^{-1}\sum_C V|a|^2 . \tag{6}
$$

The scalar variance about the cell mean is bounded by $\ell^2$ times the internal energy by the path Neumann eigenvalues and tensorization. Scalar differences of $u$ are bounded by the corresponding covariant differences. On the good half use $|\bar u|^2\le2|u|^2+2|u-\bar u|^2$ to control the mean. The same inequality holds if $C$ is the whole torus with cut bonds discarded for the variance.

For $t>0$ sufficiently small put $\ell=\min(N,\lfloor c_1 t^{-1/4}\rfloor)$ for a small absolute $c_1$. Partition into rectangles of side lengths in $[\ell,2\ell]$. A cell is exceptional if fewer than half its sites have $V\ge c_2\sqrt t$, for a sufficiently large absolute $c_2$. If a vector in the spectral subspace $F\le t$ vanishes on exceptional cells, sum (6) on the rest and use (4) and (2). The result is

$$
 \|a\|^2\le (5\ell^2+32/(c_2\sqrt t))4\sqrt t\,\|a\|^2 .
$$

Choosing $c_1=1/10$, $c_2=512$ makes the coefficient strictly below one. Restriction of that subspace to the exceptional sites is therefore injective. For each cell of $m$ sites its exceptional probability is at most $2^m(C(1+\beta)c_2\sqrt t)^{m/162}$ by (5). Taking dimensions and expectations gives, with absolute constants,

$$
 \frac{\mathbb E\operatorname{Tr}\mathbf1_{[0,t]}(F)}{12N^4}
 \le \big(C(1+\beta)\sqrt t\big)^{c\min(N^4,t^{-1})} \tag{7}
$$

whenever the base is below one and $t$ sufficiently small. This estimate alone controls an averaged eigenvalue count. For spatial decay we use the weighted identity.

## 5. A slowly varying random weight

Write $b'=B b$, where the constant $B\ge4$ will be chosen depending only on $p$. Take $S=\lceil 2^{20} b'\rceil$. In each direction partition the ring into intervals with integer lengths in $[S,2S]$. If $N<S$ use a single interval. Their products are called boxes. Use half-open intervals to assign sites uniquely to boxes. In each box partition further into cells with lengths between $\ell=\lceil\sqrt{b'}\rceil$ and $2\ell$, taking a single cell if $N<\ell$. Such partitions follow by dividing into as many intervals of the minimum length as fit and distributing the remainder as evenly as possible.

Give box $B_i$ the smallest nonnegative integer $s_i$ such that in **every** cell at least half the sites have $V\ge e^{-s_i}/b'$. Call the box bad if $s_i>0$. For any prescribed $M_0$ we may take $B$ and $N_p$ large enough that for any distinct boxes and integers $n_i\ge1$,

$$
 \Pr(s_i\ge n_i\ \text{for all prescribed }i)
 \le \exp(-M_0\textstyle\sum_i n_i). \tag{8}
$$

Indeed a witnessing cell with $m$ sites has more than half below $e^{-(n_i-1)}/b'$. For any prescribed subset of those sites the conditional argument of (5) applies, and the choices can be summed over. For disjoint boxes with different thresholds, color the graph of intersecting supports with at most $81$ colors by the degree bound. Choose the color maximizing the sum of $-\log(Ce^{-(n_i-1)}/B)$ over the prescribed sites it contains. This gives at least $1/81$ of the full sum. Thus the joint union bound costs a factor at most

$$
 2^m(Ce^{-(n_i-1)}/B)^{m/162}
$$

per witnessing cell before summing over cell locations. If $N\ge\ell$ each $m\ge (b')^2$ and there are at most $(2S)^4$ cells per box. The negative exponent dominates this polynomial uniformly for $B$ large. When $N<\ell$ there is one cell with $m=N^4$, and $N_p$ can be chosen for the coefficient of $n_i$. These choices require no control on the total volume.

Use the graph of coarse vertices (box corners) with a clique on the corners of each box. Its ordinary graph distance is denoted by $d_0$. Each box is indexed by its lower corner $v_i$. Use the shortest-path pseudometric $\rho$ charging one per box traversal, except that a bad box and every box sharing a corner with it charge zero. A traversal goes between any two corners of the given box. Set

$$
 \phi(v)=\max\big(0,\max_{i:s_i>0}[s_i-\rho(v,v_i)]\big).
$$

An empty maximum contributes zero. The values are constant on zero-cost boxes and have oscillation at most one per box. Extend by multilinear interpolation and set $w(x)=e^{-\phi(x)}$. Then $\phi\ge s_i$ on $B_i$, and the slope of $\phi$ on each fine bond is at most $1/S$. Every bond with nonzero slope has both endpoints assigned to good boxes, by the collar of zero-cost boxes. In the single-box case the extension is constant.

Multiplying (6) by the minimum weight in each cell and using the oscillation bound gives

$$
 \sum_i\sum_{x\in B_i}e^{-s_i} w(x)|a(x)|^2
 \le 20e\, b' E_w+4 b'\sum_x w(x)V(x)|a(x)|^2
 \le 256 b' E_w .
$$

Here $\ell^2\le4b'$ and the potential term uses the actual site weight as an upper bound for the minimum. On good boxes the left side includes the full weighted mass. Thus (3), with $64/S\le 1/(512 b')$, absorbs its last term. Also $w\le e^{-s_i}$ on each box. We obtain the deterministic estimate

$$
 \boxed{\displaystyle F\ge (2048 b')^{-2} w^2 .} \tag{9}
$$

Indeed $\|wa\|^2/(512 b')\le4\|wa\|\,\|\mathcal Da\|$. Equation (9) leaves a weaker bound deep in exceptional regions, with no sign error where the weight varies.

## 6. Two path estimates

Define a second pseudometric $\rho'$ on the same vertices. Charge zero to a box if it or a box sharing one of its corners has any vertex with $\phi>0$. Charge one otherwise. Every vertex of a zero-cost box for $\rho'$ lies in a $\rho$-ball of radius $s_i+2$ about some marked $v_i$ with $s_i>0$, with the same ball for the whole box. This follows by joining through the shared corner.

For any fixed $h>0$, by making $M_0$ in (8) sufficiently large there are constants independent of the side such that

$$
 \sup_x\mathbb E e^{h\phi(x)}\le C_h,\qquad
 \Pr\{\rho'(v,u)\le d_0(v,u)/2\}\le C_h e^{-h d_0(v,u)} . \tag{10}
$$

Here are details of the counting argument.

* If $\phi(v)\ge t>0$, join $v$ to a witnessing $v_i$ by a $\rho$-path of cost at most $s_i$, with $s_i\ge t$.
* For the second event start with a shortest $\rho'$-path from $v$ to $u$. Its positive steps cost at most $d_0(v,u)/2$ also in $\rho$. Assign each zero step to one of the covering balls above. Replace the portion from the start of the first such step to the end of the last step assigned to the same ball by a path via that ball's center. Continue on the unprocessed suffix, starting from its first zero step. Each used center is paid for once, and the new $\rho$-cost is at most $d_0(v,u)/2+6\sum_{\rm used} s_i$, since $2(s_i+2)\le6s_i$. Each paid center is visited.

In either construction keep the connected union of the walks, counting distinct vertices. Each zero-cost traversal in $\rho$ is in the one-box collar of a bad box. Attach one such witnessing lower corner to the walk for each zero traversal by at most two graph edges. For each distinct witnessing box there are at most a dimension-dependent constant number of vertices in its collar and the added paths, since the graph has bounded degree and all lie at graph distance at most two from its lower corner (choose shortest attachments). Hence the resulting connected set $A$ containing $v$ satisfies

$$
 |A|\le 1+D/2+C_0\sum_{i:v_i\in A}s_i,
$$

where $D=0$ in the first case and $D=d_0(v,u)$ in the second. This estimate counts the distinct edges with positive cost by the total paid cost and charges the remaining vertices to the collars. In the first case the sum is also at least $t$. In the second $|A|\ge D+1$.

For a fixed set of $n$ vertices the tail of the sum above a threshold $m$ is at most $2^n e^{-M_0 m/2}$ for $M_0$ large, by summing (8) over integer profiles, including zero at unmarked sites. The number of connected sets of size $n$ at $v$ is at most $\Delta^{2(n-1)}$ with $\Delta$ a fixed upper bound on the degree (traverse a spanning tree). In the first case the threshold is at least $\max(t,(n-1)/C_0)$, and in the second at least $(n-1)/(2C_0)$. Summing the two geometric tail estimates proves (10), taking an exponent larger than $h$ for the first tail before integrating. Interpolation to fine sites preserves the first estimate by convexity.

## 7. Inverting the form

Fix $y$, with associated vertex $v_y$ the lower corner of its assigned box. Let $g$ interpolate the vertex function $\theta\rho'(v_y,\cdot)$, where $\theta=(1+H\sqrt\alpha)^{-1}$. Its fine bond slopes are at most $\theta/S$. Whenever a matrix block of $F$ connects points with different $g$ values, both have $w=1$. In fact the sup range is at most $2H<S/2$. A shortest coordinate path between such points has a bond with nonzero slope inside a positive-cost box for $\rho'$. Both endpoints of the full path are in that box or in boxes sharing a corner with it, where $\phi$ vanishes. If there is just one box the assertion is vacuous.

For the real part of $e^g F e^{-g}$ the change in each block is multiplication of that block by $\cosh(g(x)-g(z))-1$. The curl and divergence terms together have range one in sup distance and block row sums at most $40$ when rows are indexed by link and the blocks are color matrices. Indeed the absolute curl row and column sums are at most $4,6$, and those of the gradient are at most $2,8$. The averaging term has range $2H$ and row sums at most $\alpha$. The change is supported on $w=1$ and by the Schur test has norm at most

$$
 \frac{16\theta^2}{S^2}(40+4\alpha H^2)
 \le \frac{640}{S^2}
 \le \frac{1}{2(2048 b')^2},
$$

using $\cosh u-1\le u^2$ for $|u|\le1$ and at most four times the sup distance in fine bonds. By (9) the real part therefore dominates $w^2/(2(2048b')^2)$. Sandwiching by $w^{-1}$ and inverting gives

$$
 \|F^{-1}(x,y)\|\le
 2(2048b')^2\exp\{\phi(x)+\phi(y)+2\theta-\theta\rho'(v_x,v_y)\}.
$$

Indeed $g(y)\le\theta$ and $g(x)\ge\theta\rho'(v_x,v_y)-\theta$. This step bounds a block of the inverse using the norm of the weighted inverse on the full space.

Take $p$th moments, using Cauchy–Schwarz on the factors with $\phi$ and $\rho'$, and (10) with $h>4p$. The expectation involving $\rho'$ is bounded by splitting at $d_0/2$. This gives exponential decay in $\theta d_0(v_x,v_y)$ after taking the root. Finally $\mathrm{dist}_\infty(x,y)\le2S(1+d_0(v_x,v_y))$, proving (1).

## Scope

The expectation and the conditional estimates used the finite, isotropic Wilson law. There is no hypothesis about the extraction or perturbative running of the coupling. The constants in (1) may be large and depend on the moment order. No thermodynamic or mesh limit was exchanged with an inverse. The estimate addresses the auxiliary positive operator only. In particular, substituting the full signed second variation in (9) would require a new argument. A separate obstruction examines that substitution. Control of this inverse does not establish any fixed-time contraction of centered gauge-invariant Wilson words or give a bound on the selected continuum Hamiltonian.
