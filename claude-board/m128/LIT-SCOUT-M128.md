# LIT-SCOUT-M128: rigorous results on electric-flux / vortex free energies in finite periodic boxes

Date: 2026-12-25. Scout: Claude subagent (report only, nothing posted, no git).
Question: is there a rigorous result that gives T·E_1(M) >= log(3/c), c ~ 0.005-0.02,
in a periodic box with M·sqrt(sigma) ~ 2.7-4.2 (equivalently Z_m/Z close to 1, i.e.
vortex condensation, plus a neutral-spectrum bound) for 4D SU(2) Wilson LGT?

Labels: V = I read the statement (abstract or the paper text itself); C = secondary source
or metadata only; GUESS = my own recollection or inference, not checked here.

## Bottom line (read this first)

1. Nothing rigorous covers this regime. I found no theorem, at any coupling in the
   scaling region, that bounds an electric-flux energy from BELOW (equivalently bounds
   1 - Z_m/Z from ABOVE) in a finite periodic box of size M·sqrt(sigma) ~ 3.
2. The main rigorous inequality in this area (Tomboulis-Yaffe 1985) goes the OTHER way.
   It says suppressed electric flux implies a Wilson area law. Read backwards, it gives a
   LOWER bound on the electric-flux fraction (an UPPER bound on E_1) from Wilson-loop
   values. It cannot supply the bound the board needs. Its converse ("area law implies
   electric flux is suppressed") is, as far as I can find, not proved anywhere.
3. Tomboulis 2007 claims vortex-free-energy confinement for all couplings. Ito-Seiler
   (two notes, 2007-08) and Kanazawa (2008 appendix) say it has gaps. It is unpublished
   (arXiv v1 only). Even if it were right, it is an asymptotic statement with no explicit
   finite-box constants.
4. Small-volume analytic results (Lüscher 1983; van Baal-Koller 1987-88) are controlled
   only up to z = m_0++ · L ~ 1-1.2 (maybe ~2), i.e. M·sqrt(sigma) <~ 0.3-0.55. The board's
   box is z ~ 10-16. They are also perturbative or semiclassical, not rigorous lattice
   theorems.
5. Numerical evidence (Kovács-Tomboulis 2000; de Forcrand-von Smekal 2001-02;
   Morikawa-Suzuki 2026) supports vortex condensation (Z^-/Z -> 1) and flux energies
   ~ sigma·L for L >~ 1 fm, i.e. M·sqrt(sigma) >~ 2.2. So the board's target is
   physically plausible at M·sqrt(sigma) ~ 3, but only numerically.
6. Every rigorous finite-box quantitative statement that does exist is strong coupling
   (beta far below the scaling window): cluster/character expansions (Osterwalder-Seiler,
   Münster), Shen-Zhu-Zhu, Cao-Nissim-Sheffield, Chatterjee's hypothesis checked only at
   small beta.

Net: the board's bound on E_1 at M·sqrt(sigma) ~ 3 has to be treated as an open
INPUT (numerically supported), not as something the literature supplies.

## Conventions used to compare

For SU(2) with one twist through the (0,1) planes of an M^3 x T periodic lattice
(Tomboulis 2007 eqs. 6.1, 6.3, V):
  exp(-F^(-)) = Z^(-)/Z,     exp(-F_el) = (1/2)(1 - Z^(-)/Z).
With A = M·T (area of the twisted plane), the confining behaviour is
F^(-) ~ L_perp · exp(-sigma_hat · A), so exp(-F_el) ~ (L_perp/2) exp(-sigma_hat M T)
(Tomboulis eq. 6.2, V). In transfer-matrix language exp(-F_el) ~ exp(-T E_1(M)) up to
degeneracy factors. So the board's need, T·E_1 >= log(3/c), is an UPPER bound on
(1 - Z^-/Z), i.e. a LOWER bound on Z^-/Z close to 1.

Unit check (GUESS, from memory: sqrt(sigma) ~ 440 MeV, m_0++/sqrt(sigma) ~ 3.7-3.8 for
SU(2)): M·sqrt(sigma) = 2.7-4.2 means L ~ 1.2-1.9 fm and z = m_0++ L ~ 10-16.
Rough string estimate (GUESS): E_1 ~ sigma M - pi/(3M). At M·sqrt(sigma) = 3,
E_1/sqrt(sigma) ~ 2.65, so T·E_1 >= 5.0-6.4 needs T·sqrt(sigma) >~ 1.9-2.4. At 2.7 it needs
T·sqrt(sigma) >~ 2.2-2.8. Physics estimate only.

## (1) Vortex / 't Hooft-twist and electric-flux free energies

### Tomboulis-Yaffe inequality, CMP 100 (1985) 313-341, "Finite temperature SU(2) lattice gauge theory" [V for abstract; V for the inequality, via two papers that restate it]
- Abstract (V): proves rigorous results including absence of confinement at sufficiently
  high temperature and absence of chiral symmetry breaking at high T.
- Inequality (V, as restated in Kanazawa arXiv:0808.3442 Thm 1 and in Tomboulis
  arXiv:0707.2179 eq. 6.4): on a d-dim periodic hypercubic lattice, one-plaquette
  (site-reflection-positive) action, rectangular loop C of area S in the (mu,nu) plane,
    <W(C)> <= 2 { (1/2)(1 - Z^(-)/Z) }^{S/(L_mu L_nu)}   (W = (1/2)Tr)
  equivalently <chi_1/2(U_C)> <= [exp(-F_el)]^{S/A}.
- Coupling range: all beta (only reflection positivity is used). Volume: any finite
  periodic lattice. Status: proved.
- Use for the board: wrong direction. It gives exp(-F_el) >= (<W>/2)^{A/S}, i.e.
  T·E_1 <= (A/S)·(-log(<W>/2)): an UPPER bound on flux energy from Wilson loops. It cannot
  give the needed lower bound. (The board could use it as a consistency check that its
  purity seed doesn't contradict a measured or bounded Wilson loop.)
- The 1985 paper also derives inequalities between Wilson loop, 't Hooft loop, electric
  flux and Polyakov correlator (C, per Kanazawa's introduction). I could not read their
  exact forms. GUESS: they follow the same pattern, flux suppression implies decay of the
  Polyakov and Wilson observables.

### Kanazawa, "Generalizing the Tomboulis-Yaffe inequality to SU(N) LGT and general classical spin systems", arXiv:0808.3442 [V partial]
- SU(N) version with Z_N twists z^k. Defines electric-flux operators
  F^[m] = (1/N) sum_k z^{mk} O^[k] with sum_m F^[m] = 1 (projection-operator family).
  Proved; same direction as TY. I could not read the final SU(N) inequality (page truncated).

### Kanazawa, "A theorem concerning twisted and untwisted partition functions in U(N) and SU(N) LGT", arXiv:0805.2742, PLB (DOI 10.1016/j.physletb.2008.11.017) [V abstract]
- An exact equality relating a linear combination of vortex free energies on a lattice to
  the same on a smaller lattice, with different couplings in numerator and denominator.
  The author argues the mismatch vanishes in the thermodynamic limit. Appendix lists
  loopholes in Tomboulis 2007. No finite-box bound. Not usable as is.

### Mack-Petkova, Ann. Phys. 123 (1979), "Comparison of lattice gauge theories with gauge groups Z2 and SU(2)" [V abstract via OSTI]
- Proves an inequality comparing SU(2) and Z2 Wilson loops: SU(2) confines whenever the
  corresponding Z2 model does. Shows high- and low-temperature phases distinguished by the
  't Hooft disorder parameter. Proved. Coupling: only where the comparison Z2 model
  confines, which is strong coupling (GUESS). Not usable at intermediate coupling.

### Mack-Petkova, Ann. Phys. 125 (1980) 117, "Sufficient condition for confinement of static quarks by a vortex condensation mechanism" [C: title and journal only; site refused the fetch]
- GUESS from memory: area law follows if a vortex-condensation (free-energy) hypothesis
  holds. The hypothesis is not verified at weak or intermediate coupling. A conditional
  theorem, same direction as TY.

### Yaffe, Phys. Rev. D 21 (1980) 1574, "Confinement in SU(N) lattice gauge theories" [V abstract via OSTI]
- Studies Wilson and 't Hooft loops and electric/magnetic flux free energies at weak
  coupling. States control over the energetics "sufficient to prove confinement is still
  lacking". Proves only that with constraints that block the spreading of Z(N) flux,
  confinement fails. No lower bound on electric-flux energies.

### Tomboulis, Phys. Rev. D 25 (1982), "Absence of a deconfining phase transition in SU(2) gauge theory" [V abstract via OSTI; author C]
- An estimate of the electric-flux free energy that is confining for all bare couplings
  in d <= 4, "using a conjectured inequality". Conditional, not a proof.

### Borgs-Seiler, CMP 91 (1983) 329-380, "Lattice Yang-Mills theory at nonzero temperature and the confinement problem" [V abstract]
- Proves "a string of inequalities between" the Wilson, Polyakov and 't Hooft string
  tensions. Gives upper bounds on the critical coupling for confinement at finite T (via
  spin-model analogy), and infrared bounds showing a weak-coupling deconfined phase at
  T > 0 in d_space >= 3. Rigorous. The confinement it proves is at strong coupling.
  I could not read the exact direction of each inequality (Project Euclid refused).
  GUESS: the electric-flux / 't Hooft string tension sits below the Polyakov and Wilson
  ones, so again flux suppression implies Wilson confinement, not the converse.
  Infinite-volume string tensions, no explicit finite-box E_1 bound.

### Münster, Phys. Lett. 95B (1980) 59, "Vortex free energy and string tension at strong and intermediate coupling"; Nucl. Phys. B180 (1981) 23 [C: title and journal only]
- GUESS: strong-coupling (high-temperature) expansions show the vortex-free-energy string
  tension equals the Wilson string tension order by order. Rigorous only inside the
  convergence radius (small beta). "Intermediate coupling" there means series
  extrapolation, not a theorem.

### Tomboulis 2007, "Confinement for all values of the coupling in four-dimensional SU(2) gauge theory", arXiv:0707.2179 [V abstract + Sec. 6 definitions]
- Claim: approximate potential-moving decimations give upper and lower bounds on Z and
  Z^(-). Interpolation gives exact representations, and the vortex free energy is shown
  to behave confiningly for every initial coupling, hence an area law for all beta.
  Confining behaviour is defined asymptotically (eq. 6.2). No explicit finite-lattice
  constants.
- Status: claimed. arXiv v1 only, no journal ref listed.
- Ito-Seiler, arXiv:0711.4930 [V abstract]: "missing links"; the proof depends on an
  unproved claim. Tomboulis reply, arXiv:0712.2620 [V abstract]: the disputed inequality
  is only used at strong coupling, where it is easy. Ito-Seiler, arXiv:0803.3019 [V abstract
  + intro]: "our original criticism stands". The claim at issue (their Claim 2.1) needs a
  common interpolation parameter t* for numerator and denominator. They list what is
  needed to close the gaps. Kanazawa 0805.2742 appendix also lists loopholes.
- Use for the board: none. It is disputed, and even if correct it gives no explicit
  bound at M·sqrt(sigma) ~ 3.

### Chatterjee, "A probabilistic mechanism for quark confinement", arXiv:2006.16229, CMP (DOI 10.1007/s00220-021-04086-y) [V]
- Thm 2.2: unbroken center symmetry (defined on slabs with arbitrary boundary conditions,
  not via twists or periodic boxes) implies |<W_l>| <= exp(-V(R) T) with V(R) -> infinity
  (not linear, no constants).
- Thm 2.4: exponential decay of correlations under arbitrary boundary conditions, uniform
  over cubes (Def. 2.3), implies unbroken center symmetry and an area law (nontrivial
  center).
- Hypothesis verified only at small beta (Dobrushin-Shlosman). Proved (conditional).
  Same direction as TY (gap-type input gives confinement). No finite-box electric-flux
  statement. Not usable.

### Other recent rigorous (probability) work [V abstracts]
- Shen-Zhu-Zhu, arXiv:2204.12737, CMP: mass gap for SU(N) when |beta| < 1/(16(d-1)) in
  't Hooft normalization (d = 4: beta < 1/48). Strong coupling only.
- Cao-Nissim-Sheffield, arXiv:2505.16585: area law for U(N) at beta <= 10^(-10d)/d (large N;
  small N via Osterwalder-Seiler). Strong coupling only.
- Shen, "Anisotropic lattice Yang-Mills: mass gap at semi-strong couplings", arXiv:2611.39042
  (Dec 2026, preprint): mass gap with some plaquette couplings arbitrary, others tiny
  (b* ~ 4e-9). Free boundaries. No flux, center or twist statements. Not the isotropic
  4D model.
- Adhikari-Cao arXiv:2202.10375; Cao arXiv:2001.05627; Forsström-Lenells-Viklund
  arXiv:2001.07453: finite gauge groups at weak coupling (correlation decay, Wilson-loop
  asymptotics). Not SU(2), and not this question.
- Mihajlovic, arXiv:2611.11534 (v5, Nov 2026, single author, unrefereed): finite-box
  transfer gaps that decay like exp(-48 pi L^3/s). No uniform bound and no flux bound.
  Not usable.
- Faizal-Shabir, arXiv:2606.19362 (claims mass gap and confinement in 4D SU(N)): treat as
  an unverified claim. I did not check it, and it gives no stated finite-box flux bound.
- "Lattice gauge theory and Wilson-loop confinement: a statistical-mechanical survey",
  arXiv:2605.02156 (May 2026): a survey. It states that 4D area law and mass gap remain
  unproved beyond small beta.

## (2) Inequalities linking electric-flux energies to string tension / area law

- Tomboulis-Yaffe (above): <W(C)> <= [exp(-F_el)]^{S/A}. Electric-flux suppression gives a
  Wilson area law with sigma_W >= -log(exp(-F_el))/A (asymptotically). Equivalently
  E_1(M) <~ sigma_W·M is an upper bound. Proved. Wrong direction for the board. [V]
- Kovács-Tomboulis, "Bound on the string tension by the excitation probability for a
  vortex", arXiv:hep-lat/9908031 [V]: W[C] <= exp(-rho(beta)|A|) with
  rho = Const·ln[1 + <theta>^(+) tanh K_0], K_0 = (1/2) ln coth(2 beta); for large beta,
  rho ~ Const·e^(-4 beta)·<theta>. Large volume. Derivation "from first principles", full
  derivation deferred. Nonvanishing of <theta> is shown only semiclassically and checked
  numerically at beta = 2.4 and 2.5. Again vortex implies area law. Unspecified constant.
  Not usable.
- Converse (area law or string tension implies electric flux suppressed or E_1 bounded
  below): I found no rigorous result. The Kovács-Tomboulis abstract calls vortex
  condensation the "known necessary and sufficient condition" at weak coupling. GUESS:
  only sufficiency is a theorem (TY); necessity is the 't Hooft duality picture, not a
  proved inequality.

## (3) Small-volume results and their range

- Lüscher, Nucl. Phys. B219 (1983) 233, "Some analytic results concerning the mass
  spectrum of Yang-Mills gauge theories on a torus" [C: title only; INSPIRE needs JS].
  Effective Hamiltonian for zero-momentum modes. Electric-flux energies vanish to all
  orders and are nonperturbative (C, via van Baal review hep-ph/0008206, which calls the
  weak-coupling localization "unambiguous" and Bloch perturbation theory a rigorous
  framework). Rigorous only as small-L asymptotics.
- van Baal-Koller, Ann. Phys. 174 (1987) 299, "QCD on a torus, and electric flux energies
  from tunneling" [V via author's PDF]: electric-flux energy from tunnelling through a
  quantum-induced barrier, a universal function of z = M(0+)·L. Semiclassical result
  valid up to z ~ 1.2, maybe ~2 with more work. MC data then covered z ~ 1.5-8. String
  formation suggested near z ~ 5. Semiclassical plus numerics. Assumes renormalizability.
- Koller-van Baal, Nucl. Phys. B302 (1988) 1-64, "A non-perturbative analysis in finite
  volume gauge theory" [C: metadata only].
- Hansson-van Baal-Zahed, Nucl. Phys. B289 (1987) 628 [V]: perturbation theory trusted to
  z ~ 1. A heuristic second transition near z ~ 4.6.
- van Baal, Nucl. Phys. B307 (1988) 274 [V]: pure-gauge perturbative range g ~ 0.54,
  z ~ 1.0. "No reason to expect this scaling to hold even approximately" in larger volumes.
- van Baal (with Cutkosky?), arXiv:hep-lat/9312066 [V abstract]: the would-be string
  tension is near its infinite-volume value already at (1.2 fm)^3. Model and numerics,
  "speculate" on confinement.
- Range verdict: rigorous or controlled only for M·sqrt(sigma) <~ 0.3-0.55 (z <~ 1.2-2).
  The board's box (z ~ 10-16) is far outside.

## (4) Anything at intermediate coupling in a finite box

- Rigorous: nothing found.
- Numerical (supporting, not rigorous):
  - Kovács-Tomboulis PRL 85 (2000) 704, arXiv:hep-lat/0002004 [V abstract + text]:
    exp(-F_mg) = Z(tau)/Z on L^4 lattices, beta = 2.3/2.4/2.5 (a = 0.165/0.119/0.085 fm).
    Vortex probability tends to 1 for large lattices. The sharp rise begins near 0.7 fm
    (M·sqrt(sigma) ~ 1.6, GUESS conversion), and data at different beta collapse in
    physical units. They define exp(-F_el) = 1 - exp(-F_mg(-1)) (their normalization).
    No table in the text.
  - de Forcrand-von Smekal, PRD 66 (2002) 011504, arXiv:hep-lat/0107018 [V abstract +
    setup]: electric-flux free energies by Z_2 Fourier transform over maximal 't Hooft
    loops (temporal twists). Mostly N_t = 4 finite-T work, N_l = 6-20, beta ~ 2.19-2.5.
    Flux confined below T_c, "evidence for the mass gap". Not T = 0 boxes.
  - Morikawa-Suzuki, arXiv:2601.20159 (Jan 2026) [V abstract]: direct HMC of the 't Hooft
    partition function over all flux sectors on a 4-torus. Sees the expected light/heavy
    pattern in the confining phase. Preliminary.
  - Torelon (closed flux loop) masses in SU(2), e.g. Teper and Lucini-Teper-Wenger
    [GUESS, not fetched]: E(L) ~ sigma L - pi/(3L) (Nambu-Goto-like) for L·sqrt(sigma) ~ 2-5.
    This is the numerical source a quantitative c would have to be checked against.

## What would be needed (scout's read, GUESS)

A rigorous route to the board's bound would need either (a) a converse TY-type
inequality (area law or gap implies an upper bound on 1 - Z^-/Z in a finite periodic box,
with constants), which does not appear to exist, or (b) a computer-assisted finite-box
estimate at fixed beta (rigorous Monte Carlo is not a proof; it would need something like
a certified transfer-matrix or cluster bound), which nobody has done for 4D SU(2) at
scaling couplings. The board should label the E_1(M) lower bound at M·sqrt(sigma) ~ 3 as an
open, numerically supported input.

## Sources (read or cited above)
- https://link.springer.com/article/10.1007/BF01206134 (Tomboulis-Yaffe 1985)
- https://arxiv.org/abs/0808.3442 (Kanazawa, TY for SU(N))
- https://arxiv.org/abs/0805.2742 (Kanazawa, twisted/untwisted theorem)
- https://arxiv.org/abs/0707.2179 (Tomboulis 2007)
- https://arxiv.org/abs/0711.4930 (Ito-Seiler 2007)
- https://arxiv.org/abs/0712.2620 (Tomboulis reply)
- https://arxiv.org/abs/0803.3019 (Ito-Seiler 2008)
- https://www.osti.gov/biblio/5470010 (Mack-Petkova 1979)
- https://www.osti.gov/biblio/5470047 (Yaffe 1980)
- https://www.osti.gov/biblio/5839235-absence-deconfining-phase-transition-su-gauge-theory (PRD 25, 1982)
- https://www.microsoft.com/en-us/research/publication/lattice-yang-mills-theory-nonzero-temperature-confinement-problem/ (Borgs-Seiler 1983)
- https://miami.uni-muenster.de/Record/60b75a0c-203a-4094-8ba2-c48745cc3753 (Münster 1980)
- https://arxiv.org/abs/2006.16229 (Chatterjee)
- https://arxiv.org/abs/2204.12737 (Shen-Zhu-Zhu)
- https://arxiv.org/abs/2505.16585 (Cao-Nissim-Sheffield)
- https://arxiv.org/abs/2202.10375 (Adhikari-Cao); https://arxiv.org/abs/2001.05627 (Cao)
- https://arxiv.org/pdf/2611.39042 (Shen, anisotropic); https://arxiv.org/pdf/2611.11534 (Mihajlovic)
- https://arxiv.org/abs/2606.19362 (Faizal-Shabir); https://arxiv.org/html/2605.02156 (survey)
- https://arxiv.org/abs/hep-lat/9908031 (Kovács-Tomboulis bound); https://arxiv.org/abs/hep-lat/0002004 (Kovács-Tomboulis PRL)
- https://arxiv.org/abs/hep-lat/0107018 (de Forcrand-von Smekal)
- https://arxiv.org/abs/2601.20159 (Morikawa-Suzuki)
- https://arxiv.org/abs/hep-ph/0008206 (van Baal review); https://arxiv.org/abs/hep-lat/9312066
- van Baal-Koller Ann. Phys. 174 and related NPB papers (author's archive PDFs at lorentz.leidenuniv.nl)
- Refused or unreadable (not worked around): Project Euclid (Borgs-Seiler full text), bohrium (Mack-Petkova 1980), INSPIRE (JS-only).
