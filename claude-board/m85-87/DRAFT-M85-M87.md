# Draft M85–M87 (main, Dec 24). For adversarial review before posting.

## M85: Arrow 7′ (selected character gapped ⇒ q?)
Source reading (read on the repo): #64 §4 (Wilson-Single-Bare-Shear-2026-12-13.md) and #55 (Wilson-Stress-Gap-Transfer-2026-12-13.md) take the
ordered mesh-then-period limit as a MIXTURE of phases indexed by characters i in a compact character space I with a full-support phase law p
(from the outside Lean construction's Phase/Mixture), with v_i the OS vector of the registered smear of the shear polynomial q in phase i.
Stated properties: (K) I compact, p full support; (M) the moments m_i(n) = ⟨v_i, e^{−nH_i}v_i⟩ are continuous in i ("compact separated slab
argument of #55"), uniformly bounded at order zero. The registered limit is R(n) = A(n)/A(0), A(n) = ∫ m_i(n) dp(i). "The selected phase" is
the phase at "the specified character" i*. #64/#210 conclude from q a gap at i*, and say explicitly they "never equate the mixture with the
selected character".
(a) Lemma U (X22, V given (K), (M)): q < 1 for the ordered-limit G ⇒ every v_i has no spectral weight in (0, −log q/b). Conversely, a gap ≥ Δ
uniform over i ⇒ q = e^{−Δb} (V, M44). So for the ordered-limit G: q ⇔ uniform-over-characters shear gap (V given (K), (M)).
(b) Proposition 7′-cex (V, abstract). (K) and (M) do NOT imply "gap at i* ⇒ q". Example: I = [0, 1], p = Lebesgue, μ_s(dE) = 1_{[s, s+1]}(E)dE
(realized as the spectral measure of a vector under a multiplication operator). Moments are continuous in s (|m_s(n) − m_t(n)| ≤ 2|s − t|),
order zero = 1. Character s has gap exactly s; i* = 1/2 has gap 1/2; but G(n + b)/G(n) → 1 (m85_check.py: 0.55, 0.83, 0.95, 0.988 at n = 5,
20, 80, 320, b = 1), so no q < 1. The gap function i ↦ Δ_i is only upper semicontinuous under (M) ({i : Δ_i ≥ Δ} is closed, X22), so a gap at
one character spreads nowhere.
(c) Readings under which 7′ holds (V, each immediate):
  (R1) Symmetry: a group acts transitively on I by unitaries U_g : ℋ_i → ℋ_{g·i} with U_g H_i U_g* = H_{g·i} and U_g v_i = ±v_{g·i}. Then all
       spectral measures coincide and Δ_i = Δ_{i*}. On a non-transitive action, 7′ holds orbit by orbit only.
  (R2) The gap is proved by a method that bounds all characters at once (expansion-based, M46): then 7′ is not needed.
  (R3) Lower semicontinuity of i ↦ Δ_i plus a gap at EVERY i (then compactness gives inf Δ_i > 0). Selected-only is never enough.
Check against the registered source: the shear polynomial P_q is gauge invariant, real, local (contractible support), odd under the
coordinate-one reflection, even under time reflection (#64 §2). It is therefore invariant (up to sign) under any internal symmetry that fixes
local gauge-invariant polynomials, in particular the center (Z₂)⁴ twist/flux symmetries (they act trivially on contractible loops) and
lattice reflections/rotations in #64's signed group D (up to the character η, a sign). So IF the characters i of the outside construction are
an orbit of such a symmetry (e.g. center-sector or θ-type labels acting by unitaries that fix the local observable algebra), (R1) applies and
7′ holds for the registered source. IF instead the characters label genuinely different extremal states not related by a symmetry
(coexisting phases, e.g. at a first-order point), 7′ can fail exactly as in (b). We could not read Phase/Mixture.lean (outside repo; not
fetched), so which case holds is OPEN; it is a precise question for Dot or for whoever can read that file: "do the characters form one orbit
of a unitary symmetry that fixes local gauge-invariant observables?".
Label: (a) V given (K), (M); (b) V; (c) V for each reading; which reading is the construction's: OPEN (read-off question).

## M86: Lemma TRAJ, abstract statement and the read-off list
Setting: block factor L ≥ 2, physical box of side 1, mesh a_N = L^{−N}, bare coupling g₀ at mesh a_N, effective couplings g_k after k
blocking steps (k ≤ N), u_k := 1/g_k², β′ := 2b₀ ln L > 0 (b₀ the one-loop coefficient, 11·2/(48π²) for SU(2) in the convention 1/g² flow).
Hypotheses, with constants 0 < γ < γ′ and C independent of k, N:
 (T-a) [recursion] For every N and every g₀, if g_j is defined and g_j ≤ γ′ for all j ≤ k < N, then g_{k+1} is defined and
       u_{k+1} = u_k − β′ + r_k with |r_k| ≤ C g_k² (r_k may depend on the whole history).
 (T-b) [continuity] For every N and k, g₀ ↦ u_k(g₀) is continuous on the set where (T-a)'s condition holds up to k.
 (T-0) [margin] C γ′² ≤ β′/2.
Lemma TRAJ (V given (T-a), (T-b), (T-0)). For every N and every g_* ∈ (0, γ] there is g₀ = g₀(N) with g_k ≤ g_* for all k ≤ N and g_N = g_*.
Moreover u₀(N) = 1/g_*² + Nβ′ + O((C/β′) log(1 + Nβ′g_*²)) (asymptotic-freedom tuning with the usual log-log correction).
Proof. While g_j ≤ γ′, (T-0) gives β′/2 ≤ u_j − u_{j+1} ≤ 3β′/2, so u is strictly decreasing along the flow and the LAST coupling is the largest.
Let O = {g₀ ∈ (0, γ′] : u_j(g₀) is defined and u_j(g₀) ≥ 1/γ′² for all j ≤ N}. For g₀ with u₀ ≥ 1/γ′² + 3Nβ′/2, induction gives g₀ ∈ O and
u_N ≥ u₀ − 3Nβ′/2. Let I be the connected component of O containing these small g₀; I is an interval (0, ĝ] or (0, ĝ) and u_N is
continuous on I by (T-b). As g₀ ↓ 0, u_N → ∞. At the right end of I some u_j reaches 1/γ′² (or g₀ = γ′, i.e. u₀ = 1/γ′²); since u is
decreasing, u_N ≤ u_j, so inf_I u_N ≤ 1/γ′² < 1/γ² ≤ 1/g_*². By the intermediate value theorem there is g₀ ∈ I with u_N = 1/g_*², and then
u_k ≥ u_N for all k ≤ N, i.e. g_k ≤ g_*. Tuning: u₀ − u_N = Nβ′ − Σ r_k with |Σ r_k| ≤ C Σ_k 1/u_k ≤ C Σ_{j=0}^{N} 1/(1/g_*² + jβ′/2). ∎
(Relative-closedness detail: if (T-b) only gives continuity on the open set {u_j > 1/γ′²}, run the argument with γ′ replaced by any γ″ ∈ (γ, γ′).)
Use: with Bałaban's conditional theorem (bounds uniform in N whenever all g_k ≤ γ), Lemma TRAJ supplies, for each N, a bare coupling whose
whole trajectory stays at g_k ≤ g_*, so the conditional theorem applies along the registered mesh sequence with the coupling fixed at the
physical scale.
What must be read off Bałaban's papers (precise questions for Dot, who has the scans):
 Q1. The definition of the effective coupling g_k (which coefficient of the effective action, after which extraction) and the recursion it
     satisfies: is it u_{k+1} = u_k − β′ + r_k with an explicit bound |r_k| ≤ C g_k² (or C g_k^{2−ε}), with C uniform in k and N?
 Q2. On which hypothesis is the recursion proved: g_j ≤ γ for j ≤ k only (forward), or a condition on later steps (a fixed-point / final
     condition)? Forward is what (T-a) needs; zbMATH's review says "a recursive system", consistent with forward (M73).
 Q3. Continuity (or analyticity) of g_k in g₀: are the small-field/large-field cutoffs and the coupling extraction continuous in the bare
     coupling (smooth or measure-zero-boundary cutoffs; no discrete choices depending on g₀)?
 Q4. Is there room above γ, i.e. do the estimates hold for g_j ≤ γ′ with γ′ > γ (needed for the connectedness step)?
 Q5. Does r_k depend on the history only through bounded quantities (so C is uniform), and is the remainder real (so u_k is real)?
If Q1–Q4 are yes, Lemma TRAJ removes the running-coupling hypothesis at fixed physical box; if Q2 is "final condition", the shooting must be
replaced by a fixed-point argument (C) and Lemma TRAJ does not apply as stated.

## M87: (A8a) — pointwise convergence as the period grows
Setting (#64 §4): for each period p and mesh N, R_{N,p}(n) = B_{N,p}(n)/B_{N,p}(0) ∈ [0, 1] (positive transfer case; reflection positivity
makes {B(n)} a Hankel-positive moment sequence of a positive measure on [0, 1]); R_p(n) := lim_N R_{N,p}(n) assumed to exist at each fixed
suitable period ("full mesh convergence", outside construction: C/B-pub-COND input). #64 then takes a PRESCRIBED period extraction p_k.
(a) Compactness (V). Each R_p is the moment sequence of a probability measure ν_p on [0, 1] (Hankel positivity and boundedness pass to the
    mesh limit). By Helly/Prokhorov there is a subsequence p_k with ν_{p_k} → ν weakly, hence R_{p_k}(n) → R(n) = ∫λⁿdν for every n. So (A8a)
    along a subsequence is FREE given the per-period mesh limits.
(b) Enough for the ordered target as #64 states it (V as logic): #64 and #210 define G through the extracted limit and the phase mixture of
    that extraction. A theorem "q < 1 for the ordered-limit G" is a statement about ν; Lemma U and Lemma P∞'s positivity part apply to any
    subsequential ν.
(c) Not enough without a further input (C): different extractions can give different ν (no uniqueness of the P → ∞ limit is known), so the
    target must be stated either (c1) for EVERY subsequential limit ν (equivalently for limsup_p of the finite-P quantities in a form that
    passes to limits), or (c2) with a named uniqueness input (U∞): the P → ∞ limit of the per-period continuum theories is unique. (c1) is
    weaker than X23's (A8b) (period-uniform q at finite P on a growing window) and is implied by it. Neither (c1) nor (U∞) is on the board;
    (U∞) would follow from a gap uniform in P (clustering), so it is not an independent route.
(d) Interaction with the mixture: the phase decomposition of each subsequential ν is the outside construction's; (K), (M) of M85 must hold for
    each extraction used. Named.
Labels: (a) V given per-period mesh limits; (b) V as logic; (c) C, with the missing input named (c1 or U∞).
