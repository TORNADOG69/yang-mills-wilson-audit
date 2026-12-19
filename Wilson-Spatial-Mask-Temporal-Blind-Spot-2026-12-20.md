# Alternating Wilson masks leave temporal holonomies untouched

This note follows #230. It records an obstruction to composing spatial-only screening masks. It does not establish physical shear decay or a mass gap.

## Spatial coverage is not coverage of the shear signal

On a compatible even periodic mesh, the three-orientation mask keeps, in each orientation, three of the four even base residues modulo two. Two distinct even translations omit different residues and together cover all even bases. Two distinct odd translations do the same for odd bases. Thus four translates cover every spatial link before buffer walls. This is a counting statement, not an estimate on the shear. All four masks still freeze every temporal link.

Let $\mathcal T$ be the sigma-field of temporal links under the original finite periodic Wilson measure. Each mask projection conditions on a complement containing $\mathcal T$, so all temporal-only observables are fixed by every mask. Gauge-invariant examples include squared traced temporal holonomies. Differences of squared traces at reflected sites can even be odd under spatial reflection.

## What the signed filter cancels

Let $S$ be a gauge-invariant source and $Q=\sum_j c_j\tau_j S$ a time-translation filter with $\sum_j c_j=0$. Write $P_T=\mathbb E[\cdot\mid\mathcal T]$. Gauge invariance makes $P_T S$ a gauge-invariant function of the temporal links. Their gauge graph is a disjoint union of circles. Fixing all but one link per circle leaves its holonomy up to conjugation. Time translation cyclically permutes the ordered factors and so preserves those conjugacy classes. Thus $P_T\tau_j S=P_TS$ and $P_TQ=0$.

A fixed time-slice projection $P_C$ need not preserve this orthogonality. For a strictly positive stationary example, let $H$ be a uniform sign. Conditional on $H$, take independent signs $X_t$ with mean $\rho H$, where $0<\rho<1$. For $Q=X_0-X_1$ and cut data $X_0$, the raw common-data projection vanishes, but

$$
P_C Q=(1-\rho^2)X_0,\qquad \mathbb E[P_CQ\mid H]=\rho(1-\rho^2)H.
$$

This rules out the inference for general conditional projections; it does not identify the actual Wilson shear with the example.

The raw cancellation nonetheless gives an exact bound. If $h=P_CQ$ and $A=\|h\|_2^2$, then $A=\langle Q,(I-P_T)h\rangle$, so by Cauchy–Schwarz,

$$
\mathbb E\operatorname{Var}(h\mid\mathcal T)\ge A^2/\|Q\|_2^2
$$

for nonzero $Q$. This gives a fixed fractional bound only if the cut signal is comparable to the raw norm.

## Open step

Updating at least one temporal link per spatial site makes the common frozen temporal graph a forest. Gauge-invariant functions of these forest links alone are constant. That removes the exact temporal-only obstruction when no spatial links are frozen in common. It does not establish a uniform variance loss for the marked Wilson shear or compare auxiliary redraws with physical transfer. Both estimates remain open.
