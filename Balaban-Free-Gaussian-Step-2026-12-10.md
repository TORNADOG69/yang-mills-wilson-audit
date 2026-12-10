# The free Gaussian step: coarse action, recursion and fixed point

Third piece of the roadmap (Balaban-RG-Roadmap-2026-12-10.md). It says what the free field looks like after $k$ block-spin steps, and shows that it flows to a fixed point which is the coarse lattice Laplacian at long distance. The setting is free, abelian and in Feynman form, with the notation of the first two pieces. Here $N=L^k$, $a=\alpha/N^2$, $D_m$ and $v_m$ are the Bloch data, and $s(k)=\sum_m|v_m|^2/D_m$.

Check: `check_free_gaussian_step_20261210.py` (a few seconds).

## 1. One step (proved)

$$\min_\phi\Big\{a\|\Phi-Q\phi\|^2+\langle\phi,-\Delta\phi\rangle\Big\}=\langle\Phi,\Delta_a\Phi\rangle,\qquad \Delta_a=a-a^2QGQ^T,\quad G=(-\Delta+aQ^TQ)^{-1}.$$
The minimizer is $H\Phi$ with $H=aGQ^T$. So the Gaussian integral over $\phi$ with the soft constraint gives the coarse density $\exp(-\tfrac12\langle\Phi,\Delta_a\Phi\rangle)$, up to a constant.

On each Bloch fibre, Sherman–Morrison gives $v^*(D+avv^*)^{-1}v=s/(1+as)$, hence
$$\Delta_a(k)=\frac1{a^{-1}+s(k)}.$$
Equivalently, the covariance of the coarse field is $a^{-1}+Q(-\Delta)^{-1}Q^T$: the averaged massless field plus white noise. Brute force agrees in $d=1,2$ for scalar and gauge averaging (claim 1).

## 2. Many steps (proved)

Run soft steps with coefficients $b_1,\dots,b_k$, each from scale $j-1$ to scale $j$. The covariance of $\Phi_k$ is
$$Q_kCQ_k^T+\sum_{j=1}^k b_j^{-1}\,Q_{k\leftarrow j}Q_{k\leftarrow j}^T,$$
where $C=(-\Delta)^{-1}$ and $Q_{k\leftarrow j}$ is the averaging from scale $j$ to scale $k$.

- Scalar averaging has $QQ^T=I$, so the steps collapse to one step with $a_k^{-1}=\sum_jb_j^{-1}$. With $b_j\propto L^{-2j}$ this gives $a_k=\alpha_k/N^2$ with $\alpha_k$ between two fixed constants, the same shape as Dimock's recursion.
- Straight-path gauge averaging has $QQ^T\ne I$: on a fibre it is the multiplier $|v_{L^{k-j}}(k)|^2\in[(2/\pi)^4,1]$. So the noise term is a positive coarse convolution, not a multiple of the identity, and the single-$a$ form is only exact up to bounded multipliers. Bałaban's gauge averaging is built to handle this. The free bounds of pieces 1 and 2 still apply with $a$ replaced by the smallest multiplier.

Both statements are checked by brute force for two steps in $d=1,2$ (claim 2).

## 3. Uniform decay of the coarse action (proved)

From the decay theorem of piece 2, with $m$ and $\theta$ as there,
$$\big|N^2\Delta_a(y,y')-\alpha\,\delta_{yy'}\big|\le\frac{2\alpha^2}{m}\,e^{2\theta}\,e^{-\theta\|y-y'\|_\infty}$$
in coarse units, uniformly in $k$, $L$ and the volume. *Proof:* $N^2(\Delta_a-a)=-N^2a^2QGQ^T$. Conjugating by $e^{\gamma X}$ on the coarse side ($\gamma=\theta/N$) multiplies the norm of each $Q$ by at most $e^\theta$, and $\|G_\gamma\|\le2N^2/m$. $\square$ In 2D for $N=2,4$ the true kernel is about 100 times below this bound, and its row sums vanish (zero mode), as they must (claim 5).

## 4. Continuum limit and fixed point (identity proved, limit by dominated convergence, values checked)

Writing $1/D=\int_0^\infty e^{-tD}dt$ makes $s(k)$ a one-dimensional integral of a product of one-direction sums. That allows exact evaluation for large $N$. As $N\to\infty$,
$$N^{-2}s_N(k)\to s_\infty(k)=\sum_{n\in\mathbb Z^d}\frac{\prod_\nu\mathrm{sinc}^2\big(\tfrac{k_\nu+2\pi n_\nu}2\big)\cdot\mathrm{sinc}^2\big(\tfrac{k_\mu+2\pi n_\mu}2\big)}{|k+2\pi n|^2},$$
dropping the last factor for scalar averaging. The termwise limit holds, and the sum is dominated by $\prod_\nu\min(1,c/|k_\nu+2\pi n_\nu|^2)/|k+2\pi n|^2$, which is summable in $d=4$. So
$$N^2\Delta_{N}(k)\to\Delta_\infty(k)=\frac1{\alpha^{-1}+s_\infty(k)},$$
the free renormalization group fixed point in coarse units. Since $s_\infty(k)=|k|^{-2}(1+O(|k|^2))$, we get $\Delta_\infty(k)=|k|^2+O(|k|^4)$: at long distances the coarse action is the coarse Laplacian.

Numbers in $d=4$ with gauge weights, $\alpha=1$, $k=(0.5,0.2,0.9,1.3)$: $N^{-2}s_N=0.3126,\ 0.2892,\ 0.2832,\ 0.2817,\ 0.2813,\ 0.2812$ for $N=2,\dots,64$, against $0.28116$ in the limit. Along $k=(|k|,0,0,0)$, $\Delta_\infty/|k|^2=0.998,\ 0.968,\ 0.542,\ 0.151$ at $|k|=0.05,\ 0.2,\ 1,\ 2.5$ (claims 3 and 4).

## Scope

This finishes the free part of the programme (pieces P1–P3) in the abelian, Feynman-form, soft-constraint setting. All of it is classical in kind: Gawędzki–Kupiainen for scalars, and Bałaban and Dimock for the general framework. What is new here is only the explicit constants and the short proofs. The next piece, P4, moves to non-abelian backgrounds, where the operators depend on the gauge field.
