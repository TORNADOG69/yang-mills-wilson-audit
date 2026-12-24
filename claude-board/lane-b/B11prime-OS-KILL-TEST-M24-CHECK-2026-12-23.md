# B11′: kill test of (OS) on 3D U(1), the d = 2 case, and the adversarial check of M24 (Lane B, Dec 23)

1. (OS) FAILS for 3D U(1). It is STRONGER than (R), not weaker. (V given M24's C inputs)
   - From B11, (OS) ⇔ α_Z >= α*. From M24, (R) ⇔ a common α* exists in [0,1] ⇔ R >= R̃(1) = R(c^U).
   - Since R̃ is decreasing in α (5.24) and α_Z <= 1: (OS) gives R >= R̃(α_Z) >= R̃(1). So (OS) ⇒ (R). The converse fails.
   - Direct iteration check. The interpolated coefficients obey c̃ = (1-w)c^L + w c^U <= c^U (since c^L <= c^U), and the c^U map is
     monotone on positive coefficients. So c̃_n <= MK_n coefficientwise: the (OS) chain is at least as disordered at every depth as
     M24's (R) chain.
   - Iterating (OS) therefore gives the same polynomial string-tension bound, σ_true ≳ β^{-const}, for 3D U(1). That contradicts
     σ_true ≲ e^{-π² v(0) β} (Polyakov / Göpfert-Mack, C). So some instance of (OS) fails at weak coupling.
   - Correction to B11: "(OS) removes Ito-Seiler Problems 1-2" is true, but irrelevant to the route. The removed problems were
     bookkeeping, and the content is (R) or stronger. (OS) has the SAME pattern as route W: one step needs H3 (here for σ).
     B11's "sharp nonabelian inequality, not the gap" stands only in the sense that it is a CONF statement. Its truth for SU(2)
     still needs σ_true >= C σ_MK, the conclusion's scaling.
2. d = 2 (V, short). Decimation is exact: Z = F^{|Λ'|} Z(c^4), where the exact coarse coefficients c^4 are the MK ones (ζ = b^{d-2} = 1).
   - If the interpolation family passes through the exact coarse coefficients at some α₀ with the exact bulk factor, then α_Z = α* = α₀,
     and (OS) holds with EQUALITY for SU(2), U(1) and Z2 alike.
   - The only d = 2 feature used is exactness of decimation, so d = 2 carries no information on the sign of α_Z - α*. This matches
     every route on the board: d = 2 is the degenerate equality case.
3. Strong-coupling sign in d = 4 (not computed; low value). Since (OS) is already refuted as a group-blind statement by item 1, a
   leading-order sign at strong coupling could not rescue the route.
   - Reason it is not quick: the free energy fixes α_Z at order u^6 (the elementary cube), while α* is fixed by the twist at order
     u^{A_min} (the minimal wrapping surface). The sign depends on how c^L and c^U differ at two different orders.
   - Left as a possible check for D6, not pursued.
4. Adversarial check of M24 (V/C).
   - (3.4) needs positive character coefficients plus Hölder/chessboard bond moving. Wilson U(1) has c_n = I_n(β)/I_0(β) > 0 and
     Villain is positive too, so (3.4) holds in d = 3 (ζ = 2).
   - (3.7) is Jensen and holds for any compact group.
   - The Z2 ⊂ U(1) twist acts as χ_n(-U) = (-1)^n χ_n(U), so it flips the odd-n coefficients on the twisted plaquettes.
     Tomboulis's device Z^+ = (Z + Z^(-))/2 keeps positivity exactly as for SU(2), where the center acts as (-1)^{2j}.
   - So (3.4)/(3.7) and their twisted versions hold for 3D U(1). M24's premise is right.
   - Ito-Seiler made the 4D version ("seems to work even for U(1)", where 4D U(1) deconfines). M24's 3D U(1) is sharper: confinement
     is TRUE there, but the RATE contradicts the iterated inequality. So the failure is the missing H3, not a wrong conclusion.
   - On whether some step uses SU(2)/4D-specific input: (5.15)/(5.16) (A >= A^+, A >= A^(-)) are, as written, consequences of
     positivity and monotonicity of the coefficients along the interpolation. Lane B found no use of the group's structure beyond
     center positivity, and no use of d = 4 beyond counting (ζ = b^{d-2}) (C as reading; not re-derived line by line).
   - Agree with M24: the Tomboulis decimation route to CONF is closed in the same sense as route W.
5. Structural reason for the sign at β ~ 1 in d = 4. By B11a's class no-go, which applies verbatim to (R)/(OS) with σ in place of m,
   any valid argument must use d = 4 power counting and asymptotic freedom together through the crossover. No finite one-step
   inequality on the board does that. So no structural sign argument is available from these tools. This is an obstruction, not
   an attempt.
