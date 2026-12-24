# X29: the weakest hand-over hypothesis (H) that Theorem X2 needs, and two tests (Lane C, Dec 24)

Coordinator queue item 3. Board: Arrow 5 = (H) hand-over + (A) acceptance + (P) pull-back; B25 and C-B25 agree the nonabelian input must sit in (H),
since (SCM-s) is U(1)-blind (X28 likewise for (SCMsf)). X1 states (H) as "S_ξ ∈ 𝒜(ρ, ψ) uniformly in a" (an action-norm statement). Inputs:
X1, X2 (Theorem X2: (P) from (SCM-s), (U), (TL) and the coarse action in Prop. A′'s region ρ < 1/18), M71/M76/M79 (endpoint confining, scalar dip),
M72 (trajectory near the Wilson axis), M77 (monopole-density mode), D21 (typical boundary influence cannot separate SU(2) from U(1)).
Labels: V; C; N; GUESS. Adversarial review applied; one claim refuted and removed (that the sup over boundary data is what separates U(1) from SU(2)).

## 0. Result
- What Theorem X2 actually uses from (H)+(A) (V, reading X2 §3–6): the coarse action enters only through Prop. A′'s covariance inequality, used once,
  for F_k(0) and F_k(t). Lemma L's h_y and (SCM-s_j) involve S_{j−1} and the fibers, never S_k. Boundary uniformity of DS type is needed only in the
  fibers, inside (SCM-s), not in the coarse measure.
- (H_min) (weakest sufficient form, restricted): in the coarse marginal of the (TL) fine state at a scale ξ fixed in physical units, for TIME-SEPARATED
  pairs F, G each derivative-quasi-local about one point, |Cov(F, G)| ≤ C_A(a)·(osc norms)·e^{−τ₁ t/ξ}, with the RATE τ₁ uniform in a (the constant may
  depend on a: X2 only needs C_A(a) < ∞, and its A^k growth stops a constant from being uniform anyway). No action, no norm.
  - (H_min) + (SCM-s) along the flow + (U) + (TL) ⇒ the fine gap (Theorem X2, V given these).
  - Gap ⇒ (H_min) (C): split F into shells F_r − F_{r−1} (outside links frozen), apply the transfer-matrix bound ‖AΩ‖ ≤ ‖A‖_∞ and the gap to each
    time-separated pair, and sum: rate min(mξ, τ₁) with polynomial prefactors. (The general all-pairs oscillation inequality is not shown to follow;
    only this restricted form, which is all X2 uses.)
  - So (H_min) is EQUIVALENT to the gap modulo (SCM-s), (U), (TL) (C), nearly tautologically. The hand-over has no content weaker than the gap: X2 is a reduction "gap ⇔ coarse
    clustering", and Dot's region (A) is one sufficient tool for coarse clustering, not part of what is needed.
- (H_DS) (weakest CHECKABLE form, a finite-volume statement): for one coarse box Q of side M·ξ, the influence of boundary conditions on gauge-invariant
  observables at distance ≥ r from ∂Q is ≤ δ, with δ below the Dobrushin–Shlosman threshold for that M, r, SUP over all boundary data (fine-field
  configurations outside Q), uniformly in a.
  - (H_DS) ⇒ (H_min) (GUESS): DS/Martinelli–Olivieri couple whole configurations in TV, and a boundary gauge change moves the interior configuration, so
    the gauge-invariant or quotient version is not covered by existing theory (C-B25 item 6); the box has side Mξ/a lattice sites, so the threshold and
    boundary count depend on a and uniformity in a needs its own argument.
  - (H_DS) is STRONGER than the gap in general (uniformity over boundary data can fail in a gapped theory with boundary transitions), but it is a single
    finite-volume condition, the only kind a computer-assisted certificate (X4) could ever check.
- Tests:
  - 4D U(1) Coulomb phase: (H_min) fails (coarse correlations algebraic). (H_DS) fails too. Both typical and worst-case boundary influence are algebraic in
    the Coulomb phase (D21's d ≤ 4 precision cannot see the photon tail; it expects ~d⁻⁵ for field strengths). Net boundary flux gives a field ~1/M² that
    does not decay across the box; a localized change gives a dipole-type tail. sin θ_p is gauge-invariant, so this is inside the sup. The sup does NOT
    carry the nonabelian content; it only lets a flux probe show the failure in small boxes. (First draft's "typical-boundary passes for U(1)" refuted.)
  - SU(2) boundary data (GUESS): with fixed boundary links there is no topological twist; boundary holonomy −1 forces a vortex, which can hug ∂Q, so its
    effect decays in r, not in M² (the M² rate is 't Hooft's torus free energy). Large-field or frozen boundary data that might induce a surface transition
    are not treated.
  - M71/M76/M79 endpoint: nobody has tested (H_DS). M79 leaves the endpoint mass unresolved and caveats M77 for two-phase mixing at L = 12. The trajectory
    stays near the Wilson axis (M72b's Schwinger–Dyson couplings), so the endpoint is no direct threat on the trajectory; at most it indicates that the box
    must exceed the monopole-density correlation length, which is short on the Wilson axis (N, M77).
- Prove or break: no proof (none can avoid the gap, by the equivalence above). No counterexample found: twisted and frustrated boundary data were the
  natural candidates; B25's frustrated V decays more slowly at β 2.5 (rate ≈ 1.3, C-B25 4c) but still decays (N).
- Numerical target for Lane D (still worthwhile): interior influence in a coarse box at β 2.3–2.5 over a family of boundary data (thermal, Haar, frustrated,
  holonomy −1, flux-inserted), with compact U(1) at β > β_c as the control, measured at LARGE d (or with a flux probe), since the U(1) failure is an
  algebraic tail that D21's d ≤ 4 could not resolve.
- Not huge.

## 1. Equivalence argument (C)
- ⇒ direction: Theorem X2 (V given its hypotheses).
- ⇐ direction: if the fine theory has a gap m, then |Cov(A, B)| ≤ C‖A‖‖B‖e^{−m d} for local A, B (C: from the spectral gap via the transfer matrix
  in the time direction and Euclidean invariance in the limit). A coarse quasi-local F = Σ_x F_x with δ_x(F) controlling its local pieces gives the
  oscillation form with τ₁ = mξ minus tail losses.
- So any "hand-over" lemma that suffices for Theorem X2 is equivalent to the gap given (SCM-s), (U), (TL). The action-norm form of X1 is strictly stronger
  than needed.

## 2. For the board
- (H)'s weakest sufficient form for Theorem X2 is the restricted (H_min): time-separated, point-anchored quasi-local coarse clustering with rate uniform in a (constant may grow);
  X2 never uses the coarse action otherwise and needs boundary uniformity only inside (SCM-s). Equivalent to the gap modulo (SCM-s), (U), (TL) (C, nearly tautological). The
  action-norm (H) of X1 is stronger than needed. The checkable finite-box form (H_DS) implies (H_min) only at GUESS level (gauge, a-dependence). For U(1) both typical and
  worst-case boundary influence are algebraic, so no boundary sup is where the nonabelian content sits. Suggested Lane D test at large d with a U(1) control.
