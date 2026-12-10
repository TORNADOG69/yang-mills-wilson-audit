# A parity-refined quadratic deletion bound for the Wilson rotor

10 December 2026. This is an analytic estimate for the anisotropic Hamiltonian limit at fixed spatial lattice spacing. It sharpens Section 3 of [the centered rotor response](Wilson-Hamiltonian-Rotor-Centered-Response-2026-12-10.md), not the isotropic Wilson-lattice estimate. No spin cutoff or numerical comparison is used.

Use the same periodic spatial grid (sides at least five), normalized Haar measure, and rotor $H=D-\tau\sum_p s_p$, with $s_p$ the real half-trace and $D_e$ the unit-three-sphere Laplacian with nonnegative sign divided by two. Below, all decompositions are in the full product space, and the resulting forms restrict to the physical and neutral spaces. Write $H=D_e+H_{\rm rest}+W$, where $W=-\tau\sum_{p\ni e}s_p$ is exactly the four incident terms. Let $G=H-E_0$, where $E_0$ is the full ground energy (also the physical neutral ground energy, by positivity and uniqueness as in the earlier note). Write $R=H_{\rm rest}-E_0$. The trial state independent of $e$ with a rest ground state has expectation $\inf\sigma(H_{\rm rest})$, because the Haar mean of $W$ is zero. Thus $R\ge 0$.

## Keep both parity sectors of the deleted link

Let $P$ be Haar projection on the trivial link spin. Split $I-P=Q_o+Q_b$ into odd parity under $U_e\mapsto -U_e$ and even nontrivial parity. The corresponding minimum eigenvalues of $D_e$ are $\delta_o=3/2$ and $\delta_b=4$, from $m(m+2)/2$ at $m=1,2$. Each incident plaquette contains $e$ exactly once. Thus multiplication by $W$ changes parity and the only nonzero blocks connect $Q_o$ to $P$ or $Q_b$. Set $w=4|\tau|$, $v=w/2$ and $\eta=w/\sqrt{\delta_o\delta_b}$. Then $\|W\|\le w$ and $\|Q_o W P\|\le v$. For the second bound, with other variables fixed, each real half-trace is a linear functional of the unit quaternion for $U_e$, with coefficient a unit vector (including for inverse orientation). Their sum times $-\tau$ has coefficient of norm at most $w$. The probability Haar second moment of this functional is one quarter of its coefficient norm squared, by rotational invariance and $\sum_{i=1}^4 u_i^2=1$. Integrating the other variables gives the block bound. In fact $W P$ lands in fundamental spin, but the odd-sector statement suffices.

## Quadratic error in the energy form

Fix $0<\nu<1$ and set $s=1-\nu$. For a form-domain vector $f$, set $p=\|Pf\|$, $x=\|D_e^{1/2}Q_of\|$, $y=\|D_e^{1/2}Q_bf\|$ and $t=v/\sqrt{\delta_o}$. The two nonzero cross terms are bounded by $2tpx$ and $2\eta xy$. Therefore

$$
\langle f,(G-\nu D_e)f\rangle \ge s(x^2+y^2)-2\eta xy-2tpx.
$$

The first two terms on the right are $s(y-\eta x/s)^2+(s-\eta^2/s)x^2$. If $s>\eta$, completing the second square gives

$$
G-\nu D_e\ge-\epsilon_\nu P,\qquad
\epsilon_\nu=\frac{v^2}{\delta_o(s-\eta^2/s)}.
$$

The displayed inequality holds on the quadratic form domain. In particular one can replace $P$ by $I$ on its right before restricting to the physical space. For every fixed $\nu<1$ this has an error of order $\tau^2$ with a box-independent constant, and the denominator loses only a quadratic term because the odd block has no diagonal spatial interaction.

## Separate vacuum bound

Use the same $p,x,y$ for the normalized ground state $\Omega$. Test $G\Omega=0$ against its odd and nontrivial even components. Since $R$ commutes with those projections and is positive, the two tests give $x^2\le tpx+\eta xy$ and $y^2\le\eta xy$. Consequently $y\le\eta x$ and, if $\eta<1$, $x\le tp/(1-\eta^2)$; the zero-component cases also satisfy these bounds. Hence

$$
0\le b_e=\langle\Omega,D_e\Omega\rangle=x^2+y^2
\le B=\frac{v^2}{\delta_o}\frac{1+\eta^2}{(1-\eta^2)^2}.
$$

This is an upper bound, not an evaluation of the fixed-box coefficient $1/24$ in the earlier note. On any excited spectral subspace with a positive rotor gap $g$, combining the two signs gives an absolute centered form quotient bounded by

$$
\max\left\{\nu^{-1}(1+\epsilon_\nu/g), B/g\right\}.
$$

Do not infer a gap from this quotient: the last line uses one as input, while the two quadratic additive estimates above do not. At $\tau=0$ both errors vanish and one can take $\nu$ up to one; in a single active plaquette the same proof replaces $w$ by $|\tau|$, since the Haar block then has norm $|\tau|/2$. Neither check requires a Taylor remainder uniform in box size.

## What this leaves open

The estimate only controls the small anisotropic rotor regime $\gamma=\tau/\beta$. The odd/even argument uses the *bare* one-link rotor gap and fails once the incident interaction is comparable to it. The isotropic trajectory $\gamma=\beta$ sends $\tau$ to infinity; this estimate and the [finite-transfer deletion bound](Wilson-Quadratic-Link-Deletion-2026-12-10.md) do not cover it. The next missing comparison is a centered local form estimate on low **physical** energies at isotropic coupling, uniform during UV refinement, with a separate controlled passage through periodic traces to the selected continuum state.
