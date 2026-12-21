# Auxiliary 7/2 resmoothing extends full thin-strip Wilson gap through beta=1.13

21 December 2026. Independently audited fixed-lattice continuation of #306. Actual full OPEN spatial [0,N] x {0,1}² SU(2) Wilson physical transfer has lambda2/lambda1<=exp(-.0005) uniformly N for 1<=beta<=1.13. Full periodic spatial thin strip also has same rate N>=100 and positive uniform coarse smaller-N finite-graph gap. Odd flux controlled. Fixed transverse width, not growing cubic spatial lattice or continuum mass gap.

## 1. Exact improved auxiliary row norm

At auxiliary kinetic beta_aux=7/2 with horizontal V1, the #295 positive-kernel Schur test and aligned O4 Haar pairing domination reduce arbitrary twists to aligned four-cycle with all fields h_i=3.5 and couplings J_ij=1 divided by z(3.5)^4 z(1)^4; z(t)=2I1(t)/t. This is full Hilbert space, not even-only. Concavity of log z(sqrt s) follows derivative I2/(2 sqrt(s) I1)=[2(4+sqrt(s)I3/I2)]^-1 decreasing. Tangent integrate vertex with field h and neighbor couplings J_j at t²: factor z(t) exp[c(h²+sum J_j²-t²)], update h_j+=2chJ_j, J_jk+=2cJ_jJ_k, c=I2(t)/(2t I1(t)). Use upper c for positive terms and updates, lower c for negative tangent constant. Round updated h,J upward to 1e-6, valid for remaining aligned partition by nonnegative Haar Taylor coefficients (not pointwise monotonicity of dot products).

Eliminate [0,2,1] with t=[5.05,5.05,4.65], slope brackets [.071471,.071472] twice and [.075309,.075310]. Positive Bessel series through k40 with geometric tail certify slopes. h after two outer vertices 4.500608, J=.285888, final h<=4.694407. Accumulate exponent exactly as c_hi(h²+sum J²)-c_lo t². Exact rational product of upper z(t) factors including final field, exp(E) via reciprocal lower positive Taylor sum of exp(-E) through60, and lower z(3.5)^4 z(1)^4 gives full auxiliary norm <4.264. Independently replayed all slope/rounding/exponential tests. This is much better for high-spin resmoothing than previous 2.5 constant after ratio powers.

## 2. Combined even local block at beta=1.13

B=113/100, r=.26859, eta=(1+r^4)/(1-r^4)^3-1. Positive Bessel series through term16 + geometric tail and ratio monotonicity give gamma_m(beta)<=r^m. First Bessel ratio relative to auxiliary 3.5 <.435 (exact gamma1(3.5) lower), for further consecutive ratios recurrence (B/3.5)(1+3.5²/48)<.435. Thus high degree≥6 norm <=4.264 exp(.52)*.435^6 using V_beta<=exp(.52)V1.

Use same combined P2 plus P4 direct sparse CG algorithm #306 with 45 patterns total2 then4 each lex ascending, C4 edges [(0,1),(1,2),(2,3),(3,0)], m<=7, character upper numerators c=[1000000000,537150677,147872514,27416299,3832082,429778,40243,3234]/10^9. Arbitrary twist block norm coefficient times sqrt(min((c'+1)(b+1)/[(d'+1)(a+1)], reciprocal)) on compatible fusion; round sqrt upward1e-6. Sparse edge DP with frozen subtotal<=4, denominator10^60. Kinetic sqrt k_a/10^9 smallest integer satisfying k_a² prod_i[(a_i+1)10^9]>=10^18 prod_i c[a_i]; polar matrix W_ab denominator D=10^78. Exact weighted row vector:

[391805473,1000000000,344459964,696235222,774441096,251976598,826400137,711971828,854533376,306269704,1581689,37244683,88664503,34895274,1487729,16561216,135068392,152081132,26915612,31504340,121104380,62552176,14315339,23751803,682877,32200888,156259569,131785915,15762515,136981044,373145181,130266784,119483803,142924941,22305551,66949441,128864914,31940262,146591189,127255913,69711992,26042174,15901285,27320756,818788].

All 45 exact inequalities 10000 sum_j W_ij P_j<2979 D P_i independently replayed, max .2978017883. Full character tail m≥8 use I1≥9/16, numerator exp(B²/40)<1.033, first 81(B/2)^9/9!, successive ratio ≤(B/2)*10/81, normalized k sup<2.740. Product tail<.000214; low kinetic sandwich ≤r²*.000214. Positive low/high split and vacuum normalization W≥1-eta yield

    q ≤ [.2979+r²*.000214+4.264 exp(.52)*.435^6]/(1-eta)<.354.

Exact #296 offdiagonal sum same coefficients as #306 gives b²<.1281; #298 endpoint charge with sqrt eta<.14514 gives alpha²<.151; |log W|<.022. Independent local arithmetic replay q upper .353965404, b² .128077357, A .150858021. No omitted high-spin excitations.

## 3. Exact adaptive perimeter counts

Full physical class trace/occupation construction #300, #306 unchanged. q=.354,b²=.1281,c=b²/q,A=.151. κ=.044, attachment a(S)=κ(n+p), p=2(v+h), extra tilt δ=.005. Closed incompatibility neighborhood ≤n+p and ≤3n+2. Tilted activity ≤x^n C^v H^h with x=.372,C=.396,H=.165, exact exponent tests.

Exact D=10^18 overlap-mask recurrence widths≤9,length≤26; first orientation within-mask H/new C (tie equal dimensions only first), both extent flags, mandatory consecutive nonempty mask overlap. Head U*D=43911097575028440,M*D=84823684844314995 exactly independently reproduced. Weighted row ratios 2^pop<.33, initializer <.720 (independent maxima .314674,.706079). Long both moments <3.592e-7 by 18*.720*81 sum_{ell>=27} ell²*.33^(ell-1).

Wide min dimensions≥10 use #305 anisotropic bond percolation horizontal forest n-h internal edges then h-1 vertical connectors to spanning tree, close exterior; distinct exact root-cluster events disjoint. Weight/probability ≤pV(x/pH)^n [H pH/(pV(1-pH)^2)]^h [C/(1-pV)^2]^v. Both bracket factors≤1 and h,v≥10; choose pH=.372,pV=.31 for U and pH=.388,pV=.31 for M with n(x/pH)^n≤1/[2.718(1-x/pH)]. Exact Uwide<.000049980,Mwide<.001138428. Thus U<.043962<κ=.044 and M<.085963. Strict perimeter KP. Rooted size moment L≤M/(1-3M-2U). Translation-orbit class corner bound #305 gives weighted class row ≤exp(.005)[.088+4L+8U]<.972 (supervisor .970151948 with winding below). Strict margin, no uniform claim near a critical coupling.

## 4. Anisotropic periodic winding, including full rows

Old isotropic BFS may fail with larger C. On spatial periodic circumference N (infinite time), vertical run internal edges form forest n-v, extend by v-1 horizontal links to spanning tree. Exact cluster ratio ≤pH(x/pV)^n [C pV/(pH(1-pV)^2)]^v [H/(1-pH)^2]^h. Choose pV=.38,pH=.5; factors .9789474,.782934443,.66 all<1. Spatial winding visits every column (time infinite) so v≥N. Sum disjoint events gives Uwind≤.5*vfactor^N, Mwind≤Uwind/[2.718(1−x/.38)], at N=100 respectively <1.18e-11, <2.07e-10. Strict margins survive.

On finite temporal torus both directions may wind and p can be zero. Horizontal forest delete one edge in each full occupied cyclic row; let f count such rows. Forest n-h-f edges, h+f components. Add h+f-1 vertical connectors. Exterior boundary counts exactly 2h,2v (or smaller if open). Compared to horizontal-first ratio an extra (pH/pV)^f with f≤n/N. pH=.388,pV=.31, bracket factors≤1, n ratio bounded (x/pH)*(pH/pV)^(1/N)<.962 at N≥100, checked by integer 100th-power test. Open strip has f=0 all N. Thus temporal-spanning n≥P/2 tails geometric including p=0, rate >.019 P absorbs fixed-width full-column trace constants C0^N as P→infty at each fixed N, with spare .005 size tilt. Nonwinding short support lifts as usual. No false isotropic perimeter restriction.

Apply full #300 trace-pressure extraction using class potentials, periodize short clusters, exponential tail error, interpolate all non-onsite couplings, weighted Dobrushin window comparison. Rate .0005<.005/8 and winding tail. Positive compact trace-class physical T yields pressure→log λ1 and P roots of positive remainder bound give λ2/λ1≤exp(-.0005), full open strip and periodic even N≥100. This uses actual trace, not class-observable completeness.

## 5. Independent stronger odd local block and full periodic conclusion

Odd certificate holds already for B=1.17, hence covers [1,1.13]. r=.27713, eta as usual; m≤7 coefficients c=[1000000000,554249380,157695493,30238984,4372968,507527,49185,4092]/10^9. Sparse exact degree1 then3 lex tuples (24 patterns), frozen subtotal<=3, sqrt ceil1e-6, kinetic sqrt ceil1e-9, matrix M_ab denominator10^78 as in section2. Self-adjoint actual truncated polar block implies each block norm bounded by both forward and reverse estimates, so entrywise min(M_ab,M_ba) is also valid. Row weights

[783305820,1000000000,783305820,867927101,4907122,103619277,113097530,9212408,55845553,282120975,113097530,55845553,103619277,4907122,94528813,301063555,66877204,280539174,301063555,94528813,101152603,67388175,101152603,5387632].

All24 exact 10000 sum_j min(M_ij,M_ji)P_j<6360 D P_i independently replayed, max .63593964483253. Character tail m>=8 <.00000356; full/truncated k sup<2.851; four-bond product tail<.0004, kinetic low remainder r*.0004. Conservative all-index ratio to aux3.5 ≤B*(1+3.5²/24)/3.5=B*145/336 from recurrence. Higher odd degree≥5 norm ≤4.264 exp(.68)(B*145/336)^5. Normalized qodd≤[.636+r*.0004+4.264 exp(.68)(B*145/336)^5]/(1-eta)<.935, exact audit .934649903. This odd-only bound does NOT establish even gap through1.17.

Periodic spatial center parity exact all-even/all-odd sectors #302. Perron even by independent bond-center flip. Relative gauge unitaries and local bounded trace yield all-odd trace ≤C^N*.935^(NP) Z_base(P). Even trace ≥exp(-.044 NP) Z_base by rooted absolute log sum. P roots: λodd/λeven≤(.935 exp(.044))^N<.978^N. For N≥100 below even rate. For smaller finite nondegenerate N compact unprojected kernel Doob minorization ≥exp(-78*1.13*N), physical restriction inherits. Thus full actual periodic transfer gap positive uniformly N and beta∈[1,1.13].

Auxiliary positive Schur, exact rational tangent, combined CG, root mask counts, anisotropic temporal and spatial winding, odd sector and pressure independently audited. No theorem for beta1.14, growing transverse width, or continuum. Keep draft; no merge.
