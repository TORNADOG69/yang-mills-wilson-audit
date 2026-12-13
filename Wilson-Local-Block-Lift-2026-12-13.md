# A local right inverse for nonlinear averaged SU(2) links

13 December 2026 · [Audit base 9179cb5](https://github.com/TORNADOG69/yang-mills-wilson-audit/commit/9179cb5593f0142879f2ab711a8b5b726b520b69) · Follows [#59](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/59), [#62](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/62) and [#63](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/63)

Use precisely the normalized quaternion mean with common comb connectors and block factor two. There is a local exact right inverse of its link derivative with a volume-independent curvature estimate. It works in every flat holonomy sector. For small nonzero curvature the estimate has a lower order term proportional to background curvature times the input link norm. There is also an explicit product of conditional Haar Jacobians for the constraint.

## 1. Setup and result

Let the fine four-torus have even side $N\ge6$. Coarse vertices have even coordinates, with coarse step two. Blocks at $Y$ contain the 16 sites $Y+r$, $r\in\{0,1\}^4$. For coarse edge $(Y,\mu)$, take the mean of the 16 paths from $Y$ to $Y+2e_\mu$ formed by the comb to $Y+r$ in axis order, two forward $\mu$ steps, then the inverse of the translated comb. Write $V=\mathcal B(U)$ for the edgewise unit normalization. Use unit quaternions, Euclidean chord distance, and left tangents $\dot U_e=a_e U_e$ and $\dot V=bV$. Let $L_U$ be this left-coordinate derivative of $\mathcal B$.

Use the covariant curl of the [one-form estimate](https://github.com/TORNADOG69/yang-mills-wilson-audit/tree/research/balaban-one-form-coercivity-20261212) with edges numbered bottom, right, top and left, all positively oriented,

$$
 d_U a=a_1+\operatorname{Ad}_{U_1}a_2-\operatorname{Ad}_{U_4}a_3-a_4 .
$$

Assume $\epsilon=\max_p |U_p-1|\le 1/600$ over fine plaquettes. For each $Y$, let $B_Y,D_Y$ be the maxima of $|b|,|d_V b|$ respectively on the closed coarse grid in $Y+[0,4]^4$ in **fine** coordinates, using only contained edges and plaquettes. Set $\lambda=15\epsilon$. There is a gauge-covariant linear map $P_U$ satisfying

$$
 L_U P_U b=b,\qquad
 |d_U P_U b(p)|\le 2400 D_Y + 220000\lambda B_Y                  \tag{1}
$$

for every fine plaquette with base in the block at $Y$. Constants are deliberately loose. In unnormalized counting norms this gives

$$
 \|d_U P_U b\|_2\le \sqrt{96\cdot81}\,
      (2400\|d_V b\|_2+220000\lambda\|b\|_2).
$$

Indeed there are 96 plaquettes based per block and each coarse item occurs in at most $3^4$ patches. The error term can use the maximum fine curvature in $Y+[0,5]^4$ separately in (1). There is no assumption on individual links in the original gauge and no global change of gauge.

## 2. One pivot link per constraint

Hold fixed every fine link except the pivot from $Y+e_\mu$ to $Y+2e_\mu$ on each coarse edge. A comb stays inside one block. Every length-two segment crosses exactly one block boundary, in its own direction. The pivot occurs only for the two offsets with all transverse coordinates zero. Both paths then reduce to the same straight product $X=U(Y,\mu)U(Y+e_\mu,\mu)$, by cancellation of the last step against its inverse for the second offset. Thus

$$
                 V=(X+R)/s,\qquad s=|X+R|,
$$

where $R$ is half the sum of the other 14 paths, independent of **all** pivots. Let $c=X\cdot V$ in real four-space. When $s>0$ and $|c|\ge1/2$, a prescribed residual $r$ in left coordinates is lifted by

$$
        \dot X=s\left(rV-V\frac{X\cdot(rV)}{c}\right).
$$

It is tangent at $X$ and normalized projection gives $rV$. Its norm is at most $s|r|/|c|\le16|r|$, by resolving $X$ along and perpendicular to $V$. Left multiply the derivative by $U(Y,\mu)^{-1}$ to get the pivot variation, then convert to a left tangent. This defines $C_U$ with $L_U C_U=I$ and support on the corresponding pivots only. It is gauge covariant by orthogonality of unit left and right multiplication.

**Constraint measure.** With all other links fixed and product Haar as reference, the variables $X$ are independent Haar on the three-sphere. For a regular output direction $V$ one sums over the positive roots

$$
 s=R\cdot V\ \pm\sqrt{1-|R|^2+(R\cdot V)^2},\qquad X=sV-R.
$$

On each sheet the density factor against normalized Haar of $V$ is $s^3/|c|$. Indeed the derivative is orthogonal projection from $X^\perp$ onto $V^\perp$ divided by $s$, with two projection singular values one and the last $|c|$. The critical set $c=0$ is contained in $1+X\cdot R=0$, of Haar measure zero, and $s=0$ also has measure zero. Multiply the factors and sum over the choices of sheets, evaluating the original Wilson weight at the corresponding fine configurations. The Wilson weight generally couples these variables. In the small-curvature region below $c>0$, selecting just the plus sheet with the original region indicator. This gives a local constraint Jacobian, leaving the integration over nonpivot variables.

## 3. Interpolation and correction

Define $W_U b$ on a fine edge $(x,\mu)$ with $x=Y+r$. Start with the coarse edge from $Y$ in direction $\mu$. For every transverse coordinate with $r_i=1$, independently choose either offset zero or $2e_i$ with weight $1/2$ each. Average $b$ on the resulting parallel coarse edges, transporting each value from its tail to $x$ by the adjoint of the fine path from $x$ to that tail in coordinate order. Multiply the average by $1/2$. Each transport uses at most four steps. This rule is global and covariant. It agrees across transverse cell faces since a coordinate already at a coarse vertex needs no interpolation in that direction.

At identity $W_1$ sends a coarse gradient to the fine gradient of the multilinear vertex interpolant. Along each coarse edge the two fine increments are equal halves with the same transverse interpolation. Also $L_1$ sends every fine gradient to the coarse gradient of its vertex restriction, by telescoping on every path. Thus $L_1W_1-I$ and $d W_1$ kill all gradients locally.

Use the exact correction

$$
                     P_U=W_U+C_U(I-L_UW_U).                        \tag{2}
$$

The right inverse identity is algebraic. In particular there is no partition of unity to differentiate and no iterative solution on overlapping blocks.

## 4. Local estimates

Work on the unwrapped fine grid $Y+[0,5]^4$, which embeds with distinct vertices even for $N=6$. Gauge by the ordered paths from $Y$ to each site. Every internal fine edge then has distance at most $15\epsilon=\lambda$ from identity. Indeed inserting one forward step into its ordered position costs at most five swaps in each of three directions, and each swap changes a unit product by at most $\epsilon$. This is a local comparison gauge only.

For coarse edges in the grid $Y+[0,4]^4$, paths of length at most ten give a mean $m$ with $|m-1|\le10\lambda$, so $|m|\ge 3/4$, $|V-1|\le20\lambda$. Also $|X-1|\le2\lambda$ and $c\ge1-(22\lambda)^2/2>1/2$, as required in Section 2. With $B=B_Y,D=D_Y$ the ordinary coarse curl in this gauge is bounded by $D'=D+80\lambda B$ since $\|\operatorname{Ad}_g-I\|\le2|g-1|$.

On the coarse grid take the primitive obtained by summing $b$ along ordered paths from $Y$. Its ordinary gradient differs from $b$ by at most $6D'$ on every edge, again by swaps, now with two coarse steps in each transverse direction. Subtract this gradient in the two flat operators at the end of Section 3. Since $W_1$ costs $1/2$ in the maximum norm, $L_1$ at most ten and a curl at most four, we get

$$
             |d W_1 b|\le12D',\qquad |(I-L_1W_1)b|\le36D'.          \tag{3}
$$

Only evaluate the first expression on the target fine plaquette and the second on coarse edges whose pivots it meets. These pivots have roots in $Y+\{0,2\}^4$, with root coordinate zero relative to $Y$ in the pivot direction for a plaquette based in the first block. Their paths and all the interpolation edges used on those paths fit inside $Y+[0,4]^4$. The extra layer to 5 allows the evaluation of $V$ on all edges of that grid.

For completeness the perturbation bounds on the same stencils are

$$
 |(W_U-W_1)b|\le 8\lambda B,\qquad
 |(L_U-L_1)a|\le 800\lambda\max |a|.
$$

The first follows by the transport lengths. For the second, view the differentiated unnormalized mean as a quaternion. In a path derivative each of at most ten terms differs from its signed identity-background tangent by at most $10\lambda\max|a|$, by telescoping the unit factors including the varied link or its inverse. Hence $|\dot m-\dot m_1|\le100\lambda\max|a|$. The left derivative is $\operatorname{Im}(\dot m V^{-1})/|m|$. Use $|\dot m_1|\le10\max|a|$, $|V-1|\le20\lambda$, $||m|-1|\le10\lambda$ and $1/|m|\le2$ to get the claimed estimate.

It follows that $|d_U W_U b|\le12D'+34\lambda B$ and $|(I-L_UW_U)b|\le36D'+480\lambda B$. For the first use the four interpolation differences and two perturbed adjoints. For the second use $L_1(W_U-W_1)$ and $(L_U-L_1)W_U$. The curl of the correction in (2) costs at most $4\cdot16$ times the latter residual. Thus the total is at most $2316D'+30754\lambda B$, proving (1). The definitions in (2) use the actual links, so different local comparison gauges in this proof give a single, globally consistent lift.

The same result for the left derivative of oriented plaquette holonomy follows with modified constants. That derivative equals $a_1+\operatorname{Ad}_{U_1}a_2-\operatorname{Ad}_{U_p}(a_4+\operatorname{Ad}_{U_4}a_3)$. Its discrepancy from $d_U a$ is at most $4\epsilon\max|a|$. Equation (2) gives $|P_U b|\le B/2+16(36D'+480\lambda B)$ on the target edges. In the coarse expression the corresponding discrepancy is at most $320\lambda B$ using $|V-1|\le20\lambda$.

## 5. Scope

At flat background (1) has only covariant curvature on the right, including for nontrivial periodic holonomy. The ordinary free derivative comparison obstructed in #63 is unnecessary. Away from flatness (1) retains the link term. No bound here absorbs it into the curl uniformly at low momentum. The estimates are for a single factor-two step. The Jacobian does not bound the integral over the other links, control bad blocks or prove the infrared decay of the stress probe. A volume-independent estimate for the iterated interacting measure remains open.
