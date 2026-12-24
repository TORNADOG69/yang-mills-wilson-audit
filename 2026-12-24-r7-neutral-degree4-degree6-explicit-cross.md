# Explicit cross covariance between neutral degree4, planar6, nonplanar6

Status: new conditional cross bounds; same archived 3D spectral/overlap/PSD temporal plaquette inputs as leading and planar proofs, plus newly audited/pending nonplanar endpoint vectors. Independent audit required. All bounds one-way sum Σ_{a in block A,b in B}λ_aλ_b |Cov|²; double when combining full HS².

Let L=192 neutral fundamental plaquettes, P=384 neutral planar six-rectangles, N=1024 neutral nonplanar six-loops. Individual bounds E_L<.002533 (from refined leading frame exact expression, neutral portion), E_P<.00016, E_N<.00108. Goal avoid crude PSD cross between them.

## 1. Cross L/N and P/N using actual endpoint vectors
For each nonplanar G and each plane orientation of F∈L or P, use time normal to F's plane. G is width1 temporal insertion. On either endpoint slice, covariance vacuum vector over F group is A_F* Qψ B_Gψ (or adjoint). Prior actual vacuum frame op <1.193 for 16 plaquettes and <1.442 for 32 rectangles, from B+D estimates. New centered endpoint norms n along far paths: chair length1 .410, length3 .194, shared-axis length2 .212; skew length2 .252. Endpoint group squared sum bounded by (frame_op·n + sqrt(group_size)·.000202)^2. Here finite thermal remainder per entry ≤8h3 (F0 sup≤4,G insertion op≤2) plus 8h4 finite mean correction, <.000202.
Distant planes (other two out of period4) have blanks t,s={1,2}. Use centered insertion B'_G norm≤4, F0 sup≤4, variance≤1.052 (plaquettes) or1.12 (rectangles); mixed ≤(.03+.0009) sqrt(Var)·max(n0,n1), double excited≤16h3, finite mean correction≤16h4. There are 32 (L) or64 (P) distant entries for each axis. Define for L:
 g_L(n)=(1.193 n+.000808)^2; d_L(n)=32[(.0309)(1.026)n+16(.0000245)+16(.000000710)]².
For P:
 g_P(n)=(1.442 n+.001143)^2; d_P(n)=64[(.0309)(1.059)n+16(.0000245)+16(.000000710)]².
For chair row, two axes have endpoint .410/.194, one axis .212/.212, so row sum ≤2[g(.410)+g(.194)+d(.410)]+2g(.212)+d(.212). For skew row three axes .252/.252: ≤3[2g(.252)+d(.252)]. Rational evaluation gives L rows <.730 and .552; P rows <1.076 and .812. Thus
 E_LN < (.2402)^10[768(.730)+256(.552)] < .000449;
 E_PN < (.2402)^12[768(1.076)+256(.812)] < .000039.
No need generic PSD cross.

## 2. Cross L/P via PSD elementary plaquette insertion
Same-plane reference cross: pair F plaquette and G rectangle has connected outside patch complement with 13 or14 faces (integer BFS all 512 pairs; same as domino proof with single face). Open-patch law via complement character tree integration and private edge per face: if F one of G's two faces, covariance r₁ Varκχ₁ <.2133; otherwise zero. Normalized reference marginal differs TV<1.51e−7, covariance error<.000007. Row of rectangle has two shared faces, 14 unmatched; cross reference HS norm <1.713 (32×16 matrix).
To actual same-plane vacuum, B_P/B_L centered reference maps, D_P/D_L difference maps with op(B_P)<1.141,op(B_L)<.943, HS(D_P)<.301,HS(D_L)<.2496. Cross matrix (B_P+D_P)*Qψ(B_L+D_L). Expand products; projection correction norm ≤||(B_P+D_P)*ψ|| ||(B_L+D_L)*ψ||≤(1.141·.02514+.301)(.943·.02514+.2496), since each B*u=0. Finite thermal entry difference ≤6h4(2.116)(2.482), HS diff<.00051 across512 entries. Thus actual same-plane cross HS² <
 [1.713+1.141(.2496)+.301(.943)+.301(.2496)+(1.141(.02514)+.301)(.943(.02514)+.2496)+.00051]² <6.
For parallel distinct planes use leading/rectangle variance bounds and separated transfer: |cov|<.035 adjacent, .0022 opposite. Each plaquette row 64 adjacent rectangle entries,32 opposite, row sum²<.079.

Perpendicular choose plaquette G temporal, rectangle F width0 on plane normal to G time. Actual normalized elementary plaquette insertion B≥0 from leading proof, ||B||≤2.5, B00≤(1+h4)δ, δ<.0075. Hence ||QBψ||<.137. Adjacent endpoint group32 rectangle covariance vacuum vector bounded by1.442·.137, thermal remainder per entry≤10h3 plus4h4δ<.000246. Group square <[1.442(.137)+5.657(.000246)]²<.0396. 768 such groups (192 plaquettes×2 perp orientations×2 endpoints). Distant each entry mixed ≤(.0309)(1.059)(.137), double excited≤10h3, mean correction≤4h4δ; <.0048. Each plaquette row128 distant rectangle entries. Thus
 E_LP <(.2402)^10 [12·6+192(.079)+768(.0396)+192·128(.0048)^2] < .000076.

## 3. Aggregate impact (assuming preceding independent checks)
Neutral degree4+all degree6 combined HS² ≤E_L+E_P+E_N+2(E_LP+E_LN+E_PN)
 <.002533+.00016+.00108+2(.000076+.000449+.000039)=.004901.
Charged leading and degree6 combined via center parity PSD ≤(√.000659+√.000324)^2<.001908. Known fundamental blocks total <.006809, before high-spin simple-loop block. Including that archive-independent HS²<.000003 by PSD cross gives total <(√.006809+√.000003)^2<.00710. With repaired actual threshold E<.01470 (root's independently checked normalization margin), remaining arbitrary-sector tail HS² sufficient <(√.01470−√.00710)^2≈.00137. Do not claim larger networks bounded. This resolves the previous cross-budget bottleneck only conditionally on nonplanar endpoint proof and archived input.

Independent audit CONDITIONAL PASS. L/N .000448784084, P/N .000038150248, L/P .000075535802 are each one-way; double in total. Neutral <.004901, charged <.001908, total fundamental <.006809, high-spin PSD cross <.0070978462<.00710. With E allowed .01470, remaining weighted HS² <.00136 suffices (exact ceiling .00136767267, approximate .00137 is not a strict sufficient threshold). Archive input remains conditional; no larger-network estimate or seed.

