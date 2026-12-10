# Route status map, 10 Dec 2026

No mass gap is proved in this repository. This page lists every route tried on the branch `one-link-checks-20261210` and says where each one stops. Each line names the note and check that carry the claim.

## Proved

- **Window lemma.** $\mathcal R_E(A)\ge\|P_EAf_0\|/(2\sqrt{E\varepsilon})$. A volume-uniform one-link response bound is therefore as strong as a gap. (Wilson-Centered-Response-Gap-Link-2026-12-10.md, check_centered_response_gap_20261210.py)
- **Electric sum rule.** $\langle\psi_n,(D-b)\psi_n\rangle=\Delta_n-\tau\,d\Delta_n/d\tau$, so $\mathcal R_E(D-b)\ge|1-d\log\Delta_n/d\log\tau|$, with an integrated two-sided form. (Wilson-Electric-Sum-Rule-Ladder-2026-12-10.md, check_electric_sum_rule_ladder_20261210.py)
- **Gapless no-go for the matched block energy.** In the massless free lattice scalar the matched block quotient grows like $\sqrt L$ at fixed block and window. (Wilson-Matched-Energy-Gapless-NoGo-2026-12-10.md, check_matched_energy_free_field_20261210.py)

## Routes and where they stop

| route | status | reason |
|---|---|---|
| per-link response bound plus triangle inequality | dead | per-link bound summed over a block loses the volume factor the gap needs |
| uniform one-link response bound | equivalent to the gap | window lemma |
| coupling-normalized kinetic block insertion | dead | PR #1: the block average decays only like $M^{-1/2}$ |
| matched block energy $H_B=D_B-\tau V_B$, uniform bound | equivalent to the gap | gapless no-go (fails without a gap); cut bound gives it from a gap |
| matched block energy at strong coupling | nothing new | follows from the strong-coupling gap through the cut bound (remark, not checked for the rotor setting) |
| electric sum rule in the scaling regime | conditional only | gives $\mathcal R\gtrsim(3\pi^2/22)\sqrt\tau$ if the gap scales as asymptotic freedom predicts; a lower bound, so no gap |

Heuristic, from the exact SU(2) ladder (numerical, small sizes): the matched quotient stays within 4% of 1 for 3 to 4 faces at $\tau\le8$. Four faces are too few to see the $\sqrt M$ kinetic channel, so this says nothing about large blocks.

## What is left

Every uniform window estimate on this branch is at least as strong as the gap. A proof would have to produce mass generation directly, for example along Bałaban's renormalization group programme. None of that is attempted here.
