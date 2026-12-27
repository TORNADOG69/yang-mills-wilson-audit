# M159: step-scaling targets that pass M157's filter, for three couplings; none removes the gap-strength content (main, Dec 27). Not huge.
Labels V / C / N / GUESS. Review: REVIEW-M159.md (fresh adversarial referee, HOLDS WITH FIXES, 21 findings, all applied; the draft's
"B1 alone gives the target", its §8(e) factor-2 error and its general no-go were wrong and are corrected here). Draft kept as DRAFT-M159.md.

## 1. Couplings considered
(SF) Schrödinger-functional coupling (Lüscher–Narayanan–Weisz–Wolff, Nucl. Phys. B384, 1992; step scaling for SU(2): Lüscher–Sommer–Weisz–Wolff,
     Nucl. Phys. B389, 1993; both from memory, C). (TPL) twisted-Polyakov-loop coupling (de Divitiis et al., 1994; C). Both satisfy
     (P) u(L) = g²(1/L) + O(g⁴) at small L, and both are built to have no toron zero modes. Whether TPL is a bounded ratio that saturates in
     a confining theory is C.
(z)  Dot's purity defect in continuum form (Theorem B §2): z(L) := lim_a z_a(⌈L/a⌉), z_a(n) = max_i[2 log Z_a(axis i = n, others 2n) −
     log Z_a(all sides 2n)] = max_i[2 log(1 + ν_i(L)) − log(1 + ν_i(2L))]: both traces are on the same spatial cube of side 2L, transfer along
     the short axis, so λ₀ cancels (V). Existence of the limit is (UVz), open. z does NOT satisfy (P).
Not considered: the T = L electric-flux ratio Z_e/Z_0 on a periodic 4-torus. It is not a perturbative coupling. With a twist in one (0, i)
plane, twisted flat SU(2) connections exist (V), so twisted free energies are not O(1/g²); and small-box flux energies are tunnelling-
suppressed (van Baal–Koller, C). Their actual order is not shown here.

## 2. Target for (SF)/(TPL), with quantifiers
Hypothesis (E): the continuum coupling u(L) exists, is positive and continuous on [L_s, L*], and the step function σ(u) = u(2L) is well
defined there. Then:
(SS) there are u₀, u_c and c₀, δ > 0 such that, for every L in that range, σ(u) ≥ u + c₀u² when u ≤ u₀, and σ(u) ≥ u + δ when u₀ ≤ u ≤ u_c.
(SC) u(L*) ≥ u_c implies (B1) at scale L*, uniformly in the mesh (alternatively, LB at that scale).
Iteration (V given (E), (SS)): from u(L_s) = ε ≤ u₀, the window [ε, u₀] is left in at most (1 + c₀u₀)(1/ε − 1/u₀)/c₀ + 1 doublings, and
[u₀, u_c] in at most (u_c − u₀)/δ + 1 more.
Chain (V as logic): (SS) ⇒ ∃L* with u(L*) ≥ u_c ⇒(SC) (B1) ⇒ Theorem B(i). The full target needs Theorem B's other input (EB_δ) as well
(or B′'s (A4), (P), (S3), which give only #210's order, or B″'s (H4)). (B1) alone gives only Theorem B(i). (Corrects the draft.)

## 3. Filter and perturbative sign (C)
Free Maxwell does not run, so σ(u) = u. Compact U(1)₄ in its Coulomb phase has, at long distance, a free photon with finite renormalized
e², so σ(u) → u. 5D SU(2) at weak coupling has a dimensionless coupling that falls with L. Each fails (SS)'s strict increase. For SU(2) in
d = 4, σ(u) = u + 2b₀ log 2 · u² + O(u³), b₀ = 11·2/(3·16π²) > 0 (V for the one-loop value). The u² coefficient is scheme-independent.
Passing the filter is a necessary check on a target, not evidence for it.

## 4. Where the content sits for (SF)/(TPL) (C)
(SC) is not a fragment of (SS). The observables are on different geometries from (B1): SF has Dirichlet time boundaries, TPL a twist,
and Theorem B §6 excludes both kinds of seed. So (SC) needs an inequality from one boundary condition to another, which we do not have.
That one number cannot control a seed is not the obstruction, since z_a is itself one number.

## 5. The seed coupling z: (SC) becomes a tautology, and the content moves into the decrease of z (V for the logic, C/N/GUESS as marked)
(a) (V) With u = z, (SC) reads z(L*) < 0.022, which is (IRz′); (UVz) + (IRz′) ⇒ (B1) (Theorem B §2). So the seed coupling removes (SC)
    by renaming it. §2's iteration does not apply as written, because z fails (P).
(b) (V as logic) Given (UVz), (∃L*: z(L*) < 0.022) ⇔ (B1) up to strictness. By M124 (i), (B1) also implies a finite-box electric-flux
    bound. That this makes the existence statement strictly stronger than the gap is not shown: no model with a gap but no flux bound
    is given here. The converse (the gap plus finite-volume convergence plus a flux lower bound gives z → 0) also needs a density-of-
    states bound and is C.
(c) Filter. For the compact continuum photon with flux sectors kept, z(2L) = z(L) exactly by scale invariance (V; with non-compact
    constant modes Tr e^{−tH} = ∞ and z is undefined). Its constant is 1.94 (N, from nonzero modes only, per the referee's computation),
    above 0.022, so no seed is reached. Compact U(1)₄ and 5D SU(2) tend to constants (C), whose values against 0.022 are not checked.
(d) Small L. z ≥ log(1 + ν(L)), and ν(L) → ∞ as L → 0 because the constant-mode (toron) valley gives many levels below 1/L (C;
    Lüscher's g^{2/3}/L scaling is for the lowest levels only, so the draft's count exponent is withdrawn). So z → ∞ at small L.
(e) (GUESS, M124 (iii); M113 l.15; WILD-SEEDS l.78; corrected factor 2) z crosses 0.022 at time extent L√σ ≈ 2.1 (spatial side ≈ 4.2).
    The board's CONTROL-WINDOW (van Baal–Koller, as read there) ends the semiclassical window at spatial side ≈ 0.32 (0.53 conjectured),
    i.e. L√σ ≈ 0.16–0.27. So the crossover is 3–4 doublings.
(f) Strict decrease is not enough: z can decrease and converge above 0.022. What is needed is that the decrements across the window add
    to at least z(L_start) − 0.022. Nonzero modes alone give z ≈ 5.8 for a free SU(2) gas on this geometry (N, the referee's computation),
    so z must fall by about 6 across 3–4 doublings, about 1.5 per doubling, against a perturbative rate of order 0.1. Given (UVz) this is
    (IRz′) plus a start bound, i.e. the crossover itself.

## 6. Verdict (C)
For SF and TPL the gap-strength content sits in (SC), a cross-geometry inequality we do not have. For the seed coupling z, (SC) is
trivial and the content sits in z falling by about 6 across 3–4 doublings at L√σ ∈ [≈ 0.16–0.27, ≈ 2.1], uniformly in the mesh. This is
checked for these three couplings only. Whether some other coupling has an easy (SC) and a provable (SS) is open; no general no-go is
claimed. The full target also needs (EB_δ) in every case.
