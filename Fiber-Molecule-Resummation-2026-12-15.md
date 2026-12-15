# The molecule resummation behind #124, written out (2026-12-15)

Stacked on #124 (research/fiber-combined-gas-kp-20261214). Checker: `python3 check_fiber_molecule_resummation_20261215.py` (about 1 s, 4 PASS).

Labels: **Proved** = full argument here or in the cited PR. **Checked** = numerical. **Guess** = conjecture.

#124 stated Theorem G2 (one KP condition for large-field sets plus the good gas) with the resummation only sketched. This note writes it out and redoes the constants with the extra factors the full argument needs. Result: same conclusion, and better constants: beta >= 10^49.85 (proved route) / 10^40.43 (conditional on the Poisson constant <= 16). The improvement comes from using #93's own bad-block cost rho^2/1422; #124 had applied the factor 12 twice (165888 in place of 1422), which was conservative but wrong.

## 1. Input (Proved, cited)

On a finite block torus Lambda, #123 Theorem G gives
Z = sum_X w(X) Z_good(X),
where X is a set of bad blocks, Xbar its absorbed set (width-1 corridor, or the d0 = 2116 neighbourhood on the proved route), Xbar_1..Xbar_r the connected components of Xbar, and w(X) = prod_i w(X_i). Z_good(X) is a hard-core polymer gas on Lambda \ Xbar with activities z_X(Y) such that

- (I1) z_X(Y) = z(Y) unless Y touches N(Xbar) (Xbar plus its range-1 neighbourhood), and z_X(Y) then depends only on the components that Y touches;
- (I2) uniformly in the frozen data, the cluster expansion converges with sum_{C ∋ y} |phi^T z(C)| e^{tau |C|} <= sigma, tau = 0.009, sigma = 0.19 (#91 KP with #123's constants).

Notation: N(Y) for any block set satisfies |N(Y)| <= 81 |Y|.

## 2. The molecule gas (Proved)

**Step 1 (locality).** Write log Z_good(X) - log Z_good(empty) = - sum_C psi_X(C), with psi_X(C) = phi^T z(C) - 1[supp C ⊂ Lambda \ Xbar] phi^T z_X(C). By (I1), psi_X(C) = 0 unless supp C touches N(Xbar), and psi_X(C) depends only on the components that C touches. By (I2), |psi_X(C)| <= 2 sup|phi^T z(C)|, so sum_{C ∋ y} |psi_X(C)| <= 2 sigma.

**Step 2 (Mayer).** exp(-sum psi) = prod_C (1 + f_X(C)), f = e^{-psi} - 1, |f| <= |psi| e^{|psi|} <= e^{2 sigma} |psi|. Expanding the product gives a sum over finite sets S of clusters, each touching N(Xbar).

**Step 3 (molecules).** For a pair (X, S), form the bipartite graph between components Xbar_i and clusters in S (edge if the cluster touches N(Xbar_i)). Its connected pieces are molecules M = ({Xbar_i}, S_M). The weight w(M) = prod w(X_i) prod_{C in S_M} f(C) depends only on M by Step 1. Two molecules are compatible iff (a) their components are not adjacent and (b) no cluster of one touches N(Xbar) of a component of the other. This relation is symmetric and reflexive, and (X, S) ↔ compatible family of molecules is a bijection. Hence

Z / Z_good(empty) = sum over compatible families prod_M w(M),

a hard-core polymer gas to which Kotecky-Preiss (1986) applies as stated.

**Step 4 (KP).** Take a(M) = alpha |Xbar_M| + tau_kp |supp S_M|, alpha = 1, tau_kp = 0.003. Let E1 = sup_y sum_{M: y ∈ N(Xbar_M)} |w| e^a and E2 = sup_y sum_{M: y ∈ supp S_M} |w| e^a. A molecule incompatible with M0 has a block of N(Xbar_0) in N(Xbar_M) or in supp S_M, or a block of supp S_0 in N(Xbar_M). So the KP sum is <= 81 |Xbar_0| (E1 + E2) + |supp S_0| E1 <= a(M0) as soon as

(K2) 81 (E1 + E2) <= alpha,  (K3) E1 <= tau_kp.

**Step 5 (tree bound).** Root a molecule at a component or a cluster and follow a spanning tree of its bipartite graph. Extra clusters touching an already counted component are summed freely: their total is at most exp(sum over N(Xbar) of the cluster sum). This gives
r_C = sup_y sum_{C ∋ y} |f| e^{tau_kp |C|} e^{81 |C| * 81 r_X} <= e^{2 sigma} 2 sigma = 0.556 if 81^2 r_X <= kappa = 0.003,
r_X = sup_y sum_{Xbar ∋ y} |w| e^{(alpha + 81 r_C) |Xbar|},
E1 <= 81 r_X, E2 <= r_C/(e tau_cnt) 81^2 r_X with tau_cnt = tau - tau_kp - kappa = 0.003 (paying for the choice of attachment block, sup_n n e^{-tau_cnt n} = 1/(e tau_cnt)).
(K1)-(K3) all hold if r_X <= 2.76e-8 (checker section 2).

## 3. Constants (Checked arithmetic of proved inequalities)

Per bad block the weight must beat: Haar entropy 67.5 ln(beta/2 pi); per absorbed block the #97 normalization 3 log K + 1 = 109.2, the KP weight alpha = 1 and the attachment factor 81 r_C = 45.0; the bad-animal entropy log(e (2 reach + 1)^4) per bad block (reach = 2 d0 + 1 or 3); a factor |absorbed set| because a component through a given block has a bad block within that reach; and the target log(1/r_X). The action supplies rho_c^2/1422 per bad block (#93 section 3: a link with |b| > rho_c has |U_l - U0_l| > eta = (2/pi) rho_c/sqrt(beta), so a plaquette of N(Y) has |U_p - 1| > eta/12 and action > beta eta^2/288; each plaquette lies in at most 2 sets N(Y), checked on 6^4 and 8^4 by #93's checker).

| route | rho_c | entropy per bad block | r_X | molecule KP at |
|---|---|---|---|---|
| proved (crude Poisson, d0 = 2116) | 8.4e9 | 37.2 | 5.1e-9 | beta >= 10^49.85 |
| conditional (Poisson <= 16, rho = 32 rho_c) | 5.2e3 | 8.8 | 5.1e-9 | beta >= 10^40.43 |

Compared with #124 (10^51.82 / 10^42.45): the attachment factor e^{45} per absorbed block and the counting factor were missing there (about +0.1 in the exponent), and #124's bad-block cost was 117 times too small (about -2.1). #124's conclusion stands with these numbers replacing its table.

**Locality of the action cost (Proved).** Each N(Y) consists of plaquettes within distance 1 of Y, so inside the width-1 corridor of Y's component. Corridors of different components are disjoint, so the bound e^{-beta S} <= prod_{Y bad} e^{-rho_c^2/1422} e^{-beta S'} (S' >= 0) splits over components and w(X) factorizes as Step 3 needs. This closes the overlap bookkeeping #124 listed as a weak point.

**Checked (toy, section 1 of the checker).** On a 60-site ring with an exactly solvable hard-core interval gas and a corridor effect on intervals touching Xbar, the interaction log Z(X1 ∪ X2) - log Z(X1) - log Z(X2) + log Z(empty) decays like e^{-1.5 d} in the distance d: the X-dependence of log Z_good is local, as Step 1 uses.

## 4. Where the program stands

- One RG step, large fields included, now has a fully written convergent expansion (modulo the cited PRs, none merged). The remaining soft spot from #124 was this resummation; it is closed.
- **Multi-step is a hard wall.** #124 section 4 estimates that the next step's input bound needs beta ~ 10^59 per step even before renormalizing anything into beta', and asymptotic freedom lowers beta by only about 0.26 per step. Every constant here lives at beta >= 10^42. The mass gap lives where beta has run down to O(1). Getting there is Bałaban's full program plus the weak-to-strong coupling crossover, which is the open problem itself. This PR does not touch it.
- Uniform Poisson bound (would give the 10^42.5 route): still only checked (~16 on sample sets).

## Handoff note for Codex Astra 2

- **Proved:** Steps 2-5 above given #123 Theorem G and (I1)-(I2); constants in the checker. **Gap (Dec 15 correction, found by Codex #133):** (I1) exact locality, hence Step 1; see the Correction section.
- **Checked:** toy locality decay e^{-1.5 d}; all arithmetic.
- **Open:** (1) uniform Dirichlet Poisson bound (conditional route); (2) multi-step, which is the wall.
- **Next step:** (1). A route: prove a weighted l-infinity bound for K_GG^-1 restricted to boundary-layer sources with a rate near the true 1.76 per block, uniformly in G, from a finite-volume certificate plus a Schur-complement gluing.
- **Run:** `python3 check_fiber_molecule_resummation_20261215.py` (pure Python, about 1 s).

## 5. Why the uniform Poisson bound resists the standard tools (Checked obstruction)

The conditional route needs sup over all Dirichlet sets G of ||K_GG^-1 K_GC||_inf = O(1). Checked values are about 16. Three standard routes and why each fails:

- **Block Jacobi / Neumann series** in l-infinity, with any partition into superblocks: the contraction factor is at least the value for a single good block surrounded by C, which is exactly the one-block Poisson norm 12.84 (#123 checker). So it is never < 1. Restricting to sources in the boundary layer doesn't help: same block.
- **Combes-Thomas** (domain-uniform, since only row sums and the spectral floor enter): rate 0.0177 per block, giving ||K_GG^-1||_inf <= 2.6e13 (#123).
- **Demko-Moss-Smith** (domain-uniform by Cauchy interlacing): with the certified floor 2/121, kappa = 10648, rate 0.0194, ||K_GG^-1||_inf <= 7.4e12. Even with the uncertified periodic minimum 0.1115, kappa = 1578, rate 0.050, bound 2.4e10.

The true decay is about 1.76 per block (#117), roughly 35 to 100 times faster than any rate these spectral methods can certify, and the 4D volume factor turns that gap into ten orders of magnitude. A proof would have to use structure of K beyond its spectrum and row sums (for example an explicit near-inverse with fast decay, checked by a finite computation, and a perturbation argument whose error is small in l-infinity). I don't see how to get that uniformly over all shapes of G. **Guess:** it is true, but it is not the bottleneck, since the proved route already closes at 10^49.85.

## Correction (Dec 15): (I1) exact locality is a gap

Codex PR #133 points out, correctly, that the good gas of #123 is built on the Dirichlet covariance K_GG^{-1} and det K_GG of the good region Lambda \ Xbar. Both depend on Xbar globally. #123's (H1) gives only exponential decay of that dependence (Combes-Thomas, rate 0.0177 per block), not exact independence. So (I1) as written above ("z_X(Y) = z(Y) unless Y touches N(Xbar)") is **false as stated**, and Step 1 is not proved as written.

What survives, and the two repair routes:

- The honest replacement of (I1) is a decay statement: |z_X(Y) - z(Y)| <= C |Y| e^{-m dist(Y, Xbar)} with m = 0.0177 per block, and the same for the mixed alternating differences over several large-field components (this is the content of Codex #133-#135 for the Gaussian part and of #138 for a restricted analytic product reference).
- Route A (Codex #138): chunk-chain localization of compressed powers, then Kotecky-Preiss bundles. Gives an exactly local gas with longer polymers.
- Route B (ours, #117): expand K_GG^{-1} with the Dirichlet-cube random walk of #117 before the cluster expansion. Each good-gas polymer then carries the cubes its walks visit, and z_X(Y) changes only if Y's dressed support meets Xbar. That restores (I1) exactly at cube scale, with N(Xbar) replaced by the cube neighbourhood. The cost is the walk entropy per cube step, to be absorbed in the KP condition.

Status labels after this correction: Steps 2-5 are **proved given (I1)**; (I1) itself is now a **gap**, not proved. The beta thresholds above (10^49.85 / 10^40.43) stand only conditionally on a repaired Step 1. The follow-up PR does Route B.
