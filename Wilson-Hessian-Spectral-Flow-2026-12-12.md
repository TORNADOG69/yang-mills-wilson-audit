# The signed Wilson Hessian has spectral weight arbitrarily close to zero

12 December 2026 · [Base 9179cb5](https://github.com/TORNADOG69/yang-mills-wilson-audit/commit/9179cb5593f0142879f2ab711a8b5b726b520b69)

This is a failure of the strategy of estimating the ordinary inverse of the gauge-fixed action Hessian under the full Wilson law. There is a deterministic positive floor for the corresponding squared curl and divergence with averaging at fixed block size, even on large fields. The signed second variation breaks that estimate. I give volume-uniform bounds for the expected fraction of eigenvalues near zero and a divergence statement at each sufficiently large finite volume. None of these eigenvalues are identified with the physical energy spectrum.

## 1. Operators and bounds

Use an $N^4$ periodic lattice with probability proportional to $e^{-\beta S}$, $S=\sum_p E_p$, $E_p=1-\tfrac12\operatorname{ReTr}U_p$. Perturb links by left multiplication by $\exp(i t a_\ell\cdot\sigma/2)$ and write $S_2(a)$ for the coefficient of $t^2$ in the action, **before** multiplication by $\beta$. Write $S_j f(x)=\operatorname{Ad}(U_{x,j}) f(x+e_j)$, $D_j=S_j-I$, $(d_Ua)_{ij}=D_i a_j-D_j a_i$ for $i<j$ and $\delta_Ua=\sum_j D_j^* a_j$. All norms use counting measure.

Fix a block size $H\ge2$ dividing $N$. Take the [direct average of #24](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/24) or the [composed average of #27](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/27) with straight coarse links, total size $H$. Write $Q$ for that operator with one fixed choice throughout. Define real symmetric matrices on the $12N^4$-dimensional adjoint one-form space by their forms

$$
 F(a)=\|d_Ua\|^2+\|\delta_Ua\|^2+\|Qa\|^2,\qquad
 M(a)=8S_2(a)+\|\delta_Ua\|^2+\|Qa\|^2 .
$$

This normalization of $M$ uses the quadratic coefficient in the [P4b calculation](https://github.com/TORNADOG69/yang-mills-wilson-audit/blob/f3e2f75c3a2d7fbf29562a8096d518ff80f650e1/Balaban-Wilson-Hessian-Small-Field-2026-12-10.md). Put

$$
 A_H=10(H-1)H^4,\qquad \delta_H=1/(64 A_H^2).
$$

For sufficiently large $N$ depending only on $H$, $F\ge\delta_H I$ for **every** background. On the other hand there are positive constants depending only on $H$ such that for every $\beta\ge0$ and $0<t\le\delta_H/4$,

$$
 c_H e^{-C_H\beta}t
 \ \le\ \frac{\mathbb E_\beta\operatorname{Tr}\mathbf1_{[-t,t]}(M)}{12N^4}
 \ \le\ \frac{\mathbb E_\beta\operatorname{Tr}\mathbf1_{(-\infty,\delta_H/4]}(M)}{12N^4}
 \ \le\ C_H e^{-c_H\beta}. \tag{1}
$$

In particular the expectation of the normalized trace of $|M|^{-p}$ is infinite for every $p\ge1$, even at arbitrarily weak fixed bare coupling. Absolute inverse moments cannot be justified by discarding a set of exponentially small probability.

## 2. A positive floor and localization of negative directions

Set $\|\nabla_U a\|^2=\sum_{i,j}\|D_i a_j\|^2$. With $\mathbf e=(1,1,1,1)$ the identity

$$
 2\operatorname{Re}\left(\langle\mathbf e\wedge a,d_U a\rangle+
 \langle\textstyle\sum_i a_i,\delta_Ua\rangle\right)=-\|\nabla_Ua\|^2
$$

follows by cancelling the cross terms and using $D_i+D_i^*=-D_i^*D_i$. The squared norm of the two test components on the left is $4\|a\|^2$. Thus $\|\nabla_Ua\|^2\le4\|a\|\sqrt{F(a)}$.

In component $\mu$ each average uses exactly the endpoints $Hy+r+j e_\mu$ with $0\le r_i,j<H$, each pair with weight $H^{-3}$. This follows by base expansion of the digits also for the composed operator. The positive paths have length at most $5(H-1)$. The loss $\|a\|^2-\|Qa\|^2$ is the sum over blocks and components of $H^4$ times the variance of the transported endpoint values for uniformly random $(r,j)$. Indeed each site occurs $H$ times over all the summands at fixed $\mu$. This proves $\|Q\|\le1$. Bound the variance by the mean square deviation from the field at the corner. For each path, telescope through covariant differences and apply Cauchy–Schwarz. Each fixed directed bond can occur for at most two corners since the transverse coordinates stay inside a single block and the longitudinal range has fewer than $2H$ sites. For $N\ge3H$ it occurs at most once per path. Consequently

$$
 \|a\|^2-\|Qa\|^2\le A_H\|\nabla_Ua\|^2 .
$$

For a unit vector, either $\|Qa\|^2\ge1/2$ or the gradient energy is at least $1/(2A_H)$. This proves the stated floor. The crude $H$ dependence suffices here.

Let $u_p=\|U_p-I\|_{\rm op}=\sqrt{2E_p}$. The plaquette-by-plaquette second-order expansion gives

$$
 |8S_2(a)-\|d_Ua\|^2|\le 4\sum_p u_p\sum_{\ell\in p}|a_\ell|^2 . \tag{2}
$$

Indeed transport the four generators to the base as in P4b. The term obtained by replacing $U_p$ by identity gives the squared curl after multiplication by eight. The other terms cost at most $u_p(\sum_{\ell\in p}|a_\ell|)^2$ in that normalization. If $a$ vanishes on links touching any plaquette with $u_p>\delta_H/48$, the right hand side is at most $\delta_H\|a\|^2/2$ by six incidences per link. By restriction to those exceptional links the dimension of the spectral subspace $M\le\delta_H/4$ is at most twelve times the number of exceptional plaquettes.

For completeness, for any single face, take a direction of that face as time. Changing just that face to coupling $\beta/2$ in the time-slab transfer gives a positive operator at most $[z(\beta/2)/z(\beta)]$ times the original in quadratic form order, where $z(b)=\int e^{-b E(g)}dg$. On the affected link the normalized convolution eigenvalues $I_{m+1}(b)/I_1(b)$ are nondecreasing in $b$, by the consecutive-ratio argument in [the link estimate](https://github.com/TORNADOG69/yang-mills-wilson-audit/blob/9179cb5593f0142879f2ab711a8b5b726b520b69/Wilson-Centered-Link-Norm-2026-12-09.md). Tensoring, sandwiching by the same spatial half weights and restricting to invariant functions preserve order. Trace against the positive power for the other $N-1$ time slices. Thus $\mathbb E_\beta e^{\beta E_p/2}\le z(\beta/2)/z(\beta)\le 2^{3/2}$ (also immediate by rescaling the Haar density proportional to $\sqrt{E(2-E)}$). The upper bound in (1) follows by Markov's inequality, with no restriction to dyadic sides.

## 3. A finite change forcing many crossings

Choose a cube $B$ of $R$ sites per side, with $R$ a large multiple of $H$ to be fixed independently of $N$, and $N\ge3R$. On links based in this cube consider two patterns

$$
 U^+_{x,j}=I,\qquad U^-_{x,j}=(-1)^{\sum_{i<j}x_i} I .
$$

Use local integer coordinates inside the cube. All fully internal plaquettes are $+I$ and $-I$, respectively. Both patterns have exactly the same adjoint links. At the second pattern every fully internal face contributes **minus** its squared curl to $8S_2$ by the central sign in the defining trace. No approximation to a noncentral Hessian is involved.

Use as interior degrees of freedom the links with tails at least $4H$ from the cube boundary, and as exterior those at least $4H$ beyond the cube. Delete the remaining collar degrees of freedom, of number $r\le C_H R^3$. Both $M$ and the dependence of each matrix entry on the background have finite range bounded by the plaquette or averaging paths (at most $2H$ in sup distance from a participating link). The compressed matrix splits into interior and exterior. The exterior compression is independent of the pattern and of all changes supported inside the cube.

At the positive pattern the interior compression has floor $\delta_H$ by extending the background to the global identity. At the negative pattern use oriented unit circulations around elementary $12$ plaquettes, with a fixed unit color. They have zero ordinary divergence, squared norm four, and the squared curl on their own face is sixteen. Select base sites well inside the interior on a grid of spacing four. There are at least $m\ge c R^4$ such vectors for sufficiently large $R$, with disjoint link supports and no cross contributions on the selected faces. The curl energy on their span is therefore at least four times the squared norm. Since $\|Q\|\le1$, the negative-pattern interior compression is at most $-3$ on that span. Take $R$ large enough that $m>2r$. One such $R$ is fixed henceforth.

Join the patterns by multiplying each affected link on the left by $\exp(i\pi u\sigma_3)$, $0\le u\le1$, on precisely the links where the second pattern is negative. Denote this change by $T_u$. There is an open event $\mathcal E$ on the links based in $B$, a product neighborhood of the positive pattern, on which the initial interior floor is at least $\delta_H/2$ and the final interior has at least $m$ eigenvalues below $-1$. This follows by continuity of the two finite interior matrices. The neighborhood can be chosen uniformly in the exterior, volume and position by using the finite possible block alignments. Its product Haar probability $p_H$ is positive.

For $0<t\le\delta_H/4$ put $f_t(s)=1$ for $s\le -t$, zero for $s\ge t$ and linear in between. Cauchy interlacing implies that deleting $r$ degrees can reduce $\operatorname{Tr} f_t$ by a number between zero and $r$, by integrating eigenvalue counts. As the exterior contribution is unchanged, on $\mathcal E$ we have

$$
 \operatorname{Tr}f_t(M(T_1U))-\operatorname{Tr}f_t(M(U))\ge m-r. \tag{3}
$$

This is a statement about the full matrix regardless of eigenvalues in the exterior. It does not follow just by counting negative trial vectors at the endpoint. The comparison at the initial endpoint is essential.

## 4. Localizing the spectral flow in the trace

Let $P_B$ project onto links in the cube enlarged by $4H$. Along the path $M_u=M(T_u U)$ its derivative is supported on both sides by $P_B$ and has norm at most a constant $J_H$ by locality, smoothness and compactness with fixed $R$. Integrating the trace derivative gives

$$
 m-r\ \le\ \frac{J_H}{2t}
 \int_0^1\operatorname{Tr}\big(P_B\mathbf1_{[-t,t]}(M_u)\big)\,du
 \qquad(U\in\mathcal E). \tag{4}
$$

For detail one may smooth $f_t$ by convolution with a nonnegative mollifier of radius $\eta$. The derivative of the trace is then $\operatorname{Tr}(f'_{t,\eta}(M_u)M'_u)$, by polynomial approximation with the first derivative. Its absolute value is bounded by the right hand integrand times $J_H/(2t)$ with the interval enlarged by $\eta$, since $-J_H P_B\le M'_u\le J_H P_B$. Let $\eta$ decrease to zero. This avoids any choice of eigenvectors at crossings.

Write $D_H$ for twice the number of plaquettes touching the changed region, enlarged if necessary to include all plaquettes touching the conditioned links in $B$. The Wilson action varies by at most $D_H$ when those links vary. Conditional on the exterior,

$$
 \Pr_\beta(\mathcal E\mid\text{exterior})\ge p_H e^{-\beta D_H}.
$$

Also $T_u$ preserves product Haar and the density ratio costs at most $e^{\beta D_H}$. Multiply (4) by the indicator of the event, average, drop the indicator on the right by positivity and change variables at each $u$. This gives

$$
 \mathbb E_\beta\operatorname{Tr}\big(P_B\mathbf1_{[-t,t]}(M)\big)
 \ \ge\ 2t(m-r)p_H e^{-2\beta D_H}/J_H .
$$

Pack disjoint enlarged cubes with at least $c_H N^4$ members. Their projections sum to at most identity. This proves the lower bound in (1). The local trace in (4) prevents charging a single global crossing once per cube.

At a global identity background $M=F$ is positive definite, hence the analytic determinant is not identically zero on the connected product group. The singular set has Haar measure zero. Nevertheless the averaged normalized spectral measure places at least $c_H e^{-C_H\beta}t$ in $[-t,t]$ down to arbitrarily small $t$. Integrating this estimate against $p t^{-p-1}dt$ proves the divergence of absolute inverse moments for $p\ge1$. The same argument gives a logarithmic lower divergence for the regularized absolute inverse as the regulator tends to zero.

## What failed

Even with the upper tail estimate in (1), there can be no unqualified finite first absolute inverse moment for the signed matrix. A proof using such inverses must change the treatment of the exceptional regions, retain a regulator, or exploit cancellation in a different quantity. A localized restriction or an integrated representation with correlated numerators could behave differently. The estimate concerns this particular averaged gauge-fixed quadratic form on the unmodified Wilson law. It neither gives a counterexample to the Yang–Mills gap nor proves any spectral statement about the physical transfer.
