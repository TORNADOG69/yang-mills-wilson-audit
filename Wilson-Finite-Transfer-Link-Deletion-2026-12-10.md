# Finite-transfer single-link deletion bound

10 December 2026. This gives an analytic, volume-uniform additive form bound for the vacuum-centered temporal derivative before the fixed-box Hamiltonian limit. It complements the [rotor deletion bound](Wilson-Hamiltonian-Rotor-Centered-Response-2026-12-10.md). It is not a mass-gap bound.

## Statement

Use the normalized SU(2) Wilson transfer $T=A/\kappa$, $A=MKM$, $M=\exp(\gamma V/2)$, where $K$ is the product of normalized temporal link convolutions at common coupling $\beta\ge2$, $\kappa=\|A\|$ is the global Perron eigenvalue, and $V$ is the sum of spatial plaquette half-traces. Differentiate the temporal coupling on link $e$ only; hold the spatial coupling fixed. Let $L=\beta(I-T)$, $D=\beta^2\partial_e T$, and $r_e$ count spatial plaquettes containing $e$ (four on the cubic lattices considered here). Assume each such plaquette uses $e$ exactly once. Define $b=\beta(\exp(r_e|\gamma|)-1)$. Then

$$-4bI\le D\le4L+4bI.$$

For $\gamma=\tau/\beta$, the additive constant satisfies $b\le r_e|\tau|\exp(r_e|\tau|/2)$ for all $\beta\ge2$, with $b\to r_e|\tau|$. The bound uses no spin cutoff or gap assumption. It holds on the full link space and restricts to the physical space and reducing symmetry sectors with the same global normalizer.

## Proof

**1. Delete the spatial plaquettes incident to the marked link.** On the full Haar product let $V_e$ be the sum of their half-traces and $M_e=\exp(\gamma V_e/2)$. Write $M=M_e M_0$. The deleted transfer $A_0=M_0KM_0=K_e\otimes A_{\rm rest}$ has top eigenvalue $\kappa_0=\|A_{\rm rest}\|$ and a positive unit top vector $\phi_0$ independent of link $e$. The probability measure with density $\kappa_0^{-1}\phi_0(U) A_0(U,U')\phi_0(U')$ relative to two product Haar measures has both marginals $\phi_0^2$ times Haar, by the eigenvector equation. Each marginal gives $V_e$ mean zero, since integrating the fundamental factor in link $e$ gives zero in each incident face. Jensen's inequality gives

$$\frac{\kappa}{\kappa_0}\ge\frac{\langle\phi_0,A\phi_0\rangle}{\kappa_0}=\mathbb E\exp\!\left[\frac{\gamma}{2}(V_e(U)+V_e(U'))\right]\ge1.$$

This step uses nonnegativity of the kernel, not an operator-order assertion that $A\ge A_0$. Simplicity and gauge symmetry of the positive ground state make the global Perron scalar the physical one.

**2. Compare the uncentered derivative in operator order.** Use the [all-spin logarithmic link bound](Wilson-Pointwise-Transfer-Entropy-2026-12-09.md) also used in the rotor note: $0\le\beta d_m\le4(-\log q_m)$, with $q_m=I_{m+1}(\beta)/I_1(\beta)$ and $d_m=\partial_\beta\log q_m$. If $s\in[0,1]$ is a spectral value of $A_{\rm rest}/\kappa_0$, put $t=q_ms$. Then

$$0\le\beta^2t d_m\le4\beta(-t\log t)\le4\beta(1-t),$$

where the middle bound uses $t\le q_m$ and extends at $t=0$. Tensor-product spectral calculus gives $0\le\beta^2\partial_e A_0\le4\beta(\kappa_0 I-A_0)$. Congruence by $M_e$ and division by $\kappa$ give, for $B=\beta^2(\partial_e A)/\kappa$,

$$0\le B\le4\beta[(\kappa_0/\kappa)M_e^2-T]\le4(L+bI),$$

using $|V_e|\le r_e$ and step 1.

**3. Differentiate the Perron normalizer.** For the unit global vacuum $\Omega$, simple-eigenvalue differentiation gives $D=B-cT$ with $c=\langle\Omega,B\Omega\rangle$. Thus $0\le c\le4b$ by $L\Omega=0$. Since $0\le T\le I$, this gives both inequalities. At $\gamma=0$, $b=c=0$ and the comparison reduces to the free multiplier inequality. The result is analytic; no numerical or spin-truncation check is used.

## What remains

On a vacuum-orthogonal subspace with a separate lower bound $L\ge gI$, $g>0$, this would give $|\langle f,Df\rangle|\le4(1+b/g)\langle f,Lf\rangle$. The proof does not produce $g$; invoking an assumed uniform gap to absorb the additive term cannot establish that gap. At $\gamma=\beta$, the exponential bound for $b$ is unusable. The next step is a localized, vacuum-subtracted estimate replacing the worst-case incident-plaquette factor in step 2 on low-energy states, followed by the separate periodic-state and physical continuum bridge. No positive continuum SU(2) gap follows.
