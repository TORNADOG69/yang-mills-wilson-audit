# Hostile review of E1 (fresh reviewer, Dec 28)
Read: E1 as of Dec 28, ed425af, B74, X16, X54 and its REPORT.md. The Lean sources are not on this machine, so no claim about the `Accepted` object was checked at source.

## Verdicts
| Claim | Verdict |
|---|---|
| Theorem 1 | HOLDS WITH FIXES as a conditional theorem (V given H1-H5, after fixes F1-F6; none changes c0 = .23) |
| Theorem 2 | HOLDS WITH FIXES (quantifier and exponent made explicit, F7) |
| Proposition 3 | HOLDS (dominated convergence and the atom statement are right). Its "Use" line FAILS as written (F8) |
| Obstruction 4(a) | HOLDS. (b) HOLDS as a statement about generic axioms only (F9) |
| Application to Astra's object (s.1 status, s.5) | NOT ESTABLISHED: H4 is not covered by the cited source (F4). Label it C / unverified |

I found no counterexample to Theorem 1 and no circular step.

## Theorem 1, line by line
**Step 1 (Ward).** Correct, but the cut-off is incomplete.
- alpha(x_0) as written equals 1 on a half line, so the grad-beta term lives on {|z| ~ R} x {infinite time} and the vector field is not compactly supported.
- F1. Take alpha = 1 on the support of O_{t/2} and let it return to 0 around a later time T0.
  - grad-beta terms: the time range is now bounded. Reflecting perpendicular to z gives a bound uniform in x_0, so they are O(T0 R^2 e^{-mR}) -> 0.
  - The second step at T0 is a new T_00 term. Reflection in time bounds it by C e^{-m T0}, reflection in space by C e^{-m|z|}, so its z-integral is O(T0^3 e^{-m T0}) -> 0. (Equivalently H Omega = 0.)
  - Order: R -> oo, then T0 -> oo. In Theorem 2 the same works with eps in place of the exponentials.
- T is always inserted away from the supports of O, so contact terms and the ambiguity of T at coincident points play no role. State that int G = 1 and that the vacuum energy is subtracted (E[T] = 0). Otherwise F does not decay.

**Step 2 (reflection positivity).**
- Mean subtraction of X_t is not needed. E[X_t] = S(t) != 0, but [T] is orthogonal to the vacuum in the direction-n OS space, so the vacuum part of X_t drops out of E[TX]. Plain Cauchy-Schwarz with the raw X_t only costs a constant.
- Monotonicity is right. Time reflection commutes with reflection in a hyperplane parallel to the time axis, so X_t theta X_t = Theta(Y_t) Y_t, Y = O . theta O. With the note's own convention for S the expectation is <Y, e^{-tH} Y>, not e^{-(t-2)H}. Correct the exponent; "bounded by its value at t = 2" stands.
- F2 (uniformity in direction). Y depends on the direction n = z/|z|, and (H1) gives finiteness for each n, not a uniform bound. Two repairs:
  - assume sup_n E[X_2 theta_n X_2] < oo (automatic if the dense set of O consists of bounded functionals); or
  - use a finite net of normals n_j with max_j z.n_j >= (1-e)|z|. Then |F| <= C(e,O) e^{-(1-e)m|z|}. M < c* m is an open condition, so a small fixed e keeps delta > 0. This needs no new hypothesis.
- F3 (separation). At |z| = 4 with bump radius 1, T touches the hyperplane, and 2(|z|-3)-2 = 0. Use |z| >= 5; the rest goes into C1 by H4.

**Step 3 (strip).** Correct.
- For z = x + iy, |<A, e^{-izP} K e^{izP} B>| <= ||K|| ||e^{yP - h_t H}psi|| ||e^{-yP - h_t H}psi|| and sup_p (|y||p| - h sqrt(p^2+M^2)) = -M sqrt(h^2-|y|^2). The factor 2 is right, and it is valid for vector y. psi is orthogonal to Omega, so there is no vacuum term.
- F4 (H4). Two problems.
  - (i) Support. ||e^{-H/2} T(G) e^{-H/2}|| only makes sense if G lives in |x_0| < 1/2. "Unit bump" of radius 1 is too wide. Say supp G in |x_0| <= 1/4, or state H4 with e^{-sH} for some fixed s; then h_t = t/2 - s and nothing else changes.
  - (ii) Source. H4 is a real extra input, and s.1's status line does not support it. X54 item 6 and REPORT.md l.31 record "bounded slab operators" and that the BLANK slab is e^{-sH}. Neither says that a slab with a stress insertion is bounded. Label H4 "not verified for the limit object", or quote the source line that covers a T insertion.
  - H4 is reasonable: it follows from an H-bound +-T(f) <= C(1+H). It holds for massless free fields in d = 4. For the aa term with kernel K(k,p) one has ||aa(K)v|| <= ||K/sqrt(|k||p|)||_2 ||Hv||. After damping the worst singularity in K/sqrt(|k||p|) is |k|/|p|, which is L^2 in three dimensions. A linear term f dd phi is also bounded, since 1/|k|^2 is integrable there. So H4 does not secretly exclude massless theories.

**Step 4 (harmonic measure).** Correct.
- g is entire across the slits, so there is no jump. log|g| is subharmonic, bounded above on D, and D has regular boundary, so the majorant holds with total harmonic mass 1 (Phragmen-Lindelof is free for functions bounded above). -oo is allowed.
- The edges carry mass 1 - w_ray and value -2M sqrt(h_t^2 - h^2t^2) + C = -2Mt sqrt(1/4-h^2) + O(1), so the factor is right.
- z0 != 0: |Im(z0+we)| = |Im w| for unit e, and |z0+xe| >= |x| because e is perpendicular to z0. C1, C_T||psi||^2 and the harmonic measures do not depend on z0. The error is O(1/t), uniform in z0, and depends on O only through the constant.
- Constants recomputed with my own code. s = tanh(pi w/2h) sends the strip to C minus {real |s|>=1}, and D to C minus {real |s|>=sigma}, sigma = tanh(pi r/2h). Inverting sigma/s gives the arcsine law, so
  1 - w_ray = (2/pi) arcsin(sigma), X = (2/pi) int_{arcsin sigma}^{pi/2} (2h/pi) artanh(sigma/sin a) da.
  - r=.33, h=.345: X = .110459, w_ray = .278843, c* = .231077. Optimum over (r,h): .231081 at (.3308, .3472). h -> 1/2: .185613.
  - Finite differences on D, no map, meshes h/23, h/46, h/69: X = .1116, .1110, .1108; w = .2855, .2821, .2810; converging at first order to the values above.
  - c0 = .23 is safe. Suggest printing these two formulas in the note.
- Optional: the best constant from the same two bounds (largest subharmonic minorant, an obstacle problem) is about .25 numerically (coarse grid). The true 1/2 needs another input.

**Step 5 (bootstrap).** Logic is right.
- delta = mX - M(1 - 2 sqrt(1/4-h^2)(1-w_ray)) contains only m, M, h, r, not O. M is a fixed number, so there is no iteration and no uniformity problem. Say that M is the exact infimum, not a running bound. (With F2's net replace m by (1-e)m.)
- delta <= mX < m, so L = (M+m)/m covers |z0| > Lt.
- Energy versus mass infimum: the spectral measure is Lorentz invariant and every shell near mass M has weight near p = 0, so inf E = inf mass. Fine, including M = 0 (the massless orbit reaches energy 0).
- F5 (density). (H1) assumes density for functionals in the unit cell 0<x_0<1, |z|<1. That is a Reeh-Schlieder statement and is not needed. Let O have any bounded support in x_0 > 0: only constants, shifts and the hyperplane distance change, delta does not. Then H1 needs only the density that OS reconstruction gives by definition.
- F6 (phases). ed425af averages over phases. State that the theorem is applied in each phase with unique vacuum, with m_* and M essential infima over phases. The constant is phase independent, so this works.

**H5 with m = m_*.** Holds given ed425af. Conservation leaves only spin 2, spin 0 and the null p p term. In (4) each gives strictly positive shear weight for k > 0, and the smear multiplier is positive. Spin 1 is excluded. So the 12 component at general momentum sees the full support of the mass measure of T, and B74 Claim C passes this to the low ball. It needs the proportionality "raw line = nonzero constant times J_12", which is C.

**Hidden assumptions.** Unique vacuum is used (no mass of nu_O at 0) and is listed. Lorentz invariance is listed. No clustering rate is used. The conclusion covers only the vacuum sector (local neutral operators): charged, flux and torelon sectors are not seen. Say so wherever "full gap" or "any massless sector whatever" is used.

**Counterexample attempts.**
- Generalized free fields: no conserved T satisfying the Ward identity. H3 fails.
- Product theories: the full T is the sum and m_* is the minimum. With only one factor's T, H3 fails (E1 remark iii).
- Infinitely many free fields with masses -> 0: each adds to <T_12 T_12>(x) an amount bounded below at fixed x as m -> 0. The sum diverges, and T cannot be rescaled because the Ward identity fixes it. No T exists.
- Topological factor: degenerate vacuum, or no local operators, or invisible in the vacuum sector.
- Improvement T -> T + (dd - eta Box)Y: both tensors satisfy H3. The theorem gives both values of m_* inside [M, M/c0], consistent (free massive scalar: 2M, and M if a term linear in phi is added).
- Free scalar: S'/F exponents are consistent with the bound (true rate M against bound .743M at z0 = 0).

## Theorem 2
Proof works with M = 0. My value is w_ray(1/4,1/4) = .26096 (1 - (2/pi) arcsin tanh(pi/2)). eps is nonincreasing by reflection positivity, so the sup is eps(t/4) up to shifts, and the region |z| > t is covered by the far bound.
- F7. Give the quantifier. If eps(r) <= C r^{-N} for all large r, then S_O(t) <= C' t^{4 - .261N}. Hence S_O(t) >= c t^{-p} for all large t implies limsup r^N eps(r) = oo for every N > (p+4)/.261.
  - So the lower bound holds along SOME sequence r_k -> oo. "At arbitrarily large separations" is right in that sense only. Do not write "at all large separations". The proof cannot give that: S' can be far below any power on long time windows when the spectrum near 0 is lacunary.
  - The correlator itself is eps^2, so its power is 2N.
  - "One observable with S >= c t^{-p}" must mean for all large t.

## Proposition 3
- Domination holds shell by shell: t^8 G_m(t) <= (45/4) t0^8 G_m(t0) for t >= t0, integrable since G(t0) < oo. For m > 0 the limit is 0. For m = 0 t^8 C'' is constant, and the filtered kernel is only asymptotically constant (42 b^2 t^{-8}); say "tends to a constant". So L exists, is finite, and L > 0 iff there is an atom at 0.
- The helicity statement and f p_m p_n are right (eta_mn is excluded by conservation). ed425af s.1 gives the same directly from positivity on the null orbit, which avoids Weinberg's finite-dimensional field assumption.
- F8. "A scale-invariant sector would give t^{-10}" is not true in general. If the infrared theory has a scalar Y of dimension D with 1 < D < 2, the limiting T may contain mu^{2-D}(dd - eta Box)Y, and the filtered reading then decays like t^{-(2D+6)}, strictly between t^{-8} and t^{-10}. Continuous mass spectra that are not scale invariant can give any faster or non-power behaviour.
  - Write: "t^{-10} for a scale-invariant sector whose T has dimension exactly 4 (no such improvement term)".
  - What is proved is only: t^8 G_b -> 0 iff no atom. It does not test for a scale-invariant sector, nor for m_* > 0.

## Obstruction 4
- (a) f(d_m d_n - eta Box)phi is identically conserved, so int d_m xi_n (...) = 0 for every compactly supported xi, off shell and including contact terms. T' therefore has the same local Ward identity for all O in the field algebra, phi included, and the same P. Positivity of <T'T'> is automatic, since T'(f) is a functional of an OS-positive field with the correct reflection signs. <T_impr phi> = 0 by phi -> -phi, so the shear's null atom has weight f^2 p_1^2 p_2^2 and L > 0. H4 holds (see Step 3). Correct.
- (b) Maxwell: correct (T is quadratic, continuous mass spectrum to 0, no atom, L = 0). The adjoint-Higgs reduction to links in U(1) with (1/2)Tr U_p = cos theta_p is right after gauge fixing. The Coulomb phase and the continuum identification are C, as labelled.
- F9 (scope). These models show that H1-H5 do not exclude m_* = 0. They do not show that the axioms plus pure SU(2) input (asymptotic freedom, no gauge-invariant scalar of dimension <= 2 in the UV) fail to. In particular (a) uses a dimension-1 field. Keep "closed in this form" and add "using only H1-H5".

## Wording to correct in s.0 and s.5
- "One statement" / "exactly the full continuum mass gap": equivalent as to positivity; the values may differ by a factor up to 1/.23.
- "No route can win by proving only the shear channel", "(IR) can be dropped": true only for an object satisfying H1-H5. Until H4 is sourced, the (IR) assumption is traded for H4 on the limit object, not removed. H4 is a much milder, ultraviolet type of input. Say this.
- The converse consequence "late ratio -> 1" when m_* = 0 follows from B74 Theorem 1 and is fine.

# Second pass, Dec 28
Read: E1 (final version of Dec 28), the review above, and the Lean source at 319ecd52. Files opened: OS/Slabs, Flow, Dynamics, Core; Phase/Mixture; Heat/Lift; Spec/Closed; Fields/Spectrum; Space/Configurations; Next/BOUNDARY/Core, Stage; EveryPhase/Pack, Compatibility, Surjective, Extension; Euclid/Table, Words, Stress; Independent/Core; HeadlineSpec; AcceptanceSpec. Statements were read and followed; nothing was compiled.

**Verdict.** Theorem 1: HOLDS as conditional on H1-H5, constant .23 confirmed. Two gaps in the write-up need closing (S1, S2), neither changes the constant. Theorem 2: true, but as printed its exponent is rounded the wrong way and is far from what the proof gives (S3). H1-H4 mapping: HOLDS at statement level; H4 and the E/P-spectrum link are both covered by `Accepted`. The "all fixes applied" line is not yet true.

## A. Fixes F1-F9
| Fix | Status |
|---|---|
| F1 windows | Applied. One new omission: S2 |
| F2 uniformity in n | Applied, correct. Points of Y_n at t = 2 stay distinct for every n once O lies inside the reflecting distance. The labels move by the rotation action, continuous in n (`Rotation.Laws.spin`), and every tilted plane is covered (`allPlanes`, Extension.lean). Compactness of the sphere does the rest. Needs S1 |
| F3 separation | Applied for O inside radius 3. Needs S1 |
| F4 e^{-sH}, source | Applied; source confirmed (part B) |
| F5 density | NOT applied: S1 |
| F6 phases | Applied |
| F7 Theorem 2 | Quantifier applied, exponent wrong: S3 |
| F8, F9 | Applied |

**S1 (required; F5).** s.1 fixes words with times in (0,1) and gives no spatial bound, while Step 2 reflects at distance 3 and Step 5 uses density.
- With spatially unbounded words the plane at distance 3 need not separate X_t from T. With times only in (0,1) density is a Reeh-Schlieder statement, not what the source gives.
- Repair: let O be any word with distinct points in 0 < x_0 < tau, |z| < R_O. Reflect at distance R_O + 1 and use |z| >= R_O + 3. Constants and shifts depend on O, delta does not.
- A word is not mean zero. Put psi = (O - <O>)Omega. The Ward identity extends by linearity (the unit in the later copy contributes 0). Step 3 needs this psi; with raw O Omega the vacuum cross terms are not damped. One word at a time is enough: the spectral projection on (0, M+delta) kills each word, hence the dense span.

**S2 (required; the summed Ward identity is not in the note).** The source identity has a window equal to 1 near ONE point and 0 near all others (`Window`, Stress.lean 72-73). Step 1 uses one window alpha*beta that covers all points of the later copy. The step is valid:
- take single-field windows chi_i for the later points; eta = alpha*beta - sum chi_i vanishes near every point of the word;
- chi_1 and chi_1 + eta are both windows at x_1, so `window_independent` and linearity give shell(eta) = 0;
- hence shell(alpha*beta) = sum_i shell(chi_i) = sum of the gradients at the later points = d/dt. Permutation symmetry (`Table.Symmetric`) moves each point to slot 0.
Add these lines.

**S3 (required; Theorem 2 exponent).**
- At r = h the harmonic measure is w = 1 - (2/pi) arcsin tanh(pi/2) = .26096 for EVERY h. "w -> .261 as h -> 1/2" is wrong, and .261 is rounded up, so t^{3-.261N} does not follow from the stated choice.
- Better: w depends only on r/h, and with M = 0 there is no reason to take r = h. w = .5447, .8032, .9004, .9900 at r/h = .5, .2, .1, .01 (formula; finite differences agree at 1, .5 and .25 within grid error). For a power law, eps(rt)^w costs only a constant for fixed r > 0.
- So the same proof gives |S_O'(t)| <= C_kappa t^{3 - kappa N} for every kappa < 1, hence limsup r^N eps(r) = oo for every N > p + 4. State this. (Free massless scalar, O = phi: p = 2, eps ~ r^-4, consistent with N > 6.) Theorem 1's (r,h) are already optimised, so nothing changes there.
- Say why |z| > t is harmless: for N > 3 the far bound integrates to t^{3-N}; for N <= 3 the claim is trivial because S' is bounded.
- Define eps as the maximum over components of T and over directions. Step 1 also uses T_0j across a spatial plane and T_00 across a time plane, not only one T_00 correlator.

**Checked and fine.** T0 term and order of limits; monotonicity of <Y_n, e^{-tH} Y_n>; strip bound and its factor 2; z0 perpendicular to e; X = .110459, w = .278843, c* = .231077; delta < m; m = oo and M = 0; Proposition 3; Obstruction 4 as now scoped.

## B. Source mapping
**H4: yes, in every phase, and implied by `Accepted`.**
- `AllCopy` (Slabs 111-113) bounds ||place d w|| for every slab word with labels of bounded degree and size and buffer r. For one token `spaced` is empty, so w = [T_00 at time s], d = 2s, r = min(s,1) qualifies. No condition on the transverse position.
- `Spread.reads` with GNS density identifies place 2s [T] with e^{-sH} T_00 e^{-sH} on the chamber space, and `blank` gives place d [] = flow.E d.
- `Laws.cap` is a field of the certificate inside `Final` (Mixture 137, `lengths`). `Almanac.copy` proves the bound for ANY Almanac of F with constants chosen before the phase i, through `sameBound`. `Accepted.source` contains an Almanac L (`SourceConclusions`: exists L). So both existence and bound are covered.
- `place` acts on raw labels: fix one representative of the class `energy 0 0`.
- The source does not say <T_00> = 0. Use T - <T>. K changes by a multiple of e^{-2sH} and stays bounded; a constant drops out of the Ward identity. Say so in H3.

**H2 on the same space: no gap, but the note must cite it.** The forward cone in HeadlineSpec 68-69 is on the Wightman space of `actors i`; K and flow.E live on the chamber space. The link:
- `Attachment.acts` (`Intervenes`): J i is an isometry, intertwines translations with the chamber translations, sends vacuum to vacuum. `Attachment.projections`: it intertwines the joint spectral projections.
- Attachment alone is only "into, not claiming onto" (Next/BOUNDARY/Core header). By itself that would be a gap, because K need not preserve the range of J.
- It is closed by `EveryPhase.Completed.into_onto`: Surjective (L.J i) for every i (Extension.lean 53; proof `onto`, Surjective.lean 178). `Completed F L` is the field `reconstruction` of `Independent.Core`, which sits in `SourceConclusions` for the same L. So J i is unitary, and E >= |p| holds for the joint measure of flow.E and flow.U.

**H1.** `OperatorContent.dense_words` concerns `F.action`, the selected phase only, and so does the scalar `PhaseAndOS.os_and_growth`. For every phase cite instead: `Selection.Certificate.states` (Hierarchy: RP, smooth, translations) and `sym` (rotations), Mixture 141-142; `allPlanes`; GNS density of point words in each chamber; `Completed.euclid` (unique vacuum in the chamber); `Reconstruction.characters`.

**H3.** Confirmed: `TranslationWard` for every i; `Locals.conserved` gives symmetric, real, divergence-free; `flux` gives the stress laws in every phase.

**Side correction to X54/X73.** Confirmed, and stronger: the joint (E,p) spectral measure is there too (`ℚmeasure`, `joint`, `nonneg`, Heat/Lift 60-102).

All of this is what an unrefereed source states. H5 with m = m_* still rests on ed425af and B74 (C).

## C. Wording
- W1 (required). Header "all fixes applied in this version": not true until S1-S3 are in.
- W2 (required). Remark (ii) "1/2 is the best possible constant": the free scalar only shows that no constant above 1/2 can hold. Whether 1/2 holds is not shown.
- W3 (required). s.0 "a positive answer to Astra's open piece is equivalent to a positive ... gap" and s.5 first bullet: add "given H1-H5 and the identification of m_* in B74/ed425af (C)".
- W4 (required). s.5 "There is no easier 'only the shear channel' target": equivalence of two statements says nothing about which is easier to prove. Write "the shear target is not weaker than the full vacuum-sector gap".
- W5 (minor). Slabs "101-112" should be 101-113; Pack 202-206.
