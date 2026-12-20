# The constrained Wilson second variation at a smooth critical field

December 19, 2026. Base 9179cb5. Uses the estimates in [#219](https://github.com/TORNADOG69/yang-mills-wilson-audit/blob/e9666d9e327400d61dacb6b553eac9713272a14d/Fiber-Comb-Relative-Shift-2026-12-19.md) and [#222](https://github.com/TORNADOG69/yang-mills-wilson-audit/blob/5e2583f4df4d99a423b6bace7ae844eaa9587868/Fiber-Curved-Wilson-Hessian-2026-12-19.md). We address the constraint Hessian omitted in the scope paragraph of #222. The multiplier satisfies an exact conservation law. This removes a whole part of each derivative before the estimates are summed.

## Setting and result

On a four-dimensional periodic lattice let $L=2^n$ divide all sides. Use counting norms and quaternion angle, and omit the overall coupling. Write $P(U)=(U_p)_p$ for the oriented plaquettes, $S=\|P-1\|_2^2/2$ with one orientation per square. Let $C=\mathcal B^{(n)}$ be the $n$-step normalized sixteen-path comb of #222, and $U_j$ the fields with $U_0=U$. In the frame $\delta U_e=u_e U_e$ put
$$
 J_j=d\mathcal B_{U_j},\quad Y_0=I,\quad Y_{j+1}=J_j Y_j,\quad J=Y_n=dC_U .
$$
Use the product bi-invariant metrics and their Levi-Civita derivatives throughout. Let $\nabla_j$ be the covariant forward difference in #222 and $r_j u$ the restriction of $\nabla_j^*Y_j u$ off the next sublattice. Fix $a=b=1$, $1/4<\theta<1$, and set
$$
 R=(\theta^{(n-1-j)/2} r_j)_{j<n},\qquad K=(R,J),\qquad
 D=(dP,K),\qquad N(u)=\|D u\|_2 .
$$
Assume
$$
 \max_p\operatorname{dist}(U_p,1)\le \epsilon/L^2.                 \tag{1}
$$
All constants below are uniform in depth and volume for sufficiently small fixed $\epsilon$, and can depend on $\theta$ and the stencil. Use basepoints for distances. Define $E$ as the maximum of $\|P-1\|_2$ on an aligned block of $L^4$ fine sites, assigning plaquettes to basepoints. Thus $E\le\sqrt6\,\epsilon$.

We will prove that $K$ is onto with a bounded lift in $N$. Suppose in addition $dS$ vanishes on $\ker J$, so that
$$
 dS=J^*\lambda .
$$
Then $\|\lambda\|_\infty\le c_1 E$, and the Lagrange Hessian
$$
 Q=\operatorname{Hess} S-\langle\lambda,\nabla dC\rangle
$$
satisfies $Q[u,u]\ge c N(u)^2\ge c' L^{-2}\|u\|_2^2$ on $\ker K$. This represents the constrained Hessian modulo gauge transformations pinned on the final lattice. The Green operator on this slice, extended by orthogonal compression, has norm between fine supports $A,B$ at most $c_2 L^2 e^{-\sigma\,\mathrm{dist}(A,B)/L}$. The stationary coarse action Hessian has the same type of estimate with prefactor $c_2$ in counting norm on final links. We give also a local bound on the variation of plaquettes along this stationary branch. These conclusions are local in field space.

## 1. Estimates inherited from the soft problem

Write $T^\varphi=e^\varphi T e^{-\varphi}$, using values at basepoints on the input and output grids. The weight is real with lattice Lipschitz constant at most $\sigma/L$. From #222, equations (8)–(11), choosing first the chart size $R_0 L$ large in block units, then $\epsilon,\sigma$ small, we have
$$
 \|u\|\le c_3 L N(u),\qquad
 \|(D^{\pm\varphi}-D)u\|\le \delta N(u),\qquad
 \|(\operatorname{Hess} S-dP^*dP)^{\pm\varphi}\|\le c_4\epsilon/L^2. \tag{2}
$$
Here $\delta$ can be taken as small as needed. Constants in (2) can be kept bounded as $\delta$ decreases. We also need
$$
 \|Y_i^{\pm\varphi}u\|\le c_5\,2^{n-i} N(u).                        \tag{3}
$$
For clarity, in a chart let $t_i=2^{i-n}$, $N_i$ the flat energy norm for the hierarchy stopped at $i$ with its own weights, and $y_i$ its flat blocked field. Then $N_i^2\le\theta^{i-n}N_n^2+\|y_i\|^2$ and $t_i\|y_i\|\le cN_n$ by #219 (3). Thus $t_i N_i\le cN_n$. In #222 (7), for the differences between perturbed and flat prefixes, take the maximum over $i$ and absorb the last sum using $\sum_{i<n}t_i<1$. The differences cost at most $c\delta' N_n$ for small stencil error parameter $\delta'$. This applies also to conjugated prefixes by the same chart estimates. For the partition $\sum\xi_\alpha^2=1$ of #222 write $u=\sum_\alpha \xi_\alpha(\xi_\alpha u)$. Multiplication by $\xi_\alpha$ is bounded in the flat energy of its chart, and the sum of squared flat energies of the inner inputs is at most $4N(u)^2$ by #222 §3. Use finite overlap of the outputs, with buffers of size $O(L)$. This gives (3). For short periods work on an enlarged periodic cover as below.

## 2. Lifting both the gauge and final rows

At identity the map $K_0$ has a right inverse $V_0$ with $\|D_0 V_0 h\|\le c\|h\|$. Indeed lift the last row as in #219 §6 at curl cost bounded by a constant times the row norm. Add a gradient whose potential vanishes at the final sites. The projected divergences of this gradient are the off-sublattice Laplacians of the restricted potential, by endpoint transport. Prescribe each row after undoing its positive weight, solving Dirichlet problems from coarsest to finest. These corrections cost zero curl and preserve the last row. No estimate on the potential itself is needed.

In each axial chart $\alpha$ solve the flat problem with data $\xi_\alpha h$ in that chart's frames, extended by zero. Denote the solution by $v_\alpha$. It may extend beyond the chart. Form $Vh$ by summing $\xi_\alpha v_\alpha$ back in the original frames. Then
$$
 N(Vh)\le c\|h\|,\qquad
 \|K Vh-h\|\le c(R_0\epsilon+1/R_0)\|h\| .
$$
Indeed, for a summand subtract $\xi_\alpha^2 h$ from its $K$ output. In chart coordinates the error is
$$
 (K-K_0)\xi_\alpha v_\alpha+[K_0,\xi_\alpha]v_\alpha .
$$
The terms cost at most $cR_0\epsilon\|D_0 v_\alpha\|$ and $cR_0^{-1}\|D_0 v_\alpha\|$ by #222 (9) and the flat cutoff argument with $\log(1+\xi_\alpha)$. The same argument bounds the full $D$ output by $c\|D_0 v_\alpha\|$. Errors are supported in the enlarged boxes. Sum by bounded overlap and $\sum\|\xi_\alpha h\|^2=\|h\|^2$. The partition can be taken on a finite cover with sides multiples of the original periods and of the chart spacing, large enough to embed each enlarged box. After inverting $KV$ by a Neumann series there, repeat the desired datum periodically and average its lift over deck transformations. The norm estimate descends because both squared counting norms of periodic arrays scale by the degree of the cover. This proves the lifting assertion, with uniform constants once the error is below $1/2$.

## 3. Localized lift and the size of the force

Equip the fine space with norm $N$ and its dual with $N^*$. For a symmetric form $M$ comparable to $N^2$ the system
$$
 \mathcal A_M=
 \begin{pmatrix}M&K^*\\ K&0\end{pmatrix}
$$
has bounded inverse from $N^*\oplus\ell^2$ to $N\oplus\ell^2$. To see this, first lift the specified $K$ data, then solve for the correction in $\ker K$ by coercivity. The residual first equation annihilates $\ker K$, so has a unique representation by $K^*$, bounded by the lifting estimate. This reasoning applies in particular to $M=D^*D$. Its conjugated system is a small perturbation in the same norms by (2), since $(D^*D)^\varphi=(D^{-\varphi})^*D^\varphi$ and $K$ consists of rows of $D$. The inverse bound thus holds for the conjugated system too.

For a unit datum on one final link $e$, lift $(0,h_e)$ using that system with zero first right side. Taking $\varphi=\sigma\,\mathrm{dist}(\cdot,e)/L$ gives an input $u$ with $\|e^\varphi D u\|\le c$, since $D^\varphi$ is bounded by (2). Consequently at a critical point
$$
 |\langle\lambda,h_e\rangle|
 =|\langle P-1,dP u\rangle|\le c\|e^{-\varphi}(P-1)\|\le c' E .    \tag{4}
$$
The sum of the squared exponential weights over blocks is bounded by the corresponding convergent sum on the covering lattice up to a fixed factor for the diameter of a block. This argument bounds the multiplier before using the Lagrange Hessian.

## 4. The constraint term

Gauge invariance and endpoint covariance imply $\nabla_n^*\lambda=0$. Indeed a site parameter on the last lattice extends to the fine lattice, $dS$ kills its fine gradient, and the derivative of the block map on that gradient is exactly its last gradient. Define $\lambda_n=\lambda$, $\lambda_i=J_i^*\lambda_{i+1}$. The same transport identity gives
$$
 \nabla_i^*\lambda_i=0,\qquad
 \|\lambda_i\|_\infty\le c\,8^{i-n}\|\lambda\|_\infty.              \tag{5}
$$
Here the supremum is over links with Euclidean color norm. To prove the estimate, use a local axial chart around the input link covering its whole one-step incidence and all fine dependencies. As in #222 §2–3, level-$i$ links there have angle at most $c\epsilon\,2^{i-n}$ using a fixed size buffer in final units. In that chart
$$
 J_i=A-\nabla_{i+1}h+\mathcal E_i .
$$
The flat straight term $A$ sums two consecutive links averaged over the sixteen offsets. The flat scalar tooth $h$ averages the paths to those offsets. The displayed gradient is the **curved** one. This changes the flat splitting by a stencil of size at most $c\epsilon\,2^{i-n}$, as does replacing the identity differential with the one at the background. Only the indicated finite set of entries is needed to evaluate one adjoint link. Thus the tooth drops exactly in the pairing and the error costs $c\epsilon\,2^{i-n}\|\lambda_{i+1}\|_\infty$. For each of the two straight slots a given input link belongs to exactly one translated cube, with weight $1/16$. The adjoint straight term costs at most $\|\lambda_{i+1}\|_\infty/8$. All changes of frame are isometries. Iterate the resulting bound, using $\sum_{i<n}2^{i-n}<1$. This proves (5), including on short periods by lifting the stencil. In particular the fine equation gives
$$
 \|dS\|_\infty=\|\lambda_0\|_\infty\le c E/L^3 .                  \tag{6}
$$

Let $T=\langle\lambda,\nabla dC\rangle$. The covariant chain rule gives the exact bilinear identity
$$
 T[u,v]=\sum_{i<n}\langle\lambda_{i+1},
      (\nabla d\mathcal B)_{U_i}[Y_i u,Y_i v]\rangle.
$$
Each single-step tensor has bounded entries and incidence by smoothness away from a zero quaternion mean, ensured by #222. Thus the absolute sum over output links of its evaluation on two inputs is bounded by a constant times the product of their counting norms. The conjugated form satisfies
$$
 |\langle u,T^\varphi v\rangle|\le
 c\|\lambda\|_\infty\sum_{i<n}8^{i+1-n}4^{n-i} N(u)N(v)
 \le c' E N(u)N(v).                                             \tag{7}
$$
Indeed use the identity with $e^\varphi u,e^{-\varphi}v$, extract the two weights at level $i$ and apply (3) to the remaining conjugated prefixes. Ratios of the two weights inside one stencil are bounded by $\exp(c\sigma 2^{i-n})$. The multiplier and its propagation remain unweighted. This last point is essential to the divergence cancellation.

## 5. Slice, inverse and coarse derivatives

Set $M=Q+K^*K$. Its conjugate differs from $D^*D$ by a small operator $N\to N^*$ by (2), (4) and (7). First choose the chart and shift parameters, then shrink $\epsilon$ as necessary. The real form is coercive, and $\mathcal A_M^\varphi$ has a bounded inverse in the same norms as in §3 by perturbing $\mathcal A_{D^*D}$. In particular the upper left block $G$ of $\mathcal A_M^{-1}$ satisfies
$$
 \|\mathbf1_A G\mathbf1_B\|_{2\to2}
       \le c L^2 e^{-\sigma\,\mathrm{dist}(A,B)/L}.
$$
Use the increasing distance weight from $B$ and apply the first bound of (2) twice, once by duality. This block solves the variational equation restricted to $\ker K$, where $M$ agrees with $Q$.

To identify the slice, let $\mathcal V$ be fine gauge directions with parameters zero on the last lattice. Then $J\mathcal V=0$ and $R$ restricted to $\mathcal V$ is bijective onto all row data. The same descending Dirichlet construction as in §2 uses the covariant Laplacian at each step. Null vectors with zero pins vanish by parallel transport on the connected graph. Therefore $\ker J=\ker K\oplus\mathcal V$. The Lagrangian $S-\langle\lambda,\log_{C(U)} C(\cdot)\rangle$ in target normal coordinates is stationary and invariant under the pinned transformations. Differentiating that invariance gives $Q[\mathcal V,\cdot]=0$. Thus the positivity on $\ker K$ gives a strict local minimum on the fiber modulo pinned gauge, with the asserted second variation. We use the word horizontal for this chosen complement, without asserting metric orthogonality.

For fixed finite lattice, $J$ is surjective by §2. The pinned action is free because a stabilizing transformation with a fixed pin is determined by transport. A local slice tangent to $\ker R$ is obtained by exponentiating that subspace at the reference point and applying the inverse function theorem to the action map. On the slice, the linearized stationarity and constraint equations are invertible by the positivity on $\ker K$ and surjectivity of $J:\ker R\to T_{C(U)}$ onto the final tangent space. The finite-dimensional implicit function theorem gives a smooth local stationary branch modulo pinned gauge. This statement gives no uniform radius yet.

Write $f$ for its stationary action as a function of final links. Then $df=\lambda$. For a final velocity $h$ choose the derivative $u$ of the branch in the horizontal complement, by adding a pinned gauge direction. Covariantly differentiate stationarity to obtain $Q u=J^*\nabla_h\lambda$, $Ru=0$, $Ju=h$. Hence
$$
 \mathcal A_M
 \binom{u}{(0,-\nabla_h\lambda-h)}
   =\binom{0}{(0,h)} .                                          \tag{8}
$$
The lower right block consequently gives the coarse Hessian with a minus sign and an identity subtraction. Conjugating (8) proves the exponential bound stated above for that Hessian. It also gives
$$
 \|e^\varphi D u\|_2\le c\|e^\varphi h\|_2 .
$$
For example the norm of the plaquette derivative on any one fine block is bounded by $c\|h\|_\infty$, by using a decreasing distance weight from the block. These constants do not depend on the size of the torus.

## Status

This removes the missing multiplier term in #222 for a genuine smooth constrained stationary field. It does not justify a Gaussian replacement of the conditional integral. The existence and persistence of a small-curvature branch require an additional argument. Typical raw configurations need not obey (1), as shown in [#224](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/224). The centered comparison in fixed physical time of [#210](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/210) is still missing.
