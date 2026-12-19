# Unit weight fails for both relative estimates

December 19, 2026. Failure record for [#185 §5m](https://github.com/TORNADOG69/yang-mills-wilson-audit/blob/d43ff24cd829faef53a4569e1ba31bf3f32608bd/Fiber-Qn-Uniform-Decay-2026-12-16.md), at d43ff24. This is a statement about the auxiliary hierarchical norm of the flat quadratic model. It does not obstruct locality of the gauge quotient.

Take the unitary Fourier normalization $y_j=4^{-j} C_j u$ for the unnormalized alias sums $C_j$. Write $r_j$ for the sibling mean-zero projection of the divergence on $y_j$, $w_j=b\theta^{n-1-j}$, and $H=D^*D$ where the stacked rows are fine curl, $\sqrt{w_j} r_j$ and $\sqrt a\,y_n$. Use $D(s)$ for the shifted stack, $k\mapsto k+i s e_1$. The analytic continuation is $H(s)=D(-s)^*D(s)$ for real $s$. The sign on the left matters.

## One input and all depths

At $k=0$ take only the fine zero alias, with value $2^n e_1$. Then $H[u]=a$. For this field the shifted curl is still zero. A comb on an axis wave polarized along its own direction sums exactly the two consecutive links. In fact each detour along that axis cancels by telescoping and links in the other directions vanish. The raw symbol on this vector is $1+\exp(i p_1)$ along the axis and zero in the other components. Hence only the central alias survives, with value
$$
 y_j(s)=2^{n-j} A_j(s)e_1,\qquad
 A_j(s)=2^{-j}\sum_{m=0}^{2^j-1}\exp(-s m/2^n).
$$
The divergence before projection has one nonzero slot of value
$$
 d_j(s)=2^{n-j}(\exp(s/2^{n-j})-1) A_j(s).
$$
The squared norm of the projected unit slot is $15/16$. In particular $d'_j(0)=1$ exactly. The level contribution to the squared relative slope on this input is
$$
 \frac{15}{16a}\sum_{j<n} w_j .
$$
At $a=16$, $b=\theta=1$ this is $15n/256$, explaining the measured increment of about $0.058$ in the squared norm. Thus (R) cannot hold with unit weights uniformly in $n$.

The same input tests the full relative operator $K(s)=H^{-1/2}(H(s)-H)H^{-1/2}$. On the unit vector $H^{1/2}u/\sqrt a$ its diagonal is exactly
$$
 A_n(-s) A_n(s)-1+\frac{15}{16a}\sum_j w_j d_j(-s)d_j(s).
$$
By Cauchy-Schwarz $A_j(-s)A_j(s)\ge1$, and $4\sinh^2(x/2)\ge x^2$. Thus $d_j(-s)d_j(s)\le-s^2$ and the diagonal is at most
$$
 \exp(|s|)-1-\frac{15s^2}{16a}\sum_j w_j .
$$
At every fixed nonzero shift this tends to minus infinity for $\theta=1$. In particular replacing the square roots by (R′) cannot restore a uniform strip with this weight. Excluding the single value $k=0$ does not help a supremum over the punctured torus, by continuity of the same input quotient at each fixed depth.

## First order of the local operator

The diagonal above is even. Nevertheless the first derivative of the **local** part (curl and levels) is already unbounded. Let $G$ be the gradients of potentials zero on the last lattice. The map $J:g\mapsto(\sqrt{w_j}r_j(g))_j$ is isometric on $G$ with the $H$ norm because curl and top comb vanish. It is onto the projected sibling data. Indeed prescribe the Laplacian at each site outside the next sublattice, starting at the coarsest such level with zero boundary values and then descending with the previous solution as boundary data. Each finite Dirichlet problem is invertible, and restriction commutes with gradient blocking by endpoint cancellation. The Fourier transformation here is unitary, so prescribing the mean-zero alias tuples is exactly prescribing these off-sublattice values.

For the input $u$ above all real local rows vanish. Pair its differentiated rows against $Jg$ with $g\in G$ of unit energy. Only the differentiated level stack contributes, with an irrelevant sign depending on the side differentiated. Taking the supremum over $g$ gives exactly $\sqrt{15\sum_jw_j/(16a)}$ after normalizing $u$. This is a lower bound on the norm of the first derivative of the relative local operator. In particular, a bound on the top row alone cannot control this block at $\theta=1$.

## The critical lower endpoint also fails

For $0<\theta\le1/4$ we can force growth of the **last comb itself**, so both (R) and (R′) fail. Work in real space in one $L^4$ cell, $L=2^n$, with Bloch momentum $k=\pi e_2$ (antiperiodic in direction 2). Use counting norm on each scale, equivalent to the unitary alias convention. Pick a nonnegative smooth function $\phi$ compactly supported in $(0,2)^4$, equal to one on $[1/4,3/2]^4$. For $n\ge5$ let
$$
 \chi(x)=\sum_{i=2}^{n-3} 2^{n-i}\phi(x/2^i),\qquad u=\nabla\chi
$$
on the cell with the stated extension. Use the forward difference. Each bump vanishes on the lattice of spacing $2^{i+1}$. Thus curl and top comb are zero, and at level $j$ the field is the gradient of the restricted potential in level units, by telescoping.

For $j\le i$ the level Laplacian of the $i$-th bump has pointwise bound $C 2^{n-i}2^{2(j-i)}$ by second differences, on at most $C2^{4(i-j)}$ sites, including neighbors across the boundary. Its counting norm is therefore at most $C2^{n-i}$. For $j>i$ it vanishes. Projection can only decrease the norm. Consequently
$$
 \|r_j\|\le C\sum_{i\ge j}2^{n-i}\le C'2^{n-j},\qquad
 H[u]\le C'' b n
$$
since $w_j\le b4^{j+1-n}$. This estimate allows arbitrary cross terms.

For the shifted comb $\mathcal B_n(s)$ (product of all steps), shifted gradient transport gives
$$
 \mathcal B_n(s)\nabla_s\chi=0,\qquad
 \mathcal B_n'(0)u=L^{-1}\mathcal B_n(0)(e_1\chi(\cdot+e_1)).
$$
Here $\nabla_s$ uses the factor $\exp(-s/L)$ on forward shifts along axis 1, and the top potential is zero. These are identities of the symbols on the fixed real Bloch basis.

There is an exact positive formula for the second component on the right. For $M=2^j$ let $X_j$ be uniform on $\{0,\ldots,M-1\}^4$, and $Z_j$ independent uniform on $\{0,\ldots,M-1\}$. Then
$$
 [\mathcal B_n'(0)u]_2=L^{-1}\sum_{j=0}^{n-1}2^j
       \mathbb E\,\chi(X_j+(Z_j+1)e_1).                  \tag{*}
$$
Indeed the single-step symbol is $\beta=A-g(2p)h^T$ with $g_m(p)=e^{ip_m}-1$, $A$ the diagonal straight comb and $h_1=1/2$ in the coordinate order of #185. Expand at the first tooth from the fine end. Subsequent factors carry the gradient exactly to $g(k)$, with $-g_2(k)/2=1$. The straight prefix in component 1 is $2^j$ times the Fourier multiplier of the average over $X_j+Z_j e_1$ by binary expansion of the offsets. The entirely straight term has no second component. The $4^{-n}$ in the alias sum is exactly the unitary inverse Fourier normalization for evaluating a fine field at the origin. This proves (*).

All sampled points lie in the original cell, so no negative image enters. In the summand $j=i$, the event that all five uniform integers lie in $[M/4,M/2)$ has probability $4^{-5}$. On it the $i$-th bump equals $2^{n-i}$. Thus (*) is at least $4^{-5}(n-4)$. The squared relative slope of the last row is at least $c(a/b)(n-4)^2/n$ for an absolute positive $c$ with $\phi$ fixed. A uniform bound on a strip would bound this derivative, a contradiction.

Together with Fiber-Comb-Relative-Shift-2026-12-19.md this identifies the exact open interval $1/4<\theta<1$ for the two estimates, since the unit-weight failure above applies unchanged when $\theta>1$. None of these tests is a counterexample to a gap in the interacting Wilson theory.
