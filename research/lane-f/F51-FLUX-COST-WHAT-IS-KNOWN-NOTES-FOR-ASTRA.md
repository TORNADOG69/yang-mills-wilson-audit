# F51: flux cost in one box: what is known (notes for Astra)

Lane F, 31 Dec 2026, 03:50 UTC. These are reading notes, not a result. The flux-cost piece now belongs to Astra; Lane F stops here and works on the neutral part (F52).
Labels: V proved here or checked by us; C from a source or physics knowledge; N numerics; OPEN.
Reading: "read" = the paper's text through a reading tool; "abstract" = abstract only.

## The target, exactly

Box: time T, spatial torus S. Z_m = partition function with a temporal Z2 twist m in {0,1}^3. f = 1 - (1/8) sum_m Z_m/Z is the flux share of Z (V, X59/X66).
Needed at the starting box (F50): f about .008 for the h2 shape, side about 3.4/sqrt(sigma), i.e. every Z_m/Z >= 1 - (about .01).
A Laplace estimate gives the opposite at weak coupling: in a fixed box the twist costs a classical energy and Z_m/Z is far from 1. So the bound must come from disorder at scale 1/sqrt(sigma).
Flux cost bounds only part of the box number. See F52.

## What each source gives

| item | what is proved | where | where it stops | kind of failure |
|---|---|---|---|---|
| 't Hooft 1979 (C; lattice form V in X59, X66) | duality between twists and electric flux | every beta, every box | identity, no size | not a bound |
| Mack-Petkova, Z2 against SU(2) (abstract, OSTI 5470010) | an inequality for Wilson loops: confinement in the Z2 model implies it in SU(2) | no coupling given in the abstract | the 4D Z2 model deconfines at weak coupling, so nothing comes out there | the input is false at weak coupling |
| Mack-Petkova, thick vortices (as described in Kanazawa 0808.3442, read) | area law if the free energy of a thick vortex falls fast enough with its diameter | conditional | the hypothesis | OPEN input |
| Tomboulis-Yaffe (as restated and proved in 0808.3442, read) | <W(C)> <= 2 [ (1 - Z_-/Z)/2 ]^(area ratio) | every beta, periodic box, one-plaquette action | goes from flux cost to area law, not back | wrong direction, not a gap |
| Tomboulis 2007 (0707.2179, read for M23) | upper and lower decimation bounds; each partition function alone can be matched exactly | SU(2), d <= 4 | one common parameter for Z and Z_+ | gap in the proof; see next line |
| Ito-Seiler (0711.4930, 0803.3019, read) | not a refutation for SU(2). They list the missing steps: the parameter t* is not shown to exist, the continuation to lambda = 1 is not shown, and for r < 1 the flow can go to weak coupling | the argument "seems to work" for U(1), where the conclusion is false | | gap in the proof for SU(2); the method as written proves a false statement for U(1) |
| Tomboulis's reply (0712.2620, read) | says the inequality (5.15) is needed only at strong coupling | | does not discuss U(1) | dispute not settled |
| M24 (ours, V given C inputs) | the disputed step is the same as the one-step comparison (5.23), "the true twist ratio is at least the decimated one" | | for 3D U(1) at weak coupling that comparison is false, though the model confines | actual counterexample to the general step, not to SU(2) |
| Kanazawa (0805.2742, read) | twisted and untwisted ratios on a coarse box equal those on a fine box, up to a mismatch O(1/volume) in the coupling | every beta, SU(N) and U(N) | the mismatch acts on an extensive quantity; author: confinement "not yet achieved" | gap; holds for U(1) too |
| Borgs-Seiler 1983 (abstract) | chain of inequalities between Wilson, Polyakov and 't Hooft string tensions; at fixed time extent there is no confinement for beta large | positive temperature, 3 or more space dimensions | | actual counterexample to any flux cost uniform in beta at fixed box size |
| Kovacs-Tomboulis (hep-lat/0002004, read) | N: Z_-/Z rises to 1 with the box; sharp rise starts near 0.7 fm, beta 2.3 to 2.5 | | no certified error | evidence |
| de Forcrand-von Smekal (hep-lat/0107018, read) | N: flux free energy grows linearly with L below T_c; at T_c, Z_k(1)/Z = .54(1) | N_t = 4 | | evidence |
| B71 (ours, N) | on 3^3 x 2 the flux part alone passes .0104 near beta 1.15 to 1.2 | | small boxes stop being seeds | actual, by simulation |
| B46/B47 (ours, C/N) | known certificates stop near beta 1.1 to 1.4 | | | limit of methods |
| M130 (ours, V) | no general inequality from reflection positivity makes flux energy double with the box: deconfined Z2 and Coulomb U(1) satisfy the hypotheses | | | actual counterexample |
| M227 (ours, V as steps) | the rare-bad-block route is closed for beta about 1.5 to 10 | | | route closed |
| 3D U(1), Wilson action, every beta (2611.38488, read in part, unrefereed) | area law at every coupling | 3D, U(1) | uses the Hartman-Watson mixture, Ginibre's inequality and duality, all abelian. Its comparison to other groups needs the scalars U(1) in the group; SU(2) has only +1 and -1, which leads back to Z2 | does not reach SU(2) |
| Cao-Nissim-Sheffield (2505.16585, read in part) | area law for U(N) at small beta | strong coupling | states that large beta, d = 4, N = 2 or 3 is open | not our range |

## What is left to try, ranked

1. **A one-step comparison of twist ratios that uses an SU(2) fact which fails for 3D U(1).** This is the only known shape of an argument (M24). No candidate fact is known to us.
2. **The Z2-in-random-background form.** Write U = z V with z = +1 or -1. Then Z_m/Z is an average over V of a Z2 twist ratio with couplings beta tr(V_p)/2 (V, F52). One would have to show that the V-background disorders the Z2 field over a side of 3.4/sqrt(sigma). This is the center vortex picture; it is confinement strength (C).
3. **A certified computation of the ratio on 12^3 x 8 at beta 2.3.** No method is known (F50).

Beyond these we know nothing. A Monte Carlo value of the ratio would be evidence only.
