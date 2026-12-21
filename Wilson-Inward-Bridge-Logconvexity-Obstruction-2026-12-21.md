# Inward unequal-arc bridge log-convexity obstruction (discrete and continuous)

21 December 2026. Negative comparison result for the registered Wilson search, independently exact-replayed. NOT an actual Wilson counterexample or a counterexample to the mass gap. It rules out a shortcut from positive transfer and local multiplication/guard/reflection hypotheses alone.

## 1. The shortcut and its precise scope

On the actual finite periodic ring, move one cut inward into a source-containing arc while retaining the other cut; let N_j=E M_j² be the squared conditional forecast. The Markov tower gives N_{j+1}≥N_j. If additionally log-convexity held, a polynomial bound N_k/N_0≤a^-C and k~1/a would imply first-step relative gain (N_1−N_0)/N_0≤exp(O(log(1/a))/k)−1=o(1), without an improved source-relative upper bound deep inside guard. Stationary one-cut reversible spectral norms do have the positive-moment log-convexity. The unequal-arc denominator K_j is an additional ingredient, and this inference fails generically.

There is still an exact adaptive gain budget: sum_{j<k} log(N_{j+1}/N_j)=log(N_k/N_0). With polynomial source sup and polynomial positive baseline, this is O(log(1/a)); some step among k~1/a has relative gain O(a log(1/a)) against its OWN N_j. It does not bound N_1/N_0 at fixed original cut since gains may concentrate near the beginning. The required Wilson comparison is stronger.

## 2. Discrete strict positive guarded counterexample

Take T=MM^T+11^T+I with M=[[0,13,10,0],[1,0,20,0],[2,24,2,0],[0,0,54,0]], giving

    T=[[271,201,333,541],[201,403,43,1081],[333,43,586,109],[541,1081,109,2918]].

Strict positive definite by Gram+I, entrywise positive, symmetric, simple Perron. Periodic eight-state-time Markov law product of eight T edges normalized Z=Tr T^8. Original cuts at0,4 and source at3; move first cut inward j=0,1,2. Both source guards ≥1 throughout. Take O=diag(5,1,-3,2)-m I with exact thermal mean m=Tr[T^8 diag(5,1,-3,2)]/Z. Bounded and centered. J_j=T^(3-j) O T, K_j=T^(4-j), B_j=T^(4+j); h_j=J_j/K_j, cut density K_j B_j/Z. Thus actual N_j=sum_xy B_j J_j²/(Z K_j). Exact Z=19395393888053052594510994082, numerator m=38162777233605737725826417497. Intervals in units1e-12: N0∈[49220041,49220042], N1∈[550516879,550516880], N2∈[5636545187,5636545188]. They certify N0 N2<.92 N1² while N0<N1<N2, disproving log-convexity.

Reflection parity can be imposed exactly: Ttilde=T⊗T, Otilde=O⊗I-I⊗O. Factor exchange commutes with transfer and negates observable. Periodic law factors, centered htilde_j=h_j(first)-h_j(second), so Ntilde_j=2 N_j; violation persists for exact reflection-odd bounded centered multiplication and positive guards.

## 3. Continuous positive semigroup: midpoint vs nonzero displacement

If symmetric Metzler generator L (nonnegative offdiag) gives truly positive continuous kernels, at outward t around antipodal cut per fixed far endpoint write K=e^(tL)k, B=e^(-tL)k, J=e^(tL)j, h=J/K, k>0; require K,B positive on interval. N(t)=sum_z,x B_x K_x h_x² (constant normalization suppressed). By differentiation and symmetry

    N'(t)=-sum_z,x,y B_x L_xy K_y (h_y-h_x)²,
    h'=L^K h, L^K f(x)=sum_y L_xy K_y/K_x (f_y-f_x).

At t=0 B=K=k, derivative of weight (-Lk)_x k_y+k_x(Lk)_y antisymmetric, cancels against squared difference. L^k reversible in k²; direct sums over far endpoints give N'(0)=2<h,L^k h> and N''(0)=4||L^k h||². Cauchy implies N N''-(N')²≥0 at t=0 only. Away from midpoint conditional weights differ and this cancellation fails. Also strictly positive SPD T alone does NOT ensure log T is Metzler, so continuous identity is not an available Wilson lattice argument.

Exact continuous positive counterexample to GLOBAL log-convexity: let Q=R/100-8I,

    R=[[268,74,469,6,54],[74,158,0,99,13],[469,0,21,0,0],[6,99,0,509,0],[54,13,0,0,101]].

Q symmetric irreducible Metzler, T=exp(Q) strictly positive SPD. Scalar exp(-8t) cancels all normalized forecasts and trace ratios; compute exp(tR/100). H=6,s=5, period12, original cuts0,6, source5, inward j=2,3,4 both guards≥1. Uncentered multiplier diag(75,6,118,114,159)/100, subtract its exact thermal mean. Certified N2∈[3971676837,3971676838]×10^-15, N3∈[20333894945,20333894946]×10^-15, N4∈[102468233314,102468233315]×10^-15. N2 N4<.985 N3². Thus even genuinely continuous positive semigroups do not give general unequal-arc global log-convexity, consistent with the local midpoint curvature identity. Exact factor-swap reflection oddness remains via tensor product, with generator Q⊗I+I⊗Q Metzler.

## 4. Reproducible rational check (both tests independently executed)

    from fractions import Fraction as F
    T=[[271,201,333,541],[201,403,43,1081],[333,43,586,109],[541,1081,109,2918]]
    def mm(A,B):
        n=len(A)
        return [[sum(A[i][k]*B[k][j] for k in range(n)) for j in range(n)] for i in range(n)]
    def P(n):
        R=[[int(i==j) for j in range(4)] for i in range(4)]
        for _ in range(n): R=mm(R,T)
        return R
    Q=P(8); Z=sum(Q[i][i] for i in range(4)); o=[5,1,-3,2]
    m=F(sum(Q[i][i]*o[i] for i in range(4)),Z)
    O=[[o[i]-m if i==j else 0 for j in range(4)] for i in range(4)]
    N=[]
    for j in range(3):
        J=mm(mm(P(3-j),O),T); K=P(4-j); B=P(4+j)
        N.append(sum(F(B[x][y],Z*K[x][y])*J[x][y]**2 for x in range(4) for y in range(4)))
    assert 100*N[0]*N[2]<92*N[1]**2 and N[0]<N[1]<N[2]
    R=[[268,74,469,6,54],[74,158,0,99,13],[469,0,21,0,0],[6,99,0,509,0],[54,13,0,0,101]]
    S=10**100
    def expo(t):
        lo=[[S*int(i==j) for j in range(5)] for i in range(5)]
        hi=[r[:] for r in lo]; SL=[r[:] for r in lo]; SH=[r[:] for r in hi]
        for k in range(1,401):
            lo=[[t*v//(100*k) for v in row] for row in mm(lo,R)]
            hi=[[(t*v+100*k-1)//(100*k) for v in row] for row in mm(hi,R)]
            SL=[[a+b for a,b in zip(A,B)] for A,B in zip(SL,lo)]
            SH=[[a+b for a,b in zip(A,B)] for A,B in zip(SH,hi)]
        tail=2*max(map(sum,hi))
        return SL,[[v+tail for v in row] for row in SH]
    # All entries nonnegative. max rowsum tR/100 <=105 (t<=12), so beyond
    # degree400 the omitted series is bounded by twice max upper term400 rowsum.
    P={t:expo(t) for t in (1,2,3,4,8,9,10,12)}
    o=[75,6,118,114,159]
    Zlo=sum(P[12][0][i][i] for i in range(5)); Zhi=sum(P[12][1][i][i] for i in range(5))
    mlo=F(sum(P[12][0][i][i]*o[i] for i in range(5)),100*Zhi)
    mhi=F(sum(P[12][1][i][i]*o[i] for i in range(5)),100*Zlo)
    Nlo=[];Nhi=[]
    for j in (2,3,4):
        Jlo=mm([[P[5-j][0][i][k]*o[k] for k in range(5)] for i in range(5)],P[1][0])
        Jhi=mm([[P[5-j][1][i][k]*o[k] for k in range(5)] for i in range(5)],P[1][1])
        Klo,Khi=P[6-j]; Blo,Bhi=P[6+j]
        nlo=sum(F(Blo[i][k]*Jlo[i][k]**2,10000*S**3*Zhi*Khi[i][k]) for i in range(5) for k in range(5))-mhi*mhi
        nhi=sum(F(Bhi[i][k]*Jhi[i][k]**2,10000*S**3*Zlo*Klo[i][k]) for i in range(5) for k in range(5))-mlo*mlo
        Nlo.append(nlo); Nhi.append(nhi)
    assert 1000*Nhi[0]*Nhi[2]<985*Nlo[1]**2
    print('Both exact counterexamples passed')

All exponential bounds directed outward integer intervals, using positive entry series and rational denominators; uncentered norm minus mean² uses correct opposite interval endpoints. No floating exponent or open-seam approximation. Both assertions passed independent replay. The paper's actual registered Wilson source may obey more structure; a source/measure-specific initial gain or curvature estimate remains necessary. The center/twist criterion likewise does not imply neutral gap in general: tensor a center-sensitive sector with an independent neutral gapless sector and all center twist partition ratios cancel the neutral factor, while neutral spectral edge remains zero. No such factorization claimed for Wilson. No mass-gap proof. Keep draft; do not merge.
