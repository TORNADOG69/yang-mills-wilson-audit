# Recursive full-strength Wilson face-interface certificate

21 December 2026. Independently audited finite open spatial 1 x 1 cube strip at isotropic beta=1. This proves actual finite-graph transfer gaps via recursively joined blocks, not a uniform infinite-chain or continuum mass gap. The strongest finite bound below reaches 6143 cubes; the conservative unweighted base reaches 3071.

## Geometry and exact normalized transfer

Two disjoint rectangular blocks of L cubes each are joined by four longitudinal links between the matching end faces, and all four mixed side plaquettes. This creates the actual 2L+1 cube chain, with no duplicate faces or identified independent variables. For L=1 the resulting triple cube has V=16,E=28,P=16. The end-face vertices within each unjoined block have degree 3, independently of L.

Use temporal K normalized by z(beta)=2 I1(beta)/beta, with multipliers gamma_m(beta)=I_(m+1)/I1. Let A_i=M_i K_i^{1/2}/sqrt(lambda_i) for each block, lambda_i true Perron eigenvalue. Here M_i is the spatial half-action factor. Set V=exp(sum of four mixed normalized plaquette traces)/z(1)^4, W=K_bridge^{1/2} V K_bridge^{1/2}. The full polar transfer divided by lambda_L lambda_R z(1)^4 is exactly (A_L tensor A_R tensor I)* W (A_L tensor A_R tensor I). K and M commute with gauge action; all true Perron vectors are gauge invariant by positivity and uniqueness.

Center gauge flip on all vertices of the left block flips all four bridges and no block link, so physical states are bridge-center-even. Let P0=bridge constant, Q=even complement. P0 physical states require both blocks separately singlet. Nonzero bridge spin forces a nonzero local gauge charge at one of its unique incident end-face vertices in BOTH blocks, regardless of other spins. The one-vertex charged domination follows by decomposing the relative gauge coordinate at a charged vertex: its incident temporal weights combine into a central shifted von Mises-Fisher kernel with concentration at most beta times degree. Its nontrivial Fourier block is bounded by gamma_1(beta degree) times the scalar positive kernel (other gauge projections only insert unitary cocycles). Perron comparison yields each charged-sector relative operator norm <=gamma_1(beta degree). Thus A_L tensor A_R on Q has norm <=u with u<=gamma_1(3)<.57, since the relevant boundary vertices have degree three, not four. The Bessel ratio is certified below. On P0 orthogonal to the product of block Perron vectors its norm is <=sqrt(q), q the maximum of the two physical singlet ratios.

## Uniform bridge estimates (all fixed end configurations)

Integrate the four bridge variables around C4: P0 W P0=E V=sum_m gamma_m(1)^4 chi_m(U)chi_m(V_face^-1) by fourfold central convolution and Schur orthogonality. With r=49/204, gamma_m(1)<=r^m, so |E V−1|<=delta(r)=(1+r^4)/(1-r^4)^3−1<.014. Similarly E V² <= [z(2)/z(1)^2]^4(1+delta(13/30))<2.775, using gamma_1(2)<13/30, z(2)<1.591, z(1)>=217/192. Var(V)<1.803. Q has total label at least two, hence ||P0 W Q||<=r sqrt(Var V)<.33.

For QWQ resmooth only the temporal bridge convolution to B=5/2, holding V fixed. D is diagonal sqrt(gamma_m(1)/gamma_m(B)), W=D W_B D. Consecutive Bessel ratios have upper beta/[2(j+1)] and lower B/[2(j+1)+B²/(2(j+2))]. Consequently gamma_m(1)/gamma_m(B)<=(121/240)^m; Q even gives ||D Q||²<=(121/240)^2. By positive-kernel Schur test with weight sqrt(V), ||W_B||<=sup_x K_B V(x). Its row integral consists of four Haar S³ spins with C4 internal O(4) twists of strength one and four external fields of strength B. Expanding positive exponent monomials and even Haar moments via pairings bounds each closed index loop by 4, each open path between two unit external vectors by 1. These maxima are attained in the common aligned untwisted model, giving row <=I_B/(z1 zB)^4. Exact polynomial integration with degree 9 internal,24 external and a Taylor telescoping error certifies it <2.875, hence ||QWQ||<.732. This estimate retains all bridge spin sectors of even parity; it is not a fundamental-only truncation.

## Schur comparison and finite recursion

The product of the true block Perron vectors and bridge constant is physical and its normalized Rayleigh value is >=.986. On its physical perpendicular complement, P0 and Q are orthogonal invariant sectors of the block factors. Apply their norm bounds to the bridge diagonal and cross terms. Minmax gives

    q_new <= lambda_max([[1.014 q, .33 u sqrt(q)], [.33 u sqrt(q), .732 u²]])/.986.

At u=.57 this is verified by the rational determinant condition: lambda=.986 Q_new > max(a,d), (lambda−a)(lambda−d)>c², a=1.014q,d=.732u²,c²=.33²u²q. Starting with the actual two-cube q<.2 from #293, this proves the sequence L=2,5,11,23,47,95,191,383,767,1535,3071 with respective upper bounds .200,.311,.394,.469,.540,.609,.678,.747,.816,.886,.957. No approximation of the full interactions occurs.

Stronger base: #293 enumerates 11 fundamental face loops at m=4, 36 fundamental simple six-cycles at m=6, and W8=1283; its tail is 60000 r^10/(79/24). Instead of squared character sup 4, condition one edge of each loop in the spatial Gibbs law. A link on at most h faces has vMF concentration kappa<=h. The maximal one-coordinate square moment of the unit quaternion is 1−3 gamma_1(kappa)/kappa (perpendicular moment gamma_1(kappa)/kappa<=1/4). The Bessel recurrence gamma_1(kappa)/kappa=1/(4+kappa I3/I2)>=1/(4+kappa²/6) gives E chi_1²<=4(1−3/(4+h²/6)), valid for any staple orientation. Ten of eleven faces admit an edge in at most 2 faces; the middle transverse face has at most 3. Each simple six-cycle uses a longitudinal edge incident to only 2 faces. Hence the same minmax and tail give q2 <=(10*(10/7)+20/11)r^4+36*(10/7)r^6+1283r^8+60000r^10/(79/24)<.090. This uses the exact previously enumerated low sectors, not a substitute source.

The improved base gives the finite L=2,5,11,23,47,95,191,383,767,1535,3071,6143 sequence with q<.090,.261,.354,.432,.505,.575,.644,.713,.782,.851,.921,.992. Each strict determinant is exact rational; the 6143-cube graph still has positive relative gap. The next doubling loses the bound. This does NOT prove a length-uniform gap.

## Reproducible exact arithmetic checker

    from fractions import Fraction as F
    from math import factorial as fac
    from collections import defaultdict

    def bess(beta,n):
        s=sum((beta/2)**(2*k+n)/fac(k)/fac(k+n) for k in range(21))
        t=(beta/2)**(42+n)/fac(21)/fac(21+n)
        return s,s+t/(1-(beta/2)**2/F(22*(22+n)))
    assert bess(F(1),2)[1]/bess(F(1),1)[0]<F(49,204)
    assert bess(F(2),2)[1]/bess(F(2),1)[0]<F(13,30)
    assert bess(F(3),2)[1]/bess(F(3),1)[0]<F(57,100)
    assert bess(F(2),1)[1]<F(1591,1000)
    def aligned_upper(B,N,L,exp_upper,zB_lower):
        A=[(a,b,c,d) for a in range(N+1) for b in range(N-a+1)
           for c in range(N-a-b+1) for d in range(N-a-b-c+1)]
        Bnum,Bden=B.numerator,B.denominator
        h=(2*N+L)//2
        HD=2**h*fac(h+1)
        D=HD*fac(L)*Bden**L*fac(N)
        def momentnum(v):
            if any(a%2 for a in v): return 0
            num=1
            for a in v:
                for j in range(1,a,2): num*=j
            den=1
            for j in range(sum(v)//2): den*=4+2*j
            assert HD%den==0
            return num*(HD//den)
        cache={}
        def M(v):
            if v not in cache:
                s=0
                for k in range(L+1):
                    w=(v[0]+k,*v[1:])
                    s+=momentnum(w)*(fac(L)//fac(k))*Bnum**k*Bden**(L-k)
                cache[v]=s
            return cache[v]
        groups=defaultdict(list)
        for a in A: groups[tuple(v%2 for v in a[1:])].append(a)
        trace=0
        for G in groups.values():
            n=len(G); X=[]
            for a in G:
                row=[]
                for b in G:
                    den=1
                    for v in b: den*=fac(v)
                    row.append(M(tuple(x+y for x,y in zip(a,b)))*(fac(N)//den))
                X.append(row)
            Y=[[0]*n for _ in range(n)]
            for i in range(n):
                for k in range(n):
                    if X[i][k]:
                        for j in range(n): Y[i][j]+=X[i][k]*X[k][j]
            trace+=sum(Y[i][j]*Y[j][i] for i in range(n) for j in range(n))
        # Truncated sphere integral is trace(X^4)/D^4.  Eight-factor Taylor telescoping.
        error=4*exp_upper*(F(1,fac(N+1))+B**(L+1)/fac(L+1))
        return (F(trace,D**4)+error)/(F(217,192)*zB_lower)**4
    B=F(5,2)
    zB=sum((B*B/4)**k/F(fac(k)*fac(k+1)) for k in range(6))
    assert sum(F(14**k,fac(k)) for k in range(101))+F(14**101,fac(101))*F(102,88)<1203000
    C=aligned_upper(B,9,24,1203000,zB)
    assert C<F(2875,1000)
    assert C*F(121,240)**2<F(732,1000)
    r=F(49,204)
    def delta(r):
        x=r**4
        return (1+x)/(1-x)**3-1
    assert delta(r)<F(14,1000)
    EV2=(F(1591,1000)/F(217,192)**2)**4*(1+delta(F(13,30)))
    assert EV2<F(2775,1000)
    assert r*r*(EV2-(1-delta(r))**2)<F(33,100)**2
    q2=(10*F(10,7)+F(20,11))*r**4+36*F(10,7)*r**6+1283*r**8+60000*r**10/F(79,24)
    assert q2<F(9,100)
    def recursive(qs):
        for q,Q in zip(qs,qs[1:]):
            q,Q=F(q,1000),F(Q,1000)
            u=F(57,100); a=F(1014,1000)*q
            d=F(732,1000)*u*u; c2=F(33,100)**2*u*u*q
            lam=F(986,1000)*Q
            assert lam>a and lam>d and (lam-a)*(lam-d)>c2
    recursive([200,311,394,469,540,609,678,747,816,886,957])
    recursive([90,261,354,432,505,575,644,713,782,851,921,992])

The row polynomial calculation was independently reproduced by exact BigInt arithmetic, with truncated integral 75.7150711541588... and row upper 2.873394267. The earlier unweighted recursion was separately checked. All constants are upper or lower rational bounds rather than approximate eigenvalues.

## Outstanding problem

An infinite-chain result needs a linked-cluster or local normalized transfer comparison that controls adjacent nonvacuum interfaces which share charged block factors. An extensive product bound loses the Perron normalization and the displayed recursion degrades each join. Even an all-length strong-coupling narrow-strip proof would not itself establish the continuum SU(2) mass gap in the ordered limit of the actual registered shear. No such conclusion is claimed.
