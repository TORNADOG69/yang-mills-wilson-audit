# Two-time bridge fluctuation and mirrored finite recursion

Follow-up to #293 and #295. Independent exact enumeration, nonbacktracking DP and arithmetic audit passed. At full isotropic beta=1 the recursive physical singlet gap now extends to finite open 1 x 1 x 393215 cube strip. The bound degrades under further recursion. This is NOT a length-uniform gap, full spatial grid gap, or a continuum Yang-Mills mass-gap proof.

## 1. Exact offdiagonal cancellation

With #295 notation W=K_bridge^{1/2} V K_bridge^{1/2}, V four normalized mixed plaquette weights, P=bridge constant, Q=even complement, V is even. Using the ORIGINAL beta=1 connector kinetic (not resmoothing B=5/2),

    ||P W Q||² = <V,K_bridge V> - (E_Haar V)².

The first integral has two copies of the four mixed plaquette weights joined by four normalized temporal weights. The interaction graph is the eight-vertex twelve-edge simple cube C4 x {0,1}, with arbitrary unitary twists from fixed end configurations. In SU(2) character expansion with spin m_e/2 and coefficient (m_e+1) gamma_m_e, terms with all four vertical labels zero equal precisely (E V)². Subtracting leaves labelings with at least one temporal edge nontrivial. Their absolute contractions are bounded by the normalized spin-network squared sup weights of #293: collapse degree-two paths, each nonloop path contributes d=m+1, each self-loop or isolated cycle d², each vertex contributes its singlet intertwiner dimension. Left/right twist contractions obey the same bound. Total label is even by bipartiteness.

Exact fusion enumeration through total 20 gives for m=4,6,...,20:

    C=[4,16,24,108,206,480,1069,2112,4128]
    W=[16,64,236,1728,14752,131652,1150832,8262892,50278174].

To reproduce with #293 checker, use nx=2, cutoff=20, and insert at start of its leaf(total) function: if not any(a[j] and V[x][0]!=V[y][0] for j,(x,y) in enumerate(E)): return. Coordinate 0 denotes time. Read C/W accumulators, not the q bound in that checker. Two independent implementations reproduced all coefficients. At r=49/204 the low-label sum is .070312436402 (rational below).

## 2. All-spin absolute loop majorant

Replace each spin m_e/2 by Sym^{m_e} of the fundamental. At a vertex with 2k fundamental strands, the singlet projector is the normalized pairing tight frame: P_inv=[2^k/(k+1)!] sum of |pairing><pairing| over all normalized pairings. The symmetric-group orbit is irreducible on singlet Specht (k,k), dimension Catalan(k); the frame trace fixes its coefficient. Symmetrizing edge bundles kills pairings internal to the same bundle. Expand the symmetrizers into permutation averages; dual fundamental factors convert by the unitary antisymmetric tensor. Strands now form cyclic nonbacktracking physical paths. Each normalized singlet costs 2^(-1/2) per copy and each closed unitary loop contraction has modulus <=2. Left/right loop numbers may differ, but AM-GM bounds their product by the mean of 4^L for the two systems; summing local permutations preserves the pairing set.

For a fixed multiset of unoriented cyclic loop words with edge multiplicities m_e, labeled pairings are bounded by prod_e m_e! / prod_gamma n_gamma!, since permutations of identical loop slots act freely on distinct labeled occurrences. Rotations and reversals can only overcount. The edge coefficients, normalized pairing factors, frame weights and labeling factors combine to local factor sqrt(prod_{e incident v}(m_e+1)!)/(k+1)! <=1: sum m_e=2k, each m_e<=k, and convex log factorial maximizes the product at two labels k. The absolute spin-amplitude sum with weight t^{sum m_e} is therefore bounded by exp(sum of loop activities 4 t^ell), including nonbacktracking loops with repeated physical edges. No positivity or normalized loop probability is claimed.

At t=2/5 on the finite cube, let n_ell count rooted directed cyclic NB walks at one vertex. Each unoriented loop touching this vertex gives at least two rooted orientations (inverse coincidence would force a fixed edge equal to its inverse or cyclic backtrack), so S_vertex<=sum 2 n_ell t^ell. Exact DP through 40 gives n4=6,n6=24,n8=42,n10=300,n40=274877415882; remaining counts <=3*2^(ell-1). Hence S_vertex<.718 with tail 3*(.8)^41/(1-.8). Every NB closed walk touches at least four distinct vertices by girth four, so total loop activity<=8 S_vertex/4<1.436; exponential <5. Total labels m>=22 have r^m<=(r/t)^22 t^m. Absolute tail <5(r/t)^22<.000068, giving ||PWQ||² <= sum W_m r^m+5(r/t)^22<.267². This holds uniformly in twists, including every spin sector.

## 3. Mirrored normalization and long finite recursion

Join two identical reflected blocks. The product of true block Perron vectors and constant connector is physical. Its normalized Rayleigh value is the product-block expectation of PWP=sum_m gamma_m(1)^4 chi_m(H_L)chi_m(H_R^-1). The corresponding face distributions under normalized block images are identical by reflection, and SU(2) characters are real and invariant under inversion. Thus the value is sum_m gamma_m(1)^4(E chi_m)^2>=1, improving the .986 denominator in #295. No Haar-product approximation is assumed.

Retain #295 bounds 1.014 on PWP, .732 on QWQ, and u=.57 charged bound at degree-three face vertices. Replace its cross constant by .267 and denominator by 1. Thus the physical Schur comparison has a=1.014q,d=.732*.57²,c²=.267²*.57² q. Starting at the Gibbs-weighted actual double-cube q<.09 from #295, the strict determinant test Q>max(a,d), (Q-a)(Q-d)>c² certifies lengths 2,5,11,...,393215 (L_new=2L+1). This includes all actual mixed plaquettes and kinetic terms.

## 4. Exact arithmetic checker (DP, tail, recursion)

    from fractions import Fraction as F
    from collections import defaultdict
    from math import factorial
    r=F(49,204); t=F(2,5)
    nbr={v:[v^1,v^2,v^4] for v in range(8)}
    counts=defaultdict(int)
    for first in nbr[0]:
        d={(0,first):1}
        for ell in range(2,41):
            nxt=defaultdict(int)
            for (a,b),n in d.items():
                for c in nbr[b]:
                    if c!=a: nxt[(b,c)]+=n
            d=nxt
            counts[ell]+=sum(n for (a,b),n in d.items() if b==0 and a!=first)
    assert [counts[i] for i in (4,6,8,10,40)]==[6,24,42,300,274877415882]
    S=sum(2*counts[i]*t**i for i in range(1,41))+3*(2*t)**41/(1-2*t)
    assert S<F(718,1000)
    x=2*F(718,1000)
    assert sum(x**k/factorial(k) for k in range(21))+x**21/factorial(21)/(1-x/22)<5
    W=[16,64,236,1728,14752,131652,1150832,8262892,50278174]
    assert sum(w*r**m for w,m in zip(W,range(4,21,2)))+5*(r/t)**22<F(267,1000)**2
    qs=[9000,25089,32280,37994,43086,47838,52382,56791,61110,65370,69591,73789,77976,82162,86354,90559,94782,99027]
    length=2
    for q0,Q0 in zip(qs,qs[1:]):
        q,Q=F(q0,100000),F(Q0,100000)
        u=F(57,100); w=F(267,1000)
        a=F(1014,1000)*q; d=F(732,1000)*u*u; c2=w*w*u*u*q
        assert Q>a and Q>d and (Q-a)*(Q-d)>c2
        length=2*length+1
    assert length==393215

The certified full finite singlet ratio is <.99027 at length 393215. Minimum exact determinant slack is 1505729/500000000000000>0. The next conservative recurrence fails. The unresolved issue is a local normalized comparison (linked clusters or dressed excitation control) whose error does not accumulate every time blocks join. No continuum mass gap has been proved.
