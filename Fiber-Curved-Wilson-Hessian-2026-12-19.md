# Locality of a gauge-fixed Wilson Hessian on curved backgrounds

December 19, 2026. Base 9179cb5. Uses the flat estimates of [#219](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/219), with the normalized quaternion comb of [the pivot construction](https://github.com/TORNADOG69/yang-mills-wilson-audit/blob/d43ff24cd829faef53a4569e1ba31bf3f32608bd/Fiber-Pivot-Analyticity-2026-12-13.md) and the local gauge idea of [the covariant minimizer note](https://github.com/TORNADOG69/yang-mills-wilson-audit/blob/d43ff24cd829faef53a4569e1ba31bf3f32608bd/Fiber-Covariant-Minimizer-2026-12-16.md). The main additional estimate is for arbitrary **position-dependent** errors in each differential. A Fourier shift alone does not address these errors.

## Statement

Let $L=2^n$, on a four-dimensional periodic lattice of sides divisible by $L$. Use counting norms, $a,b>0$, $1/4<\theta<1$ fixed, $w_j=b\theta^{n-1-j}$. Measure $SU(2)$ distances by quaternion angle. Suppose
$$
 \max_p \operatorname{dist}(U_p,1)\le\epsilon_0/L^2.                  \tag{1}
$$
No global gauge bound on links is imposed. Iterate the sixteen-path normalized comb $U^{(j+1)}=\mathcal B(U^{(j)})$ starting at $U$. Write $y_0=u$ and $y_{j+1}=d\mathcal B_{U^{(j)}} y_j$ in tangent coordinates $\delta U_e=u_e U_e$, with $u_e$ imaginary quaternion. Let $r_j$ be the covariant divergence of $y_j$ on the sites off the next sublattice. Use the adjoint of the gradient $\chi\mapsto\operatorname{Ad}(U_e)\chi_{\rm end}-\chi_{\rm start}$ at that level. Define
$$
 \mathcal H_U[u]=\operatorname{Hess}_U S[u,u]
     +\sum_{j<n} w_j\|r_j\|^2+a\|y_n\|^2,\qquad
 S(U)=\sum_p(1-\operatorname{Re}U_p).
$$
The Hessian uses the product group metric, i.e. differentiate twice on $e^{tu_e}U_e$. Use one orientation per plaquette. Suppress the overall coupling. There are positive constants $\epsilon_0,c,\sigma,C$, depending only on the fixed parameters and local rule, such that the iterates exist and
$$
 \mathcal H_U\ge c L^{-2}I,\qquad
 \|\mathbf1_A\mathcal H_U^{-1}\mathbf1_B\|_{2\to2}
 \le C L^2 e^{-\sigma\,\operatorname{dist}(A,B)/L}.                  \tag{2}
$$
Use lattice distance of link basepoints on the torus. The constants are independent of the number of steps and volume. The bound applies also to flat fields with nontrivial global holonomy.

**Scope.** This operator adds the quadratic penalties on tangent vectors. For a nonlinear constrained minimizer, the Lagrange multiplier times the second derivative of the constraint can enter the true Hessian on the fiber. We do not discard that term in any claim about the fiber. Equation (2) concerns the defined soft operator only.

## 1. Perturbing all steps in real space

Work first at the identity with finitely supported fields on the covering lattice, or on periodic tori. Denote by $D$ the stack of curl, weighted projected divergences, and $\sqrt a$ times the last comb, so $\|Du\|^2=H_n[u]$ of #219. Let $B$ be the flat one-step comb with decimation. Suppose at level $i$ it is changed to $B+E_i$, where every entry of the local stencil of $E_i$ has norm at most $\delta\,2^{i-n}$, with bounded radius in level sites and bounded multiplicity. No translation symmetry or color restriction is required. Allow errors of the same size also in the unweighted divergence stencils, and of size $\delta/L$ in curl. Then for all sufficiently small $\delta$
$$
 \|(\widetilde D-D)u\|\le C\delta\|Du\|.                           \tag{3}
$$
The new stack uses the changed iterates in all output rows. Constants may depend on stencil bounds. We prove (3) including the repeated insertions.

### Sampling one site per last block

For level $i$, $d=n-i$, define
$$
 S_d(y)=\sup_r\left(\sum_X |y(2^d X+r)|^2\right)^{1/2}
$$
with the supremum over fixed offsets. Normalize $\|Du\|=1$. Then
$$
 \|y_i\|\le C2^d,\qquad S_d(y_i)\le C(1+d)\theta^{-d/2}=:A_d.       \tag{4}
$$
The first estimate is #219 (3). For the second use the Fourier transform relative to the final blocks. At each root momentum sampling has coefficients of modulus $4^{-d}$ on its aliases. The central alias costs $C2^{-d}$ per unit fiber energy norm, all transverse parts cost $C$ by #219 (4) and the longitudinal parts away from the center cost at most $4U_d$ by $|g|\le4$ and #219 (5). Integrate the squared bound by Plancherel. This works for each offset with the same constant. No supremum over offsets is taken inside the spatial sum.

### Two estimates for the same straight prefix

Write $A$ for the straight part of $B$ (including decimation), $h$ for the scalar tooth average, $\nabla$ for a gradient. Thus $B=A-\nabla h$ using the output gradient and $B\nabla f=\nabla(f|_{\rm coarse})$. By expanding at the first tooth, $B^m$ consists of $A^m$ and, for each $j<m$, minus the **last** gradient on the scalar $h A^j$ restricted to the last sites. In particular
$$
 \|B^m\|_{2\to2}\le C,\qquad
 \|B^m\|_{\infty\to\infty}\le C2^m.                              \tag{5}
$$
Indeed $A^j$ acts in component $\mu$ by $2^j$ times averaging over a cube of side $2^j$ and another independent length-$2^j$ interval along $\mu$, then sampling at spacing $2^j$. Thus $\|A^j\|_{\infty\to\infty}\le2^j$ and $\|A^j\|_{2\to2}\le 2^{-j}$ by disjoint cubes and averaging the extra shift. Restriction alone has counting norm at most one. Sum in $j$, including the last straight term.

For $m=d-1$ and $z=E_i y_i$, each such term acting on $z$ has norm at most
$$
 C\delta 2^{-d}\min(2^{-j}2^d,\ 2^j A_d).
$$
The first estimate uses (4) in full norm. For the second, $S_{d-1}(z)\le C\delta2^{-d}S_d(y_i)$ by bounded coefficients at each fixed offset. Each term is a sum of fixed-offset samples of $z$ with total absolute coefficients at most $C2^j$, including the final gradient. This is why arbitrary errors can be used here. Splitting the geometric sums where the two estimates meet gives
$$
 \|B^{d-1}E_i y_i\|\le C\delta\sqrt{2^{-d} A_d}.                   \tag{6}
$$
The right side is summable for $\theta>1/4$.

Let $z_j=\widetilde y_j-y_j$ and $N_j$ be the flat energy norm for a hierarchy ending at $j$ with its own weights $b\theta^{j-1-i}$ and soft term $a\|y_j\|^2$. In particular $N_n=\|Du\|$, and $N_0^2=\|\mathrm{curl}\,u\|^2+a\|u\|^2$. Put $t_j=2^{j-n}$. Telescoping with flat steps on the outside gives
$$
 \|z_j\|\le C\delta t_j N_j+C\delta\sum_{i<j} t_i\|z_i\|.         \tag{7}
$$
Indeed (6) summed for depth $j$ has perturbation parameter $\delta t_j$. For the rest use (5) on $B^{j-i-1}E_i z_i$. There is no factor growing exponentially with the number of steps.

By the three sums in #219 §5, $\sum_{j<n} w_j t_j^2 N_j^2\le C N_n^2$. For $Z^2=\sum_{i<n}w_i\|z_i\|^2$ one has
$$
 \sum_{i<n} t_i\|z_i\|\le Z(\sum_{i<n}t_i^2/w_i)^{1/2}\le C Z .
$$
Since $\sum w_j$ is bounded, (7) implies $Z\le C\delta(N_n+Z)$ and then $Z+\|z_n\|\le C'\delta N_n$. The divergence changes cost $C(\|z_j\|+\delta t_j\|y_j\|)$ per level and the curl error costs $C\delta L^{-1}\|u\|$. Apply (4) and the weight sum. This proves (3).

## 2. The normalized group map in a chart

Use the stack $D_U$ with first row the differential of the plaquette quaternion in $\mathbb R^4$ and all other rows as in the statement. At identity embed the curl into the imaginary subspace. Since $1-\operatorname{Re}U_p=|U_p-1|^2/2$, differentiation gives
$$
 \mathcal H_U=D_U^*D_U+R_U,\qquad
 \|R_U\|\le C\epsilon_0/L^2 .                                    \tag{8}
$$
Indeed the remaining bilinear terms pair $U_p-1$ with the mixed second derivative of the four-link product in normal coordinates. All such derivatives are bounded on the compact group, with bounded stencil and incidence. The same bound holds after conjugation by any weight $e^\varphi$ with lattice Lipschitz constant at most $1/L$, since $R_U$ is nearest-plaquette supported.

Assume first that in a chart each fine link has angle at most $\eta/L$. Extend that representative by identity outside the chart. We work only with rows whose full dependence neighborhood is in the chart when interpreting the result for the original field. In log coordinates the normalized average is smooth near identity and has expansion
$$
 x_{j+1}=Bx_j+O(\|x_j\|_\infty^2)
$$
uniformly, by a fixed finite stencil and the nonzero norm of the quaternion mean at identity. Equation (5) and variation of constants give $\|x_j\|_\infty\le K\eta t_j$ for small $\eta$. Indeed assuming that bound up through $j-1$, the sum of propagated remainders is at most $C K^2\eta^2\sum_{i<j}2^{j-i}t_i^2\le C K^2\eta^2 t_j^2$. Take $K$ twice the linear bound and then $\eta$ small. This proves existence through depth $n$ and keeps every normalization separated from zero.

The left-frame differential of the group map is therefore $B+E_j$ with stencil errors at most $C\eta t_j$ by smoothness. The covariant divergence and plaquette differential have the required errors too. For any real function $\varphi$ of fine sites with Lipschitz constant $\lambda/L$, assign its value at the basepoint to every input and output, including coarser sites in fine coordinates. Write $D_U^\varphi=e^\varphi D_U e^{-\varphi}$ with the appropriate diagonal matrices. Insert the intermediate weights between steps. Each stencil coefficient changes by at most $C\lambda t_j$ because its physical support radius is $O(2^j)$ fine sites. Thus in this chart
$$
 \|(D_U^{\pm\varphi}-D)v\|\le C(\eta+\lambda)\|Dv\|               \tag{9}
$$
for small $\eta+\lambda$, by (3). All local applications below have a buffer covering the full dependence neighborhood. Its radius is at most $C_0 L$ by summing the step radii. Take $C_0$ large enough also to include neighborhoods of all rows touched by a supported input.

## 3. Removing the global gauge assumption

Work on the infinite periodic cover for now. Choose a large constant $R$ and a real nonnegative partition $\sum_\alpha \xi_\alpha^2=1$ of bounded overlap on boxes of radius $O(RL)$ and spacing $RL$, with slopes $C/(RL)$. For example take translates of product tents of radius $2RL$ on that grid and normalize by the square root of the sum of squares. Use integer $R$. Extend every box by a buffer of $2C_0 L$. In each such box an axial tree gauge gives links of angle at most $C R\epsilon_0/L$. Indeed a tree path to the start of a link, that link and the reversed path from its end bound a staircase of at most $C R L$ plaquettes by moving one step across the later coordinate segments. Products of conjugates cost at most the sum of angles. This works on the cover even when the original period is short.

The block mean and its normalization commute with gauge changes at the two endpoints, and the real tangent frames, divergences and plaquette differentials transform by isometries at their basepoints. Local existence in the charts hence defines the same blocked field on overlaps by induction. Set $\eta=C R\epsilon_0$. For a compactly supported input $u$ put
$$
 X^2=\sum_\alpha\|D v_\alpha\|^2,\qquad
 v_\alpha=(\xi_\alpha u)\ \text{in chart }\alpha
$$
with zero extension for the tangent vector. Then $\|u\|\le F L X$ by #219 (3). From (9) with zero shift,
$$
 \left(\sum_\alpha\|D_U(\xi_\alpha u)\|^2\right)^{1/2}
     \ge (1-C\eta) X .                                          \tag{10}
$$

Here is the commutator argument allowing the flat energy in each chart to differ. For any cutoff $\xi_\gamma$, multiplication by $1+\xi_\gamma$ and its reciprocal are bounded in flat energy by (9) at $U=1$, taking $\varphi=\pm\log(1+\xi_\gamma)$. Explicitly $D M=M(M^{-1}D M)$ with $M=1+\xi_\gamma$. Subtract identity to bound multiplication by $\xi_\gamma$. Moreover on input $v$ supported in chart $\alpha$ with the stated buffer,
$$
 \|[D_U,\xi_\gamma]v\|\le C(\eta+R^{-1})\|Dv\|.
$$
Indeed use $[D_U,M]=M(M^{-1}D_U M-D_U)$, and compare both operators inside the parentheses to $D$ in that chart by (9). This identity uses the corresponding row and column multiplications.

Now write $u=\sum_\alpha \xi_\alpha(\xi_\alpha u)$ inside each commutator. For each term use chart $\alpha$ and the flat multiplication bound to pay at most $C(\eta+R^{-1})\|D v_\alpha\|$. Only boundedly many $\alpha$ interact with a fixed $\gamma$ and conversely by the support radius. Hence
$$
 \left(\sum_\gamma\|[D_U,\xi_\gamma]u\|^2\right)^{1/2}
 \le C(\eta+R^{-1})X .
$$
Comparing with (10) and using the square partition also at output sites yields $\|D_Uu\|\ge X/2$ for $R$ large and then $\epsilon_0$ small. In particular $\|u\|\le 2FL\|D_Uu\|$. By the same decomposition of $u$, finite overlap and (9) applied with and without shift,
$$
 \|(D_U^{\pm\varphi}-D_U)u\|\le C(\eta+\lambda) X
 \le 2C(\eta+\lambda)\|D_Uu\| .                                 \tag{11}
$$
There is no comparison of two flat energy norms in different gauges here.

For a finite torus lift $U,u,\varphi$ periodically, cut off only the lifted input on a union of many periods and divide the squared inequalities by the number of copies. Boundary terms vanish as the number of copies in each direction tends to infinity, since for fixed $L$ the operators have finite range and bounded entries and the boundary fraction tends to zero. This gives the last two global estimates on the original torus with the same constants.

## 4. Inversion and exact remaining issue

By (8), after decreasing $\epsilon_0$ we have $\mathcal H_U\ge \frac12 D_U^*D_U\ge (8F^2 L^2)^{-1} I$. Conjugating the square by $e^\varphi$ gives $(D_U^{-\varphi})^*D_U^\varphi$. By (11), the change between $\mathcal H_U^{-1/2}$ factors is bounded in norm by $C(\eta+\lambda)$ for small parameters. The change of the remainder costs at most $C\epsilon_0$ in the same norm by (8). Fix $R$ large, then $\epsilon_0$ and $\lambda=\sigma>0$ sufficiently small that the total is less than $1/2$. A Neumann series yields
$$
 \|e^\varphi \mathcal H_U^{-1} e^{-\varphi}\|\le 16 F^2 L^2 .
$$
Taking $\varphi$ equal to $\sigma/L$ times distance from $B$ proves (2).

The smallness in (1) is a deterministic condition on **every fine plaquette** at the scale of the entire block. Even if each plaquette is close to identity in a probabilistic sense, that alone gives no estimate of this type as $L$ grows. To use this route for the actual constrained integral one needs control of the omitted constraint Hessian and a replacement for (1) that survives rough Wilson backgrounds and exceptional regions. No such estimates are supplied. In particular (2) is a bound on an auxiliary inverse, with length proportional to the chosen block size. The fixed physical decay comparison for the centered periodic readings of #210 and its selected continuum application remain open.
