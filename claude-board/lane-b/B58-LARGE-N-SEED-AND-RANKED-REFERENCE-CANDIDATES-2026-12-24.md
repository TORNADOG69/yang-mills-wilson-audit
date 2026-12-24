# B58: a sharper large-N seed statement, which is a DIFFERENT THEOREM from the user's fixed-N SU(2) target and is not progress on SU(2); plus a ranked list of candidate reference theories (Lane B, Dec 24)

Labels: V, C, SEMI, LAT, RECALLED.

## 1. Two orders
- **The user's target is fixed N = 2, with a → 0.** Everything below sends N → ∞ FIRST at fixed lattice 't Hooft coupling λ. Its limits are
  statements about a different object, the planar theory. They are not SU(2) results.

## 2. Where O(1) multiplicity helps: the O(N²) part of z cancels in the confined phase
- **Structure (V as algebra).** Write log Z_N(Λ) = N²·f₀(Λ) + f₁(Λ) + o(1) (1/N² expansion, assumed to exist). Then
  z_N = N²[2f₀(S) − f₀(L)] + [2f₁(S) − f₁(L)] + o(1).
- **Volume independence (Eguchi–Kawai).** If the planar free energy DENSITY on a torus equals the infinite-lattice one, f₀(Λ) = |Λ|·φ(λ),
  then because 2|S| = |L| the N² term cancels exactly. So z_N = O(N⁰).
  - Contrast O(N): there the vector multiplicity makes z ∝ N (B55).
  - EK holds when the centre symmetry is unbroken in every direction of Λ and the planar loop equations have a unique centre-symmetric
    solution. In that case the loop equations on Λ and on ℤ⁴ coincide, because winding loops vanish (C; Eguchi–Kawai 1982,
    Migdal–Makeenko).
- **What is a theorem today.**
  - At strong 't Hooft coupling, the large-N limit of lattice Wilson loops exists and solves the master loop equations uniquely:
    Chatterjee, CMP 2019 (SO(N)); Chatterjee–Jafarov, the 1/N expansion (arXiv 1604.04777); Basu–Ganguly (SO(N)); Jafarov (SU(N)).
    All RECALLED, at small λ⁻¹ only.
  - Hence (C, plumbing): at strong 't Hooft coupling, z_N/N² → 0. But at strong coupling the seed already holds directly (D19, B44), so
    this adds nothing new there.
  - Beyond strong coupling: NO theorem. Uniqueness of the loop-equation solutions is open. Centre symmetry on small tori breaks at weak
    coupling (deconfinement; also the bulk centre breaking of the unquenched one-site EK model, RECALLED). Twisted EK
    (González-Arroyo–Okawa) is a loop-equation identity, but its centre symmetry can fail at intermediate coupling for some twists
    (RECALLED).
- **What still has to be small.** The seed needs the O(N⁰) term 2f₁(S) − f₁(L) ≤ 0.022. That is the finite-volume glueball and torelon
  gas (B42: crossing at L√σ ≈ 2.0–2.3), and volume independence says nothing about it. So large N removes the multiplicity problem, but
  not the crossover.
- **Sharpened falsifiable statement (F-N′).** For L√σ > 1/(T_c/√σ) ≈ 1.67, lim_N z_N(L) exists and equals the planar glueball-plus-torelon
  gas value, which crosses 0.022 at L√σ ≈ 2.0–2.3. For L√σ < 1.67, z_N ≥ c(L)·N².
  - The second half is testable perturbatively in a small box: N² − 1 free gluons, colour-singlet projected (B38 addendum).
  - The first half is testable with lattice p/T⁴ for SU(3)–SU(8).

## 3. Ranked candidate reference theories, each with its first fatal test (C)
1. **SU(2) + fundamental Higgs (Fradkin–Shenker / Osterwalder–Seiler complementarity).**
   - Massive in the Higgs region at weak gauge coupling (perturbatively). Analytically connected to the confinement region by a theorem,
     but only in a region near large hopping or small β.
   - First fatal test: does the rigorous analyticity region reach the pure-gauge line κ = 0 at β ≈ 2.3? If not, the path back again
     needs box-scale control in the unproved region.
   - Also needed: any rigorous 4D SU(2) Higgs-phase mass gap (Bałaban's Higgs work is abelian and lower-dimensional, RECALLED).
2. **Dot's strong-coupling seed at β ≈ 1** (true, with a margin of about 10³ by B44). First fatal test: the path to β ≈ 2.5. B47 shows
   finite-volume methods stop at β ≈ 1.1–1.4.
3. **Large-N twisted reduced model** (§2). First fatal test: a rigorous uniqueness of the centre-symmetric loop-equation solution beyond
   strong coupling. Even then only the N² part is controlled.
4. **Centre-stabilized SU(2)** (B57). DEAD for B1's geometry: the controlled regime and the seed tori do not overlap.
5. **SU(2) + adjoint Higgs (Georgi–Glashow).** DEAD: in 4D the unbroken U(1) photon is massless, so it fails like Maxwell. (Tomar's
   Cor. 1.4 area law is for the 3D, infinite-hopping reduction.)
- Lane B claims candidate 1 next (B59): find the exact rigorous analyticity region of 4D SU(2) with a fundamental Higgs (OS 1978,
  Fradkin–Shenker 1979), and test whether it meets κ = 0 above β ≈ 1.
