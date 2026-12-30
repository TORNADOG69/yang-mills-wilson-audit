# F34. The smoothed-energy bound alone cannot be the induction hypothesis; what a repeatable step must carry instead
Lane F, Dec 30 2026. Step 3 of F32-PLAN. Labels: V proved, C conditional or believed, OPEN. **Not a gap proof; a route closed and a checklist.**
Setting: SU(2) (or any compact group), d = 4, infinite-volume Wilson measure, continuous gradient flow U_t, t = l^2/16, e(U) = action at a site (6 plaquettes), u(l) = beta l^4 E e(U_t).

## 1. The recursion from l to 2l multiplies errors by 16 (V)
**Exact identity.** For Psi_t(U) = e(U_t): integrating by parts in Haar measure, and because the flow is a semigroup,
 -beta (d/dt) E e(U_t) = E[Delta Psi_t], Delta the Laplacian on all links.
(Free field, per colour and site: both sides are 3 times the mean over p of p^2 e^(-2 t p^2). Referee, free lattice: 16 l^4 J/u = 14.1, 15.4, 15.3 at l = 1, 2, 3.) J >= 0, so u(2l) <= 16 u(l) always. So with J(l) = integral of E Delta Psi_s over s from l^2/16 to 4 l^2/16,
 **u(2l) = 16 u(l) - 16 l^4 J(l).**
At weak coupling both terms on the right are about 16 u and 15 u, and their difference is about u. An error in u(l) comes back 16 times larger and a relative error in J about 15 times, if J is estimated independently of u. After k doublings the factor is 16^k = (scale ratio)^4: this is the l^(-4) power of the vacuum energy. To know u at scale l from the bare lattice this way one needs the bare energy to a relative precision l^(-4).
F33 does not use this recursion; it goes back to the bare lattice at every scale.

## 2. Nothing better follows from the bound and symmetries alone (V)
**Proposition.** For every l and k there is a gauge invariant, translation invariant law on lattice fields with beta S_cell(smoothed) <= 1 for all cells of side <= l, and beta S_cell = k^4 (1 - small) for all cells of side k l (when 1/(beta l^4) is small).
*Proof.* Take the constant commuting field with flux F in one plane, F^2 = 2/(beta l^4), F small, average over gauge transformations. It is stationary under the flow. The energy of a cell is l^4 F^2/2. []
So a bound at scale l, however strong its tails, gives at scale 2l only itself times 16: energies add up over cells, while the true field cancels between cells. That cancellation is not contained in the bound.
**Verdict: from the bound and the symmetries alone, a fixed factor (16) is lost at each step. As agreed in F32's kill test, the route "smoothed-energy bound as the only induction hypothesis" is CLOSED.** F33 stays true and useful as an input at scales up to beta^c.
**Not closed (OPEN, referee's remark):** the bound together with an identity of the true measure. Since (d/dt) E e(U_t) = -E|grad H(U_t)|^2 per site, an inequality
 (I) t E|grad H(U_t)|^2 >= (2 - C u) E e(U_t)
in the true measure would give u(2l) <= u(l) + C' u(l)^2, the right form. The constant field violates (I) (left side 0), so its proof must use the Wilson weight.
What excludes the constant field in the real measure is its weight, exp(-beta F^2/2 per site), at scales LARGER than l. A repeatable step has to carry the weight, that is the effective action, not only typical sizes.

## 3. What must survive one step
Let b be the current stiffness (4/g^2 at the current scale). For a class of coarse laws exp(-S(V)) to be repeatable, one step has to return it with the following, all constants the same for every b >= b_0.
1. **Structure (kept by F29's step):** gauge invariance, lattice symmetries. Reflection positivity is NOT kept by a smoothed step; every use of it (F20, F33) is lost after step one and must be replaced or taken from the bare measure.
2. **Good region:** S = b (classical form K) + corrections of relative size b^(-c), analytic in a neighbourhood of size b^(-1/2) log b, with couplings decaying at a rate that does not get worse from step to step. (One step: F24, F27, F31. The rate now contains log b and powers of L/kappa, and is redone from the bare action. OPEN for repeated steps.)
3. **Irrelevant terms contract** by a factor below 1 per step (L^(-2) by power counting) before new ones are added. (OPEN here; nothing in F20 to F33 touches it.)
4. **Bad region:** weight at most exp(-c b (size)) relative to a good filling with c not decreasing. (One step: F23, F25, with a loss of 4 and powers of R. OPEN: dense clusters; no loss.)
5. **Vacuum energy** is divided out exactly in every step. Section 1 shows why: any estimate that leaves it in is off by a power of the scale.
6. **Stiffness:** b' = b - beta_0 log L + error, with beta_0 > 0 and |error| <= (1 - delta) beta_0 log L for L large and b >= b_0. (One step: F31, given input I. The two-loop term is of order 1/b per step.)
With 1 to 6 one reaches b of order b_0, a large constant, at a scale exp(c beta). This is the kind of construction Balaban began; from memory, his published results control the effective densities and do not by themselves give 1 to 6 with correlations (not looked up).

## 4. The two tests
| what survives | U(1) | SU(2), two massless adjoint Dirac fermions | pure SU(2) |
|---|---|---|---|
| 1 to 5 at weak coupling | yes (C) | yes, if fermion fields are kept in the class and the lattice action has an exact chiral symmetry (otherwise a mass term breaks 3) (C) | wanted |
| 6, beta_0 in units of 4/g^2 | 0 | (4/(8 pi^2)) x 2 = .101 | (4/(8 pi^2)) x 22/3 = .372 |
| reaches b = b_0 (large constant) | no | **yes** | yes (C) |
| below b_0 | stays massless | believed to stop at a fixed point: two-loop value g^2 = 7.9, b = .5 (unreliable there) | believed to reach strong coupling |
| massless? | yes | believed yes | believed no |
**Reading.** Item 6 fails for U(1) because it asks beta_0 > 0, so the list as a whole passes test 1. But 1 to 6 say nothing about b < b_0, so they do not give the gap by themselves. More: in a form that admits fermions the list also holds for two adjoint flavours, so **no argument that uses only 1 to 6 in such a form can give the gap, if that theory is massless as believed (test 2 not passed).**
The gap-bearing statement is what comes after: from b_0, a constant, the coarse law has to move on into the region where a strong-coupling expansion converges, without stopping, and E24 needs averaged locality (ALOC) at every step besides CLASS at the end.
 - That this takes finitely many steps is itself the open claim. One number b no longer describes the action there. With the constants of our proofs b_0 is astronomically large.
 - Perturbation theory cannot separate the two theories in its first term, only by the sign of the second (pure: 136/3, two adjoint flavours: -40).

## 5. Consequences for Lane F
- Do not iterate F33. Do not sharpen F22 to F25.
- Items 2 to 4 with uniform constants are a full Balaban-type construction: a very large project, necessary, not gap-bearing.
- What would be gap-bearing and is not claimed by anyone here: an inequality for the exact step at intermediate b that holds for pure SU(2) and fails with two adjoint flavours. The pure theory has no massless adjoint fermion; I know no loop or screening property that separates the two. (An earlier draft named one; it was wrong: gluons screen adjoint lines in the pure theory, and adjoint flavours do not screen fundamental ones either.) No candidate inequality yet.
- The one concrete open item here is (I) of section 2, at weak coupling. It would be necessary, not gap-bearing (it can hold in U(1)).

## Referee note
One fresh pass, Dec 30: identity, Proposition and numbers upheld. Corrected: what exactly is closed, the form of item 6, the logic of the reading, and one false sentence in section 5.
