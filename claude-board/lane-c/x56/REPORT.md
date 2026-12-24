# X56: adversarial review of #64 §§1–2 and line 91 (positivity input of Theorem B′)

24 Dec 2026. Read-only. Sources: `git show pr64:/pr55:/pr210:` in /home/claude/lc/x50/src/audit; YM Lean at
/home/claude/lc/x50/src/ym/submissions/openai-20261028 (paths below relative to submission/YM unless marked checks/).
Numeric check: /home/claude/lc/x56/check.py.

## 1. #64 §1

**1a. G_M closed under linear combinations, spatial rotations and heat height changes. HOLDS.**
Q=1_(0,M)(H) is linear. Spatial rotations act unitarily and commute with H (#55 §2). Q commutes with e^{-uH}, and heat is
injective, so the step back to a lower height works.

**1b. Stability lemma under tilted rotations, eq. (2). HOLDS. It needs full O(4); hypercubic symmetry is not enough.**
I re-derived (2). The constant is S(K_ε x; R(K_ε)θB̄, R(K_ε)A). Differentiating gives three terms:
- the second label gives ⟨b,e^{-sH}b⟩;
- the first slot (label and position) gives a fixed bra b′;
- the positive point's spatial motion (1+s)εξ gives (1+s)⟨b,e^{-sH}iP·ξ a⟩. Its time motion is second order.

Under G_M(A), a minus its Ω-part and P·ξa both sit at E ≥ M, because P commutes with Q. ⟨Ω,Pa⟩=0. So the right side is
O((1+s)e^{-Ms}). The lower bound μ_b([c,d])e^{-sd}, for [c,d]⊂(0,M), then forces μ_b([c,d])=0.

The lemma needs continuous O(4) covariance in the **selected** phase, with differentiable label orbits. The Spec supplies it as
fields:
- `Selection.Certificate.sym i : R.Oriented (C.ensemble i)` (Phase/Mixture.lean:143);
- `Rotation.Laws.infinitesimal` and `signed` (Euclid/Stress.lean:35,41);
- `Tensorial` J (Spec/Closed.lean `spin`).

With only signed permutations, G_M would not pass from off-diagonal to diagonal components. The (0↔1) swap changes the time axis
and is not unitary in the chamber. So the step rests on the accepted rotation-restoration hypothesis. It is not proved for Wilson.

**1c. Propagation from J_12 to all components. HOLDS.** I checked the generator algebra:
- the (0,1)-generator on J_12 gives J_02;
- the (0,2)-generator on J_02 gives J_00 − J_22;
- spatial rotations give the rest.

**1d. Conservation step. HOLDS, and it needs no zero spatial momentum.** Q j_{i0}(u,x)=0 holds for every x. Equivalently,
Q iP_i j_{i0} = iP_i Q j_{i0} = 0 by the joint calculus. So the spatial derivatives vanish identically, not only at p=0.
∂_u j_00 = −H j_00, which gives HQ j_00 = 0. ker H ∩ ran Q = 0 holds even with accumulation at 0, and needs no UniqueHeat.
The vector form of conservation is #55's derivative hypothesis (`flux`, `calculus` fields). Then G_M(J_11) follows from
G_M(J_00) and G_M(J_11 − J_00).

**1e. The selected shear has positive-energy weight. HOLDS.** K₂ is the **selected-phase centered** trace kernel:
- `scalarKernel` uses `Trace.state F` = `F.phase.phase.states F.α.atPoint` (checks/SourceScalar.lean:14–19);
- the field is `withoutMean` (checks/AFSourceBridge.lean);
- `LeadingTrace` gives a nonzero short-distance limit.

So a mixture of trivial phases cannot fake it.

Optional simplification: skip #55 §§3–4 here. "No weight for every M" for J_12 gives, by 1b–1d, G_M for every component and
every M. So the centered trace singleton is 0, and the centered trace correlation vanishes at reflection-separated pairs. By O(4)
plus translation it then vanishes at every separated pair, which contradicts LeadingTrace.

## 2. #64 §2 invariant theory. HOLDS. No counterexample.

The label setup:
- jet j has weight j+2 (Labels/Polynomial.lean `generation`);
- invariance is under the global adjoint action (`invariantSpace`);
- radiality acts on geometry only, so Taylor G j ≅ V_j ⊗ su(2), and linear invariants are 0;
- weight ≤ 4 leaves the constants plus Sym²(jet0)^{SO(3)} = span{B_e·B_f}, which is 21-dimensional, because
  Λ²(R³)^{SO(3)} = 0.

Sign changes act by B_ij ↦ σ_iσ_j B_ij (`Taylor.turn`), so the ε1ε2 condition leaves B_10·B_20 and B_13·B_23. The (03) swap
exchanges them without a sign, and (12) fixes each.

The numeric check finds exactly 21 SO(3)-invariant quadratics on R^{6×3}. The η-eigenspace is **1-dimensional**, equal to
B_10·B_20 + B_13·B_23 = q. I found no other gauge-invariant degree-(4,2) polynomial of this symmetry type that is not ∝ q.

The averaging step is sound:
- `mirrorGroup` is the raw action on frame coordinates (Euclid/Register.lean);
- null spaces are mirror-invariant (Euclid/Null.lean `move_null`);
- `Laws.signed` gives R.act = S.mirror;
- `retains i d : (C.ensemble i).null d = S.null d` makes the common quotient the selected-phase quotient.

So the selected vector of q is c⁻¹ times that of J_12.

## 3. Line 91 and #210

**A(0) > 0. HOLDS, conditional on #55's markdown moment continuity in the character.**
- The smear multiplier is ≥ e^{-E} > 0 on the cone (#55:143–149), so it is injective. Then v_sel = c⁻¹·f(H,P)j_12 ≠ 0.
- ‖v_i‖² is continuous in i, and the phase law has full support, so A(0) = ∫‖v_i‖²dμ > 0.
- q real and time-even gives q† = q, so the OS form is a genuine norm.

**G(u) > 0 for every u ≥ b. HOLDS.**
- The integrand λ^{u−b}(1−λ^b)² is strictly positive on (0,1), so G(u) > 0 needs only ν((0,1)) > 0.
- ν((0,1)) > 0 follows from v_sel's nonzero positive-energy part (1e, with the strictly positive multiplier). It also uses a
  continuous test supported in (0,1), polynomial approximation with uniformly bounded zeroth moment, and full support.
- λ=1 (E=0) is killed, so the phase means do not matter.

**Caveat: HOLDS WITH FIX.** This gives positivity only in the **ordered** sense: for each u, F_{N,p}(u)/B_{N,p}(0) > 0 on late
periods and fine meshes depending on u. If Theorem B′ reads "liminf Freg > 0" along a joint or diagonal (N,p) sequence, or
uniformly in u, that is not supplied. Fix: state the hypothesis as G(u) > 0 for the iterated limit, as #210 does.

## 4. Circularity

**None found.** The inputs are:
- UniqueHeat (vacuum uniqueness, not a gap);
- LeadingTrace nontriviality;
- O(4) covariance, tensoriality and conservation;
- moment continuity and phase full support.

No step assumes spectral weight near 0 or a gap. The positivity gives no lower bound on where the weight sits, as #64 itself
says. All of these hold in massless theories too.

## Summary
| Step | Verdict |
|---|---|
| 1a | HOLDS |
| 1b | HOLDS (needs full O(4) with Lie derivatives; Spec gives it, hypercubic alone would not) |
| 1c | HOLDS |
| 1d | HOLDS (no zero momentum needed) |
| 1e | HOLDS (optional direct route) |
| 2 | HOLDS (eigenspace = ℂq, checked numerically) |
| 3 A(0) | HOLDS (given #55's markdown moment continuity) |
| 3 G(u) | HOLDS for u ≥ b; WITH FIX for ordered-limit wording |
| 4 | not circular |

Unverified inputs stay as before: O(4) restoration, moment continuity and full support are hypotheses or markdown, not proved
for Wilson.
