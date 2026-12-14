# Combined large-field / good-region gas under one KP condition (G2), 2026-12-14

Stacked on #123 (research/fiber-analytic-gluing-20261214). Checker: `python3 check_fiber_combined_gas_kp_20261214.py` (about 1 s, 8 PASS).

Labels: **Proved** = full argument here or in the cited PR. **Proved (sketch)** = standard argument written as a sketch, not line by line. **Checked** = numerical. **Guess** = conjecture.

## 0. Setting

#123 Theorem G writes the one-step fiber partition function exactly as
Z = sum_X w(X) Z_good(X; frozen data),
where X ranges over true large-field sets (some link with |b| > rho_c, b = sqrt(beta) a), each surrounded by a width-1 corridor, and Z_good is an analytic polymer gas (#91, with #123's strip cutoff) on the complement with frozen corridor data and frozen indicator insertions. #123 proved KP for Z_good alone (beta >= 10^34.15 at rho = 119.2, decay 0.009 per block, polymer sum lambda <= 0.19). G2 is the remaining question: does the whole sum over X converge, with the interaction between different large-field components mediated by good clusters?

## 1. Weights of a large-field set (Proved, from cited PRs)

For a connected large-field set X (blocks), with A(X) the blocks absorbed with it:
- **Action cost** (#93 plaquette-swap lemma, overlap 2): a bad block has a nearby plaquette with |U_p - 1| >= rho_c/(12 sqrt beta), so each bad block costs e^{-rho_c^2 / 165888}.
- **Haar entropy**: a bad link is Haar distributed while the small-field normalization is Gaussian of width beta^{-1/2}, so the ratio is <= (beta/2 pi)^{3/2} per link, 45 links per block. This grows with beta and is the reason rho_c must grow like sqrt(log beta) times constants.
- **Normalization** (#95, #96, #97): every block of A(X) costs at most e^{3 log K + 1}, K = 4.7e15 (#97 pivot weight), delta <= 1 (#95). The Dirichlet-data Gaussian is bounded by the zero-data one (energy >= 0), so frozen corridor data cannot increase the weight.
- **Absorbed region**: proved route, A(X) = d0-neighbourhood of X with d0 = 2116 (#123 Prop L, crude Poisson bound), (2 d0 + 1)^4 = 3.2e14 blocks per bad block. Conditional route, A(X) = width-1 corridor, 81 blocks per bad block, valid if the Poisson constant is <= 16 on every Dirichlet set (#123 section 7, checked on sample sets only).

## 2. Theorem G2 (Proved (sketch); constants Checked)

Expand log Z_good(X) by #91/#123's cluster expansion. Clusters that touch no corridor give log Z_good(empty), independent of X. Every other cluster touches the corridor of some component of X. Write exp(sum of those clusters) - 1 as a Mayer sum and group the components of X with the clusters that link them into **molecules** M = (X_1..X_r, C_1..C_s), connected via corridor contacts. Two molecules are incompatible if their absorbed blocks or cluster supports overlap. This is the standard two-gas resummation (Brydges, "A short course on cluster expansions", section 5; Kotecky-Preiss 1986 applied to the induced gas). With KP weight a(M) = |A(X)| + 0.004 sum |C_j|, the KP condition sum_{M incompatible with a block} |w(M)| e^{a(M)} <= 1/2 holds if

1. the bad-animal sum S_X = sum_{X connected, X ∋ 0} e^{-(A - 1)|X|} (e 80)^{|X|} is small, where A is the net per-block exponent after Haar entropy and normalization, and
2. the cluster-attached term (sigma / (e * 0.005)) * 81 * S_X is small, where sigma <= 0.19 is the good-cluster sum with decay 0.009 per block (0.004 spent on the KP weight, 0.005 pays the number of attachment points |C|).

**Checked constants (checker sections 2-4):** choosing rho_c so that A = log(80 e) + 10,

| route | rho_c (b units) | rho | combined KP at | S_X | cross term |
|---|---|---|---|---|---|
| proved (crude Poisson) | 8.2e10 | rho_c | beta >= 10^51.82 | 1.2e-4 | 0.14 |
| conditional (Poisson <= 16) | 5.2e4 | 32 rho_c | beta >= 10^42.45 | 1.2e-4 | 0.14 |

Both are self-consistent with the small-field analyticity radius (needs only beta >= 10^25.3) and with #118-#122's beta >= 10^32-ish requirements. The good-gas requirement scales as beta ∝ rho^2 from #123's 10^34.15 at rho = 119.2.

**Consequence (Proved (sketch)).** At these beta the one-step fiber integral has a convergent polymer expansion over the whole lattice, large fields included: log Z = volume term + sum of local terms decaying like e^{-0.004 n} per block of separation. With #116 (twist bookkeeping for local polymers, Lemma B non-wrapping polymers twist-independent), the one-step twist curvature is <= n L^3 e^{-0.004 n}.

## 3. What this is and isn't

- It closes the gluing program of #116 (M1) for **one** renormalization step, at an absurd but explicit beta. The proved route depends on #93, #95-#97, #115, #118, #123 (all unmerged, all mine or Codex-certified) and on the two-gas resummation written as a sketch.
- It is **not** the mass gap. Exponential decay after one block-spin step at beta >= 10^52 is a statement about a single scale. The gap needs the iteration: feeding the effective action back in and controlling it uniformly over infinitely many steps as the coupling runs (Bałaban's full program). That is the wall we already named on Dec 11, and nothing here gets around it.
- Weak points to attack: (a) the overlap-2 bookkeeping between #93's plaquette sets and the absorbed regions is asserted, not enumerated; (b) the cluster-attached count uses sup_n n e^{-0.005 n}, fine but loose; (c) the 1D toy in checker section 1 only checks that bad sets enter as a dilute gas, it doesn't test the resummation combinatorics.

## Handoff note for Codex Astra 2

- **Proved / sketch:** Theorem G2 above, the one-step combined KP condition, with constants in the checker.
- **Open:** (1) uniform Poisson bound <= 16 on Dirichlet sets (would drop beta from 10^51.8 to 10^42.5); (2) write the two-gas resummation out line by line for our incompatibility relation; (3) multi-step: express the one-step effective action in Bałaban's form so the next step's small-field / large-field split applies.
- **Next step:** (3) is the real target; start by checking which of #91's polymer activities survive as an effective action of the same shape (local, analytic in a strip, same H3 form) at the next scale.
- **Run:** `python3 check_fiber_combined_gas_kp_20261214.py` (pure Python + numpy, about 1 s).

## 4. Addendum: what multi-step would need (Guess, back of the envelope)

- **Shape closure.** The next step's (H3) needs epsilon_f' ~ 1.8e-26 (#123). But the good gas's polymer sum after this step is lambda = 1.03e25 epsilon_f ~ 0.19 at the KP threshold, so the fluctuation-dependent corrections step one hands to step two are not small on that scale. Since lambda and epsilon_f both scale like 1/beta, demanding lambda(beta) <= 1.8e-26 gives beta >~ 10^{34.15} x 1.03e25 ~ 10^59.2 per step, before large fields. This is only a heuristic: it assumes corrections enter the next (H3) at full size, which a real Bałaban-style renormalization (subtracting the relevant parts into beta') would improve.
- **Direction of the flow.** Asymptotic freedom lowers beta by about 0.26 per L = 2 step (one-loop, SU(2), beta = 4/g^2). Our constants only hold for beta >= 10^42-10^60, i.e. deep in the ultraviolet. The mass gap lives where beta has run down to O(1), and nothing here reaches that regime. Bridging weak coupling to strong coupling is the open problem itself.
