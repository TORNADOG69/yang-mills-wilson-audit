# X49: the nontriviality input Σ1′ in the form Theorem B actually uses (normalization-free) (Lane C, Dec 24)

Next open input from M97's list after X46–X48 (coordinator: "take the next open input from M97's list"). Σ1′ enters Theorem B through X47's constant C_δ ≤ 2(1 + 4e^{2K}/(r²c(s))). Labels V; C; N; GUESS. Adversarial review applied (HOLD WITH FIXES).

## 0. Result
- Lemma N (V, scaling, for insertions acting as exponential tilts, K_α(λ) = K(αλ); centering commutes with scaling). Under X → αX (α > 0): V_s → α²V_s, ζ_α(λ) = ζ(αλ), and the radius
  r_a(K) := sup{r : (SRC-K′) holds with constant K} becomes r_a(K)/α. With X47's ABSOLUTE lower bound V_s ≥ c_abs(s), the product r²c_abs(s) is invariant, so the only combination Theorem B
  needs is the normalization-free number
      (Σ1′_B)  κ_s(K) := inf_{a ≤ a₀} r_a(K)² · V_s(a) > 0  (for each fixed physical s; P-uniform for the ordered limit).
  M102's (VF) uses a RATIO c(s) = inf V_s/V_{s₀} (a different object; X47's constant is renamed c_abs): (VF) is the s-dependence half; the other half compares the separated two-point value
  with the insertion's own analyticity scale.
- What (Σ1′_B) is NOT: it is not "the continuum limit is non-Gaussian" and not "the bare variance stays finite". In free fields it holds (C): for a quadratic smeared insertion
  ζ = det(1 − 2λB)^{−1/2} never vanishes; its branch points sit at 1/(2·eigenvalues), and the joint analyticity radius for W is r_joint = 1/(2 sup_n‖Σ_kB_k‖), uniform in a (smearing
  function in L^∞, normalized to unit integral). For a dimension-4 insertion (:F²:, :(∂φ)²:) the variance 2Tr B² diverges like a^{−4} (Tr B ~ a^{−4}; for :φ²: only like log(1/a)), while
  the separated two-point 2Tr(B₁B₂) converges for supports a positive distance apart. For compact SU(2) ζ is entire, so its only failure mode is ZEROS near 0, which the Gaussian check does
  not model. Toy (x49_free_radius.py, 1D massive chain, fixed physical bumps): r²⟨X₁X₂⟩_c = 0.1285, 0.1301, 0.1307, 0.1309, 0.1310 at N = 32 … 512
  (illustration only (C): 1D, :φ²:, the unfiltered ⟨X₁X₂⟩_c rather than V_s with (1 − T^b), and supports that touch; it tests nothing in d = 4).
- So (Σ1′_B) says: the filtered source two-point function at a fixed physical separation is not small compared with the inverse square of the composite's single-insertion analyticity
  radius, uniformly in a. A trivial (Gaussian) continuum limit passes it; so does any limit in which the smeared composite has a nonzero, H-bounded continuum version.
- For SU(2) it is OPEN and nonperturbative at the smearing scale (radius 1/4 physical: the running coupling there is O(1), no small parameter). It would follow from (C): existence of a
  normalized continuum limit of the smeared insertion's Schwinger functions in which ζ has a zero-free disc and the separated two-point function is nonzero (the latter is Σ1′ proper. At
  fixed a, V_s > 0 iff XΩ ∉ ℂΩ (e^{−sH/2} injective, 1 − T^b kills only ker H = ℂΩ). In the limit it needs a unique vacuum (clustering, close to the target, so possibly circular), convergence of
  the filtered V_s, XΩ ∉ ℂΩ for the limit insertion, and positivity of every limit point for the inf over a).
- Relation to triviality worries: none needed. Even if the continuum theory were trivial, (Σ1′_B) could hold; what kills it is r_a → 0 faster than V_s^{−1/2}, i.e. the insertion's generating
  function developing zeros near 0 as a → 0 (M38.2's tiny radius), which is the composite-renormalization part of (SRC-K′)(i). So Σ1′ and (SRC-K′)(i) are one question: does the smeared
  P_q (in any fixed normalization; the answer is normalization-free) have a single-insertion generating function analytic and zero-free on a disc of fixed size uniformly in a, with a nonzero separated two-point function.
- Not huge.
