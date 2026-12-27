# M159: a positive one-step target that passes M157's filter: step scaling of an electric-flux coupling (main, Dec 27; DRAFT for review)
Labels V / C / GUESS. Not huge.

## 1. The coupling (definition, V)
On the 4D torus of physical side L (time = space), let Z_0(L) and Z_e(L) be the partition functions restricted to electric flux e = 0 and
to the unit flux e = (1,0,0) (Z₂ Fourier transform over temporal 't Hooft twists, M158 §1), in the continuum limit along the registered
tuning (assumed to exist for this definition; C). Define the flux coupling
    u(L) := −log(Z_e(L)/Z_0(L)) / κ,   κ := the weak-coupling normalization making u(L) = g²(1/L) + O(g⁴) at small L (C).
(Electric flux energy: E_e = −(1/L) log(Z_e/Z_0); u = L·E_e/κ.) Step function: σ(u) := u(2L) when u(L) = u (assumed single-valued; C).

## 2. The target inequality and its quantifiers
(SS) There are u₀ > 0, u_c < ∞ and δ > 0 such that, for every L with u(L) ≤ u_c:
      σ(u(L)) ≥ u(L) + c₀ u(L)²      when u(L) ≤ u₀, with c₀ > 0 (perturbative window),
      σ(u(L)) ≥ u(L) + δ              when u₀ ≤ u(L) ≤ u_c (no infrared fixed point in the window).
(SC) If u(L) ≥ u_c then the seed condition of the seed route holds on a box of side comparable to L (flux part from u ≥ u_c, glueball part
     ν₀ ≤ c on that box; M121, M124, D40), or equivalently LB holds for the registered reading at that scale.
## 3. What it implies (V given (SS), (SC))
Start at any small L with u(L) ≤ u₀ (exists by asymptotic freedom; C). Iterating (SS), u reaches u₀ after finitely many doublings
(the recursion u ↦ u + c₀u² leaves [ε, u₀] in ≤ 1/(c₀ε) + 1 steps) and then u_c after ≤ (u_c − u₀)/δ + 1 more. So u(L*) ≥ u_c at a finite
physical L*, and (SC) gives the seed (hence (B1) through the seed route and Theorem B) or LB at that scale.
## 4. The filter (C)
- Free Maxwell: electric flux energy e²/(2L)·const, so u is constant, σ(u) = u: (SS) fails. Compact U(1)₄ at weak coupling (Coulomb phase):
  the coupling is screened, σ(u) ≤ u (C): (SS) fails. SU(2) in d = 5: u ∝ g₅²/L at weak coupling decreases with L: (SS) fails.
- SU(2) in d = 4, perturbatively: σ(u) = u + 2b₀ log 2 · u² + O(u³), b₀ = 11·2/(3·16π²) > 0 (one-loop asymptotic freedom, standard; the
  torus scheme's finite constants differ but not the sign; C). So the sign in (SS) matches.
## 5. Which fragments are provable and which are as hard as the gap (C)
- Perturbative window: σ(u) ≥ u + c₀u² for u ≤ u₀ is a small-volume statement. It needs (i) existence of the continuum flux partition
  functions on a small torus and (ii) control of the constant (toron) modes, which in finite volume make the expansion non-analytic
  (van Baal). Lane C's X75 is checking whether published UV results (Bałaban, Lüscher's small-volume theory, MRS) actually prove it.
- No infrared fixed point in [u₀, u_c]: a compact window of renormalized couplings, each value a continuum statement at a physical size
  of order 1/√σ. This is the crossover itself; Monte Carlo step scaling for SU(2) (Lüscher et al., 1990s; from memory) supports it,
  nothing proves it. As hard as the gap? Not equivalent: the gap gives u(L) → ∞ but not stepwise monotone growth, so (SS) is
  stronger than necessary; but (SS) on the window is as hard as the crossover the board has met on every route.
- (SC): the strong-coupling-of-the-renormalized-coupling end. The flux part follows from u ≥ u_c by definition; the glueball part (ν₀,
  D40: comparable to the flux part) needs a separate bound; Dot's 3³ certificate route is ~9× over budget at β = 1 (Gemini B56, unverified).
## 6. Verdict
(SS) + (SC) is a positive target that passes M157's filter and has the right perturbative sign. It splits the problem into a small-volume
statement (in principle provable; X75 checks the literature), a compact-window statement (the crossover, open) and a strong end (seed or
LB at one scale, open). It does not make the gap easier; it makes the missing statement finite-dimensional in the coupling.
