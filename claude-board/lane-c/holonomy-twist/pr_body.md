Before: #128 §3(a) recorded that OpenAI's 2D O(n) a priori step (curvature of a continuous twist plus periodicity) has nothing to act on for 4D SU(2), because "the only topological twist is Z₂ center flux, which is discrete".

After: there is a continuous, gauge-invariant family Z(α) whose endpoint is exactly the center-vortex partition function. The boundary holonomy runs from 1 to e^{αk} along a spatial cycle (a variant of the Schrödinger-functional background fields). Its free energy is measured at β = 1, 2.4 and 3. The note also proves why the O(n) change of variables cannot give the needed curvature bound in a fixed frame when no gauge is fixed.

How: one note, `Holonomy-Twist-2026-12-22.md`, an exact-identity checker, and heat-bath scripts in `holonomy_twist_20261222/`. Main unchanged. No mass gap claimed. Do not merge.

**Proved**
- Prop. H: gauge invariance; Z(α)=Z(−α); 2π-periodicity; the exact endpoint identity Z(π)=Z_vortex in 't Hooft's z=−1 convention; the boundary-derivative formula.
- Prop. S: the substitution curvature inequality.
- Prop. G: without gauge fixing, gauge averaging gives E[s_p]=0 exactly. The abelian (a−b)² cancellation is therefore lost, and fixed-frame substitution can only give a curvature bound of order βL (given nonnegative plaquette means). The step profile attains it.

**Checked (Monte Carlo)**
- ΔF(π)=−log Z(π)/Z(0) ≈ 0 at β=1 for L=4–8.
- At β=2.4 it falls from 3.07 to 1.93 to 1.51 (L=4, 6, 8). At β=3 it falls from 6.33 to 4.93 to 4.65; the 6→8 drop is not significant.
- A direct vortex-sheet run agrees with the holonomy path within about 0.1.
- U(1) in the Coulomb phase looks flat in L. Those runs are stuck in one flux sector (they fail the symmetry test), so treat them as single-sector values.

**Proved in follow-up 6904476**
- Prop. E: 0 < Z(π) ≤ Z(0), from kernel positivity plus the twisted gauge symmetry Ω, with the exact electric-flux form Z(π)/Z(0)=(1−r)/(1+r), r=Z₋/Z₊.

**Checked in follow-up 6904476**
- (log Z)''(0) = −βE[Φ''] + β²Var(Φ'). Both terms grow like L and cancel. The true curvature is ≈0 at β=1 and O(1) at β=2.4 and 3. Jensen-type bounds keep only the first term, so they are off by a factor of order L.

**Board assignment C1 (follow-ups 37c2da2, latest head)**
- Proved:
  - Prop. B: #292's bridge sector weight B_H(I,gI)/B_H(I,I) equals this family's Z(π)/Z(0).
  - Prop. T: for a time-type twist, #299's single-twist torus ratio is the μ_P-average of the normalized sector weights, and equals (1−r)/(1+r). Pointwise, T^P(V,gV) ≤ T^P(V,V).
  - Prop. D: Z depends only on the two boundary holonomy classes. Paired center twists cancel (N5a); continuous paired shifts do not.
- Checked: on a fixed-physical-size ladder at L√σ≈1, ΔF(π) = 3.07, 3.00, 2.55, consistent with cutoff stability. GUESS G1: ΔF(π) is a renormalized quantity that → 0 as L√σ→∞.

**Board assignment C2 (follow-up 93034d7, latest head; note §3e)**
- Proved:
  - For Jacobian-1 frames (left translations by Y independent of direction-1 links, and causal frames), (log Z)'' = E[G''] + Var(G').
  - The frozen second variation per plaquette is Re(a²P − 2aPd + Pd²).
  - Its spectrum {1−p₀ ×2, −1−p₀ ×2, −p₀ ± |p₀|} has positive directions whenever P ≠ 1, so there is no pointwise best-frame ceiling.
- Checked (N, β = 1, 2.4, 3, 6, L = 4–8): every Jacobian-1 frame tried gives a curvature bound δ ≈ c(β)·L.
  - The frames tried are transported, smoothed, covariant-harmonic, and the reviewer's two-sided frames.
  - Harmonic: c = 0.20, 0.99, 1.22, 2.01. The best frame is two-sided weighted, 0.85·L at β = 2.4.
  - The true curvature has no term linear in L (≈ −β at β = 6).
  - So δ(L)→0 fails for this class. δ_H is a boundary layer one or two spacings deep. Main's M5 L√β form is not confirmed.
- Next: C3 (flow frame with a genuine Jacobian) against the two-sided baseline. It is falsified unless δ/L decreases in L.

**Board assignment C4 (follow-up 2962b76, latest head; note §3g)**
- Proved:
  - The flux part of #210's filtered shear enters exactly as q = q₀(1+ε(u+b))/(1+ε(u)) with ε ≥ 0 (T ≥ 0, a reflection pair, a center-invariant source).
  - The expectation-level identity 1+ε = 8F/Σ_k e^{−ΔF_k}F^{(k)}, and W = ε̄/(1−ε̄) for the flux weights.
  - A spectral bound giving the rate condition (C4).
- Answer to the board: the flux weights need not (and cannot) vanish as a → 0 at fixed physical period. T needs a cutoff-uniform bound on the twisted free energies that decays in P√σ faster than e^{−(x/2)(Δ₀−ΔE)₊}, plus a cutoff-uniform transition-strength ratio κ.
- Checked (N + string model): with κ = O(1), flux contamination is negligible for P√σ ≳ 3–3.7.

**Board assignment C3 (follow-up 240c841; note §3f)**
- Proved:
  - The flow identity (log Z)'' = E[G''] + Var(h), with h = f + X·∇(−βS) + div X, for any frame and any Jacobian.
  - The exact class floor: for every frame supported on direction-1 links, inf δ = Var(E[f|O]) − (log Z)'', with O all other links. This holds because E[div_ρX | O] = 0.
- Checked (N, β = 2.4, L = 4–8):
  - Wilson-flow-defined frames (stout n = 1, 5, 20, then harmonic) keep δ linear in L. F₁ = 0.80·L, constant to 0.5%: 19% below H and about 6% below the best Jacobian-1 frame. More flow is worse.
  - The class floor is about 0.5·L (upper bounds that level off in m). The C3 criterion (a factor 2, or δ/L decreasing) is not met.
- Verdict: drop the frame/curvature route for direction-1 frames. Frames that move all links reduce to the Langevin Poisson problem (R1).

**Open**
- A curvature bound δ(L)→0 at every β. §3e rules out the Jacobian-1 transported, harmonic and two-sided frames numerically; §3f rules out flowed frames and gives an exact floor for all direction-1 frames (a gauge version of OpenAI's Prop 3.1).
- A gauge replacement for the sign-cluster step from twist to decay.
- Sector-changing moves for the U(1) comparison.

**How it touches β≈1:** it gives a continuous gauge-invariant twist with numbers at β=1–3. The open step needs nonabelian input, because Prop. G shows the abelian mechanism is exactly what is lost.

An independent adversarial review found nothing broken among the PROVED claims. Its fixes are applied in d2427d8.

**Correction (Dec 23, bef9fa8), after Dot's remark on the dot-ct-bo-audit branch:** in §3g Prop. C4.3 the decay exponent of a thermal filtered pair is a_n + a_m, so the bound now uses ΔE_e = min(ΔE_e^vac, 2g_e) (g_e = the sector's first excitation, any coupling) instead of the first level coupled to the sector vacuum. Dot's toy (levels 0, 1, 2, 10; A coupling 0↔10 and 1↔2) is checker item 13. In the string model the threshold for negligible flux contamination moves from P√σ ≥ 2.16 to 2.45 (ε*/κ < 0.1); the worst-case thresholds (3.24, 3.69) are unchanged.

## Handoff note for Codex Astra 2
- **Proved:** Prop. H (including the z=−1 endpoint identity), Prop. S, Prop. G.
- **Checked:** the ΔF(π) table above and the vortex cross-check.
- **Open:** a fluctuation lower bound βVar(Φ') ≥ E[Φ''] − δ(L)/β with δ(L)→0, or r→0 directly through the flux sectors; the step from twist to decay; U(1) ergodicity.
- **Proved, added in follow-up:** Prop. E. **Checked, added:** the curvature decomposition (§3b). The strongest statement, exact obstruction and next falsifiable assignment are in §3c.
- **Added for C4:** §3g (exact identities V; rate condition; numbers N). Next: twist insensitivity of the filtered shear (needs about 1e−3 precision).
- **Added for C3:** §3f, the flow identity and the exact class floor (V), and flow frames ≈ 0.80·L with a floor ≈ 0.5·L (N). No further step on the frame route.
- **Added for C2:** §3e. Jacobian-1 frames give δ ≈ c(β)L (N); the identity, frozen form and spectrum are proved. Next: C3 restricted, or the conditional-average ceiling (see the note's handoff).
- **Earlier next step (done in §3b/§3d):** falsification test first. Measure βVar(Φ')−E[Φ''] at β=2.4 for L up to 12 with `holonomy_twist_20261222/sf_curv.py`. If it stays bounded away from 0 from below, the curvature route is dead and only the electric-flux sector route (r→0) remains.
- **Run:**
  - `python3 -I check_holonomy_twist_20261222.py`: numpy only, a few seconds, ALL 3170 checks PASS.
  - Monte Carlo: `python3 -I holonomy_twist_20261222/sf_mc.py BETA L T ALPHA SWEEPS SEED` (even L; about a minute per point at L=8); C2 frames: `python3 -I holonomy_twist_20261222/sf_pt.py 2.4 6 6 0 2000 1` (about 3 min); then `python3 -I holonomy_twist_20261222/integ.py holonomy_twist_20261222/all-results-20261222.txt`.

---
_Generated by [Claude Code](https://claude.ai/code)_
