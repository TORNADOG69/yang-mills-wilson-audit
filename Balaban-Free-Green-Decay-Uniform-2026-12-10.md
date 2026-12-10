# Free block Green's function: decay uniform in the number of steps

Second piece of the roadmap (Balaban-RG-Roadmap-2026-12-10.md). After $k$ soft block-spin steps of size $L$, the free field is described by
$$G_k=(-\Delta+a_kQ_k^TQ_k)^{-1},\qquad H_k=a_kG_kQ_k^T,$$
where $Q_k$ is the $k$-fold averaging and $H_k\Phi$ is the fine field that minimizes $\langle\phi,-\Delta\phi\rangle+a_k\|\Phi-Q_k\phi\|^2$. This is the soft-constraint form in Dimock's account of Bałaban's method. Everything here is free, abelian, and in Feynman form. Componentwise it covers the 1-form case with straight-path gauge averaging.

The point is uniformity: the kernels must decay at the coarse scale with a rate that does not shrink as $k$ grows. Bałaban proved this with unspecified constants. This note gives a short proof with explicit ones.

Check: `check_block_green_decay_20261210.py` (about 20 s, numpy and scipy).

## Setting

By the composition corollary of Balaban-Free-Block-Averaging-Coercivity-2026-12-10.md, $Q_k$ is the one-step averaging at block size $N=L^k$. So it is enough to fix any $N\ge2$. In fine lattice units the natural scaling is $a=\alpha/N^2$ with $\alpha$ of order one (Dimock's recursion keeps $\alpha$ between $a(1-L^{-2})$ and $a$). Distances are measured in coarse units, $\|x-x'\|_\infty/N$. $X_y$ is the centre of the support of the $y$-th averaging row: the support has half-width $R=N-1$ along the path direction and $(N-1)/2$ across it.

## Theorem (proved)

Let $d\ge1$, $N\ge2$, $\alpha>0$, $a=\alpha/N^2$, on $\mathbb Z^d$. Put $m=\min(8,\alpha(2/\pi)^4)$ for gauge averaging, $m=\min(8,\alpha)$ for scalar averaging. If $\theta>0$ satisfies
$$\theta^2\cosh\theta+\alpha\big[2(\cosh\theta-1)+(e^\theta-1)^2\big]\le m/2,$$
then for all $x,x'$ and coarse $y$
$$|G(x,x')|\le\frac{2N^2}{m}\,e^{-\theta\|x-x'\|_\infty/N},\qquad |H(x,y)|\le\frac{2\alpha e^{\theta}}{m}\,e^{-\theta\|x-X_y\|_\infty/N}.$$
None of the constants depends on $k$, $L$ or the volume. For $\alpha=1$ one can take $\theta=0.1607$. On a periodic box the same bounds hold for the periodized kernels, summed over images.

### Proof

*Spectral floor.* From the coercivity note, $-\Delta+aQ^TQ\ge\min(c_N,\,a|v|^2_{\min})$ on every Bloch fibre. Here $N^2c_N=4N^2\sin^2(\pi/2N)$ increases in $N$ and equals 8 at $N=2$. For gauge averaging $|v(k)|^2=\sum_m|g_N(p_m)|^4\ge|g_N(k/N)|^4$, and $|g_N(k/N)|^2=\frac{\sin^2(k/2)}{N^2\sin^2(k/2N)}\ge\frac{\sin^2(k/2)}{(k/2)^2}\ge(2/\pi)^2$ for $|k|\le\pi$. For scalar averaging $|v|^2=1$. So $-\Delta+aQ^TQ\ge m/N^2=:\lambda$.

*Second-order Combes–Thomas.* Fix a direction $\nu$, set $\gamma=\theta/N$ and $M_\gamma=e^{\gamma x_\nu}Me^{-\gamma x_\nu}$. Both pieces of $M$ are real symmetric, and only the even part of the conjugation survives in the Hermitian part.
- Laplacian: the $\nu$-hops become $-e^{\mp\gamma}$, so the Hermitian part changes by $-(\cosh\gamma-1)(T_\nu+T_\nu^{-1})$, norm at most $2(\cosh\gamma-1)\le\gamma^2\cosh\gamma\le\theta^2\cosh\theta/N^2$.
- Averaging: $e^{\gamma x}Q^TQe^{-\gamma x}=\tilde Q_-^T\tilde Q_+$, where $\tilde Q_\pm$ has entries $Q(y,x)e^{\mp t}$ with $t=\gamma(x_\nu-X_{y,\nu})$ and $|t|\le\theta$. Write $\tilde Q_\pm=Q+E_2\mp E_1$, with $E_2$ having entries $Q(\cosh t-1)$ and $E_1$ having entries $Q\sinh t$. Then $\langle\tilde Q_-f,\tilde Q_+f\rangle-\|Qf\|^2=(\langle E_1f,Qf\rangle-\overline{\langle E_1f,Qf\rangle})+2\,\mathrm{Re}\langle E_2f,Qf\rangle+\langle\tilde Q_- f-Qf,\tilde Q_+f-Qf\rangle$. The bracket is purely imaginary. Entrywise domination by $Q$ (with $\|Q\|\le1$) bounds the real part of the rest by $[2(\cosh\theta-1)+(e^\theta-1)^2]\|f\|^2$.

Hence $\mathrm{Re}\langle f,M_\gamma f\rangle\ge(\lambda-\eta)\|f\|^2$ with $\eta\le N^{-2}\{\theta^2\cosh\theta+\alpha[2(\cosh\theta-1)+(e^\theta-1)^2]\}\le\lambda/2$. The same holds for $M_\gamma^*=M_{-\gamma}$, so $\|M_\gamma^{-1}\|\le2/\lambda=2N^2/m$. Then $|G(x,x')|=|\langle\delta_x,e^{-\gamma x_\nu}M_\gamma^{-1}e^{\gamma x_\nu}\delta_{x'}\rangle|\le e^{-\gamma(x_\nu-x'_\nu)}\,2N^2/m$. Choosing $\nu$ and the sign to realize $\|x-x'\|_\infty$ gives the bound. For $H=aGQ^T$, conjugate $Q^T$ by $e^{\gamma x}$ on the fine side and $e^{\gamma X}$ on the coarse side. Its norm grows by at most $e^\theta$, which gives the second bound. $\square$

## Checks

1. $\min_k\sum_m|g_N|^4$ is $0.5,\ 0.375,\ 0.344,\ 0.336,\ 0.3333$ for $N=2,4,8,16,256$, always above $(2/\pi)^4=0.164$. The limit looks like $1/3$.
2. 4D Bloch scans for $N=2,4,8,16$ and $\alpha=0.5,1,4$: $N^2\lambda_{\min}=\alpha$ in every case (the constant mode), above the proved floor $\min(8,0.164\alpha)$. The floor is loose by a factor $1/(2/\pi)^4\approx6$. The true infimum is attained at $k=0$, where $|v|^2=1$.
3. On explicit 2D matrices, the Hermitian part of $M_\gamma-M$ has norm $2.2\times10^{-2}$ ($N=2$) and $5.6\times10^{-3}$ ($N=4$), under the proved $\eta$.
4. In 2D, $N=2,4,8$, $\alpha=1$: the proved bounds hold with room to spare (ratios below 0.01). The fitted decay rates are $1.30,\ 1.52,\ 1.64$ per coarse spacing, roughly ten times the proved $\theta=0.16$, and rising toward a continuum value. That is numerical evidence that the uniform rate is real and the proof is only crude in its constant.

## Scope

This is the abelian, Feynman-form, soft-constraint version. Bałaban's gauge theory uses hard constraints in axial-type gauges, contour averaging with parallel transport, and non-abelian backgrounds. Extending to those is pieces P3–P4 of the roadmap. Nothing here bears on the mass gap.
