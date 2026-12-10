# Electric sum rule for the window quotient, and an exact SU(2) ladder

10 December 2026. Rotor conventions of [Wilson-Hamiltonian-Rotor-Centered-Response-2026-12-10.md](Wilson-Hamiltonian-Rotor-Centered-Response-2026-12-10.md): $H_\tau=D-\tau V$, $D=\sum_eD_e$ with $D_e=m_e(m_e+2)/2$, $V=\sum_ps_p$, $s_p=\operatorname{ReTr}U_p/2$, $G=H_\tau-E_0$, $b=\langle\Omega_\tau,D\Omega_\tau\rangle$, and for a window projection $P_E$ the quotient $\mathcal R_E(A)=\sup|\langle f,Af\rangle|/\langle f,Gf\rangle$ over nonzero $f\in\operatorname{Ran}P_E$.

## Sum rule (proved)

Let $\psi_n(\tau)$ be an analytic eigenvector branch of $H_\tau$ in the window, with excitation energy $\Delta_n=E_n-E_0$, on a finite box (any cutoff, or none: $V$ is bounded and $H_\tau$ has compact resolvent, so Kato–Rellich gives analytic branches). Then

$$\langle\psi_n,(D-b)\psi_n\rangle=\Delta_n-\tau\,\frac{d\Delta_n}{d\tau}.$$

*Proof.* $D=H_\tau+\tau V$, so $\langle\psi_n,D\psi_n\rangle-b=\Delta_n+\tau(\langle V\rangle_n-\langle V\rangle_0)$. Hellmann–Feynman gives $dE_n/d\tau=-\langle V\rangle_n$ for both branches. ∎

Hence, for every window level,

$$\mathcal R_E(D-b)\ \ge\ \Big|1-\frac{d\log\Delta_n}{d\log\tau}\Big|.$$

**Integrated form.** If $\mathcal R_E(D-b)\le C$ for all $\tau\in[\tau_1,\tau_2]$, with the lowest excitation inside the window throughout, then the gap $\Delta(\tau)$ (a minimum of analytic branches, hence Lipschitz) satisfies

$$(\tau_2/\tau_1)^{1-C}\ \le\ \Delta(\tau_2)/\Delta(\tau_1)\ \le\ (\tau_2/\tau_1)^{1+C}.$$

So a coupling-uniform bound on the centered response of the whole electric energy forces the rotor gap to change at most polynomially in $\tau$.

This is the Hamiltonian counterpart of Michael's lattice action sum rules and of the trace-anomaly mass relation. It is standard in spirit; what is new here is only its reading as a statement about the repo's window quotient. [Michael, Nucl. Phys. B280 (1987) 13, as cited in Rothe, hep-lat/9508005](https://arxiv.org/abs/hep-lat/9508005)

## What it says about the program

1. **Fixed box, weak coupling.** In a fixed finite box the rotor gap grows like a power of $\tau$. In the one-face sector of the rotor check, $\langle D-b\rangle_1/\Delta_1=1-d\log\Delta_1/d\log\tau$ is 0.929, 0.420, 0.485, 0.496 at $\tau=2,32,512,8192$ (checked numerically), tending to 1/2 because $\Delta\propto\sqrt\tau$ there. No obstruction in a fixed box.

2. **Scaling regime (heuristic input).** In a box large against the correlation length, asymptotic freedom predicts that the rotor-unit gap falls exponentially. With $\tau=16/g^4$ (the repo's $\tau=\beta^2$, $\beta=4/g^2$, which is also the Kogut–Susskind ratio in these units) and the one-loop coefficient $b_0=11/(24\pi^2)$ for SU(2), $\log\Delta=-\sqrt\tau/(8b_0)+O(\log\tau)$, so $d\log\Delta/d\log\tau=-(3\pi^2/22)\sqrt\tau+O(1)$. The sum rule then forces $\mathcal R_E(D-b)\ge1.35\sqrt\tau-O(1)$ on the lowest glueball level. This rests on assumed perturbative scaling, not on anything proved here.

3. **Consequence for smeared insertions (heuristic).** A one-glueball wave packet localized inside a physical block sees roughly the same centered diagonal value from the block sum $A_B=\sum_{e\in B}(D_e-b_e)$ as from the whole slice. So the block quotient in lattice normalization should also grow like $1/g^2$. Point 3 of [Wilson-Centered-Response-Gap-Link-2026-12-10.md](Wilson-Centered-Response-Gap-Link-2026-12-10.md) stated its target without coupling factors. The corrected target is for $g^2A_B$, the normalization in which the electric energy density has a continuum limit: its quotient should stay bounded while its visibility stays of order one. The gap lemma only uses the ratio of quotient to visibility, so the lemma is unaffected. The unnormalized per-link target $\mathcal R_E(D_e-b_e)=O((a/\ell)^3)$ should read $O(g^{-2}(a/\ell)^3)$.

4. **No-go for one shortcut (proved from the sum rule, conditional on the scaling input of point 2).** No argument can bound $\mathcal R_E$ of the full-slice electric insertion uniformly along the weak-coupling trajectory in large boxes, since that bound would make the gap decay polynomially, contradicting asymptotic freedom.

## Exact SU(2) ladder (checked numerically)

`check_electric_sum_rule_ladder_20261210.py` builds $H_\tau$ exactly on a periodic ladder of $N$ square faces ($2N$ trivalent vertices, $3N$ links) in the gauge-invariant spin-network basis, keeping spins $m_e\le M$ and the sector reached from the strong-coupling vacuum by plaquette moves. Intertwiners come from the null space of the vertex generators. The plaquette matrix is built by Clebsch–Gordan fusion on each face link. The script checks, at random link variables, that $(s_p\Psi)(U)$ equals the matrix action, that states are gauge invariant, that $s_p$ is symmetric in the normalized basis, and that $E_0=-N\tau^2/24+O(\tau^4)$ with a free face gap of 6.

Results, window $E=13$ (one- and two-face loops at these couplings):

| | N=3 | N=4 |
|---|---|---|
| one rung, τ=1 | 0.246 | 0.246 |
| one rung, τ=4 | 0.195 | 0.195 |
| block of 2, 3, 4 rungs, τ=1 | 0.490, 0.490 | 0.490, 0.492, 0.531 |
| block of 2, 3, 4 rungs, τ=4 | 0.377, 0.379 | 0.378, 0.383, 0.407 |
| all links, τ=1 / τ=4 | 1.073 / 1.167 | 1.099 / 1.139 |

Cutoffs $M=3$ and $M=4$ agree to $10^{-3}$ on $N=3$. So at strong to intermediate coupling the single-link quotient does not change from three to four faces, and block quotients saturate near twice the one-rung value, the footprint of one face excitation (two rungs). The triangle inequality $\mathcal R_E(A_B)\le n_B\max_e\mathcal R_E(A_e)$ overestimates by about $n_B/2$. This saturation is a small-size fact: four faces hold at most two disjoint faces, too few for the coherent $\sqrt M$ channel of open PR #1. See [the matched block energy note](Wilson-Matched-Block-Energy-Ladder-2026-12-10.md). The sum rule holds on the lowest level to $10^{-6}$ against finite-difference derivatives at $\tau=0.5,2,6$.

This ladder is quasi-one-dimensional and far from the scaling regime. It cannot test the $(a/\ell)^3$ question or the $\sqrt\tau$ growth of point 2, and nothing here is evidence about four dimensions.

## What remains

The sum rule shows the window quotient of the whole electric energy is a spectral quantity, the logarithmic derivative of the gap. Uniform bounds must therefore be sought for coupling-normalized block insertions, and they are as strong as the gap itself by the earlier lemma. A rigorous multiscale argument would have to control $\mathcal R_E(g^2A_B)$ and its visibility across scales. Balaban's renormalization group is the only existing machinery of that strength, and it does not reach a mass gap. No positive four-dimensional mass gap follows from anything here.

Run `python3 check_electric_sum_rule_ladder_20261210.py` (NumPy and SciPy, about two minutes).
