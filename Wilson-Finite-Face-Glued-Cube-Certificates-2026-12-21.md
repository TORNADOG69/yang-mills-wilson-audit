# Finite full-strength face-glued cube transfer certificates

Scope: actual isotropic SU(2) Wilson transfer on finite open spatial cube chains, with each shared face counted once. Independently checked exact enumeration and rational bounds. No arbitrary-length chain or continuum gap is claimed.

## Proof
Vertices are [0,nx-1] x {0,1}^2, open boundaries. There are E=8nx-4 edges and P=5nx-4 faces. At beta=1 normalize the single-link temporal convolution by the trivial coefficient, so spin m/2 has multiplier gamma_m=I_(m+1)(1)/I_1(1). The elementary Bessel-series ratio bound gives gamma_1<49/204=r and gamma_m<=r^m: successive ratios I_(m+1)/I_m<=1/[2(m+1)] for m>=2. The graph is bipartite and singlet intertwiners have even label sum at each vertex. Consequently total label m is even; nonempty support has no degree-one vertex, so m>=4.

For a normalized invariant spin network, each edge contributes sqrt(d_e), d_e=m_e+1. A degree-two intertwiner is the normalized invariant pairing, so its 1/sqrt(d_e) cancels an edge factor. Collapse maximal degree-two paths. A pure cycle is a character with squared sup <=d^2. Each remaining nonloop reduced path contributes sqrt(d) times a unitary, absorbed into an endpoint tensor without altering its Frobenius norm. A self-loop contraction costs sqrt(d) by Cauchy-Schwarz, so the squared bound is d^2 including the path factor. The other absolute tensor contraction is at most the product of endpoint Frobenius norms by successive Cauchy-Schwarz in each shared edge index. Thus the summed squared sup bound W_m is obtained by multiplying d for nonloop reduced paths and d^2 for self-loops or pure cycles, and multiplying by the exact intertwiner multiplicity from Clebsch-Gordan fusion.

Let S be the sum of normalized spatial half-traces and M=exp(beta S/2), T=M K M. Haar center sign change on the j-link at x by (-1)^(sum_{i<j} x_i) reverses every plaquette trace. E S^2=P/4. In E S^4 all terms with odd multiplicities vanish by a private edge: a face meets at most one edge of each of the other <=3 faces. A single normalized trace has fourth moment 1/8 and two distinct squares have expectation 1/16 by private-edge integration. Hence E S^4=(3P^2-P)/16. The variational lower bound on the Perron eigenvalue is Z_s=E exp(beta S)>=1+P beta^2/8+(3P^2-P) beta^4/384, by the rank-one constant kinetic term and symmetry. The min-max upper bound on the second eigenvalue, tested on the complement of M1, removes that rank-one term. Truncate at even cutoff k: each retained network contributes <=Z_s W_m r^m in total. The higher-spin positive remainder is bounded by exp(P beta) r^(k+2). Thus

    lambda_2/lambda_1 <= sum_{4<=m<=k} W_m r^m + exp(P beta) r^(k+2)/Z_s.

## Exact results (beta=1)
Columns are nx, even cutoff, summed invariant multiplicities C_m, summed squared sup W_m for m=4,6,...,cutoff, and certified upper q.

- nx=3 (2 cubes), k=8: C=[11,36,146], W=[44,144,1283], q<0.200.
- nx=4 (3 cubes), k=10: C=[16,56,294,1420], W=[64,224,2712,20320], q<0.366.
- nx=5 (4 cubes), k=12: C=[21,76,467,2464,12931], W=[84,304,4541,35200,381252], q<0.826.
- nx=6 (5 cubes), k=16: C=[26,96,665,3708,21038,113332,603247], W=[104,384,6770,53280,610360,6686372,83442105], q<0.723.

The checker below enumerates labels exactly and uses rational arithmetic, including the tail bound on exp(P beta). The 5-cube enumeration was also performed with an independent JS recursion (9,430,973 recursion nodes). At beta=23/20, the same 2-cube weights with r=273/1000 and exp(11 beta)<312000 yield q<0.506.

## Reproducible Python checker

    from math import factorial
    from fractions import Fraction as Q
    from collections import defaultdict
    from functools import lru_cache
    
    def certify(nx, cutoff, exp_upper, beta=Q(1), r=Q(49,204)):
        V=[(x,y,z) for x in range(nx) for y in range(2) for z in range(2)]
        idx={v:i for i,v in enumerate(V)}
        E=[]
        for i,v in enumerate(V):
            for k,Nk in enumerate((nx,2,2)):
                w=list(v); w[k]+=1
                if w[k]<Nk: E.append((i,idx[tuple(w)]))
        I=[[j for j,e in enumerate(E) if v in e] for v in range(len(V))]
        a=[0]*len(E); s=[0]*len(V); l=[0]*len(V)
        rem=list(map(len,I)); need=[0]*len(V)
        counts=defaultdict(int); weights=defaultdict(int)
        @lru_cache(None)
        def fusion(labels):
            D={0:1}
            for m in labels:
                F=defaultdict(int)
                for k,n in D.items():
                    for j in range(abs(k-m),k+m+1,2): F[j]+=n
                D=F
            return D.get(0,0)
        def leaf(total):
            mult=1
            for edges in I:
                mult*=fusion(tuple(sorted(a[j] for j in edges if a[j])))
                if not mult: return
            deg=[sum(a[j]>0 for j in edges) for edges in I]
            seen=set(); bound=1
            for v in range(len(V)):
                if not deg[v] or deg[v]==2: continue
                for j in I[v]:
                    if not a[j] or j in seen: continue
                    d=a[j]+1; u=v; e=j
                    while True:
                        seen.add(e)
                        x,y=E[e]; u=y if x==u else x
                        if deg[u]!=2: break
                        e=next(k for k in I[u] if a[k] and k!=e)
                    bound*=d*d if u==v else d
            for j in range(len(E)):
                if not a[j] or j in seen: continue
                d=a[j]+1; u=E[j][0]; e=j
                while e not in seen:
                    seen.add(e)
                    x,y=E[e]; u=y if x==u else x
                    e=next(k for k in I[u] if a[k] and k!=e)
                bound*=d*d
            counts[total]+=mult
            weights[total]+=mult*bound
        def rec(i,left,needtot):
            if i==len(E):
                leaf(cutoff-left); return
            u,v=E[i]
            old_l=(l[u],l[v]); old_need=(need[u],need[v])
            rem[u]-=1; rem[v]-=1
            for m in range(left+1):
                a[i]=m
                for w,l0 in zip((u,v),old_l):
                    s[w]+=m; l[w]=max(l0,m)
                    need[w]=max(0,2*l[w]-s[w])
                    if (need[w]+s[w])%2: need[w]+=1
                nt=needtot-sum(old_need)+need[u]+need[v]
                if (rem[u] or need[u]==0) and (rem[v] or need[v]==0) and nt<=2*(left-m):
                    rec(i+1,left-m,nt)
                s[u]-=m; s[v]-=m
            l[u],l[v]=old_l; need[u],need[v]=old_need
            rem[u]+=1; rem[v]+=1
        rec(0,cutoff,0)
        p=5*nx-4
        Z=1+Q(p,8)*beta**2+Q(3*p*p-p,384)*beta**4
        S=sum(Q(w)*r**m for m,w in weights.items() if m)
        q=S+exp_upper*r**(cutoff+2)/Z
        x=p*beta
        exp_bound=sum(x**k/factorial(k) for k in range(101))+x**101/factorial(101)*102/(102-x)
        assert exp_bound<exp_upper
        # Bessel ratio check: I2/I1=(beta/4)*ratio of two positive series.
        def bessel(n):
            terms=[(beta/2)**(2*k+n)/factorial(k)/factorial(k+n) for k in range(21)]
            nxt=(beta/2)**(42+n)/factorial(21)/factorial(21+n)
            rho=(beta/2)**2/Q(22*(22+n))
            return sum(terms),sum(terms)+nxt/(1-rho)
        assert bessel(2)[1]/bessel(1)[0]<r
        assert beta/6<r
        return dict(sorted(counts.items())),dict(sorted(weights.items())),q
    
    for nx,k,exp_upper,lim in [(3,8,60000,Q(1,5)),(4,10,8900000,Q(183,500)),(5,12,1320000000,Q(413,500)),(6,16,196000000000,Q(723,1000))]:
        C,W,B=certify(nx,k,exp_upper)
        print(nx,C,W,B,float(B))
        assert B<lim
    C,W,B=certify(3,8,312000,Q(23,20),Q(273,1000))
    assert B<Q(506,1000)

The enumeration pruning is necessary only: at a vertex with assigned label sum s and maximum l, the minimum further sum required for a singlet is max(0,2l-s), adjusted to make total parity even. If no edges remain and need>0, reject. Sum of all vertex needs cannot exceed twice the remaining edge budget. Leaves use exact fusion, not merely necessary tests. Therefore no admissible label assignment is lost.

## Limitations
These certificates include actual shared faces, but the tail bound exp(P beta) increases with chain size. No uniform growing-chain result follows. Gauge averaging separate cubes cannot identify their common face holonomy, and the exact identification is not an ordinary tensor-product subspace restriction. A growing full-strength interface estimate and the continuum singlet mass gap remain open.
