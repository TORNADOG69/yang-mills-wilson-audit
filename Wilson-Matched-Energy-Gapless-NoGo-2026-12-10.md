# The matched block energy bound fails in a gapless theory

10 December 2026. Follows [Wilson-Matched-Block-Energy-Ladder-2026-12-10.md](Wilson-Matched-Block-Energy-Ladder-2026-12-10.md) and the window lemma of [Wilson-Centered-Response-Gap-Link-2026-12-10.md](Wilson-Centered-Response-Gap-Link-2026-12-10.md): for a unit $f_0\in\operatorname{Ran}P_E$ with $\varepsilon=\langle f_0,Gf_0\rangle$,

$$\mathcal R_E(A)\ \ge\ \frac{\|P_EAf_0\|}{2\sqrt{E\varepsilon}}.$$

## Question

Open PR #1 proposes the matched block energy $H_B$ (kinetic plus magnetic terms wholly inside a block) and names a signed boundary estimate, uniform in volume, as the missing step. On the exact SU(2) ladder that estimate holds with room to spare. Could it be a local estimate that holds without any gap, and so be an easier intermediate step than the gap itself?

## Answer: no (proved, with a numerically evaluated constant)

Take the free lattice scalar $H=\sum_x\pi_x^2/2+\sum_{\langle xy\rangle}(\phi_x-\phi_y)^2/2+m^2\sum_x\phi_x^2/2$ on an antiperiodic chain or cube of side $L$. Let $H_B$ be the same sum restricted to the sites of a fixed block and the bonds with both ends in it, normal ordered. Normal ordering is vacuum centering here. Let $f_0=a^\dagger_{k_0}\Omega$ be the softest one-particle state, so $\varepsilon=\omega_{k_0}$.

The pair-creation part of $H_B$ maps $f_0$ to three-particle states $a^\dagger_pa^\dagger_qa^\dagger_{k_0}\Omega$. Keeping only $p,q\ne k_0$ with $\omega_p+\omega_q+\omega_{k_0}\le E$ gives an orthogonal piece of $P_EH_Bf_0$, so

$$\|P_EH_Bf_0\|^2\ \ge\ 2\sum_{p,q}|C_{pq}|^2,\qquad C_{pq}=\sum_{\text{terms}}\alpha\,\bar c_p\bar c_q ,$$

where each block term $\alpha X^2$ has $X=\sum_k(c_ka_k+\bar c_ka_k^\dagger)$. Since $c_k=O(L^{-d/2})$ and there are $O(L^d)$ modes on each side, the sum is a Riemann sum. It tends to $2\iint|c(p,q)|^2\mathbf 1\{\omega_p+\omega_q\le E\}\,dp\,dq/(2\pi)^{2d}$, which is positive because $c(p,q)$ is a nonzero trigonometric polynomial times powers of $\omega$. So visibility tends to a positive constant $v_\infty$.

- **Massless** ($m=0$): $\varepsilon=\omega_{k_0}\sim\pi\sqrt d/L$, so $\mathcal R_E(H_B)\ge v_\infty\sqrt L/(2\sqrt{\pi\sqrt d\,E})\,(1+o(1))\to\infty$ for every fixed block and window.
- **Massive** with $E<3m$: there are no three-particle states in the window and this channel is absent. The exact Fock-space quotient stays near 0.79 for $L=16$ to 64 (chain, 4-site block, $m=0.5$, $E=1.2$).

The numbers below are evaluated with `check_matched_energy_free_field_20261210.py`.

| | L | visibility | lemma lower bound on $\mathcal R_E(H_B)$ |
|---|---|---|---|
| chain, 4-site block, m=0, E=1.2 | 64, 256, 1024, 4096, 16384 | 0.094, 0.101, 0.102, 0.102, 0.102 | 0.19, 0.42, 0.84, 1.68, 3.36 |
| cube, 2×2×2 block, m=0, E=1.6 | 16, 32, 48, 64, 80 | 0.009, 0.017, 0.020, 0.022, 0.023 | 0.006, 0.017, 0.024, 0.029, 0.034 |

In three dimensions the prefactor is small (about $0.004\sqrt L$ at these sizes), but the growth is unbounded. On the chain the exact window quotient, from full Fock diagonalization, is 0.72, 0.80, 0.80, 0.83, 0.87 at $L=16,24,32,48,64$, above the lemma bound as it must be. The kinetic-only block insertion behaves the same way (scratch run, not in the check).

## What this means for the program

A volume-uniform bound on $\mathcal R_E(H_B)$ for a fixed block and window fails in the simplest gapless theory, through a soft particle plus a hard pair created inside the block. So no argument that would apply equally to the massless free field can prove it. In a gapped theory the same channel is harmless, which matches the ladder. Together with the earlier lemma this closes the loop: the kinetic block insertion fails outright (PR #1), and the matched block insertion's uniform bound is itself gap-strength. None of the intermediate uniform window estimates studied in this branch is weaker than the mass gap in a usable way. A proof has to produce mass generation directly. Bałaban-type multiscale analysis aims at that, and no existing version reaches it.

Run `python3 check_matched_energy_free_field_20261210.py` (NumPy and SciPy, a few seconds).
