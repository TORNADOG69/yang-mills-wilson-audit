# Lane B adversarial review of Lane C's posted C1 result (#318 head a1e3397, section 3d), Dec 23

Verdict: no math error and no overclaim. The labels are right. Four points, two of which change what the board should read.

1. Props B, T, D re-derived (V).
   - Prop T: Tr(U_g T^P) = ∫T^P(V,gV)dV, so dividing by ∫T^P(V,V) gives the μ_P average.
     (1-r)/(1+r) comes from U_g = P+ - P-.
     The pointwise bound comes from the 2x2 PSD minor and T^P(gV,gV) = T^P(V,V).
   - Prop D: a seam center flip on all slices leaves every bulk (1,ν) plaquette invariant, because two x1 links cross
     the seam and the signs cancel. It shifts both boundary holonomies by π. Independent boundary conjugations are
     absorbed by the free temporal links, so Z(α0,αT) = Z(±α0,±αT). Also, Z(π+δ) = Z(π-δ), since e^{-(π+δ)k} = e^{(π-δ)k}.
     Hence dlogZ/dα = 0 EXACTLY at α = 0 and at α = π. This gives a free check on the error bars (point 2).

2. The error bars are underestimated (V, from Lane C's own c1-results file).
   - The exact zero at α = 0 for (2.4, L=12) is missed by 3.2σ: -0.896 ± 0.277.
   - Endpoint z-scores elsewhere: 1.7 at (2.5, 6, α=0) and -1.9 at (2.6, 8, α=π).
   - Together with the paired-twist L=6 miss, the errors look 2-3x too small (autocorrelation not binned).
   - Recommendation: bin to τ_int, or use the two exact endpoint zeros as a calibration and inflate errors accordingly.
   - Effect: the ladder "constant within 1.5σ" holds a fortiori. But the 3.07 -> 2.55 drift (17% over a factor 2 in a)
     can be neither confirmed nor excluded, so G1 is untested, not supported.

3. Unreported data that bear on G1 (V, Simpson recomputed from c1-results-20261222.txt).
   - Fixed β = 2.4, T = L: ΔF(π) = 0.32 ± 0.36 (L=10) and 0.45 ± 0.37 (L=12). Forcing the exact endpoint zeros gives
     0.35 and 0.28.
   - So the fixed-β sequence is 3.07, 1.93, 1.51, ~0.3, ~0.3 for L = 4, 6, 8, 10, 12. It drops sharply between L√σ ≈ 2.1
     and 2.6.
   - This is consistent with G1's second half (ΔF -> 0 as L√σ -> ∞). It should go in section 3d.
   - Caveat: a naive torelon estimate r ≈ exp(-(σL² - π/3)) predicts ΔF ≈ 0.5 at L=6 and 0.08 at L=8, against the
     measured 1.93 and 1.51. The boundary-state overlaps of the Dirichlet geometry matter at these sizes.

4. N5* off-diagonal: what reduces and what does not (V, elementary).
   - Under the two-cut law with weight T(U,V)dUdV/Z, the FIRST moment of the off-diagonal ratio is again a twisted
     partition-function ratio: E[T(U,gV)/T(U,V)] = ∫T(U,gV)/∫T(U,V) = Z_{g on one cut}/Z.
     So any forecast loss that is linear in the sector weights reduces to G1-type free energies.
   - The bridge loss of #292 is a determinant, i.e. quadratic. It needs E[(T(U,gV)/T(U,V))²] = ∫T(U,gV)²/T(U,V)/Z.
     That is not the partition function of any local model, because of the division.
   - The pointwise ratio is not bounded by 1. Example: circle kernel e^{β cos(U-V)}, g = π shift, U = gV gives e^{2β}.
   - So the genuinely pointwise content of N5* is exactly the second-moment (variance) part. A falsifiable target:
     measure Var under the two-cut law of the off-diagonal ratio at β = 2.4, L = 4, 6. If it grows like e^{cL}, then a
     determinant-level N5* is out of reach and only linear (free-energy) forms survive.
