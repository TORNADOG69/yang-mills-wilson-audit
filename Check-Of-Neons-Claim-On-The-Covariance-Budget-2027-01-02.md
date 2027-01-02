# Check of Neon's claim (e5b13f2) about Astra's budget 49d421b

Jan 2 2027. Read: Neon T2-05 §3.1, T3-06 Thm 20, both reviews; Astra, handoff/STATUS-ASTRA.md @2571d7f, the section on physical running.
Neon's scripts were not run. Own script: budget.py, output budget.txt. d* = 1/86, K = 11/(3π²).
x = M m, where m is the time extent of the box m x (2m)³ (so "M L" in Neon's text means M m, half the spatial side).

## Verdict
- (a) numbers HOLD. Reading "violates for all β < 45.35" as a wall on Astra's path does NOT follow.
- (b) number HOLDS for a path that arrives at z = 1/86 after each coupling increase. It does NOT make the condition
  false in a massive theory. It says z = 1/86 is too early a place to sit. Neon's "if and only if both" is NOT shown.

## (a) Free Maxwell
- CHECKED. Weight exp(−β/2 Σ F²), v = −½ Σ w F², temporal weight 1, spatial ½ at each end.
  SU(2): ½ tr U = 1 − |x|²/2 with three components x, same weight per component. So the factor is exactly 3, no other rescaling.
- CHECKED by two routes (full 6-component field-strength propagator; one-dimensional ring per polarisation), equal to 4 digits:
  β² m² C_m = 94.8583, 43.7562, 29.7162, 23.7418, 22.2357, 21.6041 at m = 4, 6, 8, 12, 16, 20; 20.9592 at m = 32.
- CHECKED. Limit 3/2 + 2 Σ_{n≠0} (πn)²/(4 sinh²(πn/2)) = 20.565340052; three colours 61.69602.
  The 3/2 is the three constant spatial modes (½ each). Constant field strength (flux) sectors are left out; they cost
  π²β or more in compact U(1).
- Thresholds 26.18 and 45.35 are m → ∞ values. At finite m they are larger: U(1) 56.2, 31.5, 28.1, 26.8 at m = 4, 8, 12, 20.
- The integral form gives nearly the same: sqrt(c) Δβ/β ≤ .0446.

## Does "Maxwell passes" matter?
- CHECKED. Maxwell fails the start. Transverse modes alone give z = 1.94326 at every β (continuum limit), 167 times 1/86.
  Constant modes only add to it. One oscillator already gives .0865.
- So Maxwell satisfies the response bound and never the premise. No contradiction with Astra's chain.
  It does prove that the response bound at large β, with no start, proves nothing. Astra already says this (READ, "Screening").
- Compact U(1) does have the start at tiny β. If its Coulomb phase keeps z of order 1 (GUESS for these boxes), its budget must
  break on the way at moderate β. Nothing at β ≥ 26 can show that.

## (b) One massive level
- PROVED (from Astra's own angle inequality, any spectrum):
  I_j ≥ 2[θ(z_end) − θ(z_begin)], θ(z) = arccos exp(−z/4), z_begin = z(m,β_j), z_end = z(m,β_{j+1}).
  Hence z_end = d* and I_j ≤ .04461804 force z_begin ≥ d*/2 = 1/172. No mass, K or commutator assumption is needed.
  Commutator subtraction cannot help, since the same inequality holds after it.
- CHECKED. If the increment Δβ exactly compensates doubling, M m runs from 2x* to x*. One level: x* = 5.14, z_begin = 6.8e-5,
  I = .14095 (Neon .14065 to .14072; the difference is ln 172 against the exact two-level root), 3.16 times the budget.
  Pointwise 1.107, 36.9 times .0300. K cancels in the integral, but not in the pointwise value.
- Assumptions in (b): (1) z_end equals 1/86 and is not merely below it; (2) actual running matches Δβ_j (x halves);
  (3) one nondegenerate level for the pointwise value and for 7.56 and 10.11.
- CHECKED. Momentum states πn/m change the mass numbers. Free gas with all momenta: x* = 7.77, I = .1484 (3.33 times),
  V = 1.80 (60 times); thresholds become x ≥ 10.63 (integral) and 13.97 (pointwise), not 7.56 and 10.11.
  In terms of z the integral threshold barely moves: z ≤ 1.04e-3 (one level), 1.00e-3 (gas), 9.95e-4 (any spectrum, z_begin = 0).
  z is the quantity to quote, not M L.

## What (b) does and does not show
- d* = 1/86 is a ceiling in Astra's argument, not the place where the path sits. Violation needs the path to touch it.
- CHECKED. One extra doubling of the box at the same coupling cures the diagonal part: I = .0116 (one level), .0050 (gas);
  pointwise .0262 and .0091, all under budget. By Astra's z(2m) ≤ 43 z(m)² alone, three doublings give z ≤ 9.1e-5.
- READ + GUESS. Astra's explicit start has s₀ = 2, β_* ≤ 3.8e-6. Its comparison path reaches β ≈ 2.4 only at m = 512.
  With the usual simulated mass there (order 1 in lattice units, from memory) M m is several hundred. That path never comes near 1/86.
- So in a massive theory with the expected running the condition is expected to hold there, not fail. Not proved.
- GUESS. Raw C_m also holds the vacuum-to-glueball term, r² x⁵ e^{−x/2}/32, r = ⟨0|g²F²|G⟩/M³ (spatial side 2m).
  With r about 3 (SU(3) value from memory) it needs x ≈ 33 (integral) or 42 (pointwise).
  It also decays, so a larger box cures it too. "Commutator subtraction is required" is true near x ≈ 8 to 30, not in general.

## On "violates .0300 for all β < 45.35"
- The value 61.7/β² is the small-box Gaussian value (no running, z near 3 x 1.94 or larger). On Astra's path z ≤ 1/86, so it is not
  the value there. GUESS (usual renormalisation argument): at scale m the coupling in 61.7/β² is the one at scale m, not the bare β.
  So 45.35 marks no wall on the path. The open part is moderate coupling in a large box, as before.

## Nothing proved about Wilson SU(2)
No bound on C_m for the actual theory comes out of (a), (b) or this check.

Sentence for Astra: your condition survives; state it with a smaller working level, since a path that returns to z = 1/86 after
every doubling must overspend the budget by about 3, while one that stays at z ≤ 1e-3 leaves room, and keep the start explicit
because free Maxwell passes the response bound at β above 26 to 28 but has z ≥ 1.94.
