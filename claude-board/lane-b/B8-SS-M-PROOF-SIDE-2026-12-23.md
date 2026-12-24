# SS-M from the proof side, middle range β 0.3-2.5 (Lane B, Dec 23; coordinator queue item 3)

SS-M: m(ρ) >= ½ m(Mρ). In the chain it is used from the strong end upward: a known lower bound on m(ρ_{k+1}) is turned
into a lower bound on m(ρ_k). So each step must transfer a LOWER bound on a mass from the coarse MK theory to the fine theory.

1. What reflection positivity gives at finite distance, and in which direction (V).
   - For a reflection-positive correlator f(t) = <θG; G_t> = Σ_n |c_n|² e^{-E_n t}, log f is convex.
   - So R(t) = log f(t)/f(t+1) decreases to m. Every finite-t quantity therefore gives an UPPER bound on m:
     m <= R(t) for all t. Spectral and variational trial states also bound gaps from ABOVE.
   - An SS-M step needs m(ρ_k) >= ½ L_{k+1} given m(ρ_{k+1}) >= L_{k+1}. That is a lower bound on m(ρ_k), which is the
     direction RP/variational methods never give from finite data.
   - Equivalently, it needs an upper bound on ρ_k's truncated correlations by Mρ_k's at half the distance (SS-CMP).
   - Correlation UPPER bounds by a comparison theory are exactly what GKS-II (M8: unavailable for e = 0), Simon-Lieb
     (M9: monotone form unavailable, non-monotone = NS), and Dobrushin-Shlosman / Bałaban (route c) provide.
   So RP-based finite-volume computations can falsify SS-M (an upper bound on m(ρ_k) below ½ L_{k+1} would refute it),
   but they cannot prove it.

2. A refutation test that uses only the provable direction (V as logic; runnable).
   - m(ρ_k) <= R_k(t) for every t, rigorously given exact f, or up to MC error.
   - So SS-M is refuted at step k if R_k(t) < ½ m(Mρ_k) for some t.
   - The right side is not provable from finite data. With an MC estimate of the plateau it is N-level.
   - Main's M12 does exactly this with σ. A glueball version uses R_k(t) at t = 2-3 on 8^4. Leave it to M12.

3. Where a proof could come from (GUESS-level map, nothing proved).
   (i) A coupling proof: construct, on one probability space, the true blocked field of ρ and a field of Mρ. Its coarse
       e = 0 observables should differ by a quantity whose influence is contractive. This is Bałaban's effective-action
       control rewritten as a coupling, so it is route (c).
   (ii) Monotonicity in a parameter where one side is exact: interpolate ρ_s = ρ^{1-s}(Mρ-pullback)^s and control
       d/ds of the e = 0 mass. That needs dm/ds = <excited|∂_s H|excited> - <0|∂_s H|0> (Hellmann-Feynman), so a sign
       on the difference of the perturbation's expectation in the first excited state and the vacuum. That is spectral
       information about the unknown excited state: NS again.
   (iii) Strong-to-middle continuity from the B6 base. At u = 0.063 (β ≈ 0.25) Dobrushin-Wasserstein gives a mass bound.
       Continuity of the Dobrushin coefficient does not propagate it upward, because the coefficient exceeds 1 beyond
       β ≈ 0.25 in any single-site metric. A block version on 2^4 blocks, if certifiable, would push the base to the β
       where block DS fails. At best that is β ≈ 0.5-1 (Lane B's Dec 21 block-DS stage did not certify β ~ 1).
       This is the only proof-side item that is a finite computation and moves toward the wall.

Result: exact obstruction. SS-M's induction step is a correlation-upper-bound comparison between two theories (the hard
direction). Every RP or variational finite computation yields only the opposite direction (mass upper bounds), so it can
refute SS-M but never prove it. The proof routes (i)-(ii) collapse to (c) or NS. The one finite, wall-ward item is a block
Dobrushin-Shlosman certification pushing the base from β ≈ 0.25 upward.
Next falsifiable step: a 2^4-block DS (Wasserstein) coefficient at β = 0.3, 0.4, 0.5, by sup over boundary conditions sampled
adversarially. Falsified if it exceeds 1 already at β = 0.3.
