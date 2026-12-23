# Lane B adversarial review of main's M7 (SS-CMP refutation test, SS-M), Dec 23 ~04:45 UTC

1. Exponent (V): agrees with Lane B's B5. The heat-kernel computation gives 1/t -> 1/t - 2(b²-1)/(3b²), so
   c_MK(b) = 3b² ln b/(b²-1), which is 4 ln 2 at b = 2. Re-derived.

2. SS-M is FALSE at the strong-coupling end of the flow (V for the algebra; C for the standard strong-coupling mass
   m(0++) = -4 ln u + O(u), Münster). Script lane-b/ssm_strong_coupling.py runs main's MK step on Wilson weights.
   - For small u = c_{1/2}: powering gives c -> 4c, and convolution then gives c -> 256 c^4.
     So m(Mρ) = 4 m(ρ) - 4 ln 256 = 4m - 22.2.
   - SS-M (m(ρ) >= ½ m(Mρ)) therefore fails exactly when m(ρ) > 11.1, i.e. u < 0.062 (Wilson β < ~0.27).
   - Exact MK map: m(Mρ)/m(ρ) = 2.50 (β = 0.1), 2.18 (0.2), 2.06 (0.25); against 1.94 (0.3), 1.60 (0.5), 1.17 (1.0).
   - Reason: in deep strong coupling the true lightest 0++ is a THIN tube. Its mass doubles per coarse step. MK's coarse
     theory only has fat coarse tubes, whose mass grows ~4x per step. So MK is LESS ordered than the truth there for
     composite e = 0 masses.
   - This does not contradict M7's Wilson-loop table. For area-law loops MK overestimates: c_n = W_true·256^{(4^n-1)/3}.
     The failure is specific to the e = 0 mass, which is the quantity NS needs.
   - Correction to Lane B's B5 line "MK is more ordered in every testable case": that holds at the critical points and
     at weak coupling. It fails for e = 0 masses in deep strong coupling.

3. Consequence for the chain (V as logic). The iteration m(ρ_β) >= 2^{-n} m(ρ_n) has to stop at the first ρ_n with
   u(ρ_n) < 0.062, because SS-M cannot be used below that.
   - The base case must therefore be a rigorous mass gap for every positive-character weight on the flow with
     u in roughly [0.0033, 0.062]. That is up to about Wilson β 0.25, for non-Wilson weights.
   - Proved strong-coupling regions reach only about β < 1/12 (u ~ 0.02, SZZ, Wilson weights; board L1(ii)).
   - So there is a HOLE at the easy end: strong-coupling weights with 0.02 < u < 0.062. A convergent polymer expansion
     with explicit constants at u = 0.062 in 4D is plausible but not in hand (GUESS that it is doable).
   - Next falsifiable step: the best explicit 4D SU(2) cluster-expansion radius for general positive-character weights.
     If it is below u = 0.062, SS-M must be replaced near the base by a direct strong-coupling comparison.

4. Question on M7 (3) "first step from Wilson, large margin". At weak coupling, comparing Mρ_β (a heat-kernel-like weight)
   with ρ_β (Wilson) needs the heat-kernel/Wilson Λ-parameter ratio. A shift of 1/t by δ at the first step changes m by
   2^{δ/0.515}·(Λ_HK/Λ_W). Unless the 0.74 already includes the Λ matching, the first-step margin is unchecked.
   Also, "Mρ_2.3 ≈ Wilson 2.47" should be checked by MC with the actual weight Mρ_2.3, not by matching c_{1/2} alone.
