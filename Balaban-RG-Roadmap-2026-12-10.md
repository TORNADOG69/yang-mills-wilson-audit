# Roadmap: a Bałaban-style multiscale programme for this repo

The one-link branch ended with every uniform window estimate as hard as the gap (Wilson-Route-Status-Map-2026-12-10.md). The only known way to control four-dimensional lattice Yang–Mills across scales is Bałaban's renormalization group. This page lays that programme out, says what it proves and what it does not, and splits it into pieces that can each be stated and checked on their own.

Honesty line first. Bałaban's completed results give ultraviolet stability: bounds on the partition function and effective actions of the Wilson theory on a fixed torus, uniform in the lattice spacing. They do not give infinite volume, a continuum limit of correlations, or a mass gap. Even a full reproduction of his work would leave the gap open. The infrared, where the coupling grows, is where nobody has a method.

## Sources

Titles and journals below were checked by web search on 10 Dec 2026. Page numbers were not all checked.

- T. Bałaban, Regularity and decay of lattice Green's functions, Commun. Math. Phys. 89 (1983).
- T. Bałaban, Propagators and renormalization transformations for lattice gauge theories I and II, Commun. Math. Phys. 95, 96 (1984).
- T. Bałaban, Averaging operations for lattice gauge theories, Commun. Math. Phys. 98 (1985).
- T. Bałaban, Spaces of regular gauge field configurations on a lattice and gauge fixing conditions, Commun. Math. Phys. 99 (1985).
- T. Bałaban, The variational problem and background fields in renormalization group method for lattice gauge theories, Commun. Math. Phys. 102 (1985).
- T. Bałaban, Ultraviolet stability of three-dimensional lattice pure gauge field theories, Commun. Math. Phys. 102 (1985).
- T. Bałaban, Renormalization group approach to lattice gauge field theories I (small field approximation and coupling constant renormalization in four dimensions), Commun. Math. Phys. 109 (1987); II (cluster expansions), 116 (1988).
- T. Bałaban, Large field renormalization I (the basic step of the R operation) and II (localization, exponentiation, and bounds for the R operation), Commun. Math. Phys. 122 (1989).
- J. Dimock, The renormalization group according to Balaban I, II, III (scalar $\phi^4_3$ as a test bed), arXiv:1108.1335, 1212.5562, 1304.0705.
- J. Dimock, QED in $d=3$ in Bałaban's framework, arXiv:1502.02946, 1512.04373, 2009.01156.
- J. Magnen, V. Rivasseau, R. Sénéor, Construction of YM$_4$ with an infrared cutoff, Commun. Math. Phys. 155 (1993). This is a continuum, covariant-gauge route to finite-volume UV control.

## The machine, step by step

1. **Averaging.** A block-spin map $Q$ sends a fine gauge field to a coarse one by parallel transport along fixed contours and averaging over the block. It must be gauge covariant: a fine gauge transformation becomes a coarse one.
2. **Constrained minimizer.** Given coarse field $B$, the background $A=H(B)$ minimizes the Wilson action subject to $QA=B$, in a gauge fixed block by block (axial-type gauges along the contours). Its regularity and decay are where the Green's function estimates enter.
3. **Fluctuation integral.** Write the fine field as background times fluctuation. In small-field regions the fluctuation is Gaussian to leading order, with covariance built from $G=(-\Delta+aQ^TQ)^{-1}$ in a suitable gauge. That covariance must decay exponentially at the block scale, uniformly in the number of steps.
4. **Effective action.** Integrating the fluctuation yields a new action of the same form plus a renormalized coupling and a convergent, local remainder (polymer or cluster expansion). The coupling flows by the one-loop law $g_{k+1}^{-2}=g_k^{-2}-2b_0\log L+O(g_k^2)$ (the coupling grows toward coarse scales) with $b_0=11N/(48\pi^2)$ for SU($N$) in this normalization (to be fixed against the repo's convention $\tau=16/g^4$ for SU(2)).
5. **Small and large fields.** Where the field strength is large the expansion fails. Bałaban shows such regions are suppressed by $e^{-c\,p(g)/g^2}$ factors, using gauge invariance and the R operation. This is the hardest technical part of the UV problem.
6. **Iterate.** Repeat until the lattice spacing reaches the physical scale. In a fixed physical volume this terminates. In infinite volume it does not, because the coupling grows.

## How this connects to the repo

The repo works with the Kogut–Susskind Hamiltonian and its window quotient. Bałaban works with the Euclidean Wilson action. The bridge is the transfer matrix: by Osterwalder–Seiler reflection positivity, the gap of the Wilson transfer matrix is the mass gap, and the anisotropic limit gives the Kogut–Susskind Hamiltonian. A multiscale bound on the Euclidean side is therefore the natural input for a window estimate on the Hamiltonian side. The one-link branch showed that the window estimate must carry gap strength. In this language, it must come from the infrared step 6, not from steps 1–5.

## Pieces, in order

Each piece gets a note and a check script. Status is updated as pieces land.

| piece | statement | status |
|---|---|---|
| P1 | free abelian averaging: $\inf\mathrm{spec}(-\Delta|_{\ker Q})=4\sin^2(\pi/2L)$, uniform in volume and steps; Feynman and Landau corollaries; explicit decay | **proved and checked** (Balaban-Free-Block-Averaging-Coercivity-2026-12-10.md) |
| P2 | free abelian minimizer $H_k=a_kG_kQ_k^T$ and $G_k$: exponential decay uniform in $k$, explicit constants | **proved and checked** in soft-constraint Feynman form (Balaban-Free-Green-Decay-Uniform-2026-12-10.md) |
| P3 | Gaussian step: coarse action $1/(a^{-1}+s(k))$, recursion, uniform decay, fixed point $\approx$ coarse Laplacian | **proved and checked** (Balaban-Free-Gaussian-Step-2026-12-10.md); gauge averaging closes only up to bounded multipliers |
| P4 | non-abelian linearization around a small SU(2) background | **one step proved and checked** in adjoint-scalar form, block-local, any topology (Balaban-SU2-Background-Step-2026-12-10.md); 1-form Hessian, path averaging and many steps still open |
| P4b | Wilson-action Hessian near a small SU(2) background: covariant curl form plus a remainder at most (d−1)ε‖a‖², linear term at most (ε/2)Σ\|d_U a\| | **Proved and checked** ([note](Balaban-Wilson-Hessian-Small-Field-2026-12-10.md), `check_wilson_hessian_bound_20261210.py`) |
| P5 | one small-field SU(2) step at weak coupling: one-loop coupling flow and a bound on the local remainder, checked numerically against lattice perturbation theory | planned |
| P6 | large-field suppression for one step | open-ended |
| P7 | infrared: anything that produces a gap | unsolved by anyone |

P1 to P3 are free-field statements and can be proved here. P4 and P5 are where real difficulty begins. P6 is years of work in the original. P7 is the Millennium problem.
