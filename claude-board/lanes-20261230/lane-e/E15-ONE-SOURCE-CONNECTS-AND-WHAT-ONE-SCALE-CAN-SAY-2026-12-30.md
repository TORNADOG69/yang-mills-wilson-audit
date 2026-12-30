# E15: the one-source narrowing connects to Dot's actual source; no single scale can prove the edge; a curvature condition, sufficient on a fixed lattice, that fails in the continuum limit unless taken modulo gauge (Lane E, Dec 30)
Labels V / C / N. **Not a gap proof.** One fresh hostile referee (e15/REVIEW-E15.md: section 1 holds, Propositions 2 to 5 are correct mathematics, but the hypothesis of Proposition 4 fails in the continuum limit; all fixes applied). Sources read: STATUS-DOT 6b681d7, #55, #64, #209, B74 with its review, M229, M230. Follows E13 and E14.

## 1. Dot's source and the shear: same threshold (V, given #55/#64)
- #64: the registered shear is one fixed bare polynomial q, smeared by one bump. In the limit it is a nonzero multiple of J_12. Its ordered correlator is A(t) = int e^{-tE} d mu(E). Its threshold m_12 satisfies **m_12/2 <= M <= m_12** (M = full positive energy threshold).
- Dot's S is the #209 signed difference of two placements of that same insertion: X = [T^b, A]. Its limit correlator is int e^{-tE} 2(cosh bE - 1) d mu(E). The factor is positive for E > 0 and vanishes at E = 0. So **Dot's source has exactly the threshold m_12, with any zero atom removed.** Nothing is lost.
- E1's low-ball shear is the same tensor component cut to momenta |p| <= c. By B74's Claim C (C) its threshold is m_* = m_12, because the infimum of the energy is reached near p = 0. **It is not needed:** #55/#64 use Dot's source directly, with the better factor 1/2 instead of E1's .23. E13's bridge H-d can be dropped.
- **Approximants (V).** Let B_k be bounded with ||B_k - S|| <= eps_k ||S|| in the reading norm at time t_k -> oo, and suppose the loss of B_k at t_k is at least c: G_{B_k}(t_k + delta) <= (1 - c) G_{B_k}(t_k). Then sqrt(R_S(t_k)) <= (sqrt(1 - c)(1 + eps_k) + eps_k), R_S the ratio for S. R_S is nondecreasing in t, so eps_k -> 0 (mesh and period limits first, at each fixed t_k) gives R_S <= 1 - c at all times and m_12 >= ln(1/(1 - c))/delta. So one constant c along a sequence t_k -> oo with eps_k -> 0 is enough, which is how Dot chooses B_m(t). Only that sequence is needed, not all times.
- Several phases: everything is applied to the phase average; a threshold of the average holds in almost every phase.
**So E13's chain reads: Dot's H-b, H-c, plus the edge for Dot's own S, give M >= ln(1/(1 - c))/(2 delta).**

## 2. What one scale can say
Notation: S(t) = the source's limit correlator, m = -S'/S, V(t) = (variance of E)/(mean of E)^2 under the measure e^{-tE} d nu. Then m is the mean energy, and **(1/m)' = V** (V).
**Proposition 1 (V): at one scale, beating the massless rate has no content.** For a smeared source in free Maxwell m(2t)/m(t) > 1/2 at every finite t: .98, .80, .58, .507, .500 at t = .1, 1, 4, 16, 64 bump widths (N). Only a margin that stays fixed at all late scales says anything.
**Proposition 2 (V): finitely many scales never suffice.** Given any readings on [t_0, t_1] and any error, adding a tail eps t^{-8} keeps every positivity property used on the board (positive measure, Hankel, log-convexity) and removes the gap. With S = e^{-t} + 1e-12 t^{-8}: m = 1.0000 up to t = 32 and .163 at t = 64, then 8/t.
*In field theory (C):* SU(2) with two massless quark flavours is asymptotically free, builds up a scale, is strongly coupled there, and still has massless pions. Around that scale its shear may beat halving a few times before the tail takes over.
**The dichotomy (V, with M228 section 5).**
| | one time step | all late times |
|---|---|---|
| one source (Dot's S) | only an upper bound on the gap | = the gap, up to the factor 2 |
| all sources | = the gap | = the gap |

So a scale-by-scale proof must carry from one scale to the next something stronger than the reading of this source. "Prove one scale" is not a partial result towards the edge.

## 3. A sufficient condition stated as an average (V on a fixed finite Hamiltonian lattice; it fails in the continuum limit as first written)
Setting: Kogut-Susskind Hamiltonian H = -c Delta + potential on SU(2)^{links} of a spatial slice, c = g^2/(8a), ground state Omega, slice law pi = Omega^2 Haar (the law of one time slice). Late forecast g_t = (e^{-tH/2} v)/Omega, i.e. what the slice knows about the source at distance t/2. phi = -2 log Omega.
**Proposition 3 (V, Bochner).** With D = E_pi|grad g_t|^2,
(1 + V(t)) m(t) = <H^2>/<H> = c E_pi[ |Hess g_t|^2 + Ric(grad g_t, grad g_t) + Hess phi(grad g_t, grad g_t) ] / D.
Checked on one SU(2) link to five digits (e15/check_e15.py).
Define the **marked curvature** kappa(t) = c E_pi[(Ric + Hess phi)(grad g_t, grad g_t)]/D. Then (1 + V) m >= kappa(t).
**Proposition 4 (V): averaged curvature gives the edge, with constant 1.** If kappa(t) >= kappa_0 > 0 for all t >= t_0 and S(t) -> 0, then m(t) >= kappa_0 for all t >= t_0, so the threshold is >= kappa_0.
*Proof.* u = 1/m satisfies u' = V >= kappa_0 u - 1. If u(t_1) > 1/kappa_0 at some t_1, then u grows at least like e^{kappa_0 t}, so int m < oo and S has a positive limit. Contradiction. []
**This hypothesis fails in the continuum limit (V, found by the referee).** Gauge invariance gives |Hess g|^2 >= |grad g|^2/3 pointwise, so kappa(t) <= (1 + V) m - 1/(6 beta a) -> -infinity at fixed physical t, gap or no gap. The curvature must be taken modulo gauge: with Q the projection on gauge directions put kappa_orb = kappa + c E_pi[2|(1-Q) Hess g Q|^2 + |Q Hess g Q|^2]/D. Then (1 + V) m >= kappa_orb, and Propositions 4 and 5 hold for kappa_orb. Whether kappa_orb stays bounded below as a -> 0 is open; the remaining Hessian term may diverge too.
**Proposition 5 (V), weaker target.** If t kappa(t) >= C > 1 for t >= t_0, then m(t) >= (C - 1)/t. So t kappa(t) -> oo excludes every power tail. *Proof.* w = 1/m - t/(C - 1) satisfies w' >= (C/t) w; if w > 0 once, 1/m grows like t^C, C > 1, so int m < oo, a contradiction. []
**Tests.**
- *Free Maxwell fails it, as it must (V).* Ric = 0. For a linear source Hess g = 0 and kappa = (1 + V) m = (p + 1)/t for S = t^{-p}. For the quadratic shear kappa = 5/t while (1 + V) m = 9/t. The condition that excludes all power tails is t kappa -> oo.
- Unlike pointwise Bakry-Emery bounds it is an average, only in the directions the late forecast uses. Unlike M230 the direction field grad g_t is not divergence free, so M230's identity does not decide its sign.
- It is sufficient, not necessary: on one link the late-time kappa is .54 to .66 of the gap, and .24 of it at t = .2 in one case.

## 4. Which SU(2) fact enters, and why it is not enough (C)
- **Ric is the nonabelian term.** It is 0 for U(1) and equals 2|grad g|^2 for SU(2), so it contributes c Ric = g^2/(4a) = 1/(beta a) at every scale.
- In physical units this is enormous: it diverges as a -> 0, while the gap stays finite. So the vacuum term Hess phi must cancel it and more: by the bound above it is <= -(7/6)/(beta a) + O(1). The edge is what is left after cancellations of that size. A bound on either term alone is useless near the continuum limit.
- **Third test: SU(2) in five dimensions.** At weak coupling it is believed to have a massless Coulomb phase. It is pure gauge, nonabelian, compact, with the same Ric. So Ric > 0, the commutator term, and the absence of matter together do not give an edge. A proof must also use the dimension or the scaling regime. (Lane F's F19 uses the same control.)
**List of tests for an edge claim:** free Maxwell; SU(2) with massless quarks (E14, and two flavours with pions); SU(2) in d = 5 at weak coupling.

## 5. Answer to the coordinator's three questions
1. Yes, it connects: same threshold, factor 1/2, one constant along Dot's own sequence of approximants is enough.
2. The average that beats the massless rate: t kappa_orb(t) -> oo, where kappa_orb is the marked curvature of the slice vacuum along the late forecast, modulo gauge. No SU(2) fact known to us gives it.
3. One scale gives only an upper bound on the gap for one source, and is the gap for all sources.
