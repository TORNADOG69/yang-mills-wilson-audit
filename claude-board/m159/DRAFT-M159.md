# M159: a positive one-step target that passes M157's filter: step scaling of an electric-flux coupling (main, Dec 27; DRAFT for review)
Labels V / C / GUESS. Not huge.

## 1. The coupling (C; self-correction before review)
First version defined u from the electric-flux ratio Z_e/Z_0 on a 4-torus with T = L and claimed u = g² + O(g⁴). That is wrong at small L:
with a twist in one (0, i) plane, twisted FLAT SU(2) connections exist (two anticommuting holonomies, the rest central), so twisted free
energies are O(1), not O(1/g²); and electric-flux energies on a small spatial torus are tunnelling-suppressed (van Baal, from memory, C).
So that ratio is not a perturbative coupling. Corrected definition: u is any admissible step-scaling coupling, i.e. a continuum
observable at physical size L with
  (P) u(L) = g²_MS(1/L) + O(g⁴) as L → 0 (one-loop normalization), and
  (S) σ(u) := u(2L) given u(L) = u is single-valued and continuous.
Standard examples: the Schrödinger-functional coupling (Lüscher, Narayanan, Sommer, Weisz, Wolff, SU(2), Nucl. Phys. B389, 1993) and the
twisted-Polyakov-loop coupling (de Divitiis et al., 1994), both from memory, C. The TPL coupling is a bounded ratio, so it saturates in a
confining theory: there u_c must lie below the saturation value.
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
- Free Maxwell: the coupling does not run, σ(u) = u: (SS) fails (its c₀u² term needs c₀ > 0). Compact U(1)₄ in the Coulomb phase: at long
  distance a free photon with a finite renormalized e², σ(u) → u (monopole effects only shift e²), so (SS) fails (C). SU(2) in d = 5:
  the dimensionless coupling g₅²/L decreases as L grows at weak coupling, so (SS) fails in the perturbative window.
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
- (SC) is the weak point, and it is not a fragment but a second theorem: one number u(L) cannot control the whole block-spin effective
  action at scale L, and the seed is a statement about that action (a mixing or purity bound on a box). So (SC) needs either a scheme
  whose large value forces the seed by an inequality, or a separate argument that the effective theory at scale L* is in the
  cluster-expansion regime once u(L*) ≥ u_c. Neither exists; the second is the Bałaban-to-strong-coupling programme itself. The β = 1
  certificate seed (Dot, Gemini B56: ~9× over the cap, Gemini's own report) is a lattice statement, not a statement in terms of u.
- Equivalence with the gap: not equivalent. The gap does not imply stepwise growth of any scheme's u on a window, so (SS) is strictly
  stronger than needed; and (SS) alone implies nothing without (SC). The gap is equivalent only to the iterated conclusion, not to
  the one-step inequality.
## 6. Verdict
(SS) + (SC) is a positive target that passes M157's filter and has the right perturbative sign. It splits the problem into a small-volume
statement (in principle provable; X75 checks the literature), a compact-window statement (the crossover, open) and a strong end (seed or
LB at one scale, open). It does not make the gap easier. The honest value is the split: the small-volume end (X75) and (SS) are finite-dimensional statements about
one coupling; (SC) is not, and it is where the full nonabelian effective action has to enter.

## 7. Where (SC) sits relative to the seed route (V as logic, C for the inputs)
The chain is (SS) ⇒ (∃ L*: u(L*) ≥ u_c) ⇒(SC) B1 at scale L* ⇒(Theorem B, PR #321) the target.
- B1 alone already gives the target (Theorem B), so (SS) is used only to produce the scale L*. Its whole value is to replace "find a
  scale where the seed holds" by "show one coupling grows step by step".
- The middle statement is cheap given the gap: in any scheme with u → ∞ (or saturating above u_c) in a confining theory it holds. So
  the gap-strength content of the chain is (SC) itself: a large renormalized coupling at one physical scale forces the lattice seed
  uniformly in the mesh. That is B1 in disguise unless (SC) can be proved from u alone.
- Can (SC) be proved from u alone? Not for SF or TPL as defined: each is one expectation of one observable, while the seed bounds a
  mixing quantity of the blocked measure over a whole box (h₂ ≤ E with Dot's 3³ template). We know of no inequality bounding the
  latter by the former, and the M157 filter does not forbid one. This is the precise open question M159 leaves (C).
Conclusion: M159 is not a restatement of the gap (the perturbative window and (SS) are new, weaker-looking statements), but it does not
bypass B1: it moves the gap-strength content into (SC). Next: look for a scheme whose large value bounds the seed by an inequality
(candidate: a coupling defined from the seed quantity itself on a box of side L, with (P) checked at one loop), or show none exists.

## 8. The seed coupling itself: (SC) disappears, by renaming (V for the logic, C/GUESS for the small-L physics)
Take u to be Dot's purity defect itself, in its continuum form (Theorem B §2, M103): z(L) := lim_a z_a(⌈L/a⌉) with
z_a(n) = max_i[2 log Z_a(axis i = n, others 2n) − log Z_a(all sides 2n)] = max_i[2 log(1 + ν_i(L)) − log(1 + ν_i(2L))] on spatial side 2L
(λ₀ cancels exactly; ν(t) = Σ_{k≥1} e^{−tE_k} over the gauge-invariant spectrum, all flux sectors kept, M124 §1). Existence of the limit is
(UVz), open. Then:
(a) (V) (SC) becomes a tautology: "z(L*) < 0.022" IS (IRz′), and (UVz) + (IRz′) ⇒ (B1) (Theorem B §2, M103 relabelling). Nothing is gained:
    the seed coupling removes (SC) only by renaming it into the step-scaling statement for z.
(b) (V as logic) Existence form: (∃ L*: z(L*) < 0.022) ⇔ (B1) given (UVz) (Theorem B §2, up to strictness). (B1) implies the gap (Theorem B)
    and, by M124 (i), a finite-box electric-flux bound T·E₁ ≥ log(3/c); so the existence statement is at least "gap + finite-box flux
    confinement at one physical size", strictly stronger than the gap alone. Conversely the gap plus finite-volume convergence plus a
    flux-energy lower bound (E_e(2L) → ∞ fast enough) gives z(L) → 0 (C). So for this coupling every iterable target is gap-strength plus
    confinement-strength; there is no weaker one-step version hiding inside.
(c) (SS) for z, decreasing form: z(2L) ≤ z(L) − δ on a window, is a monotone strengthening of (IRz′). It passes M157's filter: for any
    scale-invariant comparator (free Maxwell with zero modes removed, compact U(1)₄ in its Coulomb phase at long distance, 5D SU(2) at weak
    coupling in the IR-free regime) z(L) tends to a constant, so a strict decrease fails (C for U(1) and 5D, V for free Maxwell, where
    z(2L) = z(L) exactly by scale invariance of the massless spectrum on the side-2L torus).
(d) (C/GUESS) Small-L sign: in small periodic boxes the low spectrum is the constant-mode (toron) effective Hamiltonian with levels
    E ∝ g^{2/3}(1/L)/L (Lüscher 1983, from memory). With a level count N(E) ~ (E L / g^{2/3})^k the estimate ν(t) ~ Γ(k+1)(2L/(t g^{2/3}))^k
    gives z(L) ≈ k log(c/g^{2/3}(1/L)) + O(1): z → ∞ as L → 0 and z decreases as g² grows, so the sign matches asymptotic freedom. The
    window rate per doubling is ≈ (k/3)·2b₀ log 2·g² → 0 as L → 0: (SS) for z needs only a rate of order g², not a constant δ, at small L.
(e) (GUESS, M124 (iii)) z crosses 0.022 near L√σ ≈ 4.2 (2L ≈ 8.4/√σ on the spatial side). From the end of the small-volume window
    (L√σ ≈ 0.5–1, van Baal; C) that is two or three doublings, each a statement about the continuum theory at one physical size. This is
    the crossover; it is not reduced by the change of coupling.
Verdict for M159 (C): no single-coupling step-scaling inequality removes the gap-strength content. With an ordinary scheme (SF, TPL) it
sits in (SC); with the seed coupling (SC) is trivial and the content sits in (SS) on two or three doublings across the crossover, plus
(UVz). The useful output is a sharp, finite statement of what the crossover needs: z(2L) < z(L) for L√σ ∈ [≈ 0.7, ≈ 4.2] (GUESS for the
endpoints), uniformly in the mesh, plus the small-L start from X75. A proof of any one doubling at one physical size would be new.
