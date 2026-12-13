# Small-field winding cluster expansion: the twist curvature decays at rate m − δ, uniformly in the order (2026-12-13)

Stacked on [#90](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/90). Checker: `check_small_field_winding_20261213.py`.

## What this is

#90 showed that every fixed order of the $1/\beta$ expansion of the one-step fiber has twist curvature $O(n^c\rho^{-n})$, and that insertions shift the true rate by $O(1/\beta)$. Its handoff asked for the bound **uniform in the order**, through a cluster expansion. This note does the small-field half of that.

It proves an abstract theorem. A twisted Gaussian field whose infinite-line covariance decays at rate $m$ is perturbed by a local factor that is rotation invariant, analytic and small on a strip. Then for every $\delta>0$ the interacting twist curvature is at most $C\,\varepsilon\,n\,e^{-(m-\delta)n}$ per unit spatial volume, once $\varepsilon\le\varepsilon_0(\delta)$. All constants are explicit and nothing depends on the spatial size. For the fiber, $m=\log\rho-\eta$ is #90's Lemma B.

The method is standard: Mayer expansion, the Brydges–Kennedy / Abdesselam–Rivasseau (BKAR) forest formula, and Kotecký–Preiss. What is specific here is the twist bookkeeping. Section 3's lifting argument shows that the twist enters only through a closed charged path that winds once. That gives the rate $m$ and not $m/2$, which is what a naive count gives.

It does **not** treat large fields. The true fiber factor is not bounded on a uniform strip, so this is a reduction, not the uniform bound for the fiber. Section 5 says exactly what is left.

## 1. Setting and statement

**Lattice.** $\Lambda=\mathbb Z_n\times\mathbb Z_L^3$ (time circle of $n$ blocks, spatial torus). Its lift is $\hat\Lambda=\mathbb Z\times\mathbb Z_L^3$. Distances are sup-norm, periodic in space.

**Twist.** Take a real antisymmetric $N\times N$ matrix $Q$ with $\|Q\|=q$, and set $R_\alpha=e^{\alpha Q}$. Its eigenvalues are the charges, for the fiber $q=2$ as in #90.

**Gaussian.** $G(x,y)$ is a covariance on $\hat\Lambda$, translation invariant and $R$-equivariant ($R_\beta G R_\beta^{T}=G$). It satisfies

$$\|G(x,y)\|\le K\,e^{-m|x-y|_\infty}. \tag{H1}$$

The twisted ring field is the quasi-periodic field $\tilde\varphi_{x+ne_0}=R_\alpha\tilde\varphi_x$. Its covariance is the image sum
$$\tilde G_\alpha(x,y)=\sum_{j\in\mathbb Z}G(x,y+jne_0)\,R_\alpha^{\pm j}$$
(the sign is a convention; checker test 2 confirms the formula against a direct inverse). $\mu_\alpha$ denotes this normalized Gaussian measure, so its own twist dependence (#84, #90) is divided out.

**Interaction.** Fix a range $r$ with $n>2r$, and let $B$ be the window of time-radius $r$, so $|B|$ counts its sites. For $x\in\Lambda$, $f_x(\tilde\varphi)=f(\tau_x\tilde\varphi|_{B})$, evaluated on the lifted window around $x$. The function $f$ satisfies:

- (H2) $f(R_\beta\psi)=f(\psi)$ for all $\beta$, and
- (H3) $f$ extends analytically to $\{\psi+i\chi:\ \|\chi\|_\infty\le\delta_f\}$ with $|f|\le\varepsilon_f$ there.

**Object.** $Z(\alpha)=\int\prod_{x\in\Lambda}(1+f_x)\,d\mu_\alpha$ and $C_{\rm int}(n)=\partial_\alpha^2\log Z(\alpha)|_{\alpha=0}$.

**Constants.**
$$W=(|B|N)^2Ke^{2mr},\qquad S_1(\delta)=\sum_{y\in\hat\Lambda}(1+|y|_\infty)e^{-\delta|y|_\infty},\qquad \lambda=8e^2\,\delta_f^{-2}\,W\,S_1(\delta)\,\varepsilon_f,\qquad u=e^{-(m-\delta)n}.$$

**Theorem.** Let $0<\delta<m$. Suppose $e\lambda\le\frac12$, $\varepsilon_f e/(1-e\lambda)\le\frac12$, $u\le\frac12$ and $e^{-mn}\le\frac12$. Then $\log Z(\alpha)$ is given by a convergent cluster expansion for all real $\alpha$, and
$$\frac{|C_{\rm int}(n)|}{L^3}\le n\,(B_2+4B_1^2),$$
where, with $g_k=\varepsilon_f e^k\lambda^{k-1}$ and $c_1=(|B|N)^2Ke^{2mr}\delta_f^{-2}$,
$$B_1=4e^2c_1\,q\,u\sum_{k\ge1}k^2(k+1)^2g_k,\qquad
B_2=12e^2c_1q^2u\sum_k k^2(k+1)^2g_k+14\Big(1+\frac2m\Big)e^4c_1^2q^2u\sum_k k^4(k+3)^4g_k .$$
Both are $O(\varepsilon_f\,e^{-(m-\delta)n})$, so $|C_{\rm int}(n)|/L^3\le C(\delta)\,\varepsilon_f\,n\,e^{-(m-\delta)n}$. Since $S_1(\delta)\asymp\delta^{-5}$ on $\mathbb Z^4$, the condition reads $\varepsilon_f\le c\,\delta^5$. In words, the rate is $m-O(\varepsilon_f^{1/5})$.

## 2. Polymer representation (proved)

Expand $\prod_x(1+f_x)=\sum_{X\subset\Lambda}\prod_{x\in X}f_x$.

For fixed $X$, give each vertex its own copy $\varphi^{(x)}$ of the field on its lifted window. The copies have the interpolated covariance $C(s)_{(x,z),(y,w)}=s_{xy}\tilde G_\alpha(z,w)$, with $s_{xx}=1$. At $s\equiv1$ this is the true joint law, since the copies are restrictions of one field.

The BKAR forest formula gives
$$E_{C(1)}\Big[\prod_{x\in X}f_x\Big]=\sum_{\mathfrak F}\int_{[0,1]^{\mathfrak F}}dh\ \prod_{\ell\in\mathfrak F}\partial_{s_\ell}\ E_{C(s^{\mathfrak F}(h))}\Big[\prod f_x\Big]$$
with:

- $s^{\mathfrak F}_{xy}(h)=\min_{\ell\in\text{path}}h_\ell$, or $0$ if $x$ and $y$ lie in different trees of $\mathfrak F$;
- $\partial_{s_{xy}}E_C[F]=\sum_{z,w,a,b}\tilde G_\alpha(z,w)_{ab}\,E_C[\partial_{(x,z,a)}\partial_{(y,w,b)}F]$ (heat equation).

The matrix $[s^{\mathfrak F}_{xy}(h)]$ is a convex combination of block indicators, so it is PSD. $C(s)$ is its Schur product with a Gram matrix, so it is PSD too, and every expectation is a true Gaussian expectation.

Different trees have $s=0$ between them, so the expectation factorizes over trees. Hence
$$Z(\alpha)=\sum_{\{Y_i\}\ \text{pairwise disjoint}}\prod_iA_\alpha(Y_i),\qquad A_\alpha(Y)=\sum_{T\text{ spanning }Y}\int dh\prod_{\ell\in T}\partial_{s_\ell}E_{C(s^T(h))}\Big[\prod_{x\in Y}f_x\Big],$$
with $A(\{x\})=E[f_x]$. This is a hard-core polymer gas. Checker test 3 verifies the two-vertex case exactly: $E[(1+f_x)(1+f_y)]=1+A_x+A_y+A_xA_y+A_{xy}$, to $10^{-16}$.

## 3. The lifting argument (proved)

This is the step that gives the rate $m$.

Fix a tree $T$ on $Y$ and expand each edge's contraction $\tilde G_\alpha(z,w)=\sum_jG(z,w+jn)R^{j}$ into windings $j_\ell$. Root $T$ at a vertex $x_0$ and set $k_{x_0}=0$. Along each edge, $k_y=k_x+j_\ell$; because $T$ has no cycles this is consistent.

Now change variables $\psi^{(x)}=R^{-k_x}\varphi^{(x)}$, which is orthogonal for real $\alpha$. By (H2), $f_x(\varphi^{(x)})=f_x(\psi^{(x)})$. By equivariance, each edge factor becomes $G(\hat z,\hat w)$ evaluated at **lifted** positions $\hat z=z+k_xne_0$, with no rotation left. The covariance inside the expectation becomes
$$C^{\rm lift}_\alpha(s)_{(x,z),(y,w)}=s_{xy}\sum_{j'}G(\hat z,\hat w+j'n)\,R^{j'},$$
whose $j'=0$ term is $\alpha$-independent.

So **after lifting, all $\alpha$ dependence sits in image terms $j'\ne0$ inside the expectation**. Each derivative $\partial_\alpha$ brings down one such term, through one more Gaussian integration by parts, $\partial_\alpha E_C[F]=\tfrac12\sum C'_{ij}E[\partial_i\partial_jF]$.

Suppose it pairs vertices $x$ and $y$, whose lifted temporal separation is $t$. The tree path from $x$ to $y$ has length $P\ge|t|$, and $|t|+|t-j'n|\ge|j'|n$. So
$$e^{-mP}e^{-m|t-j'n|}\le e^{-(m-\delta)|j'|n}\,e^{-\delta P}.$$
The winding closed path (tree path out, image back) costs at least $n$ in total.

A naive count keeps the rotations on the edges. It then pays only $n-D$ for an edge that spans $D\approx n/2$, which gives rate $m/2$. Checker test 5 shows the true answer for a two-vertex activity with its vertices half a ring apart: $\partial_\alpha^2A_{xy}\cdot e^{mn}\to-0.008507$, so it is $e^{-mn}$, not $e^{-mn/2}$. (By charge neutrality, $E[\nabla f]=0$, so $A_{xy}$ itself is $e^{-mn}$ there too.)

## 4. Bounds (proved)

**Derivatives.** By Cauchy on a polydisc of radius $\delta_f/d$ inside the strip, $|\partial_{u_1}\cdots\partial_{u_d}f|\le\varepsilon_f(d/\delta_f)^d\le\varepsilon_f e^dd!\,\delta_f^{-d}$ on real fields (test 4). Extra derivatives cost $((d+e)/\delta_f)^{d+e}\le e^e(d+e)^e\delta_f^{-e}(d/\delta_f)^d$.

**Trees.** Summing over labeled trees with degrees $d_x$, by Prüfer,
$$\sum_T\prod d_x!=(k-2)!\binom{3k-3}{k-2}\le(k-2)!\,8^{k-1}$$
(identity checked exactly for $k\le8$, test 1). Each edge carries $W e^{-m L_\ell}$; sum over lifted positions with $e^{-\delta L}$ kept. This gives
$$\sup_x\sum_{Y\ni x,|Y|=k}|A(Y)|\le\varepsilon_f\lambda^{k-1}.$$
The $(1+L)$ inside $S_1$ pays for the second-derivative term (b) below.

**Twist derivatives.** One derivative adds a pair $(x,y)$ (at most $k^2$ choices, factor $\tfrac12$), a contraction $(|B|N)^2qKe^{2mr}$, the image sum $\sum_{j\ne0}|j|u^{|j|}\le8u$, and extra derivatives at most $e^2(k+1)^2\delta_f^{-2}$. That is $B_1$.

For $\partial_\alpha^2$ there are two terms:

- (a) $\tfrac12\mathrm{tr}(C''\nabla^2F)$, with $\sum j^2u^{|j|}\le24u$.
- (b) $\tfrac14\sum C'C'\,E[\partial^4F]$. One image factor is extracted as above. The other is bounded by $\sum_{j\ne0}|j|e^{-m|t'-jn|}\le7(1+2/m)(1+|t'|)$ with $|t'|\le\sum_\ell L_\ell$, and $(1+\sum L_\ell)\le\prod(1+L_\ell)$.

That is $B_2$. All bounds hold at every real $\alpha$, so the cluster series can be differentiated term by term.

**Cluster expansion.** Kotecký–Preiss with $a(Y)=|Y|$ (in the form of Ueltschi, J. Math. Phys. 45 (2004)) holds because $B_0:=\sup_x\sum_{Y\ni x}|A|e^{|Y|}\le\varepsilon_fe/(1-e\lambda)\le\frac12$. It gives $|\partial\log Z/\partial w(Y_0)|\le e^{|Y_0|}$. Then
$$\partial_\alpha^2\log Z=\sum_{Y_0}\partial_\alpha^2w(Y_0)\,\partial_{w(Y_0)}\log Z+G''(0),\qquad G(\lambda')=\log Z[w+\lambda'\partial_\alpha w].$$
KP still holds for activities $|w|+\Lambda|\partial_\alpha w|$ with $\Lambda=1/(2B_1)$. So by Cauchy, $|G''(0)|\le2\Lambda^{-1}\sum_{Y_0}|\partial w|e^{|Y_0|}\le4nL^3B_1^2$. The first term is at most $nL^3B_2$. ∎

## 5. What this means for the fiber, and what is left

**Inputs available.**

- (H1) is #90's Lemma B: $m=\log\rho-\eta$, $K=C\eta^{-3}$.
- (H2) holds: the flat fiber is invariant under constant conjugation, and the twist is a constant rotation.
- Translation invariance in coarse blocks holds; $N=45$.

**Missing.** (H3) fails for the actual fiber factor. After rescaling, $V=\beta^{-1/2}V_3+\beta^{-1}V_4+\dots$ (plus Haar and constraint terms) is small only for $|\varphi|\le\beta^{\epsilon}$. The standard repair is a smooth small-field cutoff per block: the theorem applies to the small-field part. The complementary large-field blocks need a separate probabilistic bound, of the form $P(\text{large field at }x)\le e^{-c\beta^{2\epsilon}}$, with locality. Those blocks enter as extra polymers with tiny activity but no analyticity. This is the large-field half of one Bałaban step; [#36](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/36)/[#45](https://github.com/TORNADOG69/yang-mills-wilson-audit/pull/45) have the plaquette-level versions. It is not done here.

**Rate.** The theorem gives $\log\rho-O(\varepsilon_f^{1/5})$. With $\varepsilon_f\sim\beta^{-1/2+3\epsilon}$ that is $\log\rho-O(\beta^{-1/10+})$, weaker than the true $\log\rho+O(1/\beta)$ from #90's insertion check. The loss is entropy in the lattice sums, not physics. The exact toy (test 6) has true shift $-0.245\,\varepsilon$, linear, while the theorem needs $\varepsilon\sim10^{-7}$ at $\delta=0.35$. Any positive uniform rate is enough downstream, so I did not sharpen it.

## 6. Labels

**Proved:** the Theorem, with the constants above, assuming (H1)–(H3), the BKAR forest formula (Brydges–Kennedy 1987; Abdesselam–Rivasseau 1995) and Kotecký–Preiss (1986). The lifting argument of section 3 is the only non-routine step.

**Checked (exact or to machine precision, toy model: charged scalar on a ring, $N=2$, $m=\log2$):**

- the tree identity for $k\le8$;
- the image formula;
- the two-vertex Mayer+BKAR identity;
- the Cauchy bound on real points;
- the $e^{-mn}$ (not $e^{-mn/2}$) scaling of a half-ring activity's twist curvature;
- the theorem's bound against the exact interacting curvature, $n=4..40$ (ratio $\le2\times10^{-10}$, very loose);
- the true rate shift is linear in $\varepsilon$, and $C_{\rm int}$ decays at the exact charged gap ($10^{-7}$ agreement).

**Not shown:**

- the large-field half for the fiber;
- that the fiber's small-field factor satisfies (H3) with $\varepsilon_f\to0$ as $\beta\to\infty$. Expected, but it needs the explicit vertices.

Nothing here touches the multiscale problem or the gap.

## Running the checker

`python3 check_small_field_winding_20261213.py` needs numpy and scipy and takes about 10 seconds. It prints nine `PASS` lines and `All checks passed.`
