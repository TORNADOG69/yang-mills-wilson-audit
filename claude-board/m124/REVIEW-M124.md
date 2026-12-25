# REVIEW of DRAFT-M124 (adversarial, Dec 25)
Reviewer did not write the draft. Read: DRAFT-M124, box_by_entry.py (run, reproduces §0(i)), M106, M113, M120, M121, M123, X59 + its
REVIEW, theorem-b/CONDITIONAL-THEOREM-B.md, lane-b/b44 notes (for the d_r and h3 definitions). Rerun with momentum states:
/tmp/rev124/var.py (numbers below). No web; literature from memory is labelled.

Verdict: HOLD WITH FIXES. The core implication (ii) is right. The exponent in (iv) is wrong. The floor in (iii) mixes two different
ratios. The conclusion claims too much ("whatever aspect", "no threshold improvement", "the seed IS").

## (1) §1 proof of (ii)
- Flux sectors are all in Tr(P_G T^t): OK (V). P_G averages only over strictly periodic gauge transformations. The center transformations
  Ω_m (multiply the links crossing one plane by −1) are a global symmetry of the Wilson action. They are not gauge transformations, so
  P_G keeps every eigenspace. Polyakov loops show this: ⟨P⟩ = 0 exactly by center symmetry, but the correlator of a loop winding
  spatial axis j decays along the transfer axis as e^{−τE_{e_j}}, which is nonzero, so the e_j sector is present. This agrees with X59's
  review (Ω_m commutes with T and P_G) and with b44's definition of h3 ("all gauge-invariant (all center/electric) states").
- ν ≥ Σ_{e≠0} e^{−tE_e}: OK (V). FIX: drop "simple at the sizes considered; if not, ν is only larger". The Wilson transfer kernel is
  strictly positive, so by Perron–Frobenius λ₀ is simple and lies in e = 0 on every finite lattice (X59 review fix 1a). Say that instead.
- d_r ≥ (r − 1)log(1 + ν(T)): OK (V). It uses ν(rT) ≤ ν(T) for r ≥ 1, and d_r = rB(T) − B(rT) matches Dot's d_r (b44 notes).
- c(r, e) values: OK. e^{.0232} − 1 = .02347. h2 = ν(2) on 3³ and h3 = ν(3) on 4³ are direct caps. z(3,4) = (4/3)B(3) − B(4) gives
  e^{.0141} − 1 = .0142.
- "3 degenerate single-winding sectors": OK (V) for cubic S. The cubic symmetry of S commutes with T and permutes e₁, e₂, e₃. This needs
  S to be cubic, and every listed entry has a cubic S.

## (2) (iii)
- Inequality direction: OK. An upper bound on E gives a lower bound on M.
- E₁(M) ≤ σM: FIX the label. It is C (Monte Carlo plus effective-string theory, i.e. a negative Lüscher term; femto-universe at small M).
  It is not proved, and σ is the infinite-volume tension, so using it in lattice units also needs a scale identification (C). Write
  "C, MC/EFT evidence" in place of "believed for all M".
- Algebra: FIX. The draft uses r for two different things: the defect ratio (which sets c) and the aspect k = M/T (which sets T). They
  are equal for the listed entries but not in general. M113's aspect-4 seed (B1₄), which Theorem B §121 cites, has r = 2 and k = 4. The
  general floor is M ≥ (k·log(3/c)/σ)^{1/2}. Floors: (B1) 3.11; odd-3³ 2.96; 4³ h3 2.94; 4³ z(3,4) 2.67; (B1₄) (c = e^{.1835} − 1
  = .201) 3.29.
- "≈ 2.4 in the most favourable case (c = .0087, r → 1)": REFUTED as stated. No entry has c = .0087 with k = 1. For a defect entry, as
  r → 1 we get c = e^{e/(r−1)} − 1 → ∞ and the floor disappears. Replace with "the smallest floor among the board's entries is 2.67
  (z(3,4))".

## (3) (iv) literature (from memory, C; not checked against sources)
- Lüscher 1983 (NPB 219): electric-flux energies vanish to all orders of the small-volume expansion, because the center-related classical
  vacua are perturbatively degenerate. The splitting is nonperturbative.
- van Baal–Koller (Ann. Phys. 174 (1987); NPB 1988): the splitting comes from tunnelling along the abelian constant-mode (toron) valley
  through the one-loop barrier. The kinetic term is ~g²/L and the barrier ~1/L, so the WKB exponent is ~1/g: E_e ∝ exp(−S/g(L)), with
  S ≈ 12.5 for SU(2) (number from memory, GUESS). FIX: "exponentially small in 1/g²" → "in 1/g". exp(−8π²/g²)-type suppression belongs
  to instanton tunnelling (θ-dependence), and exp(−4π²/g²) to fractional instantons in twisted boxes. Neither is the leading effect for
  electric flux in the periodic box.
- Near the edge of the window (z ≈ 4–6, ℓ√σ ≈ 1.3–1.7) the flux energies are no longer exponentially small. They rise toward the lattice
  values, which the femto-universe Hamiltonian matches. The conclusion inside the window for T ≤ M does not need the exponent: it follows
  from (iii). At M ≈ 1.5 the condition needs E₁ ≳ 4√σ, while E₁ ≤ σM ≈ 1.5√σ. OK with that reasoning (C).

## (4) (i) model numbers
FIX. The script omits torelon transverse momenta and glueball momentum states. X59's review found this undercounts the flux tower about
5×. With both added (var.py): (B1) M = 4.20, odd-3³ 3.43, 4³ 3.33–3.38. The draft's (B1) value of 3.55 contradicts the board's own
4.0–4.6 (M113) and 4.18 (X59, L = 2.09). The flux share at the (B1) threshold is 0.39 (X59: 0.36). For the 3³/4³ caps it is 0.82–0.88.
Report 3.3–4.2 and say the gain from the shorter aspect is about 20%.

## (5) Scope of the conclusion
- Theorem B″ (B1) and B′ (B1_ev) use the same aspect-2 seed at .022 (c = .0222), so they are covered. So are (B1₄), (B1_mix) and Dot's
  β = 1 caps. OK; list them explicitly. (EB_δ) and (H4) are not seeds and are not covered.
- "whatever aspect": overreach. FIX: restrict to T ≤ M (k ≥ 1). For T > M the condition reads T ≥ log(3/c)/E₁(M_s). A long time extent
  can meet it inside the window, with T of order the inverse tunnelling rate. Femto-universe levels make it checkable there. What blocks
  such shapes is the recursion (M113 §5's open k ≤ 1/2 question), not the flux sector. Cite that.
- "no ... threshold improvement": overreach. The floor shrinks as c grows and disappears at c ≥ 3. Say "with the board's thresholds".
- Projected or twisted variants: the §2 caveat is right in substance, but the reason should be sharper (C).
  - Projecting to e = 0 for transfer along axis i makes Z, read along any other axis k, equal to (1/4)·Tr over a direct sum of 4
    magnetically twisted spaces. The 1/4 breaks d_k ≥ 0, so (T) fails.
  - The fully symmetric variant (1/8)Σ over all 64 twists does satisfy (T). Its excitations are the 7 magnetic-flux vacua, which are
    near-degenerate in the confined large volume ('t Hooft). So a seed for it would contradict Dot's own conclusion (ν → 0) and cannot hold.
  - M113 already disposes of twisted seeds without the Ω split (positivity fails).
- "the seed IS a finite-box electric-flux confinement statement": FIX to "contains one as a necessary part". For (B1) the neutral-sector
  share is the majority (about 60%, X59 corrected). Do not cite M121's 90% as holding for (B1).
- (v): label it C. The range becomes 2.7–4.2. Add that a neutral-sector glueball bound is needed as well (X59). Drop "the precise physics
  content".

## (6) Labels
(ii) V OK. Cubic degeneracy V OK. (iii) → C (not C/GUESS: its only extra input is E₁ ≤ σM, which is C). (i) GUESS OK, numbers fixed as
above. (iv) C from memory, with the exponent corrected. (v) → C. Title: restrict to "aspect ≥ 1 purity seeds at the board's thresholds".
