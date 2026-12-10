# Free abelian block averaging: the exact coercivity constant

First piece of the Bałaban programme (see Balaban-RG-Roadmap-2026-12-10.md). This is the linear, abelian, free-field version of one ingredient: the fluctuation field that survives a block-spin step is massive at the block scale. Bałaban proved estimates of this type with unspecified constants. Here the constant is exact and the proof is short. Nothing here touches interactions, non-abelian fields, or the mass gap.

Check: `check_block_averaging_coercivity_20261210.py` (about 20 s, numpy only). Every numbered claim below is either proved here (marked **proved**) or checked numerically (marked **checked**).

## Setup

Fine lattice $\mathbb Z^d$ (or any periodic box $\mathbb Z^d_{NL}$), block size $L\ge2$, blocks $B(y)=\{Ly+r: r\in\{0,\dots,L-1\}^d\}$.

- Scalar averaging: $(Q_sf)(y)=L^{-d/2}\sum_{x\in B(y)}f(x)$, so $Q_sQ_s^T=I$.
- Gauge averaging of a 1-form $A_\mu$: $(QA)_\mu(y)=L^{-d/2}L^{-1}\sum_{x\in B(y)}\sum_{j=0}^{L-1}A_\mu(x+je_\mu)$, the block average of the straight line integral of length $L$. It is gauge covariant: $Q(d\lambda)=L^{-1}d_{\rm coarse}(Q_s\lambda)$, since $\sum_j(d\lambda)_\mu(x+je_\mu)=\lambda(x+Le_\mu)-\lambda(x)$.
- $-\Delta$ is the standard lattice Laplacian, acting componentwise on 1-forms.
- $c_L:=4\sin^2\!\big(\tfrac{\pi}{2L}\big)$, the first nonzero Neumann eigenvalue of a path with $L$ sites.

Bałaban's averaging uses other contours and a non-abelian parallel transport. The straight-path choice keeps the same gauge covariance and makes the Fourier structure exact.

## Bloch form (checked, claim 1)

For coarse momentum $k\in[-\pi,\pi]^d$ the fine momenta in the fibre are $p_m=(k+2\pi m)/L$, $m\in\{0,\dots,L-1\}^d$. On the fibre $-\Delta=D(k)=\mathrm{diag}\big(\sum_\nu4\sin^2(p_{m,\nu}/2)\big)$ and $Q^TQ=v v^*$ with
$$v_m=\prod_\nu g(p_{m,\nu})\cdot g(p_{m,\mu})\quad(\text{gauge}),\qquad v_m=\prod_\nu g(p_{m,\nu})\quad(\text{scalar}),\qquad g(p)=\tfrac1L\textstyle\sum_{r<L}e^{ipr}.$$
This matches brute-force diagonalization on periodic lattices in $d=2,3,4$ to $10^{-14}$.

So $D=\sum_\nu D^{(\nu)}$ and $v=\bigotimes_\nu v^{(\nu)}$ factorize over directions, with $v^{(\nu)}=g$ for $\nu\ne\mu$ and $v^{(\mu)}=g^2$.

## Lemma 1 (proved). A trigonometric sum vanishes

For $k\not\equiv\pi$ and $D_m=4\sin^2\frac{k+2\pi m}{2L}$, $m=0,\dots,L-1$:
$$S_1(k)=\sum_{m}\frac1{D_m-c_L}=0,\qquad S_2(k)=\sum_m\frac1{D_m(D_m-c_L)}=-\frac1{c_L}\sum_m\frac1{D_m}<0\ (k\ne0).$$
*Proof.* $\cos L\phi-\cos L\theta=2^{L-1}\prod_m(\cos\phi-\cos(\theta+2\pi m/L))$. Taking $\partial_\phi\log$ gives $\sum_m\frac1{\cos\phi-\cos\theta_m}=\frac{L\sin L\phi}{\sin\phi(\cos L\phi-\cos L\theta)}$. Now $D_m-c_L=2\cos\frac\pi L-2\cos\theta_m$ with $\theta_m=(k+2\pi m)/L$, so set $\phi=\pi/L$: $\sin L\phi=0$, $\sin\phi\ne0$, and $\cos L\phi-\cos k=-1-\cos k\ne0$. Hence $S_1=0$. Partial fractions give $S_2=(S_1-\sum1/D_m)/c_L$. $\square$ (Checked numerically for $L\le10$, claim 2.)

## Lemma 2 (proved). The one-direction inequality

For every $k$ and for $u=w/|w|$ with $w=g(p_m)$ (scalar) or $w=g(p_m)^2$ (gauge),
$$D+c_L\,uu^*\ \ge\ c_L\qquad\text{equivalently}\qquad D\ \ge\ c_L(I-uu^*).$$
*Proof.* By $k\to-k$ symmetry and continuity take $k\in(0,\pi)$. Then $D_0<c_L<D_m$ for $m\ge1$ (the angle $(k+2\pi m)/2L$ lies in $(\pi/2L,\pi-\pi/2L)$), and every $w_m\ne0$. The matrix $M=\mathrm{diag}(D_m-c_L)+c_Luu^*$ dominates a diagonal matrix with one negative entry, so $\lambda_2(M)>0$; hence $M\ge0$ iff $\det M\ge0$. The determinant lemma gives $\det M=\prod_m(D_m-c_L)\,\big(1+c_L\sum_m\frac{|u_m|^2}{D_m-c_L}\big)$ with $\prod<0$, so $M\ge0$ iff $\sum_m|w_m|^2\frac{D_m}{D_m-c_L}\le0$.

Since $|g(p_m)|^2=\frac{\sin^2(k/2)}{L^2\sin^2(p_m/2)}$, we get $|g|^2D_m=4\sin^2(k/2)/L^2$, independent of $m$. Scalar: the sum is $\frac{4\sin^2(k/2)}{L^2}S_1=0$. Gauge: $|g|^4D_m=\big(\frac{4\sin^2(k/2)}{L^2}\big)^2\frac1{D_m}$, so the sum is a positive multiple of $S_2<0$. $\square$ (Checked on a grid, claim 3.)

## Theorem (proved). Exact constant, every dimension, every volume

$$\inf\ \mathrm{spec}\big(-\Delta\big|_{\ker Q}\big)=c_L=4\sin^2\!\big(\tfrac{\pi}{2L}\big)$$
for scalar and gauge averaging on $\mathbb Z^d$. On a periodic box $\mathbb Z^d_{NL}$ the bound $\ge c_L$ holds for every $N$, with equality when $N$ is even.

*Proof.* Lower bound: let $P_\nu=u_\nu u_\nu^*$ act on the $\nu$-th tensor factor. For commuting projections $I-\prod_\nu P_\nu\le\sum_\nu(I-P_\nu)$. If $x\perp v$ in a fibre then $(I-\prod P_\nu)x=x$, and Lemma 2 gives $\langle x,Dx\rangle=\sum_\nu\langle x,D^{(\nu)}x\rangle\ge c_L\sum_\nu\langle x,(I-P_\nu)x\rangle\ge c_L\|x\|^2$.

Upper bound: take $k_\nu=0$ for $\nu\ne\mu$ (there $v^{(\nu)}=e_0$ and $D^{(\nu)}e_0=0$) and $k_\mu=\pi$, where $D^{(\mu)}$ has the two-dimensional eigenspace $\{D_0=D_{L-1}=c_L\}$, which contains a vector orthogonal to $u_\mu$. $\square$ (4D grid infimum equals $c_L$ to $10^{-9}$ for $L=2,3,4$, claim 4.)

## Corollaries

1. **Many steps (proved).** Composing $k$ steps at block size $L$ gives exactly the one-step operator at block size $L^k$, for both averagings (the path factors telescope: $\prod_{j<k}g_L(L^jp)=g_{L^k}(p)$). Checked by brute force in $d=1,2$ (claim 5). In coarse lattice units the coercivity constant is $L^{2k}\,4\sin^2(\pi/2L^k)$. It increases with $L^k$ from 8 (at $L^k=2$) to $\pi^2$, so it is bounded below by 8 uniformly in the number of steps and the volume.
2. **Feynman-gauge fluctuation operator (proved).** On each fibre $-\Delta+aQ^TQ=D+a|v|^2P\ge c_L(I-P)+a|v|^2P$, and $|v|^2=\sum_m|g(p_{m,\mu})|^4\in[1/L,1]$ (Cauchy–Schwarz and Parseval). So $-\Delta+aQ^TQ\ge\min(c_L,a/L)$ for gauge averaging and $\ge\min(c_L,a)$ for scalar averaging, with $\|Q\|\le1$.
3. **Landau gauge (proved, sharpness checked).** The lattice Hodge identity $\delta^*\delta+d\delta^*=-\Delta$ holds on 1-forms (checked, claim 6). So on $\ker Q\cap\ker\delta^*$, $\|dA\|^2\ge c_L\|A\|^2$. On the momentum grid the infimum is exactly $c_L$ for $L=2,3$.
4. **Explicit exponential decay (proved).** Let $M=-\Delta+aQ^TQ$ and $\lambda=\min(c_L,a/L)$. Conjugating by $e^{\gamma x_\nu}$ changes the Laplacian by at most $2\sinh\gamma$ in norm, and changes $Q$ entrywise by at most a factor $e^{\gamma R}-1$ with $R=L-1$ (gauge) or $(L-1)/2$ (scalar). With $\epsilon(\gamma)=2\sinh\gamma+a(e^{2\gamma R}-1)<\lambda$,
$$|M^{-1}(x,x')|\le\frac{e^{-\gamma\|x-x'\|_\infty}}{\lambda-\epsilon(\gamma)}.$$
For $L=2$, $a=1$ this gives $\gamma\approx0.06$. That rate is crude: on a $20\times20$ lattice the true kernel sits below the bound by a factor of 12 (claim 7).

## What this is and is not

It is a sharp, fully proved version of the free abelian block-averaging estimate that every Bałaban-type step relies on, uniform in volume and in the number of steps. It is not new in kind. Bałaban (Commun. Math. Phys. 89 (1983) 571, and the propagator papers) and, for scalars, Gawędzki–Kupiainen proved such bounds with unspecified constants. The exact value $4\sin^2(\pi/2L)$ and the tensor-product proof for gauge averaging are the only things I claim here.

It says nothing about the non-abelian minimizer, small and large field regions, the effective action, or the infrared. The next piece in the roadmap is the abelian minimizer operator $H_k$ and its decay.
