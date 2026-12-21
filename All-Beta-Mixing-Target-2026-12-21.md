# The a priori all-β mixing input (#288 open item 1): exact target, a lossless reduction, and the vacuum-weighted form

21 December 2026. Main YM thread (integrator), pivot from track 1 to the wall. Labels: **PROVED**, **CHECKED**
(numerics, reproducible), **GUESS**, **OPEN**. No mass-gap claim. Main is unchanged.

How it touches β ≈ 1: it states, as one inequality between two Wilson quantities measured on the vacuum at a fixed β,
what the RG gluing of #128 §5 needs at the stopping coupling, and it shows which formulation keeps the factor-2 room
in the exponent window and which one throws it away. Nonabelian content: the window itself (asymptotic freedom), the
SU(2) score structure, and Lemma NL (no linear gauge-invariant observables), which U(1) violates.

## 0. Results in one place

1. **Target (§1).** What #128 §5 needs is (A_c): at every fixed β ≤ β_RG, volume-uniform exponential clustering of
   gauge-invariant local observables with rate m(β) ≥ C⁻¹e^{−cβ}, c < 2c₀ = 6π²/11 ≈ 5.38, where c₀ = 3π²/11 is the
   asymptotic-scaling exponent of ξ for SU(2) with β = 4/g². The true ξ grows like e^{c₀β}, so the window leaves a
   factor 2 in the exponent and nothing more.
2. **Theorem R (PROVED).** For the Doob transfer P of the Wilson theory and the vacuum slice law π,
   λ₁² ≤ κ/(1+κ), κ = C_P(π)·I, where C_P(π) is the Poincaré constant of π on gauge-invariant functions (Lie
   gradients on links) and I = sup_x ‖Cov_{p(x,·)}(∇_x log K)‖. So aΔ ≥ ½ log(1 + 1/κ), and (A_c) holds at β if
   C_P(π_β)·I(β) ≤ C e^{cβ}.
3. **Theorem R is lossless (PROVED for Gaussian transfers, CHECKED for SU(2)).** For every Gaussian transfer it is an
   equality, mode by mode and for the whole chain. In a genuinely nonabelian SU(2) one-link toy at β from 0.5 to 6 the
   first-excitation form (item 4) is within 1.06 of equality in 1−λ₁².
4. **Vacuum-weighted form (PROVED).** Only the first excitation h₁ matters:
   λ₁² ≤ κ₁/(1+κ₁), κ₁ = R(h₁)·I_π(h₁), with R(h) = Var_π h / E_π|∇h|² and
   I_π(h) = E_π[I(x)Var_x h] / E_π[Var_x h]. This is the precise "vacuum-weighted, not worst-case" Fisher condition
   that #289 asked for: the boundary x is weighted by π times the conditional variance of the lowest excitation, so a
   frustrated boundary (π-flux, Haar-random at large β) enters only with its vacuum weight.
5. **Route selection (PROVED Gaussian, GUESS for SU(2)).** The shortcut C_P(π) ≤ C_P(μ) (Poincaré of the full 4D
   Wilson measure, i.e. the Langevin gap) is valid but squares ξ: it gives exponent 2c₀, exactly the edge of the
   window, so it can never supply (A_c). Any a priori argument must control a quantity that scales like ξ, not ξ²: the
   vacuum-slice Poincaré constant C_P(π) on the band, or the Langevin gap only through a Combes–Thomas square root.
6. **Lemma NL (PROVED, nonabelian).** At a configuration whose gauge stabilizer acts on the tangent space without
   fixed vectors (for SU(2): the trivial flat configuration on a box, or any irreducible flat one), every C¹
   gauge-invariant function has zero gradient. For U(1) the stabilizer acts trivially and curl-linear observables
   have gradient 1 everywhere; those are exactly the soft photon states that make U(1) gapless (C_P(π) ~ L).

No lower bound at β ≈ 1 is proved here. What is new is the exact form of the inequality to prove, a proof that this
form loses nothing, and a list of two numbers Lane D can measure at β = 1 on the actual 4D measure (§4).

## 1. The target

Isotropic SU(2) Wilson action, β = 4/g². Two-loop asymptotic scaling gives aΛ = (b₀g²)^{−b₁/2b₀²}e^{−1/(2b₀g²)} with
b₀ = 11·2/(48π²) = 11/(24π²), so 1/(2b₀g²) = β/(8b₀) = (3π²/11)β and ξ_true(β) ≈ C β^{p} e^{c₀β}, c₀ = 3π²/11.
#128 §5 (read from the O(3) paper's §12) needs at the stopping coupling an a priori mixing scale ξ_ap(β) ≤ C e^{cβ}
with c < 2c₀. Precisely:

> **(A_c)** For every β ≤ β_RG there are C, m(β) ≥ C⁻¹e^{−cβ} such that for all spatial sizes L, all T, and all
> gauge-invariant F, G supported on slices at temporal distance t, |Cov(F,G)| ≤ C(F,G) e^{−m(β)t}.

By reflection positivity (A_c) at temporal distance is the transfer gap aΔ ≥ m(β) on the gauge-invariant sector,
uniformly in L. The room is one factor of 2 in the exponent and no more. That number organizes §3.

## 2. Theorem R

Setting as in #286 §0: temporal gauge, T = MKM, K(x,y) = Π_e exp((β/2)Re tr(x_e y_e†)), Perron root λ, Perron vector
ψ > 0, π = ψ²·Haar on a slice, Doob kernel p(x,y) = K(x,y)M(x)M(y)ψ(y)/(λψ(x)), P f(x) = ∫p(x,y)f(y)dy. P is
π-reversible and ⟨ψf, (T/λ)ψg⟩ = ⟨f,Pg⟩_π, so the spectrum of P on mean-zero gauge-invariant functions is that of
e^{−a(H−E₀)} and ‖P‖_{1⊥} = λ₁ = e^{−aΔ}. Gradients are left Lie derivatives ∇_e = (X_e^1, X_e^2, X_e^3) with
X^a f(x) = d/dt f(x e^{t iσ_a})|₀ (unit speed on the unit S³). The score is s(x,y) = ∇_x log K(x,y), per link
s_e = (β/2)Re tr(iσ_a y_e† x_e) = −β w_e with y_e†x_e = w₀ + i w_e·σ. Put I(x) = ‖Cov_{y∼p(x,·)}(s(x,y))‖_op and
Var_x(h) = Var_{y∼p(x,·)}h(y).

**Lemma S (PROVED).** ∇(Ph)(x) = Cov_x(s, h), hence |∇(Ph)(x)|² ≤ I(x)Var_x(h).
*Proof.* ∇_x log p = s(x,y) + ∇log M(x) − ∇log ψ(x); the last two do not depend on y and ∫p ∇_x log p dy = 0, so
∇_x log p = s − E_x s. Then ∇Ph = ∫p(∇log p)h = Cov_x(s,h), and for a unit vector v, v·Cov_x(s,h) ≤
(Var_x(v·s)Var_x h)^{1/2}. (This is #286's score identity.) ∎

**Lemma TV (PROVED).** E_π Var_x(h) = Var_π h − Var_π(Ph) (total variance; π is P-stationary).

**Theorem R (PROVED).** Let C_P = C_P(π) be the best constant in Var_π g ≤ C_P E_π|∇g|² over gauge-invariant g. For
every gauge-invariant h with E_π h = 0,

    Var_π(Ph) ≤ C_P E_π|∇Ph|² ≤ C_P E_π[I(x)Var_x h] ≤ C_P I* (Var_π h − Var_π Ph),   I* = sup_x I(x),

so ‖Ph‖² ≤ κ/(1+κ)‖h‖² with κ = C_P I*, and aΔ ≥ ½ log(1+1/κ) ≥ 1/(2κ+1). ∎

**First-excitation form (PROVED).** Apply the chain only to h = h₁ (Ph₁ = λ₁h₁), using the Rayleigh quotient of h₁
instead of C_P and the weighted Fisher factor instead of I*:

    λ₁² ≤ κ₁/(1+κ₁),   κ₁ = R(h₁)·I_π(h₁),   R(h) = Var_π h / E_π|∇h|²,   I_π(h) = E_π[I(x)Var_x h] / E_π[Var_x h].

So κ₁ ≤ κ, and κ₁ uses the boundary x only with the weight π(x)Var_x(h₁). The sup over all h of I_π(h) is not a
gain over I* in general: h can be chosen to put its conditional variance where I is large, so the gain comes only
from evaluating at the lowest excitation (or on a band, as #289 proposed). That is the formulation to measure.

**Sharpness (PROVED, Gaussian).** For one Gaussian mode (K = e^{−β(y−x)²/2}, M = e^{−βgx²/4}) the Doob chain is AR(1),
y|x ~ N(ρx, q) with q = ρ/β and π-variance v = q/(1−ρ²). Then C_P = v, I* = β²q and κ = ρ²/(1−ρ²), so
κ/(1+κ) = ρ² exactly. For a multimode chain both maxima sit on the softest mode, so equality holds again. The checker
verifies 12 single modes and 3 chains (G1, G2). For U(1)/free Maxwell the transverse soft mode has v ~ L/β, so
C_P(π) diverges with the volume and Theorem R correctly says nothing.

**SU(2) one-link toy (CHECKED).** Slice = one SU(2) link, M(x) = e^{α Re tr x/2}, gauge sector = class functions,
y integrated over all of SU(2) (θ' by Gauss–Legendre with 400 nodes, the angle to the axis of x by 64 nodes). The
checker computes λ₁, C_P(π) on class functions (Rayleigh–Ritz in cos jθ, j ≤ 40), I(x), R(h₁), I_π(h₁), and verifies
Lemma S by finite differences:

| β | α | λ₁² | sup-form bound | h₁-form bound | (1−λ₁²)/(1−h₁ bound) | sup I/β | I_π(h₁)/β |
|---|---|---|---|---|---|---|---|
| 0.5 | 0.25 | 0.0141 | 0.0199 | 0.0193 | 1.005 | 0.125 | 0.122 |
| 1 | 0.5 | 0.0381 | 0.0661 | 0.0582 | 1.021 | 0.249 | 0.221 |
| 1 | 2 | 0.0034 | 0.0200 | 0.0148 | 1.012 | 0.173 | 0.137 |
| 2.3 | 1.15 | 0.0372 | 0.1414 | 0.0862 | 1.054 | 0.547 | 0.325 |
| 4 | 2 | 0.0288 | 0.1765 | 0.0827 | 1.059 | 0.827 | 0.351 |
| 6 | 3 | 0.0259 | 0.2009 | 0.0813 | 1.060 | 1.025 | 0.362 |

Two readings. The h₁ form is nearly an equality on the gap scale at every β. The vacuum weighting is what helps as β
grows: the sup Fisher ratio rises to about β while the h₁-weighted one stays near 0.35β, which is the same pattern as
#289's flat/thermal versus frustrated boundaries. The toy has no spatial extent, so it tests the inequality chain and
the SU(2) score algebra, not volume uniformity.

## 3. Which quantity can carry the window

Let μ be the full 4D Wilson measure and C_P(μ) its Poincaré constant for link gradients (the inverse Langevin gap on
gauge-invariant functions, the quantity of Shen–Zhu–Zhu, who bound it for β < 1/12 in the repo convention).

**Prop LZ.** (i) PROVED: C_P(π) ≤ C_P(μ), because π is μ's marginal on one slice and a slice function has the same
gradient under both. So Theorem R also holds with κ = C_P(μ)I*.
(ii) PROVED for Gaussian, GUESS for SU(2): along the critical line C_P(π) scales like ξ (it is the largest variance of
the vacuum wavefunctional, 1/(2βω) per mode), while C_P(μ) scales like ξ² (largest variance of the Euclidean field,
1/(βm²), dynamic exponent z = 2). With I* ~ β, κ = C_P(μ)I* gives ξ_ap ~ ξ² ~ e^{2c₀β} times powers of β, which is
the edge of the window and never inside it.
(iii) So the a priori input cannot come from a Langevin gap fed through Theorem R. It can come from C_P(π) on the band
(z = 1), or from the Langevin gap through a Helffer–Sjöstrand covariance plus Combes–Thomas argument, whose decay rate
is about the square root of the gap (that is how #118 turned a Hessian floor into a rate). With z = 2 the second route
needs C_P(μ) ≤ Ce^{c′β} with c′ < 4c₀ = 12π²/11 ≈ 10.8.

This is the bookkeeping that decides routes at the wall: both admissible forms keep exactly the factor-2 room, and the
one convenient shortcut spends it.

## 4. Nonabelian input and what to measure at β = 1

**Lemma NL (PROVED).** Let U be a configuration and G_U its gauge stabilizer. If G_U acts on the tangent space at U
(su(2)-valued link vectors, by Ad) with no nonzero fixed vector, then ∇f(U) = 0 for every C¹ gauge-invariant f.
*Proof.* f∘g = f for g ∈ G_U, so ∇f(U) = Ad_g ∇f(U) for all g ∈ G_U; the only fixed vector is 0. ∎
For SU(2) on a box with trivial flat U = 1, G_U is the constant gauge transformations and Ad has no invariant vector in
su(2), so every gauge-invariant function is stationary at the vacuum: the lowest gauge-invariant excitations are at
least quadratic in the fluctuation. For U(1), Ad is trivial and the linear observables f = ⟨c, curl A⟩ have |∇f| = |c|
everywhere; in the Gaussian chain these are the modes with R(h) = 1/(2βω) → ∞ that make C_P(π) ~ L.
Scope: Lemma NL removes the one-photon soft states. It does not remove two-gluon composites, which stay soft in
perturbation theory, so it is an input to the band Poincaré bound and not a proof of it.

**What Lane D can measure on the 4D measure (OPEN, request filed in lane-d/).** At β = 1 and β = 2.3, L³ × T with
L = 4, 6, take h = the zero-momentum smeared plaquette (0⁺⁺ proxy) on slice 1 and measure
(1) R(h) = Var h / E Σ_e|∇_e h|² on the vacuum slice, and
(2) I_π(h) = E_π[I(x)Var_x h] / E_π[Var_x h], with the inner Var_x and I(x) from short chains at pinned x (fisher.c
already pins a slice), outer x drawn from thermal slices.
Then κ̂ = R I_π gives the bound aΔ ≥ ½log(1+1/κ̂) to compare with the measured 0⁺⁺ mass, and the L-dependence of R
tests volume uniformity. A first-excitation proxy only gives a value of κ₁ for that h, not a bound (the true h₁ could
have larger R), so these numbers are a calibration of the formulation, not a certificate.

## 5. Status

- PROVED: Lemma S, Lemma TV, Theorem R and its first-excitation form; Gaussian equality; Prop LZ(i); Lemma NL.
- CHECKED: SU(2) one-link toy table (§2); Prop LZ(ii) scaling in the Gaussian chain.
- GUESS: z = 2 for the SU(2) Langevin gap, hence LZ(ii)–(iii) for SU(2).
- OPEN: a volume-uniform bound C_P(π_β) restricted to the band with growth e^{cβ}, c < 2c₀ (equivalently κ₁(β) ≤
  Ce^{cβ}) at any β ≥ 1. This is #288 open item 1 written as one inequality. Also the 4D measurements of §4.

## Handoff note for Codex Astra 2

- **Proved:** Theorem R (gap ≥ ½log(1+1/(C_P(π)I*))) and its first-excitation form κ₁ = R(h₁)I_π(h₁); exact for
  Gaussian transfers; C_P(π) ≤ C_P(μ); Lemma NL.
- **Checked:** SU(2) one-link toy, h₁ form within 1.06 of equality in 1−λ₁² for β in [0.5, 6]; vacuum weighting keeps
  I_π(h₁)/β near 0.35 while sup I/β grows to 1.
- **Open, next:** bound R on the band of the vacuum slice volume-uniformly with e^{cβ} growth, c < 6π²/11. Do not
  route it through the Langevin gap without a square root (Prop LZ). Lane D measures R and I_π at β = 1, 2.3.
- **Run:** `python3 -I mix_20261221/check_theorem_r_20261221.py` (numpy, scipy; about 20 s; ALL PASS).
