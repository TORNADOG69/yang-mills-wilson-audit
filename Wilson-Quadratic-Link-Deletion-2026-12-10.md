# A quadratic local error in the finite Wilson transfer comparison

10 December 2026. Analytic estimate, uniform in spatial volume and with no spin truncation in the stated anisotropic regime. This is not a mass-gap bound.

## Statement

Use the conventions of the [finite-transfer deletion note](Wilson-Finite-Transfer-Link-Deletion-2026-12-10.md). Thus $T=A/\kappa$, $A=MKM$, $M=e^{\gamma V/2}$, $\kappa=\|A\|$, $L=\beta(I-T)$, and $D=\beta^2\partial_e T$, where the derivative varies the temporal coupling on one link only. Put $w=r_e|\gamma|$, with $r_e\le4$ for the cubic geometry in question; assume that each incident face uses the link once. Define

$$q_1=I_2(\beta)/I_1(\beta),\qquad g=\tfrac12(1-q_1),\qquad a=g-(1-e^{-w}),\qquad h=e^w-1.$$

If $a>0$, put $b_2=\beta e^w h^2/a$. Then in full operator order, and hence on the gauge-invariant space,

$$-8b_2 I\le D\le8L+8b_2 I.$$

In the scaling $\gamma=\tau/\beta$, this replaces the previous additive $O(|\tau|)$ by $O(\tau^2)$ at the cost of changing the energy coefficient from 4 to 8. Indeed, $\beta g\to3/4$ and

$$b_2 \longrightarrow \frac{r_e^2\tau^2}{3/4-r_e|\tau|}\qquad (r_e|\tau|<3/4).$$

The bound $O(\tau^2)$ is uniform for $\beta\ge2$ and all sufficiently small $|\tau|$: $c_*:=\inf_{\beta\ge2}\beta g>0$ by continuity, strict $q_1<1$ and the large-$\beta$ limit, so $\beta a\ge c_*/2$ for $r_e|\tau|\le c_*/2$. Equivalently $b_2\le 2r_e^2\tau^2 e^{3r_e|\tau|/2}/c_*$. These constants depend neither on volume nor on the number of spin sectors.

## Proof

Write $V_e$ for the sum of the incident half-traces, $M_e=e^{\gamma V_e/2}$, and $A=M_e A_0 M_e$ with $A_0=K_e\otimes A_{\mathrm{rest}}$ and $\kappa_0=\|A_{\mathrm{rest}}\|$. Let $P$ average the link $e$ with respect to Haar measure and $Q=I-P$. The previous note proves $\kappa\ge\kappa_0$ by Jensen applied to the positive deleted two-slice vacuum measure. In particular, its marginals are independent of link $e$ and integrate $V_e$ to zero. This is not an operator-order comparison of $A$ and $A_0$.

By the all-spin scalar bound used there, $0\le\beta\partial_e A_0\le4(\kappa_0 I-A_0)$. Therefore the block-diagonal operator $C=(A_0+\beta\partial_e A_0/8)/\kappa_0$ obeys $C\le (I+A_0/\kappa_0)/2\le P+(1-g)Q$. Here $A_0/\kappa_0\le P+q_1 Q$, using the decreasing positive Bessel ratios $I_{m+1}(\beta)/I_1(\beta)$ for $m\ge1$ (integer-order Turán inequality, and $I_1<I_0$). This bound involves the one-link free eigenvalue, not the gap of the full spatial transfer.

The incident sum has $PV_eP=0$, from the Haar mean of a single fundamental matrix entry. Scalar $e^x\ge1+x$ thus gives $P M_e^{-2}P\ge P$. Also $M_e^{-2}\ge e^{-w}I$ and $\|M_e^{-2}-I\|\le h$. For $F=M_e^{-2}-C$ this gives $PFP\ge0$, $QFQ\ge aQ$ and $\|PFQ\|\le h$. On any vector $f$,

$$\langle f,F f\rangle\ge a\|Qf\|^2-2h\|Pf\|\|Qf\|\ge -(h^2/a)\|Pf\|^2.$$

It follows that $C\le M_e^{-2}+(h^2/a)I\le(1+e^w h^2/a)M_e^{-2}$. Conjugating by $M_e$, using $\kappa_0/\kappa\le1$, and multiplying by $\beta$ gives $0\le B\le 8(L+b_2 I)$ for $B=\beta^2(\partial_e A)/\kappa$. For the global unit Perron vector $\Omega$, $D=B-cT$ with $c=\langle\Omega,B\Omega\rangle\in[0,8b_2]$. Use $L\Omega=0$ and $0\le T\le I$ to get the stated bounds. The global Perron vector is gauge invariant by uniqueness and positivity. The proof never requires a spin cutoff or a low-energy spectral gap.

## Scope and next estimate

This controls the additive cost of one marked link. It does not replace that cost by a vacuum-centered relative bound, and even the hypothesis $a>0$ fails along $\gamma=\beta\to\infty$. A next target is a physical-space conditional replacement for the free $P/Q$ comparison that gives a vacuum-subtracted local bound in the isotropic scaling; the periodic-state and continuum bridge also remain open. No numerical check or continuum proof is claimed here.
