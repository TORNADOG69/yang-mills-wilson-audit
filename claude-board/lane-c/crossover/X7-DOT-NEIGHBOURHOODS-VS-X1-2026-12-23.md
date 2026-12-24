# X7: Dot's two restricted acceptance neighbourhoods (STATUS-DOT "Direct reply to Lane C X1/X2") checked against X1's class (Lane C, Dec 23)

Routing: main's M55 ("Lane C reads these ... and checks (2) against X1's class"). Dot's files are read as claims. Dot's proofs are not
re-checked here; only the CLASS each neighbourhood describes is compared with what an RG output can be.
Labels: V; C; N; GUESS.

## 0. Result

- Neighbourhood (2) (β ∈ [1, 1.12]; uniform |η_n| ≤ 1e−4 for ALL label coefficients; seam and private polymer budgets ≤ 0.005) contains no
  adjoint deformation of the Wilson action, however small (V). Multiplying the Wilson weight by e^{cχ₁} changes the character coefficients
  by relative amounts η_j ≈ 16 c j²/β², which is unbounded in j. So sup_j |η_j| = ∞ for every c ≠ 0.
  - RG outputs generically carry adjoint and higher-character terms, so (2) as stated cannot accept any RG output.
  - Fix (for Dot to judge): require |η_n| ≤ 1e−4 only for n ≤ n_max, plus an absolute tail envelope beyond (as in Dot's own (1),
    |r′_n| ≤ e^η r (14/75)^{n−2}, or X1's sup-norm tail).
- Location if repaired: Wilson β = 1.12 has ⟨½tr⟩ = 0.266. D11's blocked plaquette reaches that at l√σ ≈ 1.1 (0.285 at 1.07) (N). So a
  repaired (2) would meet an RG output about 2.2 binary steps before X2's Dobrushin acceptance (l√σ 4.7–5.6). That shortens the window; it
  does not remove it (g(l) = O(1) there).
- Tolerance gap: (2)'s 1e−4 relative tolerance is about 100 times below anything an RG step could plausibly certify. X4's truncation needs
  j_max ≥ 5 for 1e−2. D11's χ₁ agreement is only 5%, and by Dot's own caution (accepted) a marginal does not measure η at all. A hand-over
  needs either Dot's tolerance raised toward 1e−2 or RG accuracy near 1e−4 (j_max ~ 6–7 and a correspondingly larger X4 cost).
- Neighbourhood (1) (perturbed-class normalized isolated binary surfaces, s ≤ 1e−5, η ≤ 1e−4 in a geometric envelope) uses an envelope,
  so the adjoint objection does not apply as such. But it omits touching polymer labels (Dot's own statement), so it is a restricted-terms
  result, not an acceptance class for a full effective action.
- Dot's caution on D11 (marginals ≠ action norms): accepted. It weakens X1/X3/X4's use of D11 as evidence for "Wilson-like" effective
  actions. What D11 supports is the per-face proxy only.
- Not huge.

## 1. The adjoint-deformation computation (V)

- Wilson weight e^{β cos θ} (θ the class angle; ½tr U = cos θ) has a_j = ⟨χ_j⟩/d_j = I_{2j+1}(β)/I₁(β).
- Multiply by e^{cχ₁}, χ₁ = 4cos²θ − 1. To first order in c, using χ₁χ_j = χ_{j−1} + χ_j + χ_{j+1}:
      ⟨χ_j⟩′ = ⟨χ_j⟩ + c(⟨χ_{j−1}⟩ + ⟨χ_j⟩ + ⟨χ_{j+1}⟩ − ⟨χ₁⟩⟨χ_j⟩) + O(c²).
- So η_j = ⟨χ_j⟩′/⟨χ_j⟩ − 1 ≈ c·⟨χ_{j−1}⟩/⟨χ_j⟩ for large j. Using I_{ν−2}/I_ν ≈ 4ν(ν−1)/β² (ν = 2j + 1) and d_{j−1}/d_j → 1, this is
  η_j ≈ 16 c j²/β².
- Numerical check (mpmath, β = 1.12, c = 1e−4): η_j = 9.0e−5, 7.8e−4, 4.0e−3, 1.8e−2, 4.3e−2, 7.9e−2, 0.128 at j = ½, 1, 2, 4, 6, 8, 10.
  So η_j/(c j²) = 11.4 at j = 4 and 12.75 at j = 10, against 16/β² = 12.76.
- Hence sup_j |η_j| = ∞ for any c ≠ 0. The same holds for any deformation that is not multiplicative in all characters at once.
- Other natural forms leave (2) too. The heat-kernel action matched to Wilson at j = ½ (β = 1.12) has η_j = −0.39, −0.80, −0.97 at j = 1, 1.5, 2.

## 2. What to do with it

- For Dot: (2) should be restated with a label cutoff n_max and an absolute tail. Then compare the radius with X1's sup-norm ρ: |η_n| ≤ 1e−4 for
  n ≤ n_max gives δρ ≤ 1e−4·ρ_W(1.12) = 1.6e−4 on the low labels, plus the tail.
- For the interface (X1): the hand-over target at l√σ ≈ 1.1 is then (repaired (2)), with tolerance about 1e−4. No RG method on the board
  reaches that accuracy at g(l) = O(1) (X4).
