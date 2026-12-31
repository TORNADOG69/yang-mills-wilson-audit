# E40. The chain on one page: what is proved, what is assumed, what would follow
**Replaced on Dec 31 by [version 2](THE-CHAIN-ON-ONE-PAGE-V2-2026-12-31.md).**
(Dec 31) **Not a proof of a mass gap.** Two assumptions are open. V = proved in the note named, each read by at least one hostile referee within our own group, no outside check. N = numerical. C = expected. OPEN = no proof known to us.

## Setting
SU(2) lattice gauge theory in four dimensions, Wilson weight exp(-beta sum_p (1 - (1/2) tr U_p)), beta = 4/g^2. Z(t x l^3) = partition function on the periodic torus with time length t and spatial sides l. On the space (2n)^3 the transfer matrix has eigenvalues lambda_0 e^(-E_i), E_0 = 0 < E_1 <= ...; nu(t) = sum_(i>=1) e^(-t E_i).
**Box number:** z(n, beta) = 2 log Z(n x (2n)^3) - log Z((2n)^4) = 2 log(1 + nu(n)) - log(1 + nu(2n)). **Box n is a seed at beta if z(n, beta) <= .022.**
**Scale:** Lambda(beta) = beta^(51/121) e^(-3 pi^2 beta/11), the two-loop formula, decreasing for beta > .16. l(beta) = -log Lambda(beta).

## Step 0. A seed gives a gap (V, Theorem B 4(a))
If box n >= 2 is a seed, then on every cubic spatial torus of side >= 2n the largest eigenvalue is simple and the gap is at least log(500/473)/n >= .055/n. The bound does not depend on the torus, so it holds in every infinite volume state that is a limit of such tori.

## The numbers the assumptions share
Both assumptions are about ONE choice of: n_1 >= 2, beta_1, r in (0, .022), D >= 0, and steps m_1, m_2, ... with n_(j+1) = n_j + m_j -> infinity, m_j a divisor of n_j, m_j/n_j <= m_1/n_1.
I_1 = the interval of couplings that starts at beta_1 and has length log(1 + m_1/n_1) + 2D in the variable l.

## Assumption 1. The first box (OPEN)
**z(n_1, beta) < .022 - r for all beta in I_1.**
This is a separate input. Assumption 2 keeps the physical size of the box, so it cannot produce the first box from smaller ones.
It follows from three stronger statements (V, F56). With E_flux the lowest energy with electric flux, E_neutral the lowest excited energy without flux, both on (2n_1)^3, n_1 even, and
 R = 64 log Z((n_1/2)^4) - (1/2) log Z(n_1 x (2n_1)^3) (the free energy per site cancels),
one has nu(n_1) <= exp(2R - n_1 min(E_flux, E_neutral)/2) and z < 2 nu. So it is enough that on all of I_1
 (1a) n_1 E_flux >= K, (1b) n_1 E_neutral >= K, (1c) R <= R_max, a known number, with K = 4 R_max + 2 log(2/(.022 - r)).
- (1a) OPEN: flux cost, confinement in one box.
- (1b) OPEN. For actions with a large adjoint term the analogue of (1a) holds and that of (1b) fails (V, F52), so no argument that covers those actions derives (1b) from (1a). For the Wilson action it is not known whether (1a) implies (1b).
- (1c) R is finite; no useful bound is known to us (F57).
Expected size: time length n_1 about 2.1 divided by the square root of the string tension, for z itself (C, models, F50); larger if (1a) to (1c) are used.

## Step 1. A path between boxes (V, E37 to E39)
Let m divide n. Box n at beta and box n + m at any other coupling beta' are joined by theta in [0, 1]. Space has 2n unit steps and 2m equally spaced thin steps of length theta in each direction. A plaquette with sides d_mu, d_nu (1 or theta) has coupling beta(theta) b_rho b_sigma/(d_mu d_nu) >= 0, b_rho the mean of the two steps next to it in the direction rho. Time steps have length 1. The transfer matrix T_theta is positive, so real powers make sense; s(theta) >= 2 is the time length, s(0) = n, s(1) = n + m. Along the path z_theta = 2 log Tr T_theta^s - log Tr T_theta^(2s), with z_0 and z_1 the numbers of the two boxes.
Let T-hat = T_theta/(largest eigenvalue), omega-hat = -log T-hat, nu = nu(s), a prime = d/dtheta (including beta'), kappa = s'/s,
 K_theta = T-hat^((s/2-1)/2) (T-hat)' T-hat^((s/2-1)/2) - kappa omega-hat e^(-(s/2) omega-hat), (1 + nu) G = Tr K_theta^2.
Then **|dz_theta/dtheta| <= 2 s [nu (1 + nu) G]^(1/2),** and z_theta <= .022 implies nu (1 + nu) <= .0113.
The main term of G is the correlation, at time distance s/2, of the change of the action in one time step. Two further terms account for the change of the time length; they contain omega-hat, not known to be a local operator.

## Assumption 2. (CORR) (OPEN)
There are continuous increasing maps phi_j with |l(phi_j(beta)) - l(beta) - log(n_(j+1)/n_j)| <= d_j, sum d_j <= D, and numbers rho_j >= 0 with sum rho_j <= r. Put I_(j+1) = phi_j(I_j). For every j and every beta in I_j there are functions beta(theta), s(theta), continuous on [0, 1], smooth on (0, 1], with beta(0) = beta, beta(1) = phi_j(beta), s(0) = n_j, s(1) = n_(j+1), such that
 **integral over {theta: z_theta <= .022} of 2 s [.0113 G]^(1/2) dtheta <= rho_j.**
What is inside it:
- (2a) All low energies times the time length stay fixed, up to relative errors of order n_j^(-2) (cutoff) and, if phi_j is the two-loop shift, m_j/(n_j beta^2) (three loops and beyond; their sum is of order 1/beta_1). One running coupling, no second marginal operator (C, asymptotic freedom; published glueball mass ratios at beta 2.3 to 2.85 agree with this at the level of 2 to 8 percent, N, E42).
- (2b) Momentum leakage from the thin steps, suppressed in G like m^6 e^(-pi m) (N for free gluons, C otherwise). m_j must be about 8 or more and grow at least like log log n_j.
- (2c) **No hidden states:** no level too heavy to be seen in z falls fast enough to matter. OPEN. A seed does not exclude it (V in a two-level model, E36), and neither do all the other assumptions together: a local, reflection positive example satisfies them and has a hidden crossing (V, E41). The shape of the action does not reach the needed accuracy, and the weak coupling theorem we know, for U(N), is far too weak (F57).
Not contained, provided beta_1 lies above every transition and fixed point: a gap. (With beta_1 in the small beta region where seeds are proved, Assumption 2 alone would imply one, E36.) It is needed only in boxes of the physical size of the first box, where the coupling at the box scale is of order 1, so perturbation theory does not give it (E39).

## Step 2. Conclusion (V, given Assumptions 1 and 2)
**For every beta >= beta_1 there is a seed box n <= n_1 e^D Lambda(beta_1)/Lambda(beta). So every infinite volume state obtained from cubic tori has a gap, in lattice units,**
 **gap(beta) >= c' Lambda(beta), c' = .055 e^(-D)/(n_1 Lambda(beta_1)).**
*Proof.* (i) Start with beta in I_1. If z reached .022 for the first time somewhere on the chain, it would have risen by at most sum rho_j <= r from a value below .022 - r: a contradiction. So box n_j is a seed for every beta in I_j. (ii) Covering. Put l_1 = l(beta_1), L = log(1 + m_1/n_1). The phi_j are continuous and increasing, so I_j is an interval. Its lower end has l <= l_1 + log(n_j/n_1) + D, its upper end l >= l_1 + L + 2D + log(n_j/n_1) - D. So l(I_j) contains the window from l_1 + D + log(n_j/n_1) of length L. These windows move by log(1 + m_j/n_j) <= L at each step and go to infinity, so they cover everything from l_1 + D on; I_1 covers the rest. (iii) For beta in I_j, l(beta) >= l_1 + log(n_j/n_1) - D, which is the bound on n_j. Step 0. []

## What this would not give
- That Lambda is the scale of a continuum limit, or that a limit exists, is nontrivial and has the right symmetries. If the spacing is set proportional to Lambda(beta), the bound passes to every limit in which correlations at separated points converge, for the states made by those operators.
- Gauge groups other than SU(2).

## Tests
| theory | Assumption 1 | Assumption 2 |
|---|---|---|
| free Maxwell | fails | holds emptily (no seeds); without the restriction to seeds the form holds for free modes (N) |
| SU(2) with two massless adjoint flavours, if it has an infrared fixed point (hypothesis; path not built for fermions) | fails | holds emptily; without the restriction expected to hold (C) |
| first-order line in the family | may hold up to the line | fails, through (2c) |
| mixed action, small beta, large adjoint coupling, box fixed in advance | (1a) holds, (1b) fails (V, F52) | not studied |
| Z2, large beta, fixed box | (1b) holds, (1a) fails (V, F52) | not studied |
Assumption 1 fails in the gapless examples. Assumption 2 fails at a first-order line and does not tell gapless theories from gapped ones. So for beta_1 above every transition the gap enters through Assumption 1.

## Sources and weakest points
Theorem B: internal notes, theorem-b/CONDITIONAL-THEOREM-B.md section 4(a), proof in m106. First box: F50, F52, F56, F57. Step inside the Wilson family: E36. Path and its positivity: E37, Lemma 1. Bound: E38. Equal spacing, weak coupling: E39. End value of beta: F59. Hidden states: E41. Published ratios: E42.
**Others have the frame (added Dec 31, E43).** The box test z, the passage from one small box to all larger ones, the reduction to one box of fixed physical size and a doubling step in beta were posted by others in October to December 2026 (Sussman and Alpoge; Francescato, 3D; Bhattacharjee and others; arhancanli; Lean versions by da Silva Junior and Ciampolillo). Do not call Steps 0 and 2 new. For large beta, convergence of z at fixed physical size would replace Assumption 2; it is not in the published statements we read.
Weakest: Assumption 1, for which we know no method at beta above about 1, while beta_1 is expected to be about 3 or more (C). Then (2c).
*Status:* one hostile referee pass on a first version, all corrections applied. The covering argument with D was rewritten after it; it was then read once more within the group and held.
