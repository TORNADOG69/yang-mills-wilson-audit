# Perimeter-adaptive full Wilson strip gap: open beta up to 1.06, periodic beta up to 1.05

21 December 2026. Independently audited extension of #300 and #302. Actual one-cube-wide spatial strip [0,N] x {0,1}², fixed isotropic Wilson coupling. For all 1<=beta<=1.06, OPEN longitudinal strip full gauge-invariant transfer has lambda2/lambda1<=exp(-.0005) uniformly N. For PERIODIC longitudinal strip, the full physical result extends on [1,1.05], with same rate for N>=256 and an explicit positive finite-graph bound for N<256. Odd flux beyond 1.05 is unresolved. No continuum or growing transverse cross-section claim.

## 1. Local arbitrary-twist full-spin bounds

Reuse exact class integration, gauge averages, even occupation expansion, and positive trace-pressure method of #300. For beta∈[1,B], take r upper for gamma1(B)=I2(B)/I1(B), eta=(1+r^4)/(1-r^4)^3-1. Every consecutive I_(nu+1)/I_nu is positive increasing with beta as mean cosθ under exp(beta cosθ) sin^(2nu)θ (derivative variance), successive label ratios decrease, hence gamma_m<=r^m. z(beta)>=217/192. Fixed class W within 1±eta and |logW|<=eta/(1-eta). The audited full-space auxiliary norm at beta=5/2 is <2.875 (see #295 positive-kernel Schur with weight sqrt(V) and aligned O4 integral, B*B equality; holds without parity projection). Resmoothing ratio gamma_m(beta)/gamma_m(5/2)<=(B*121/240)^m; normalized V_beta<=exp(4(B-1)) V1.

At B=1.05, r=.25123, the even Q complement positive block split degree2 vs >=4 gives q<.5452 from exp(.2)[3.38 r²+2.875(B*121/240)^4]/(1-eta), using reviewed full-spin low CG bound 3.38 at beta1. Offdiagonal squared b² bound from #296, same coefficient vector [16,64,236,1728,14752,131652,1150832,8262892,50278174] for powers4,6,...,20 and tail 5(r/.4)^22 divided by (1-eta)^2, gives b²<.0904. Charged-average estimate X=2B²[1+(sqrt(eta)+eta)/(1-eta)], alpha²<=X/[4+X/(6+B²/2)]²<.1314 using sqrt eta<.12681; |logW|<.0165. These are full absolute locally normalized blocks, not Perron ratios.

At B=1.06 improve degree2 by direct arbitrary-twist CG recomputation, r=.25342, sqrt eta<.12905. Character upper coefficient numerators [1000000,506809,131274,22874,3003,317]/10^6 for m=0..5, exact Bessel-series checks. Use #302 low CG algorithm: edge order (0,1),(1,2),(2,3),(3,0), each character multiplication coefficient d_m gamma_m sqrt(min((c+1)(b+1)/[(d+1)(a+1)],reciprocal)) for compatible fusion. Enumerate four single label2 + six lex fundamental pairs, round sqrt ratio upward to 1/10000, denominator D=10^40. Weights [4014,3313,4474,5086,8545,7258,8356,7803,7082,10000]. Exact all10 inequalities 10000 sum_j B_ij P_j<36605 D P_i; max3.660415734. Full omitted m>=6 sup tail <=(16/9) exp(B²/32) 49(B/2)^7/7!/[1-(B/2)*8/49]<.000231; normalized k sup<2.554; four-factor telescoping <.0155. Thus ||P2 V_beta P2||<3.676, and

    q <= [3.676 r² + 2.875 exp(.24)(B*121/240)^4]/(1-eta)<.5433.

Same b²,alpha formula gives b²<.0944, A=alpha²<.134, bare |log W|<.017. All rational tests independently checked using Bessel positive series through j=16 and next term divided by 1-(B/2)^2/[(18)(18+nu)], Taylor exp upper with positive geometric remainder. No truncated Hilbert-space theorem.

## 2. Perimeter-adaptive cluster exponent

For connected occupation S (n occupied bond-time cells, v,h vertical/horizontal runs, perimeter p=2(v+h)), actual activity absolute <=q^n c^v A^h, c=b²/q upper. Closed overlap-or-adjacency incompatibility neighborhood size <=n+p and <=3n+2 by connectivity. Full cyclic rows/columns have zero runs in that direction. Choose attachment a(S)=κ(n+p) and extra time-size tilt δ=.005. Majorant tilted activity <=x^n C^v H^h with x>=q exp(κ+δ), C>=c exp(2κ), H>=A exp(2κ).

Parameter table, exact endpoints:

    B       q       b²      c              A       κ      x     C     H
    1.05    .5452   .0904   .16582         .1314   .024   .562  .174  .138
    1.06    .5433   .0944   .0944/.5433    .134    .026   .561  .184  .142

Rooted moments U=sum tilted weights, M=sum n tilted weights. If U<κ then sum incompatible tilted weights <=U|N[S]|<a(S), exactly KP. Nonnegative rooted-tree recursion T(S)=|z_S|exp(δn) exp(sum_{S' incompatible S} T(S')) has supersolution tilted majorant, starting from zero. Thus rooted absolute log-cluster sum <=U; differentiate finite tree recursion with total size marker and monotone iterate for rooted size moment L. Bound L<=M+5M L, or improved L<=M+(3M+2U)L using |N[S]|<=3n+2. Both are rigorous where denominator positive, no infinite-sum differentiability assumption.

## 3. Exact root counts and anisotropic bond tails

Use #300 exact width-mask recurrence D=10^18, with q,a,A replaced by x,C,H in table, widths≤9, lengths≤24, extent flags both extremes, transpose strict length>width; require overlap of consecutive nonempty masks (mandatory connectedness, still overcounts). Set transition zero if p_mask nonzero and (p_mask AND m)=0; upward rounding each nonnegative term. Exact integer head values independently reproduced:

    B=1.05 Uhead*D=21971430241349073, Mhead*D=38221255397084571.
    B=1.06 Uhead*D=24596984325464151, Mhead*D=44422729009320072.

Weighted test vector 2^pop: for both parameter sets row ratio <.30, initial mass <.350 or .400 respectively. Long thin tail k=1,2 bounded by 18*.400*81 sum_{ell>=25} ell²*.30^(ell-1)<1.523e-7 (for 1.05 with .350 gives <1.333e-7). These include both orientations.

For minwidth>=10 use anisotropic independent bond percolation. Horizontal-run forest n-h edges extended to spanning tree with h-1 vertical connectors; force tree open and exterior edges closed (2h horizontal,2v vertical). Event contained in root cluster exactly S; these exact cluster events disjoint. Thus ratio tilted weight / Pr(root cluster S) <= pV (x/pH)^n tH^h tV^v, tH=H pH/[pV(1-pH)^2], tV=C/(1-pV)^2. Here h,v>=10, tH,tV<1. Sum for U bounded pV tH^10 tV^10 when x<=pH. For M multiply by 1/[2.718(1-x/pH)] with x<pH. For B1.05 pH=.572,pV=.431 gives Uwide<.000864625,Mwide<.018195923. For B1.06 choose (.561,.414) for U and (.570,.438) for M, bounds .000795142,.045691005. All exact fractions checked. Totals B1.05 U<.022837<κ, M<.056418; B1.06 U<.025393<κ, M<.090114.

## 4. Improved class footprint and physical pressure

Class support of a connected incompatibility cluster whose union has k0 distinct occupation cells, total n>=k0 counting multiplicities, has D0<=2k0+2 corners (successive occupied cells share edge). Every class site touches ≤4 occupation cells. Thus weighted Dobrushin row at fixed root <=e^δ[8L+4U+4 sup|logW|], using mixed log oscillation at most four times term sup and TV<=osc/4. With B1.05 M<.05642, U<.024 (periodic correction below), L<=M/(1-5M), gives <.80.

For B1.06 sharper translation-orbit argument of independent audit: dominate open finite strip potentials by translation-invariant positive absolute cluster majorants on plane. Group cluster shapes by translation class; class target lies in at most D0 translated supports, each contributes ≤D0-1 other vertices. Occupation root belongs to exactly k0 translates. Since D0(D0-1)<=(2k0+2)(2k0+1)<=4k0 n+8k0, weighted sum <=e^δ(4L+8U). This root counting accounts for cluster multiplicities; on spatial cylinder stabilizer of finite shape divides both rooted placement counts by same order. Actual class weights need not be translation invariant, only their majorants. Open boundaries decrease possible placements. Combine L<=M/(1-3M-2U); at B1.06 total row e^.005[.068+4*.090114/(1-3*.090114-2*.025393)+8*.025393]<.81. Strict KP and Dobrushin margins.

Temporal spanning tails at fixed N: a connected support with temporal alias/winding size>=P/2 and perimeter may be zero on doubly periodic torus. Root BFS count<=binom(n+p,p), sum_p s^p binom(n+p,p)=(1-s)^(-n-1), s=.418 for 1.05 or .43 for 1.06, dominates both sqrt(C),sqrt(H). Ratio x/(1-s)<.966 or .985 respectively. Fixed-width all-Q trace prefactor as #300 is uniformly finite on compact beta interval and swallowed by exponential tail as P→infinity fixed N; no false perimeter lower for temporal-winding support. KP margin persists. The time-size tilt δ=.005 supports #300 pressure comparison: match short periodized class potentials, discard long absolute tails; weighted Dobrushin window comparison, interpolate all non-onsite potentials and integrate per-time pressure. Log Tr_phys T^P=P f_N+O_N(P exp(-.0005 P)), since .0005<δ/8 and spanning tails strict. Positive trace-class T and Perron give f_N=logλ1, P-th roots bound λ2/λ1<=exp(-.0005) uniformly N. Full open physical trace, no invisible sectors excluded.

## 5. Periodic spatial full spectrum through 1.05 ONLY

At B1.05 on infinite-time spatial cylinder a winding component visits all N columns each with finite vertical run, giving perimeter≥2N. Use s=.418, u=s/(1-x)<1. Its BFS root moment corrections <=u^(2N)/[(1-x)(1-u)] and x u^(2N)[(2N+1)/(1-u)+u/(1-u)^2]/(1-x)^2. For N>=256 respectively <2.03e-9 and <1.39e-6. Thus U<.024,M<.05642 and even pressure theorem same. At finite time use general temporal size tail above, not perimeter. Physical periodic chain center-image signs have product+1, so all-even and all-odd sectors exactly as #302; parity conserved. Unique positive full Perron invariant under independent bond flip, hence even. Need bound odd rather than dropping it.

Let r=.25123, eta as above, r2=rB/6. Odd degree1 Gram diagonal <=(1+eta)/(1-eta), pairs at cyclic distance d=1,2 <=(r^d+r^(4-d)+E_d)/(1-eta) with E_d=12(r^d r2^(4-d)+r2^d r^(4-d))/(1-1/350), direct fundamental coordinate operator norm r^d. Higher product terms only adjacent labels; consecutive bound <=3 B^4/(6³*8)<1/350. Gram row <1.725. Higher odd degree≥3 resmooth with FULL operator 2.875 as section1, third power ratio. Positive diagonal-block sum gives

    qodd <= r*1.725+exp(.2)*2.875*(B*121/240)^3/(1-eta)<.964.

Normalized odd trace per bond <=C1*.964^P with one finite trace factor and rest op norms; gauge rotations unitary. Same scalar base partition for even and odd. Even log Xi>=-.024 NP by rooted absolute cluster sum. Thus λodd/λeven <=(.964 exp(.024))^N<.988^N, which for N>=256 is below exp(-.0005). For N<256 compact unprojected positive transfer kernel has ratio R<=exp(26*1.05*N), Doob minorization >=R^-3=exp(-78*1.05*N), valid physical restriction on nondegenerate N>=3. Uniform positive finite graph lower across that finite list. At beta1.06 even periodic sector also controlled at sufficiently large N, but local odd bound exceeds one, so no full periodic extension beyond1.05.

Independent local and integer count replays and supervisors checked both scoped proofs, adaptive attachment, translation-orbit footprint, winding, full odd sector and pressure extraction. Fixed narrow transverse strip at fixed lattice coupling only. Full spatial-volume, large bare coupling and continuum gap remain open. Keep draft; do not merge.
