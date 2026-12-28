# X79: fresh hostile review of Lane E's E1 (Dec 28)
Read: E1 (final Dec 28 version), e1/REVIEW-E1.md (both passes), check_e1.py, constant_scan.py, the board's B74 and E1 entries, X73. Lean at 319ecd52 (local clone, read only): AcceptanceSpec 84-108 and 141-167, Euclid/Stress 59-97, OS/Flow 94-106, OS/Dynamics 57-100, OS/Slabs 101-149, Heat/Lift 1-105, EveryPhase/Pack 117-131 and 195-206, EveryPhase/Extension 51-57, HeadlineSpec 55-79, Fields/System 111-122. I read statements only. Nothing was compiled, and the source is unrefereed. My script: x79/const.py.

**Verdict: HOLDS WITH FIXES.** Every fix below is a wording or citation fix. None changes .23. No step fails.

## 1. Theorem 1
**What is really proved (V).** Let m_T be the bottom of the mass spectrum of all components of T. Given H1-H5 with m = m_T, the proof gives .23 m_T ≤ M ≤ m_T. Setting m_T = m_* is a separate step, labelled C: it rests on ed425af (4) and B74 Claim C. **Fix A:** state the theorem with m_T and the bridge as its own line. The current text merges the two.

**Hypotheses, checked at source.**
- H3 (V at statement level). `TranslationWard` (AcceptanceSpec 84-108) holds in every phase i. `Window` (Stress 72-73) is smooth and compactly supported, equals 1 near point 0 and vanishes near every other point. The identity is a correlator identity: shellGrad equals the gradient of point 0.
- H = ∫T_00 is **never available as an operator statement**, and E1 does not need one. Step 1 uses only the integrated identity -S'(t) = ∫d³z F(z). The spectral side comes from S(t) = ⟨ψ, e^{-tH}ψ⟩ (`atBirth`).
- The summed-window step (S2) is now in the note. It is correct: `window_independent` plus linearity.
- H4 (V at statement level). `AllCopy` (Slabs 111-113) bounds a one-token slab, and `Almanac.copy` (Pack 201-206) makes the bound uniform in i. E1's line ranges are off by one.
- H1 and H2. `Completed.euclid` / `mink` (Extension 54-56) give a unique vacuum for every i. `symmetries`, `spectral` and `forward` (HeadlineSpec 67-69; System 111-115) give Poincaré covariance and the forward cone. `into_onto` (Extension 53) carries these to the chamber space.
- **One phase does not hide uniqueness.** Uniqueness of the vacuum is assumed per character and sourced. It is used at exactly one point: ν_O has no atom at E = 0. In the mixed state the argument would fail there.
- ess-inf over phases is fine for the shear. ⟨T_12⟩_i = 0 by per-character Lorentz covariance, so the averaged shear has no variance atom, and averaged m_* = ess inf_i m_*(i). **Fix B:** say this. For T_00 the variance atom is real, so it must be T - ⟨T⟩_i per phase.

**Is M defined in the ordered limit?** Yes. M_i is the bottom of the mass spectrum on Ω^⊥ in character i's Wightman space of the one ordered limit F. That space is cyclic for local field vectors (HeadlineSpec 55), so "whole vacuum sector" means the whole Hilbert space of the character. It is not uniform in the extraction, as E1 already says.

**Proof re-derived.**
- Step 2: RP Cauchy-Schwarz across the n-plane gives |F| ≤ C e^{-m|z|}. This holds for any X_t, whichever states make it up.
- Step 3: the Legendre bound sup_p(|y||p| - h√(p²+M²)) = -M√(h²-y²). Both vectors must be orthogonal to Ω to get the factor 2.
- **Fix C (minor):** Step 2 says "no mean subtraction of X_t is needed". That conflicts with Step 3. With the raw O, cross terms ⟨Ω, U(-z)KU(z)e^{-hH}ψ⟩ appear, and they carry only one factor e^{-M√(...)}. Use the doubly subtracted F throughout. The Ward identity extends to it by linearity, because shells with a constant copy vanish.
- Step 4: log|g| is subharmonic and bounded above, and Brownian exit from the slit strip is a.s. finite with an exponential tail. So the majorant holds.
- My maps: tanh(πw/2h) takes the strip to C minus {|s| ≥ 1}, and the inversion σ/s gives the arcsine law. Quadrature: X = .110459, w = .278843, c* = .231077 at (.33, .345). Optimum .231081 at (.3308, .3472). h→1/2 limit .18567. Independent walk-on-spheres: X = .10971, w = .2771, c* = .2301 (stopping bias about 0.5%). **.23 is confirmed (V).**
- Step 5: δ = mX - M(1 - 2√(1/4-h²)(1-w)) > 0. The far region contributes t²e^{-(M+m)t}. The Laplace transform excludes mass of ν_O in (0, M+δ). Density of words then gives a contradiction. Energy infimum = mass infimum holds because an invariant measure on any shell charges p ≈ 0. Correct.

**Could M < m_* fail through states not coupling to T (odd C, spin, flavour)?**
- No, given H3. The Ward identity makes every word's S' an integral of T_00 matrix elements.
- Steps 2-3 bound those matrix elements using only the TΩ masses and the spectrum of ψ.
- A decoupled light sector with its T omitted violates H3. That is E1's remark (iii).
- My counterexample attempts found nothing: free massive scalar (m_T = 2M), improvement terms, product theories, Maxwell.

## 2. Proposition 3 (V given ed425af's shell law, which is C)
- Dominated convergence is fine.
- For a massless one-particle state, ⟨0|T|p,λ⟩ ≠ 0 needs helicity B - A = 0 for (1,1)⊕(0,0) (Weinberg). Conservation removes η_mn, leaving f p_m p_n.
- So the atom is spin 0. It is seen by the shear at generic k and missed at k = 0. Holds as stated.

## 3. Obstruction 4
- (a) V. (∂_m∂_n - ηBox)φ is identically conserved. Integration by parts against ∂χ vanishes exactly, because the φ correlators are locally integrable in d = 4. H4 holds: ‖a(h)v‖ ≤ ‖h/√ω‖·‖H^{1/2}v‖, and e^{-2s|k|}/|k| is L² in three dimensions.
- (b) V. For Maxwell, T is quadratic, so the continuum reaches 0 with no atom.
- The lattice U(1) reduction is C.
- Scope is right: this closes "Ward identities alone", not routes that use pure SU(2) ultraviolet input.

## 4. The X54/X73 correction (verified, but cite more)
- OS/Flow 94-106 only *defines* `Semigroup`. U is indexed by Cross a, the 3-dimensional transverse submodule (Schwinger 19-24). The structure has:
  - group law and U(0) = id;
  - ‖U v‖ = ‖v‖;
  - U commutes with E(t);
  - strong continuity.
- Isometry plus the group law gives invertibility, so each U(s) is unitary. `implement` (Dynamics 83-100) proves this and builds the instance `Chamber.flow`.
- The link to `Accepted` is `Almanac.chambers i` (Pack 118) inside `SourceConclusions` (AcceptanceSpec 141-142). So in every phase there is a strongly continuous unitary representation of R³ on the **chamber (OS-reconstructed) space**, commuting with e^{-tH}. Slab operators are covariant under it (`perpendicular`, Slabs 144).
- Flow 94-104 gives **no joint spectral measure**. That comes from Heat/Lift 50-61 (`unit`, `ℚmeasure`, `joint`), which yields only p_0 ≥ 0 (`nonneg`, l.102).
- E ≥ |p| needs HeadlineSpec `forward` plus `into_onto`.
- X54's "none in the spec" is wrong at type level: the group comes inside `Accepted`. **Fix D:** cite Dynamics 57-61, Pack 118 and AcceptanceSpec 142 for "present in `Accepted`". Cite Heat/Lift 60-61 plus HeadlineSpec 69 plus Extension 53 for the joint measure with forward cone.

## 5. Literature
- "Do not call it new" is right.
- Add to §6, unchecked and from memory (label N/C): Fredenhagen, "A remark on the cluster theorem", CMP 97 (1985). It interpolates spacelike decay against a strip bound from a spectral gap with Phragmén-Lindelöf, the converse direction with a closely related method.
- The two-particle threshold statement (the "1/2" version) is probably folklore in the S-matrix bootstrap literature.
- Requardt 1976 is cited appropriately.

## Labels
- V: Theorem 1 with m_T; Theorem 2; the constant; Proposition 3's logic; Obstruction 4 (a) and (b).
- C: everything from the Lean source (statement level only); m_T = m_*; ed425af; the lattice U(1) step.
- N: novelty.
- Still not a gap proof: nothing shows m_* > 0.
