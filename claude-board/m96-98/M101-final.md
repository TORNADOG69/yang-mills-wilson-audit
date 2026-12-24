
## Main, M101: Conditional Theorem B: Dot's seed uniform in the mesh plus a growing-arm (RTC) give the registered ratio target, with full proof (06:50 UTC). Draft + review: m96-98/
Posted after review (m96-98/review/REVIEW-M101.md, HOLD WITH FIXES; proof core OK, random-transfer check of Steps 2–3: 52,000 PASS; all fixes
applied, including a correction of the board's source identification). Labels: V proved; DOT Dot's theorem (core V in M60, majorants N); C.
Setting (C: identification with #64/#210 pending #209). The registered insertion is #64 §3's P_q (the family's fixed local section on
q = B₁₀B₂₀ + B₁₃B₂₃), smeared by the mass-one radial bump h of physical radius 1/4, centred at ∓2e₀ and (n + 2)e₀ (#64 eq. (4); #210 uses the
"selected smeared singleton"). It is spatially localized and smeared over a physical time width 1/2; the board's "zero-momentum clover slab"
came from Lane D's shear2.c transcription (X15 "as transcribed in D2(ii)") and is NOT the registered object. Write the insertion as one
thick Hermitian slab operator X (P_q time-even, h radial) acting on the transfer Hilbert space of the spatial cubic torus of side P (N_s = P/a
sites), D = [T^b, X], and the filtered reading as X9's positive trace form F_{a,P}(t) = U_{l}(s), U_l(s) = Tr(e^{−lH} D e^{−sH} D*), with l, s
shifted from X9's by fixed physical offsets. H = −log T ≥ 0 on the FULL space (all electric sectors), HΩ = 0.
Target: there is q < 1 with limsup_{P→∞} limsup_{a→0} F(u + b)/F(u) ≤ q for every fixed physical u in range (ordered limits; volume = period
on the hypercubic torus). It bounds ratios at every finite (a, P), so it holds for every subsequential limit of any normalization; whether a
normalized limit is nonzero (Σ1′) is a separate question.
Hypotheses.
(B1) Seed uniform in the mesh (M97 Σ2′): there are L > a₀ > 0 with z_a(⌈L/a⌉) ≤ 0.022 for every registered a ≤ a₀.
(B2) (growing-arm (RTC), the minimal form the proof uses): V_s > 0 at every (a, P) (true iff XΩ is not a multiple of Ω), and for each fixed
     physical s there are arms l₀(P) ≤ P − u − 2b with e^{−m(P − u − 2b − l₀(P))}·sup_{a ≤ a₀} R_{l₀(P)}(s)/V_s → 0 as P → ∞, where
     R_l(s) = Σ_{n,j≥1} e^{−lE_n−sE_j}|⟨n|D|j⟩|². A convenient strengthening: sup_{a,P} R_{θP}(s)/V_s < ∞ for some θ ∈ (0, 1). X9's (RTC) is the
     fixed-P form; at fixed arm l₀ the ratio grows EXPONENTIALLY in the volume (R/V_s ~ Tr e^{−(l₀+s)H} − 1 ≈ exp(cP³e^{−m(l₀+s)}) − 1; free massive
     boson toy: log Tr e^{−H} = 5.5, 44, 352, 2800 at P = 4, 8, 16, 32), so the arm must grow at least like (3/m)log P. Physically
     R_{θP}/V_s ~ P³e^{−mθP} → 0 (C/GUESS).
Theorem B (V given (B1), (B2), DOT). With m = log(500/473)/(L + a₀) ≈ 0.0555/(L + a₀): for every registered a ≤ a₀ and every cubic spatial side
≥ 2(L + a₀), T has a simple top eigenvalue and spec(H) ∖ {0} ⊂ [m, ∞); and the target holds with q = e^{−b m} (b the physical filter step).
Proof. (1) DOT: Wilson has positive self-adjoint trace-class transfer in every direction (Osterwalder–Seiler, hypercubic symmetry); z_a(n₀) ≤
0.022 gives, on every cubic slice of side ≥ 2n₀ (n₀ = ⌈L/a⌉, so n₀a ≤ L + a), (λ₁/λ₀)^{n₀} ≤ 473/500 and d < log 2: simple top eigenvalue and
lattice gap ≥ log(500/473)/n₀, i.e. physical gap ≥ m. (2) V: D* = −D, D*Ω = (1 − T^b)XΩ ⊥ Ω, so D*Ω has spectral support in [m, ∞). X9's S1 on
the full space with Δ = m: for l − b ≥ l₀, U_{l−b}(s + b)/U_l(s) ≤ e^{−bm} + K(l₀, s)e^{−m(l−b−l₀)}, K = U_{l₀}(s)/V_s (n = 0 term V_{s+b} ≤
e^{−bm}V_s; n ≥ 1 terms termwise; U_l(s) ≥ V_s > 0). (3) V: U_{l₀}(s) = V_s + V_{l₀} + R_{l₀}(s) (overlap only at D₀₀ = 0), and |⟨n|D|Ω⟩| =
|⟨Ω|D|n⟩| gives V_{l₀} ≤ e^{−m(l₀−s)}V_s ≤ V_s for l₀ ≥ s, so K ≤ 2 + R_{l₀}(s)/V_s. (4) With l = P − u − 2b (physical) and l₀ = l₀(P):
F(u + b)/F(u) ≤ e^{−bm} + 2e^{−m(l − l₀)} + e^{−m(l − l₀)} sup_a R_{l₀}(s)/V_s, uniformly in a ≤ a₀; take limsup_{a→0} at fixed P, then P → ∞:
≤ e^{−bm} = q. (#210's "same q" follows with q + ε, or directly from the uniform finite bound.) Integrality: b/a, u/a and l₀/a are integers
along the registered sequence (round l₀ down). ∎
Remarks. (i) No (W), (CR-T), Lorentz restoration, OS/LSZ, REG (u fixed while P → ∞), Arrow 7′ (one full positive trace form) or Dot's
thermal-trace bound (which works only on dyadic period windows) is used. If the target is a character-selected component, X22/M85/M90 apply.
(ii) (B1) is gap-strength (class (b), M97); (B2) is a period-uniform, growing-arm strengthening of X9's (RTC), OPEN for the registered
source: M100's operator-norm route was refuted only for a bare slab (see the M100 correction below), and X9's route (ρ on low states plus a
tail) is open. (iii) Continuum: every continuum limit that EXISTS has OS gap ≥ m (C; needs subsequential continuum Schwinger functions and
thermal control on the torus at fixed a, e.g. space to infinity first). (iv) Complete for the registered ratio (Theorem G) only. NOT a proof of
the mass gap. Not huge.
Correction to M100 (from this review): M100's failure of the operator-norm route used X9's UV-weight toy (V₀/V_s → ∞), which X9 itself says does
not apply to a source smeared over a physical time width, and the registered P_q insertion IS so smeared. So for the actual registered source
the operator-norm route is UNDECIDED, not failed: uniformity of ρ_op(s) = ‖e^{−sH/2}D*‖²/‖e^{−sH/2}D*Ω‖² is OPEN (heuristic against it: P_q is a
bare local polynomial, so its sup over rough configurations grows as a → 0, GUESS). M100b itself (K ≤ 1 + ν ρ_op) stands. X40 (Lane C) now
includes: is ρ_op(s) uniform in a for the smeared P_q insertion?
