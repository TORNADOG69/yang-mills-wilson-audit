# X60 literature scout: nonabelian input at intermediate coupling (Dec 24 2026)

Question: is there a rigorous (or seriously claimed) 2022-2026 result giving nonabelian input for 3D/4D SU(2)/SU(N) Wilson LGT at intermediate coupling (SU(2) beta ~ 1.2-2.5), usable to bound nu = Tr e^{-nH} - 1 on a spatial torus of side 2n, or its pieces (a) neutral glueball sector, (b) electric-flux / center-twist sector?

Short answer: no. Every rigorous 3D/4D result found is either strong coupling (beta << 1, below about 10^-2 for SU(2) at best), weak coupling at fixed box (beta -> infinity), or a 2D or anisotropic quasi-2D result. Nothing reaches beta ~ 1.2-2.5 isotropic 4D.

How I checked: arXiv abstract pages plus model-read full text where noted. Retrieval used stored copies, so numerical constants should be checked by hand before anyone cites them.

## Results (rigorous)

1. Shen-Zhu-Zhu, arXiv:2204.12737 (CMP, doi 10.1007/s00220-022-04609-1). Langevin / Bakry-Emery, mass gap and LSI for SU(N) with |beta| < 1/(16(d-1)), which is beta < 1/48 in 4D. Nonabelian: yes (Ricci curvature of SU(N), fails for U(1)). Bounds are uniform in volume (a finite-box LSI gives a spectral gap of the Glauber generator, not of the transfer matrix H). Gap to 1.2: about x60.
2. Shen-Zhu-Zhu, arXiv:2401.13299. Yang-Mills-Higgs, small beta and kappa. Same regime.
3. Nissim, arXiv:2510.22788. U(N), mass gap plus unique infinite-volume limit, beta < beta~(d) with beta* = 10^{-6d}. Strong coupling only.
4. Cao-Nissim-Sheffield, arXiv:2505.16585 (v3). Area law for U(N) at beta <= 10^{-10d}/d, N-uniform (beats Osterwalder-Seiler's ~1/N scaling). Uses N > 1 essentially (merger term). Uniform in finite box. Still deep strong coupling.
5. Piazza-Shen, arXiv:2610.35286. LSI for **2D** SU(N) at all beta, with a constant that blows up as beta -> infinity (lower bound ~beta^{1/3}). Nonabelian: yes (says it fails for U(1)). This is the only "all-couplings" nonabelian functional inequality found, and it is 2D only.
6. Hao Shen, arXiv:2611.39042 (Nov 2026, confirmed on arxiv.org). Anisotropic 3D/4D SU(N): mass gap with beta_12 (and beta_34) arbitrary but vertical beta_13, beta_23 <= about 4e-9/N^2. Method: replicas, marking plus 2D tree integration (Haar). It says it "does not seem to apply" when all beta_p are large. Nonabelian content unclear: the steps look group-generic, and U(1) is not discussed. It does not reach isotropic beta ~ 1.
7. Adhikari-Cao, arXiv:2202.10375 (Ann. Probab. 53(1), 2025). Finite (possibly nonabelian) groups, weak coupling. Not SU(N) or continuous.
8. Forsstrom-Lenells-Viklund, arXiv:2001.07453 (AIHP 2022): finite abelian groups. Also arXiv:2107.03718 (abelian Higgs). Abelian, so not relevant input.
9. Chatterjee, arXiv:2006.16229 (CMP, doi 10.1007/s00220-021-04086-y). Conditional: nontrivial center plus exponential decay under all boundary conditions gives unbroken center symmetry, which gives confinement. A reduction only, with no coupling range proved. Basu-Ganguly arXiv:1608.04379 and Chatterjee/Jafarov (large N): strong coupling only.
10. Chandra-Chevyrev-Hairer-Shen, arXiv:2201.03487 (Invent. Math.). 3D YMH stochastic quantisation, local in time. No gap.
11. Misumi, arXiv:2612.00849 (Dec 2026). SU(2) on R^2 x T^2 with one unit of magnetic 't Hooft flux. Rigorous mass gap and glueball bound state at **weak coupling** (g0 small, N sites fixed, no numerical beta, no N-uniformity). Nonabelian: essential (anticommuting twists remove zero modes). It does not sum flux sectors. Interesting structurally for piece (b), but at beta -> infinity in a fixed box, not intermediate.
12. Kanazawa, arXiv:0805.2742. An exact twisted/untwisted identity across lattice sizes, whose usable form still needs a strong-coupling auxiliary parameter. The author calls the confinement route incomplete.

## Claims (not accepted / not rigorous at intermediate beta)

- Tomboulis, arXiv:0707.2179 (all-coupling SU(2) confinement via the vortex free energy). Ito-Seiler, arXiv:0711.4930, 0803.3019, 0901.4246: the implicit-function step (common alpha*) in App. C only works near lambda = 0, and a Migdal-Kadanoff-type flow can't tell abelian from nonabelian. The reply 0712.2620 did not settle it. Status: unproved.
- Faizal-Shabir, arXiv:2606.19362 (hep-lat): the proved theorems are beta <= beta_0 strong coupling, and the continuum claims rest on unverified later sections.
- Jacobsen, arXiv:2506.00284: SU(3), the body restricts to beta > 630, with proof sketches. Not refereed.
- Faria da Veiga-O'Carroll, arXiv:2509.03513: small beta, and by its own words heuristic about the gap.
- Zenodo/preprints.org "proofs": not assessed and not credible inputs.

## Numerics only

- Kovacs-Tomboulis, hep-lat/0002004 (PRL 2000, journal not verified on the page): SU(2) vortex free energy at beta = 2.3-2.5, where Z_twist/Z -> 1 on large lattices, with a universal curve in physical units. This is evidence for confinement at exactly the target beta, but not a bound.

## Assessment against the criteria

- Coupling: the best isotropic 3D/4D SU(2) rigorous gap is SZZ's beta < 1/48 ~ 0.021 (4D), or about 1/32 in 3D. Osterwalder-Seiler-type cluster expansions are of similar size (about 1e-2 to 1e-1). The CNS and Nissim thresholds are far smaller. **Gap to beta ~ 2.5: about two orders of magnitude (x100+); to 1.2: about x60.**
- Nonabelian: SZZ, Piazza-Shen and CNS genuinely use SU(N) curvature or N > 1, so they would fail for U(1). That is the right type of input, but only at strong coupling (SZZ, CNS) or in 2D (Piazza-Shen). Misumi is nonabelian but at weak coupling.
- Finite-volume / thermal trace: LSI and gap results are uniform in the box, but they control Glauber/Langevin dynamics or Euclidean correlations, not Tr e^{-nH} - 1 directly. None bounds a vacuum-subtracted partition function or a twisted free energy on a 2n torus at intermediate beta.

## Bottom line

Strongest relevant result: Shen-Zhu-Zhu 2204.12737 (4D SU(2), beta < 1/48, nonabelian via Bakry-Emery, volume-uniform), plus Piazza-Shen 2610.35286 as the only all-beta nonabelian input (2D only). Shen 2611.39042 is the newest step toward larger couplings, but only for two arbitrary directions with the others tiny. Nothing found qualifies as a genuinely new nonabelian input at SU(2) beta ~ 1.2-2.5 for (a) or (b). The only information at the target couplings is Kovacs-Tomboulis numerics.

Not verified: Bauerschmidt et al. lattice-gauge LSI (none found; the LSI work in this area is Shen-Zhu-Zhu and Piazza-Shen), any "Gross" lattice-YM 2022-26 paper (none located), the journal of Kovacs-Tomboulis, and full-text constants beyond the model-read excerpts.
