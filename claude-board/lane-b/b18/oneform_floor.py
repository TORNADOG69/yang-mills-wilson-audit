#!/usr/bin/env python3
"""B18: block-constrained floor of the Feynman-gauge 1-form operator ||dA||^2 + ||d*A||^2 with coarse LINK averages
(QA)(b) = M^-d sum_{x in B} sum_{s<M} A_mu(x+s e_mu), (i) on the 2^d-block region R with only terms inside R (trivial background), and
(ii) globally on the twisted torus (one color: periodic in its own direction, antiperiodic in the others) vs untwisted. Usage: d M [L]"""
import numpy as np, sys, itertools, scipy.linalg as sl
d=int(sys.argv[1]); M=int(sys.argv[2]); Lg=int(sys.argv[3]) if len(sys.argv)>3 else 0
def build(N,periodic,signs):
    # sites: N^d box; edges (x,mu) exist if x+e_mu in box or periodic; signs[mu] = +1/-1 wrap sign (only if periodic)
    sites=list(itertools.product(range(N),repeat=d)); sid={s:i for i,s in enumerate(sites)}
    edges={}; 
    for s in sites:
        for mu in range(d):
            t=list(s); t[mu]+=1
            if t[mu]<N or periodic: edges[(s,mu)]=len(edges)
    E=len(edges)
    def ed(s,mu):  # returns (edge index, sign) for edge from s in dir mu, s may be out of range in periodic case
        s=list(s); sg=1
        for k in range(d):
            if s[k]>=N or s[k]<0:
                if not periodic: return None
                w=s[k]//N; s[k]%=N
                if w%2: sg*=signs[k]
        key=(tuple(s),mu); return (edges[key],sg) if key in edges else None
    rows=[]  # plaquette terms
    for s in sites:
        for mu in range(d):
            for nu in range(mu+1,d):
                sm=list(s); sm[mu]+=1; sn=list(s); sn[nu]+=1
                es=[ed(s,mu),ed(sm,nu),ed(sn,mu),ed(s,nu)]
                if any(e is None for e in es): continue
                r=np.zeros(E); 
                for (e,sg),c in zip(es,(1,1,-1,-1)): r[e]+=c*sg
                rows.append(r)
    for s in sites:  # divergence term: sum_mu A(s,mu) - A(s-mu,mu)
        es=[]; ok=True
        for mu in range(d):
            sm=list(s); sm[mu]-=1
            a=ed(s,mu); b=ed(sm,mu)
            if a is None or b is None: ok=False; break
            es+=[(a,1),(b,-1)]
        if not ok: continue
        r=np.zeros(E)
        for (e,sg),c in es: r[e]+=c*sg
        rows.append(r)
    A=np.array(rows); H=A.T@A
    # coarse link constraints
    nb=N//M; Q=[]
    for B in itertools.product(range(nb),repeat=d):
        for mu in range(d):
            if B[mu]+1>=nb and not periodic: continue
            q=np.zeros(E)
            for x in itertools.product(range(M),repeat=d):
                for s in range(M):
                    p=[B[k]*M+x[k] for k in range(d)]; p[mu]+=s
                    e=ed(p,mu); q[e[0]]+=e[1]
            Q.append(q/M**d)
    return H,np.array(Q)
def floor(H,Q):
    Qo=sl.orth(Q.T); P=np.eye(H.shape[0])-Qo@Qo.T; K=sl.null_space(Qo.T)
    return np.linalg.eigvalsh(K.T@H@K)[0]
H,Q=build(2*M,False,None)
print(f"d={d} M={M}: region (2M)^d Neumann floor * M^2 = {floor(H,Q)*M*M:.4f}  (constraints {Q.shape[0]}, edges {H.shape[0]})",flush=True)
if Lg:
    for name,sg in (("untwisted",[1]*d),("twisted color0",[1]+[-1]*(d-1))):
        H,Q=build(Lg,True,sg); print(f"   global L={Lg}, {name}: floor * M^2 = {floor(H,Q)*M*M:.4f}",flush=True)
