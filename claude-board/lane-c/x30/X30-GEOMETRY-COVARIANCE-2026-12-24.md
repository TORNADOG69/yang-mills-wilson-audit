# X30: X28's defect (D1), the hole-geometry covariance term — FAILED ROUTE (Lane C, Dec 24)

STATUS AFTER ADVERSARIAL REVIEW: the route below FAILS; (D1) stays OPEN. Kept as a record of a failed route.
Why it fails (reviewer, accepted):
1. (G3′) is false for nearby blocks: one large-field plaquette on a shared face makes both blocks bad, so P(η_x = 1 | η_y = 1, rest good) = O(1);
   R₀^d influences of size O(1) give row sums > 1, and Dobrushin on the indicator field fails. "(G3′) from (G3)" holds only for η_y measurable
   outside N_x (tower property). The right input is a polymer bound P(S all bad | outside) ≤ p^{|S|/K}.
2. The far-range decay is not uniform in η: on an η with a chain of bad blocks from x to y the influence crosses holes freely in TV. Dobrushin
   and Föllmer need the sup over η, so both step 1 and step 2 fail on dense geometries. Dense geometries must be controlled ANNEALED
   (disagreement percolation or a polymer expansion), which is M75's step 4.
3. Step 1's mechanism repeated X28's withdrawn first draft (a domain change at y is not a boundary force). The correct local form is the cross-ratio
   Z(1,1)Z(0,0)/(Z(1,0)Z(0,1)) ∈ e^{±ε} with x, y contents frozen; via P(1 − P) it does give the multiplicative p, with relative sensitivity
   ~β|∂N_x|·displacement (poly(β)|N|, absorbed by p) — but only on sparse η.
4. A good block is not a site in X28; adding x needs merge separation or its merged cluster as the site. Step 2 inherits X28's sparseness event
   (p ≲ e^{−10^{17}}), so "p ≲ 10^{−10} suffices" was wrong.
5. Even X28's E[Cov(f, g | geom)] needs M75's percolation estimate for its expectation (random prefactor), which this note never addressed.
6. The claimed rate improvement over M75 is empty at huge β: c g^{−2η}/(Cw*)^d → ∞, so M75's min(τ′, ·) already equals τ′.
Conclusion: the annealed (SCMsf) is probably still true by M75's percolation route (C), but (D1) is OPEN. Lemma X30: GUESS, unproved.

--- original (failed) note follows ---

# X30: X28's defect (D1), the hole-geometry covariance term (Lane C, Dec 24)

X28 gave (SCMsf) at huge β conditional on the hole geometry (the set of bad blocks), via holes-only Dobrushin. The unconditional statement needs the
third term of the covariance split, Cov(E[f | geom], E[g | geom]), where geom = (η_x), η_x ∈ {0, 1} the bad-block indicators. Small-coupling side
(Arrow 5 (P)); no nonabelian input (as X28). Labels: V; C; N; GUESS.

## 0. Result
- Lemma X30 (C, given (G1), (G2) of X28 and the strengthened (G3′) below). Under
  (G3′) uniform conditional bad probability: P(η_x = 1 | any configuration of the fine field outside block x's neighbourhood N_x, and any
  indicator values elsewhere) ≤ p, with p ≤ e^{−c g^{−2η}} (a B-pub-COND-type input, as (G3)),
  the geometry term satisfies |Cov(E[f | geom], E[g | geom])| ≤ C‖f‖‖g‖ e^{−τ″ d(f, g)} for any τ″ < τ once p·Cτ^{−d−1} ≤ 1/8. Combined with X28, (SCMsf)
  holds UNCONDITIONALLY (annealed), rate any τ′ < τ, at C with the single open input (G3′).
- Proof outline (C), three steps:
  1. The indicator field is in Dobrushin's uniqueness regime. Single-site influence C^η_{xy} := sup |P(η_x = 1 | η_{≠x}) − P(η_x = 1 | η′_{≠x})| over η, η′
     differing at y. Two bounds: ≤ 2p always (G3′); and ≤ 2p·Ce^{−τ d(x, y)} for d(x, y) beyond the finite range of the bad-event definition, because
     changing η_y changes the conditional field law near x only through the Λ-measure, by Lemma WC (displacement ≤ (D/λ′)e^{−τd}), and P(η_x = 1 | field)
     is ≤ p with relative sensitivity O(β·displacement)·… (the multiplicative form keeps the factor p). Row sums: Σ_y C^η_{xy} ≤ 2p(R₀^d + Cτ^{−d−1}) ≤ 1/4
     for p small; at τ ≈ 0.019, τ^{−d−1} ≈ 4·10⁸, so p ≲ 10^{−10} suffices (trivial at huge β).
  2. E[f | geom] is quasi-local in geom: δ_x(E[f | geom]) ≤ C‖f‖ e^{−τ d(f, x)}. Changing η_x changes the constraint on block x (small-field vs its complement).
     By Dobrushin's comparison theorem on X28's hole system with block x as an extra site (TV distance of its single-site laws ≤ 2), the change of the
     expectation of f is ≤ Σ_y δ_y(f)D_{yx}·2, and D decays as e^{−τd} (X28 §2(b), row sums ≤ 1/2); the Λ part is coupled by Lemma WC.
  3. Föllmer's covariance bound for the indicator field: |Cov(Φ, Ψ)| ≤ ¼ Σ_{x,y} δ_x(Φ)D^η_{xy}δ_y(Ψ), D^η = Σ_n (C^η)ⁿ, which decays like e^{−τd} by
     step 1. With Φ = E[f | geom], Ψ = E[g | geom] and step 2: Σ_{x,y} e^{−τ d(f,x)} D^η_{xy} e^{−τ d(y,g)} ≤ C e^{−τ″ d(f,g)}.
- What remains open: (G3′), a uniform conditional bad-block probability given arbitrary outside fields and indicators. It is the same kind of input as
  X28's (G3) = B-pub-COND, strengthened to conditioning on indicators (which are functions of the fields, so (G3′) follows from (G3) with conditioning
  on fields outside N_x if bad events are N_x-local: C).
- No nonabelian input; holds for compact U(1) at weak coupling the same way (C). Not huge.

## 1. Remarks
- The annealed rate here is ≈ τ (any τ″ < τ), not M75's min(τ′, c g^{−2η}/(CR)^d): the Dobrushin treatment of the indicator field avoids the
  percolation-of-bad-paths estimate (C; the reviewer of X28 should check this improvement specifically).
- The multiplicative form in step 1 (influence ≤ p·e^{−τd}) is essential; an additive bound e^{−τd} alone would give row sums ~τ^{−d} ≫ 1.

## 2. For the board
- X28's (D1) closed at C: the bad-block indicator field is Dobrushin-unique (influences ≤ 2p·min(1, Ce^{−τd}), row sums ≤ 2p·Cτ^{−d−1}); E[f | geom] is e^{−τd}-quasi-local in geom
  (Dobrushin comparison on the hole system + Lemma WC); Föllmer gives the geometry covariance decay. (SCMsf) at huge β unconditional at C, rate any τ″ < τ, with the one open
  input (G3′) (uniform conditional bad probability, B-pub-COND type). U(1)-blind.
