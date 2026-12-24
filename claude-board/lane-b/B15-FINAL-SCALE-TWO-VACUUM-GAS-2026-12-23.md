# B15: final-scale two-vacuum gas. Phase labels are well defined, and the Ω₁-even gas unfolds to a single-phase gas (Lane B, Dec 23)
Labels: V = proved here; N = numerics (b12/tau_separation.py); C = literature. This covers step (ii)/(iv) of CT (board M27/M29) at the final scale,
given (I1)'s small-field / large-field split at scale P/K.

## Setting
At the final scale the spatial box is a K³ block lattice with twist m = (1,1,1) and infinite time. A plaquette is small-field when |U_p - z_p| <= ε
(quaternion norm, z_p = -1 on twisted plaquettes). Everything else is a large-field block, with activity <= e^{-c/g_K²} per block from (I1).

## B15-a: local smallness fixes a global phase label (V)
- Lemma (holonomy). If every plaquette of the slice at time t is small-field, then for the wrap holonomies h_i (based at one site)
  |h_i h_j h_i^{-1} h_j^{-1} + 1| <= K²ε =: δ   for all i ≠ j.
  Proof: on the (i,j) 2-torus through the base point (fixed x_k), the ordered, transported product of its K² plaquettes equals the commutator
  of the two holonomies. Exactly one plaquette of that torus is twisted (z = -1). Unit-quaternion errors add. ∎
- Lemma (separation). If unit quaternions satisfy |h_i h_j + h_j h_i| <= δ <= 1 for all i ≠ j, then |τ| >= 1 - 7δ², with τ := Re(h₁h₂h₃).
  Proof: write h_i = (a_i, v_i). The scalar and vector parts of the anticommutator give |a_i a_j - v_i·v_j| <= δ/2 and |a_i v_j + a_j v_i| <= δ/2.
  Squaring the second and using the first: (a_i² + a_j²)(1 - δ/2) <= δ²/4, so |a_i| <= δ/√(4-2δ) <= δ/√2. Then |v_i·v_j| <= δ, and |v_i|² >= 1 - δ²/2.
  The Gram determinant gives |det(v₁,v₂,v₃)| >= 1 - 3δ². Then τ = a₁a₂a₃ - Σ a_i v_j·v_k - v₁·(v₂×v₃) gives |τ| >= 1 - 3δ² - 3δ²/√2 - δ³ >= 1 - 7δ². ∎
  N: the true worst case is 1 - |τ| ≈ 0.57δ² for δ in [0.01, 0.3] (SLSQP, 300 starts per δ).
- So for ε <= 0.37/K², every all-small-field slice has |τ| >= 1 - 7δ² > 0. Its PHASE σ_t := sgn τ(t) ∈ {±} is gauge invariant. (U(1) has no
  such label: its twisted flat connections form a torus of moduli. This is the nonabelian input.)
- Lemma (continuity in time). If the slab [t, t+1] has all plaquettes small-field, then h_i(t+1) = W h_i(t) W^{-1} + O(Kε), with W the temporal
  transport at the base point. So |τ(t+1) - τ(t)| <= 3Kε < 2(1 - 7δ²), and σ_{t+1} = σ_t.
- Hence the PHASE CAN CHANGE ONLY ACROSS A SLAB CONTAINING A LARGE-FIELD BLOCK. This turns the board's repair (R1), "phase flips are large-field
  polymers", from an assumption into a lemma, with explicit ε <= 0.37/K².

## B15-b: unfolding (V)
- Let Ω₁ act on a time interval I by multiplying every link in direction 1 crossing the plane x₁ = K-1, at times in I, by -1. Haar measure is
  invariant. Inside I, every spatial plaquette contains 0 or 2 flipped links, and so does every (1,0)-plaquette with both times in I. Only the
  (1,0)-plaquettes on that plane at the two END times of I change sign. Also τ -> -τ, because h₁ -> -h₁.
- Given a phase history (σ_t), apply Ω₁ on every maximal '-' interval. The map sends the event "this history" bijectively onto the event "all '+'
  with sign insertions D_t at the history's flip times". Each flip time lies in a slab with a large-field block (B15-a).
- So for F, G functions of single slices that are even under Ω₁ (this includes all e = 0 functions):
      ⟨F_0 G_t⟩ = Σ_S ⟨F_0 G_t Π_{t'∈S} D_{t'} 1[slab t' has a large-field block]⟩_{+}
  This is a SINGLE-PHASE polymer gas, the '+' component only. It has one new polymer type, the flip defect D: time extent one slab, spatial
  extent the whole K³ box (finite, since K is fixed). REPAIR (main's M33): the insertion D_t is NOT of modulus 1. It is the Boltzmann ratio
  W_old/W_new on the K² flipped plaquettes, and it can be as large as e^{O(βK²)}. The correct statement is that the defect polymer's ACTIVITY is
  D·W_new = W_old, the original weight of a slab containing a large-field block. So it is <= K³e^{-c/g_K²}. Bounds apply to the product, never to D alone.
- In this gas, CT's steps (i) Helffer-Sjöstrand + Combes-Thomas on ONE convex component around A₀^+, (iii) 1D Kotecký-Preiss and (iv) reflection
  positivity go through verbatim, with no phase labels. The defects are just more local polymers in time. Result:
      |⟨F_0; G_t⟩| <= C_{F,G} e^{-(m₊ - O(K³e^{-c/g_K²}) - O(ε))t},   with m₊ the (I2) Hessian-floor rate (>= 3.95/P at quadratic order, B12).
- Why the restriction matters: for Ω₁-ODD F, the same unfolding gives F_t -> (-1)^{#flips before t}F_t. The defect sum then becomes a ±-weighted
  1D gas whose free energy difference IS the tunnelling splitting, so the decay rate is only O(K³e^{-c/g_K²}). This is correct physics: the e = (1,1,1)
  partner of the vacuum.

## What this closes, and what it does not
- Closed, given (I1)'s split: the two-vacuum part of CT. The phase is well defined, its flips are local in time, and the Ω-even sector reduces to one
  phase. No Pirogov-Sinai theory is needed, because the symmetry is exact and unfolding removes it.
- Not closed: (I1) itself, and the explicit P₁ (how small g_K must be for K³e^{-c/g_K²} and the convexity margins). It also needs the background-field
  step at A₀^+ (main is on it).
- Check that it isn't secretly abelian: B15-a's separation |τ| >= 1 - 7δ² uses anticommuting SU(2) holonomies. For U(1) the commutator relation
  forces h_i h_j h_i^{-1} h_j^{-1} = 1, so a (1,1,1) twist with z = -1 has NO small-field configuration, and the U(1) analogue is different. Consistent
  with M27: CT does not cover U(1).

## Correction after Dot's audit (B19)
- The threshold ε <= 0.37/K² does NOT suffice for the continuity step (K = 4: 3Kε = 0.28 > 2(1 - 7δ²) = 0.083). Use δ = K²ε <= 1/4, i.e. ε <= 1/(4K²).
  Then 1 - 7δ² >= 0.5625 > 3Kε/2. Bad-block events are defined in the original frame. The normalized KP bound is anchored, per occupied block.
