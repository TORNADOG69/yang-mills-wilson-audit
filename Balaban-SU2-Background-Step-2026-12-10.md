# One block-spin step on a small SU(2) background

Fourth piece of the roadmap (Balaban-RG-Roadmap-2026-12-10.md). Pieces 1–3 were free and abelian. In a real step of Bałaban's method the fluctuation operators depend on the background gauge field. This piece shows that the coercivity and decay of pieces 1–2 survive for one step when the background has small field strength *inside each block*. Nothing is assumed across block boundaries, and nothing about the global gauge or topology.

Check: `check_su2_background_step_20261210.py` (about a second).

## Setting

- Lattice $\mathbb Z^d$ or any periodic box divisible into blocks $B$ of side $L$, each with a corner $c_B$.
- Background $U_{x,\mu}\in SU(2)$. Fields $f(x)\in\mathfrak{su}(2)\cong\mathbb R^3$ in the adjoint representation, with $\mathrm{Ad}(U)$ orthogonal.
- Covariant Laplacian as a quadratic form: $\langle f,-\Delta_Uf\rangle=\sum_{x,\nu}|\mathrm{Ad}(U_{x,\nu})f(x+\nu)-f(x)|^2$.
- Covariant block average: $(Q_Uf)(y)=L^{-d/2}\sum_{x\in B(y)}\mathrm{Ad}(T_B(x))f(x)$. Here $T_B(x)$ is the parallel transporter from $x$ to the corner along the complete axial tree (direction 1 first, then 2, and so on). Then $Q_UQ_U^T=I$, and $P:=Q_U^TQ_U$ is the projection onto fields that are covariantly constant along the tree in each block.
- $M_U=-\Delta_U+aQ_U^TQ_U$, $c_L=4\sin^2(\pi/2L)$, and $\varepsilon=\max\|U_p-1\|$ over plaquettes lying inside blocks.

This is the adjoint-scalar version with scalar-type averaging. The true Wilson-action Hessian acts on 1-forms and has curvature terms. That is the next piece.

## Lemma A (proved). Axial gauge inside a block

In complete axial gauge rooted at the corner of a block, every link of the block satisfies $\|U_{x,\mu}-1\|\le\big(\sum_{\nu>\mu}x_\nu\big)\,\varepsilon\le(d-1)(L-1)\varepsilon$.

*Proof.* In this gauge, a $\nu$-link at $y$ is a tree link (equal to 1) when $y_{\nu'}=0$ for all $\nu'>\nu$. For a non-tree link $(x,\mu)$, let $\nu>\mu$ be the largest direction with $x_\nu>0$. Both $\nu$-links of the plaquette in the $(\mu,\nu)$ plane at $x-e_\nu$ are tree links, so $U_{x,\mu}$ equals $U_p^{\pm1}U_{x-e_\nu,\mu}$. Unitarity gives $\|AB-1\|\le\|A-1\|+\|B-1\|$, and induction finishes it. $\square$ Checked on random backgrounds in $d=2,3$ that are small up to a large random gauge transformation (claim 1).

## Theorem (proved). Coercivity and spectral floor

Let $\delta=2(d-1)(L-1)\varepsilon$. For every $t\in(0,1)$,
$$-\Delta_U\ \ge\ (1-t)\,c_L\,(I-Q_U^TQ_U)-(1/t-1)\,d\,\delta^2,$$
$$M_U\ \ge\ \min\big((1-t)c_L,\ a\big)-(1/t-1)\,d\,\delta^2 .$$
In particular $\inf\mathrm{spec}(-\Delta_U|_{\ker Q_U})\ge c_L-2\sqrt{d\,c_L}\,\delta+O(\delta^2)$, and $M_U$ keeps a floor close to $\min(c_L,a)$ once $\delta\ll\sqrt{c_L/d}$.

*Proof.* Drop the bonds between blocks; they contribute a nonnegative amount. Each remaining block term, and $\|(I-P)f\|^2$ restricted to the block, is gauge invariant, so evaluate each block in its own axial gauge. There the tree transporters are trivial, $P$ is the projection onto constants, and $\|\mathrm{Ad}(U_\ell)-I\|\le2\|U_\ell-1\|\le\delta$ by Lemma A. For a bond write $\mathrm{Ad}(U)f(x+\nu)-f(x)=\alpha+\beta$ with $\alpha=f(x+\nu)-f(x)$ and $|\beta|\le\delta|f(x+\nu)|$. Use $|\alpha+\beta|^2\ge(1-t)|\alpha|^2-(1/t-1)|\beta|^2$. The free bond sum over a block is at least $c_L\|(I-P)f\|_B^2$: this is the Neumann Laplacian of an $L^d$ cube, whose first nonzero eigenvalue is $c_L$. Each site is the upper end of at most $d$ bonds in its block. Sum over blocks, then add $aP$. $\square$

At $\varepsilon=0$ this is the classical block-Poincaré argument, and it reproduces the scalar constant $c_L$ of piece 1.

## Corollary (proved). Decay

$M_U$ is real symmetric, because $\mathrm{Ad}$ is real orthogonal. So the second-order Combes–Thomas argument of piece 2 applies unchanged: entrywise domination becomes domination of $3\times3$ block norms. With $\lambda$ the floor above, $\gamma$ chosen so that $\eta(\gamma)=2(\cosh\gamma-1)+a[2(\cosh\gamma R-1)+(e^{\gamma R}-1)^2]\le\lambda/2$ and $R=L-1$,
$$\|M_U^{-1}(x,x')\|\le\frac2\lambda\,e^{-\gamma\|x-x'\|_\infty}.$$

## Checks

- Pure gauge backgrounds give exactly the free spectrum (claim 2).
- Random small backgrounds in $d=2$ ($L=2,3$) and $d=3$ ($L=2$), each hidden by a large random gauge transformation, give the following (claims 3–4). At $\varepsilon\approx0.007$: $\lambda_{\min}=1.000$ against a floor of 0.9997, and coercivity 1.999 against 1.949 ($d=2$, $L=2$). At $\varepsilon\approx0.08$: floors 0.945 and 1.39 against true values 1.001 and 1.993. The bound is never violated. It becomes vacuous near $\varepsilon\approx0.3$, while the true operator stays coercive up to $\varepsilon\sim1$. So the bound is safe but conservative at larger fields.
- Decay in $d=2$ at $\varepsilon=0.015$: $\gamma=0.38$, with the kernel at most 0.15 of the bound (claim 5).

## Scope

This is one step on the unit lattice with block size $L$, in adjoint-scalar form. Still missing for the gauge field itself: (i) the Wilson-action Hessian on 1-forms, which equals the covariant 1-form Laplacian plus curvature terms of size $O(\varepsilon)$; (ii) path averaging of 1-forms with parallel transport, where blocks overlap; (iii) many steps, which need the background to be small on every scale. Bałaban's papers on averaging, regular configurations and the variational problem (Commun. Math. Phys. 98, 99, 102) do all three with unspecified constants.
