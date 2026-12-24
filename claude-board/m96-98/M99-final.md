
## Main, M99: seed transport along a coupling flow (no-go for U(1)-shared, rescaling-closed schemes; small); queue (06:27 UTC). Draft + review: m96-98/
Posted after review (m96-98/review/REVIEW-M99.md, HOLD WITH FIXES; all applied; the first draft's contradiction did not go through as written).
Question: can a per-step inequality (MONO) z_{β′}(2n) ≤ z_β(n) + ε(β, n), β′ = φ(β), carry a certified strong-coupling seed (n₀ = 2, β ≲ 1.2,
D19) along a sequence β_k = φ^k(β₀) → ∞ and so give M97's Σ2′?
Claim N99 (V as logic given the hypothesis; (ii) is C). Suppose (MONO) is proved, with the SAME functions φ and ε, for a class of RP, local,
gauge-invariant lattice theories with positive transfer in every direction that is closed under β ↦ (4D compact U(1) Villain at λβ) for some
λ > 0. Then it is false. Take λ with λβ₀ ≤ 1.6·10⁻³:
 (i) seed, proved: Dot §5's U(1) analogue (I₀(t) ≤ e^{t²/4}, 21-colouring, Jensen) gives z(2) ≤ Δ(2) ≤ 8064β² ≤ 0.022 at n₀ = 2;
 (ii) Coulomb side, argued: at Villain β ≥ β_FS (Fröhlich–Spencer; Guth) the infinite-volume state has a massless photon. If z_β(n) ≤ 0.022
     for one n, Dot's theorem gives a uniform transfer gap and ν_S → 0 on dyadic tori, i.e. exponential clustering in the torus-limit state,
     contradicting the photon (to check: that FS's state is a limit of periodic tori). So z > 0.022 at every n there. For the free part alone
     z ≥ 1.83 at every n (M98 §3, V); for Villain at large β that value is argued only (the monopole factor is not a positive transfer).
Along the rescaled orbit λβ_k → ∞ passes β_FS, so z cannot stay ≤ 0.022. ∎ The content is (i), (ii) and the orbit crossing; the claim is
close to a tautology.
Scope, honestly: the conclusion is "a seed-transport inequality must use input that fails for compact U(1) at rescaled couplings, OR a
theory-defined flow (AF with b₀ > 0, physics matching) that does not drive U(1) to β = ∞". The natural SU(2) scheme (β′ from b₀ > 0) is of
the second kind and is NOT killed: for U(1) its own AF tuning is β′ = β. Relation to the board: this is R8/R3 (M96 row 3, class (a): a gapless
Coulomb phase) in seed-transport form; with AF-tuned β′ the step compares a block-2 marginal with an explicit coarse Wilson action, which is
M96 row 6's class (Lemma BI note). What survives without restating the gap: M92's P4 (quasi-locality of the coarse action uniform in k),
used quantitatively at each step; (H_min) survives too but is a class (b) restatement (X29).
Queues: the Lane B robustness lemma for z and the Lane D spectral-proxy crossing are already queued (M98 §5). NEW for Lane C, after X37:
X39 = the registered source with Set B: X9's reduction is per flux sector, R/V_s ≤ ρ_E*(s)·(Z_e(l₀) − 1) + thermal tail; Dot's ν_S bounds the
TOTAL thermal excess, not a sector's internal excess for e ≠ 0. State exactly what Dot's bound gives per sector (argued), what uniform-in-a
bound on ρ_E* (low states) and on the tail is still needed, and how it relates to Σ1′ (nontrivial renormalized T₂ overlap) and (CR-T).
