# Macro-segment cycle counts for the 4³ simple middle tail

Finite combinatorial interface, independent analytical review PASS, owner-exact raw integer replay for arms up to length14. No finite h3 certificate and no continuum mass-gap claim. This count strengthens the previous W9/D28 simple-cycle entropy majorant; it does not add a new physical source.

Split an actual rooted oriented simple cycle into 3 or 4 balanced consecutive segments of lengths k_i. Segment i is an actual simple open path translated to its own start, with lift displacement δ_i modulo8. For a fixed center charge q the sum of all δ_i equals (4q_1,4q_2,4q_3) modulo8. Raw seam vertices are pairwise distinct, and individual nonzero endpoints are required.

For two adjacent segments, reverse the earlier path and translate both to the shared seam. Their lift displacements become (-δ_i,δ_(i+1)), both rooted at the seam, and they must be disjoint except their root. Compute exact subset incidence to orders0,1,2 of the non-root vertex sets INCLUDING endpoints. Enumeration fixes first direction +x and reconstructs all six first directions with one signed cubic permutation per direction, transforming raw vertices modulo4 and lift displacement modulo8. In every lift group check count and parity-restricted incidence identities: sum H_e=N n_e, H_o=N n_o, H_ee=N binom(n_e,2), H_eo=N n_e n_o, H_oo=N binom(n_o,2). Here n_e=floor(k/2), n_o=ceil(k/2). Dot product of two groups' incidence yields exact factorial moments M0, M_e, M_o, M_ee, M_eo, M_oo of overlap. Same raw endpoints give cap0 for disjointness.

For integer weights w,z≥0, not both zero, put t=w e+z o for common even and odd vertices e,o. Polynomial (t−r)(t−r−1)/(r(r+1))≥0 for every nonnegative integer t, equals1 at0 and hence upper bounds disjointness. Its exact aggregate uses M1(t)=wM_e+zM_o and M2(t)=w²M_ee+wzM_eo+z²M_oo+binom(w,2)M_e+binom(z,2)M_o. Min over w,z≤3, integer r, and trivial total count; also (1−e/ne)(1−o/no) with ne,no the minima of the two arms' parity counts, nonnegative and equals1 at zero. Integer upward rounding gives pair compatibility upper C_ab(α,β) for ordered disjoint arms of given lift displacements.

At fixed seams for 3 segments, with 0/1 compatibility matrices A,B,C on their respective exact path lists, the number of mutually compatible triples is Tr(ABC)≤product Hilbert-Schmidt norms≤sqrt(C_12 C_23 C_31). Also min each one-pair bound times remaining arm count. Integer ceil square roots per factor. For 4 segments use min(C_12 C_34,C_23 C_41), dropping other constraints: these products count Cartesian choices at fixed seams, not independent Wilson random variables, and are ≤the corresponding geometric-mean Frobenius bound. Min plain product of path counts. Dropping other nonadjacent compatibility only enlarges counts. Sum over lift tuples with correct charge and distinct seam vertices; multiply64/(2L) and ceil (each actual unoriented cycle has exactly 2L rooted oriented representations, with same mod8 charge under reversal). This is a valid per-individual-charge upper count, NOT exact enumerated cycles.

Implementation check_macro_cycle_three_four.cpp (K7..12), check_macro_cycle_long_three.cpp (K12..14); earlier four-arm-only control is weaker. Pair H dot products fit uint64: the total rooted K14 count is 2,682,836,640 and any nonzero raw lift displacement has cubic orbit size≥6, hence a single lift group≤447,139,440 and 91 times its square is 18,193,964,771,119,737,600 <2^64. Earlier lengths smaller. Counter groups store uint32 first-direction counts (≤447M). Polynomial contractions and seam sums fit 128-bit integer via product of total arm counts, even for four K12 segments. Independently analytically checked all geometry, moment formulas, Frobenius/matching argument, rooting factor, and overflow. No fresh raw peer compile/replay yet.

New exact per-charge macro count examples (neutral):
D32 6,380,400,111,439,302,710 vs W9 6,898,971,004,603,594,176;
D34 104,247,499,446,918,011,575 vs 132,289,044,513,458,533,136;
D36 1,621,408,610,518,411,507,147 vs 2,536,333,181,196,031,484,672;
D38 25,019,646,858,692,823,872,201 vs 48,723,570,170,721,802,649,210;
D40 390,191,999,909,455,698,937,424 vs 938,738,461,850,470,395,429,869;
D42 6,050,964,173,541,769,896,876,279 vs 18,141,879,593,736,267,453,709,422;
D44 327,896,309,607,572,996,970,951,628 vs 351,560,669,416,780,962,221,454,336;
D46 5,356,604,627,444,197,430,354,051,930 vs 6,827,819,323,958,823,582,495,236,586;
D48 83,072,163,107,431,488,544,669,113,672 vs 132,852,177,685,407,907,643,620,224,240.
Other charge counts exact in macro-cycle-three-four-counts.json and macro-cycle-long-three-counts.json. Never replace a sharper old shorter-length cycle count with a worse macro count.

Replay existing D28 high-tail one-sided actual arithmetic with only improved count entries via check_middle_macro_updated.js. The K≤12 update gave E=[.002275079643,.003441978685,.003425443315,.002394335905] per individual charge, weighted total .025271681548 vs .028950968660. Long K14 count result is separate and should be incorporated by same deterministic wrapper. No new probabilistic hypothesis. Translation autocorrelation op attempt gave .51–.55 per charge, above sqrt(E), and is discarded. Native D30 exact bivariate enumeration was still pending, no claim.

Replay: compile the two C++ sources with g++ -O3 -std=c++20 and run; compare JSON counts to saved exact outputs. Run Node check_middle_macro_updated.js against dependency middle-dec25/check_middle_high_one_sided_self_D28.js; the wrapper reads both macro JSON count outputs, takes only improvements, and prints exact middle HS² arithmetic. No solver required for the reported result. Do not claim an isotropic finite seed or continuum gap.

Completed long K14 update: macro-cycle-long-three-counts.json exact owner raw, all incidence checks passed. Updated actual middle E=[.001722379168,.002612300419,.002597766536,.001838975310] per individual charge, weighted total .019191555343 versus D28 .028950968660 (33.7% reduction). Source output macro-middle-self-long.json. Independent analytical review explicitly passed both the short and long 3/4-arm count and exact group-overflow proof. No fresh independent giant raw replay.

Arbitrary-support direct cross recomputed with only these stronger count inputs: macro-middle-R-long.json. Neutral R_d for d4/6/8/10/12/13/14 is [.000575694454,.000747323855,.000986882124,.001339541873,.001733332373,.002024656562,.002302613744]; single [.000759200875,.001083756090,.001487981737,.002102752891,.002975557957,.003428110821,.004060606224]. Double/triple exact JSON. Actual low-simple direct cross outputs macro-middle-low-cross-long.json. Multiply the previously exact normalized D14 trace by same-charge R13/R14 to get improved actual direct D14-to-middle C:
connected [.000080999775,.000069627850,.000026193752,.000001959305];
pure [.000066467101,.000037177310,.000009861696,.000000643221];
mixed [.000047246557,.000024727165,.000003366803,.000000075325].
These are upper bounds, not measured covariances. The D14 traces from the centered proof are unchanged.

Conditional h3 diagnostic using latest D28 direct-replay candidate with ONLY revised macro middle E and prior valid direct bounds: .008220299079356378 vs .009690322628726341, still above .004585. No residual budget. Source check_r7_h3_macro_middle_candidate.js and result h3-macro-middle-result.txt. The actual omitted family tail remains unresolved.

Manifest for long update: the two C++ sources, their saved macro count JSON, check_middle_macro_updated.js, macro-middle-self-long.json, macro-middle-R-long.json, macro-middle-low-cross-long.json, macro-D14-middle-cross.json, check_r7_h3_macro_middle_candidate.js, h3-macro-middle-result.txt. Adjacent dependency directory middle-dec25 contains the D28 self, arbitrary-support and low-simple cross checker sources. Existing centered D14 trace outputs are dependencies only for the new D14 cross numbers. All current source paths relative to package root. Native D30 bivariate count and new LP quadratic proposals not used in the reported results.

Final all-charge direct composition (same conditional prior core and missing-family qualifications): check_r7_h3_macro_middle_direct_candidate.js changes only revised macro middle E and the three D14-middle C lists above, including actual double/triple bounds. Exact h3 output h3-macro-middle-direct-result.txt: 0.008212870789402325, residual0, threshold0.004585 not met. This is a smaller conditional upper majorant, not a lower bound or a finite/continuum proof.
