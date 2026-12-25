# M138 novelty scout: explicit strong-coupling mass gap ranges, 4D SU(2) Wilson LGT

Date: 2026-12-25. Literature scout only (no git, no posts). Labels: V = I read the statement on the paper/abstract page (via web fetch; long PDFs only partly visible to the tool), C = secondary (another paper's description, or a number computed from a formula I read), GUESS = my inference.

## Target normalization
Ours: weight exp(-beta * sum_p (1 - 1/2 tr U_p)) = const * exp((beta/2) * sum_p tr U_p), one term per unoriented plaquette, beta = 4/g^2.

Conversions used below:
- "N beta' Re Tr" over positively oriented plaquettes P+ (SZZ, CNS, Chatterjee, Jafarov, Shen): N = 2 gives exp(2 beta' sum tr U_p), so **beta = 4 beta'**.
- Cao-Nissim-Sheffield 2505.16585, exp(2 beta' Re Tr) over P+: same, beta = 4 beta' (but U(N) only).
- Knowles thesis, S = -J sum (Re tr g_p - tr 1) with unnormalized trace: exp(J sum tr U_p), so **beta = 2J**.
- Adhikari-Cao, e^{-beta' sum Re(chi(1) - chi(g_p))}: for the SU(2) fundamental this would be beta = 2 beta' (their theorem is for finite groups only).
- Mihajlovic 2611.11534: beta_W = 4/g^2 = ours (V).
- Bhattacharjee-Bhattacharya et al. "beta_W": normalization not stated on the pages I could read. Probably ours (GUESS, see below).

## Results found

| Result | Exact condition as read | Converted beta (ours, d=4, SU(2)) | What is proved | Status | Label |
|---|---|---|---|---|---|
| Shen-Zhu-Zhu, CMP 400 (2023) 805-851, arXiv 2204.12737 | Assumption 1.1: K_S = (N+2)/2 - 1 - 8N abs(beta')(d-1) > 0 for SU(N), equivalently abs(beta') < 1/(16(d-1)); action N beta' Re sum_{P+} Tr Q_p | beta' < 1/48, so **beta < 1/12 = 0.0833** (K_S = 1 - 48 beta' for SU(2)) | Bakry-Emery, so LSI (constant 2/K_S) and Poincare (1/K_S); unique infinite-volume limit (all tight limits of the Lambda_L measures agree); exponential decay of correlations ("mass gap", Cor 1.6), constants independent of L | refereed | V |
| Cao-Nissim-Sheffield, "Dynamical approach to area law", arXiv 2509.04688 (v2, 28 Sep 2025) | beta' < beta*_G = 1/(8(d-1)) for SU(N), U(N) | beta' < 1/24, so **beta < 1/6 = 0.167** | **Area law only**, via the Durhuus-Frohlich condition for a (d-1)-dim sigma model on a slab. The paper itself says its exponential decay is for that sigma model; for the YM measure, decay/LSI/uniqueness are still only in SZZ's range (beta*/2) | arXiv preprint (established authors) | V |
| Cao-Nissim-Sheffield, "Expanded regimes of area law", arXiv 2505.16585 (v3 Sep 2025) | N >= 10^{10 d^10}, beta' <= 10^{-10d}/d | beta <= 10^{-40} | U(N) area law, large N. No mass gap. For small N, defers to Osterwalder-Seiler (non-explicit) | arXiv | V |
| H. Shen, "Anisotropic lattice YM: mass gap at semi-strong couplings", arXiv 2611.39042 (Dec 1 2026) | Thm 1.2 (n >= 4): paired planes (12),(34) arbitrary; every unpaired plane N^2 beta'_r <= b*(n). From the paper's constants, b* ~ 4e-9 (non-optimized) | Isotropic case: beta' <= ~1e-9, so beta <= ~4e-9. **Does not cover isotropic beta = 0.5** | Cov(W_p, W_p') <= C N^2 e^{-m d}, m = (1/2) log 2; infinite-volume DLR uniqueness | arXiv | V (b* value: C, computed by the tool from the paper's formulas) |
| R. Nissim, "U(N) lattice YM in the 't Hooft regime", arXiv 2510.22788 | "sup_p beta bounded by a small constant" (per Shen) | not explicit | U(N) mass gap, uniqueness | arXiv | C |
| Osterwalder-Seiler, Ann. Phys. 110 (1978) 440; Seiler, LNP 159 (1982) | "sufficiently small beta"; SZZ: OS's condition "amounts to requiring beta N to be small"; convergence uniform in volume, only sketched in OS78 | **no explicit threshold stated** (per SZZ and Shen, who both call the earlier ranges non-explicit) | cluster expansion, exponential clustering, mass gap | refereed | C (could not read the originals) |
| A. Knowles, ETH diploma thesis (2005, supervised by Frohlich/Disertori), Lemma 3.8 | high-temp expansion converges if J <= -(1/c) log(1 - 1/(16 d e)), d = spatial dim, c = 2 chi(1) | d = 3, chi(1) = 2: J <= 0.00192, so **beta <= 0.0038**. The thesis also prints "J <= 0.1308.../chi(1)" (so beta <= 0.131), which does not follow from its own formula | exponential clustering of Polyakov-loop correlations (finite temperature) | unrefereed thesis | V |
| Chatterjee, CMP 366 (2019), arXiv 1502.07719; Jafarov arXiv 1610.03821 | "there exists beta_0(d) > 0" | not explicit | large-N Wilson loop results. No mass gap | refereed / arXiv | V |
| Adhikari-Cao, Ann. Probab. 53 (2025) 140 | beta' >= (114 + 4 log abs(G))/Delta_G | n/a (finite groups, weak coupling) | correlation decay | refereed | V |
| Faria da Veiga-O'Carroll, arXiv 2509.03513 | "at least for small beta" | not explicit | a gap is expected, not proved | arXiv | V |
| Borgs 1984, Forsstrom 2022, Frohlich-Spencer, Duncan-Schweinhart | finite or abelian groups | n/a | n/a | refereed | C |
| Levy, Driver, 2D LSI (arXiv 2610.35286) | 2D only | n/a | n/a | various | C |

## Unrefereed claims inside or near the range (worth knowing about)

- **Bhattacharjee, Bhattacharya (+ Lockwood, Romanov)**: Zenodo 23541099 (Oct 21 2026), 23804944 (Oct 30), 23957890 (Nov 4); Hexagon preprint 2610.00341 (v3 Oct 18, v7 Nov 6 2026). They claim for 4D SU(2):
  - uniqueness and a lattice gap up to beta_W = 2/9 = 0.222, with m >= -log(9 beta_W/2) ("ceiling of single-link Dobrushin arguments");
  - beta_W = 1/3 in a forest gauge, with m >= -log(3 beta_W);
  - beta_W = 0.345 by plaquette blocks (0.348 in a later version);
  - for SU(3), up to 0.52 to 0.76;
  - general compact simple group: N abs(beta) < 2 kappa_G/29.

  Method: Dobrushin / forest gauge, ball arithmetic, Lean certificate of the rational bounds. Status: Zenodo "software" records plus a Hexagon preprint, no peer review. The Hexagon page says the gap is "at fixed lattice spacing" and does not state it is uniform in volume (V on abstract pages only; I could not see their normalization).
  - Normalization (GUESS): beta_W = 4/g^2. Reasons: (a) Mihajlovic 2611.11534 uses beta_W = 4/g^2 and cites "the perfect-forest beta_W < 1/3 framework" to them; (b) a single-link Dobrushin sum over the 18 neighbouring links giving 9 beta/2 is natural in that normalization.
  - Check needed: if their beta_W were instead the SZZ beta', 0.345 would become 1.38 in ours and would cover 0.5-0.62. **This must be checked in their RevTeX source before any novelty claim.** On their own accounts, nothing claims SU(2) above 0.348.
- **Mihajlovic, arXiv 2611.11534 (Nov 2026)**, beta_W = 4/g^2. It gives finite-volume bounds only, and its gap bounds decay with box size. It certifies a three-link conditioning functional through beta_W = 0.354. Its abstract says a volume-uniform gap is "not established" (V, abstract). Its Section 5, "explicit strong-coupling theorem for 4D Wilson measures", was beyond what the tool could read (range unknown).
- Weak or other-coupling claims (unrefereed, not in range): Fontes (Zenodo 18906249) claims beta >= 9587; Novickis (Zenodo 20547755) is a Lean proof for U(1) at small beta; Faizal-Shabir (arXiv 2606.19362) and Jacobsen (arXiv 2506.00284) claim full gaps with no explicit beta. I saw but did not read a viXra "Uniform LSI and mass gap" and a Zenodo "Global LSI for 4D SU(2)" (Demin). Both are unchecked.

## Computer-assisted
I found no refereed computer-assisted proof of a transfer-matrix gap or exponential clustering for 4D nonabelian Wilson LGT at any explicit beta. The only computer-assisted items are the unrefereed Bhattacharjee et al. (ball arithmetic plus Lean, beta_W <= 0.348), Mihajlovic (finite functional at 0.354) and Fontes (weak coupling) records.

## Conclusion
- **Refereed literature.** The largest explicit beta with a proved mass gap (exponential clustering, uniqueness) for 4D SU(2) Wilson LGT is SZZ's beta < 1/12 = 0.0833 in our normalization (V). The collaborator's beta = 0.5 / 0.6 / 0.62 / 0.625 is **6.0x / 7.2x / 7.44x / 7.5x** beyond it.
- **Including arXiv preprints by established authors.** The largest explicit range for anything is CNS25's area law at beta < 1/6 = 0.167, and that is not a mass gap for the YM measure. Against it the factor is 3.0-3.75x.
- **Including unrefereed claims.** The largest claimed SU(2) range is Bhattacharjee et al.'s 0.345-0.348 (normalization GUESS: ours). Against it the factor is 1.44-1.8x.
- **Nothing found covers 0.5-0.62.** Osterwalder-Seiler and Seiler give no explicit constant, and every explicit version I found sits at or below about 0.13.
- **Two caveats.**
  1. Confirm the Bhattacharjee et al. normalization from their own source.
  2. My reading of the OS78 / LNP 159 originals is second-hand. If either states an explicit numerical beta_0, it is very likely tiny (GUESS, consistent with Knowles's ~0.004 for the same type of expansion).
- **Physics side (GUESS / common knowledge).** 4D SU(2) has no bulk transition at these beta (the crossover is near beta ~ 2.2), so the claim is expected to be true. The novelty is in the rigor and the explicit range.

## Sources (pages read)
arxiv.org/pdf/2204.12737; ar5iv.labs.arxiv.org/html/2204.12737; arxiv.org/pdf/2509.04688; arxiv.org/abs/2509.04688; www.arxiv.org/pdf/2505.16585; arxiv.org/pdf/2611.39042; arxiv.org/abs/2510.22788; arxiv.org/abs/2509.03513; arxiv.org/abs/2401.13299; arxiv.org/pdf/1502.07719; arxiv.org/pdf/1610.03821; par.nsf.gov/servlets/purl/10650878 (Adhikari-Cao); www.unige.ch/~knowles/diploma.pdf; arxiv.org/abs/2611.11534 (+ pdf/html, partial); zenodo.org/records/23541099, 23804944, 23957890; hexagonmath.org/2610.00341v3; zenodo.org/records/18906249, 20547755; arxiv.org/abs/2606.19362; arxiv.org/abs/2506.00284.
Not reachable: projecteuclid (bot wall, not retried); the originals of OS78 and LNP 159.

## Follow-up (main, Dec 25): normalization of the 1/3 claim (C)
Mihajlovic arXiv 2611.11534 §1.1: W = Σ_p(1 − ½Tr U_p), weight e^{−β_W W}, β_W = 4/g², "the conventional isotropic Wilson normalization";
it attributes the "perfect-forest β_W < 1/3 framework" to Bhattacharjee and Bhattacharya [5] without restating their convention. So the
unrefereed range is ≈ 0.345–0.348 in β = 4/g² at C level (their own source not read).
