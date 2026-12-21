# A length-uniform gap for the FULL open Wilson cube strip at beta=1

21 December 2026. Research draft; independently audited. Spatial graph is [0,N] x {0,1}² with open boundaries, all actual spatial faces, and ordinary positive isotropic SU(2) Wilson time transfer at beta=1, restricted to physical gauge-invariant states. For every finite N>=1 the *full uncompressed* transfer T_N has

    lambda_2(T_N)/lambda_1(T_N) <= exp(-0.0005) < 1,

with a constant independent of N. The rate is deliberately conservative. This does NOT prove a mass gap on the growing three-dimensional spatial grid, the weak-coupling continuum scaling sequence, or the registered continuum shear. Unlike #294, #298 and #296, all longitudinal excitation sectors are included, and length is unbounded within this narrow geometry.

## 1. Exact full physical class trace

Write T=M(K_T tensor K_L)M with normalized one-link Wilson convolutions, transverse squares with disjoint links and longitudinal four-link bonds. For period P, Tr_phys T^P=Tr[(T P_G)^P], where gauge projection P_G commutes M,K and independent Haar temporal gauge variables are inserted at every step. Gauge-fix a spanning tree of each transverse square independently on each time slice and disintegrate its remaining holonomy into normalized Haar class distribution and conjugation orbit. Independent Haar temporal gauge variables absorb each slice orientation and longitudinal link transformations with unit Jacobian; there is no unaccounted temporal closure constraint on these independently inserted projections. Conditioned on old/new class histories, the transverse kinetic integral is W times the normalized relative square gauge law sigma from #298, independent across squares and times.

The longitudinal kinetic K_L^{1/2} commutes relative endpoint gauge rotations rho_t. By cyclic recombination the fixed-class longitudinal trace factors over bonds into traces of products Bhat_b(U_t) rho_b(g_x(t),g_(x+1)(t)), where Bhat_b=K_L^{1/2} M_b² K_L^{1/2}. The sigma_x(t) density is invariant under common center flip of its four gauge variables. On an open spatial line these independent square flips induce independent bond center flips (one redundant global sign). Averaging them at each time projects each longitudinal bond to its even center parity exactly. This is not an approximation discarding odd spin excitations. Conditional traces are positive after cyclically recombining the original positive K kernels and gauge averages.

Normalize each even Bhat by Z_b=<1,Bhat_b 1>=z_1^4 W(U_x(t),U_(x+1)(t)). Then P0 Bhat P0/Z_b=1 for the constant projector P0, and Q=I−P0. The resulting exact relation is

    Tr_phys T_N^P = C_N^P ∫ [prod_{x,t} e^{t(U_x(t))}] [prod over adjacent x or t W(U,U')] Xi_P(U) d(class Haar),

where C_N is a known constant of kernel normalizations and per-bond z factors (irrelevant to spectral ratios). Xi_P is the integral of ALL the normalized longitudinal even traces. It is positive. The following expansion is of Xi_P itself, not a compression.

## 2. Connected excitation expansion with actual shared gauges

The local bounds established and independently audited in #298 and #296 are uniform in fixed endpoint fields: ||Q Bhat Q||/Z_b<q=.474 from degree-two Gram and higher spin tail, ||P0 Bhat Q||/Z_b<b=.271 from original-beta two-time covariance, sigma-average on nontrivial endpoint G^4 representation has norm≤alpha=.348. Q has no joint trivial representation under either endpoint action because independent multiplication on its four links is transitive. Use numerical A=.122>alpha² and b²<.074. Local q and b here are ABSOLUTE normalized block bounds, not just ratios to individual Perron eigenvalues.

Insert P0+Q at each longitudinal bond-time connector. Let S of occupied Q sites be a subset of the spatial-bond x temporal-cut grid. A maximal finite vertical Q run of ell sites between P0 endpoints contributes two cross factors and ell−1 Q/Q factors, absolute norm≤b² q^(ell−1). At a fixed time row, each horizontal run of occupied neighboring bonds has two endpoints; at each endpoint square only one occupied Q unitary depends on that gauge variable. Integrate such endpoint gauges first, replacing their unitary by a norm≤alpha contraction on Q. On a singleton bond the two endpoint actions commute. Condition on all shared interior gauge variables, then longitudinal traces factor per bond and into scalar vertical run amplitudes with P0 endpoints; use norm bounds and integrate the remaining normalized interior gauges. Thus no independent charge suppression was counted at a shared interior square. Every horizontal run costs alpha². Distinct connected occupation components (nearest-neighbor adjacency on bond x time grid) involve disjoint gauge factors and P-separated vertical products; their coefficients factor given class history. Consequently Xi_P is a hard-core gas of connected occupation sets, incompatible on overlap or nearest adjacency. For a nonwinding component S with n sites, v maximal vertical runs and h maximal horizontal runs,

    |w(S)| ≤ q^n a^v A^h, a=.074/.474=37/237.

Each occupied site at bond b,time t contributes dependence only on the four adjacent class vertices of its two time slices and spatial endpoints. Every class variable is adjacent to at most four occupation sites. The weights can be signed; positivity of Xi_P and convergence below fix the real log.

Periodic issues: a vertical all-Q column of length P has trace bound 16.1 q^(P−1), rather than the finite-run b² prefactor. Indeed Tr(Q Bhat Q)/Z_b=cosh(4)/z_1^4−1<16.1 by constant diagonal of K_even and Z_b cancellation. One trace-norm factor and other operator norms give the estimate; endpoint charged contractions still apply. More generally a temporal-spanning component can be treated conservatively with a fixed-width multiplicative constant C_N (at most one per spanning component) by a trace cut, and any spanning component has at least P occupied sites. There are at most N disjoint such components. The scalar-run conditioning proof avoids extra trace factors for finite vertical runs even when they cross the time origin. Thus all periodic ambiguities are confined to large components; no uniform-in-N trace prefactor is needed because P→infty is taken first at fixed N.

## 3. Uniform occupation animal certificate

Use inflated x=.524>q exp(.1). Let U0=sup_site Σ_{S contains site}|w(S)|e^(.1 n), M0=sup_site Σ n|w(S)|e^(.1 n), on infinite bond-time plane. The finite open strip only removes sets. Overcount connected animals by width of a minimal bounding rectangle: for min width w≤9 orient columns along longer length ell≥w; transpose requires ell>w to avoid square duplication. A nonempty column bit mask m has pop(m) sites and runs(m) vertical runs. For previous mask p, factor x^pop(m) a^runs(m) A^pop(m AND NOT p); swap a,A when transposing. Require first/last rows have been visited anywhere by flags. Ignore connectivity for an upper bound. Canonical rectangle shapes have n rooted placements, hence sum weights multiplied by n or n². Use integer DP with directed upper rounding scale 10^18, exactly as below. Upward rounded weighted row sums with test vector 2^pop are ≤1/4; first weighted mass ≤.23 for every w/orientation. The small-width rooted head (length≤20) is U<.015647,M<.025852, independently reproduced by integer arithmetic. Remaining long columns cost for BOTH moments at most 18·81·.23 Σ_{ell≥21} ell²·(1/4)^(ell−1)<.000001.

For min width≥10 use an elementary hole-safe percolation comparison. Perimeter p=2(v+h)≥40 and h≥10, sqrt(a)<s=.396. For a connected animal the distinct external vertex boundary count d≤p. Compare x^n s^p (A/s²)^h to probability r^n(1−r)^d that the iid site cluster of the root is exactly this animal, with r=.535. Sum of these disjoint probabilities≤r. Since x<r, s<1−r and A/s²<1, Uwide≤r [s/(1−r)]^40 [A/s²]^10<.000071. For Mwide insert n(x/r)^n ≤1/[e(1−x/r)], using −log(x/r)≥1−x/r. Thus Mwide<.001261. We obtain conservatively

    U0<.017, M0<.028.

The independent detailed intermediate width-moment certificate also gives M0<.027, but the simpler .028 suffices. On a periodic cylinder, any component of size<P/2 lifts into the infinite plane and obeys the same local count; any larger component can be bounded by rooted BFS encoding n−1 occupied discoveries and ≤p distinct rejected boundary sites, yielding count≤binom(n+p,p) and sum ≤(1−s)^(-1)[x/(1−s)]^n. The ratio <.868. At fixed N, trace prefactors C_N for wrapping/spanning sets are overwhelmed by this exponential tail as P→infty. The U/M bounds thus hold with arbitrarily small additional error for large P at each fixed N. This handles winding clusters as well: a connected incompatibility cluster with total size<P/2 unwraps without aliasing, and all larger ones are covered by exponential cluster moments.

## 4. KP and weighted class comparison

Use connected hard-core cluster expansion with a_KP=.09 n and exponential size inflation δ=.005. A polymer of n sites has incompatible root neighborhood of ≤5n sites, so 5U0<.085<.09, with strict slack also for sufficiently large finite periods. The series of log Xi converges absolutely. In hard-core tree-graph majorization root at a polymer containing a fixed occupation site (overcount). Rooted tree sum R(S) is ≤|w(S)| exp((.09+.005)n) by KP. Mark total occupied size: differentiating the nonnegative rooted tree recursion gives M(S)≤R(S)(|S|+Σ_{S' incompatible S} M(S')). Summing over S containing a fixed occupation site and using finite-depth iteration gives M_*≤M0/(1−5M0)<.03256. This bound includes repeated occurrences; it is not a sum over only distinct clusters.

Each class site touches ≤4 occupation sites; cluster of total occupied size n touches ≤4n class variables and temporal diameter ≤n+1. Mixed log finite difference for a term is ≤4 times its absolute weight and TV≤osc/4. Hence weighted Dobrushin row contribution of log Xi, with weight exp(.005|time difference|), is ≤16 exp(.01) M_*<.527 (safe bound .535 after periodic error). Bare W spatial/temporal log absolute value <.016 gives four-neighbor row <.064 exp(.005). Total weighted row <.61 uniformly N and sufficiently large P at fixed N. The same applies on the infinite temporal line. Uniform gap extraction below uses this weighted comparison, not an assertion that class observables themselves detect every excitation.

## 5. Periodic pressure extraction including invisible physical modes

Define periodized class log potentials by lifting the infinite-time absolutely convergent cluster expansion; anchor each cluster at its minimum time and translate mod P. Actual finite torus log Xi_P differs uniformly in class histories from periodization by O_N(P exp(−cP)): clusters with total occupied size<P/2 have unique lifts and identical activities; omitted large, winding and spanning clusters cost exponential size via inflated KP. Log partition comparison is immediate by the uniform exponential sandwich. Repeated class variables in very long periodized terms only reduce support; weighted Dobrushin bound still valid by overcounting lifted occurrences.

Interpolate lambda∈[0,1] multiplying ALL non-onsite class log potentials (bare nearest-neighbor log W and connected occupation log terms). At lambda=0 the independent onsite law has exactly linear log partition in P. Weighted Dobrushin row remains <.61 throughout. For lambda fixed write p_P(lambda)=P^-1 log Z_periodized(P,lambda). Its derivative is expectation per time of the log interaction. Compare this anchored sum to infinite temporal Gibbs local expectations at fixed width N. Terms of span or total size≥P/8 are exponentially small by weighted KP. For terms supported within P/8 of anchor zero, compare finite and infinite laws inside a centered temporal window of radius P/3. For any exterior configurations, differences of local conditional specifications come only from interactions reaching outside that window and from very long periodized terms; using weighted absolute interactions, discrepancy at a vertex is ≤C_N exp(−.005 distance-to-boundary). Weighted Dobrushin resolvent (I−C)^−1 propagates this with factor ≤1/(1−.61), since the distance function is one-Lipschitz in time. The cluster support lies at least P/6 from boundary; coupling bounds its expectation discrepancy by its oscillation times support size times exp(−.005 P/6). Long terms cost at least exp(−.005 P/8). Sum with rooted size moment and integrate over arbitrary exterior configurations. Thus |p_P'(lambda)−g_N(lambda)|≤C_N exp(−.0005 P), uniformly lambda after weakening the rate to absorb polynomial factors. Existence and uniqueness of the infinite temporal Gibbs measure at fixed N follow from the same weighted Dobrushin comparison. The unnormalized scalar constants C_N contribute only linear pressure.

Integrate lambda, combine actual-versus-periodized error, and get log Tr_phys T_N^P=P f_N+O_N(P exp(−.0005P)). Positive compact trace-class T_N at every fixed N follows factorial Fourier multipliers, bounded M, and gauge restriction; Perron is simple and positive. Therefore f_N=log lambda_1 by spectral radius limit. Positivity of the entire physical spectrum gives (lambda_2/lambda_1)^P ≤exp(C_N' P exp(−.0005P))−1. Taking Pth roots at fixed N yields lambda_2/lambda_1≤exp(−.0005) independent N. This recovers the full transfer spectrum from its trace, including all longitudinal and other class-invisible excitations.

## 6. Reproducible arithmetic head and tails

    from fractions import Fraction as F
    D=10**18; x=F(131,250);a=F(37,237);A=F(61,500)
    def cd(x,y): return (x+y-1)//y
    def up(r): return cd(r.numerator*D,r.denominator)
    s0=s1=0
    for orientation in range(2):
        v,h=(a,A) if orientation==0 else (A,a)
        for w in range(1,10):
            masks=list(range(1,1<<w)); pop=[m.bit_count() for m in range(1<<w)]
            starts=[(m&~(m<<1)).bit_count() for m in range(1<<w)]
            flag=[(1 if m&1 else 0)|(2 if m&(1<<(w-1)) else 0) for m in range(1<<w)]
            xp=[x**pop[m]*v**starts[m] for m in range(1<<w)]
            hp=[h**i for i in range(w+1)]
            trans=[[up(xp[m]*hp[pop[m&~p]]) for m in masks] for p in [0]+masks]
            scale=[1<<pop[m] for m in masks]
            assert sum(z*b for z,b in zip(trans[0],scale))*100<=23*D
            assert all(4*sum(z*b for z,b in zip(trans[p],scale))<=D*scale[p-1] for p in masks)
            n=len(masks)
            V=[[0]*n for _ in range(4)]; M=[[0]*n for _ in range(4)]; S=[[0]*n for _ in range(4)]
            for j,m in enumerate(masks):
                z=trans[0][j];f=flag[m];b=pop[m]
                V[f][j]=z; M[f][j]=z*b; S[f][j]=z*b*b
            for ell in range(1,21):
                if ell>=w+orientation: s0+=sum(M[3]);s1+=sum(S[3])
                if ell==20: break
                nv=[[0]*n for _ in range(4)];nm=[[0]*n for _ in range(4)];ns=[[0]*n for _ in range(4)]
                for f in range(4):
                    for i,p in enumerate(masks):
                        z,mom,sq=V[f][i],M[f][i],S[f][i]
                        if not z: continue
                        for j,m in enumerate(masks):
                            k=f|flag[m];b=pop[m];r=trans[p][j]
                            nv[k][j]+=z*r;nm[k][j]+=(mom+b*z)*r;ns[k][j]+=(sq+2*b*mom+b*b*z)*r
                V=[[cd(t,D) for t in v0] for v0 in nv];M=[[cd(t,D) for t in v0] for v0 in nm];S=[[cd(t,D) for t in v0] for v0 in ns]
    assert F(s0,D)<F(15647,10**6)
    assert F(s1,D)<F(25852,10**6)
    r=F(1,4)
    tail=18*81*F(23,100)*r**20*(21**2/(1-r)+42*r/(1-r)**2+r*(1+r)/(1-r)**3)
    assert tail<F(1,10**6)
    p=F(535,1000);s=F(396,1000)
    Uwide=p*(s/(1-p))**40*(A/(s*s))**10
    Mwide=Uwide/(F(2718,1000)*(1-x/p))
    assert Uwide<F(71,10**6) and Mwide<F(1261,10**6)
    assert F(s0,D)+tail+Uwide<F(17,1000)
    assert F(s1,D)+tail+Mwide<F(28,1000)

## Scope after this result

This closes the length-uniform lattice transfer step at beta=1 for the specified open strip, not for growing transverse area or the physical continuum limits. The next problem is quantitative all-spin and gauge-orbit control under transverse widening and eventual coupling growth, plus the actual registered-shear comparison. No continuum Yang-Mills mass gap is claimed.
