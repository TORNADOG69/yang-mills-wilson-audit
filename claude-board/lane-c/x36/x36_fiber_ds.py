# X36 (b): d=3 SU(2) pivot fiber at blocking factor 2, window coupling; box influence (Dobrushin-Shlosman-type) LOWER BOUNDS by reweighting.
# Quaternions q=(q0,q1,q2,q3) represent SU(2); 1/2 tr U = q0; plaquette Re(q1 q2 conj(q3) conj(q4)).
import numpy as np, itertools, sys, time
rng=np.random.default_rng(int(sys.argv[2]) if len(sys.argv)>2 else 1)
beta=float(sys.argv[1]) if len(sys.argv)>1 else 3.0
L=8; d=3
def qmul(a,b):
    a0,a1,a2,a3=a[...,0],a[...,1],a[...,2],a[...,3]; b0,b1,b2,b3=b[...,0],b[...,1],b[...,2],b[...,3]
    return np.stack([a0*b0-a1*b1-a2*b2-a3*b3, a0*b1+a1*b0+a2*b3-a3*b2, a0*b2-a1*b3+a2*b0+a3*b1, a0*b3+a1*b2-a2*b1+a3*b0],-1)
def qconj(a): return a*np.array([1,-1,-1,-1])
sites=list(itertools.product(range(L),repeat=d))
def lid(x,mu): x=tuple(c%L for c in x); return (( x[0]*L+x[1])*L+x[2])*d+mu
def step(x,mu,s=1): y=list(x); y[mu]=(y[mu]+s)%L; return tuple(y)
NL=L**d*d
# plaquettes as (l1,l2,l3,l4): Re(U1 U2 U3^+ U4^+)
P=[]
for x in sites:
    for mu in range(d):
        for nu in range(mu+1,d):
            P.append((lid(x,mu),lid(step(x,mu),nu),lid(step(x,nu),mu),lid(x,nu)))
P=np.array(P)
# staple table: for link l in plaquette p, Re(plaq) = Re(q_l * S) ; build per (l,p) the 3 other links + conj pattern
def staple_terms(l):
    out=[]
    for p in np.where((P==l).any(1))[0]:
        a,b,c,e=P[p]
        if l==a: out.append(((b,0),(c,1),(e,1)))          # q_a * q_b * conj q_c * conj q_e
        elif l==b: out.append(((c,1),(e,1),(a,0)))        # Re(a b c^ e^) = Re(b c^ e^ a)
        elif l==c: out.append(((e,1),(a,0),(b,0),'conj')) # Re(a b c^ e^) = Re(conj(..)) = Re(c e a^ b^)... handled below
        else: out.append(((a,0),(b,0),(c,1),'conj2'))
    return out
# generic: Re(plaq) for link l = Re(q_l^{s} * W) where we compute W explicitly by cyclic rewriting; simpler: Re(q_l * K) with K from plaquette directly.
def plaq_staple(Q,p,l):
    a,b,c,e=P[p]; A,B,C,E=Q[a],Q[b],Q[c],Q[e]
    if l==a: return qmul(qmul(B,qconj(C)),qconj(E))          # Re(A*S)
    if l==b: return qmul(qmul(qconj(C),qconj(E)),A)          # Re(B*S)
    if l==c: return qconj(qmul(qconj(E),qmul(A,B)))          # Re(conj(C) * (E^ A B)) = Re(C * conj(E^ A B))... (Re(xy)=Re(yx), Re(conj z)=Re z)
    return qconj(qmul(A,qmul(B,qconj(C))))                    # Re(conj(E) * A B C^) -> Re(E * conj(A B C^))
plaqs_of=[np.where((P==l).any(1))[0] for l in range(NL)]
def staple_sum(Q,l):
    K=np.zeros(4)
    for p in plaqs_of[l]: K+=plaq_staple(Q,p,l)
    return K   # exponent beta*Re(q*K) = beta*<q, conj(K)>
def sample_vmf(Kc,kap):
    # Kc: unit mean direction (n,4); kap: (n,) ; density on S^3 ∝ exp(kap <q,mean>)
    n=len(kap); a0=np.empty(n); todo=np.arange(n)
    while len(todo):
        k=kap[todo]; r=rng.random(len(todo))
        x=1+np.log1p(-r*(1-np.exp(-2*k)))/k
        acc=rng.random(len(todo))<np.sqrt(np.clip(1-x*x,0,1))
        a0[todo[acc]]=x[acc]; todo=todo[~acc]
    v=rng.normal(size=(n,3)); v/=np.linalg.norm(v,axis=1,keepdims=True); v*=np.sqrt(1-a0**2)[:,None]
    a=np.concatenate([a0[:,None],v],1)
    return qmul(a,Kc)   # <a*m, m> = a0
def heatbath(Q,links,colors):
    for col in colors:
        Ks=np.array([staple_sum(Q,l) for l in col])
        Kc=qconj(Ks); k=np.linalg.norm(Kc,axis=1)
        Q[col]=sample_vmf(Kc/k[:,None],beta*k)
# colouring of a link set so links in one colour share no plaquette
def colour(links):
    S=set(links); cols=[]
    nb={l:set() for l in links}
    for l in links:
        for p in plaqs_of[l]:
            for m in P[p]:
                if m in S and m!=l: nb[l].add(m)
    c={}
    for l in links:
        used={c[m] for m in nb[l] if m in c}; k=0
        while k in used: k+=1
        c[l]=k
    return [np.array([l for l in links if c[l]==k]) for k in range(max(c.values())+1)]
t0=time.time()
Q=np.zeros((NL,4)); Q[:,0]=1
allc=colour(list(range(NL)))
for s in range(250): heatbath(Q,None,allc)
print(f"thermalised L={L} beta3={beta}: <plaq>={np.mean([np.sum(Q[P[p,0]]*qconj(plaq_staple(Q,p,P[p,0]))) for p in range(len(P))]):.4f}  ({time.time()-t0:.0f}s)",flush=True)
# gauge fix: midpoints (one odd coord): first half link -> 1; face/body centres: one link back along first odd direction -> 1
g=np.zeros((L**d,4)); g[:,0]=1
sidx=lambda x:(x[0]*L+x[1])*L+x[2]
def kind(x,mu): return 'path' if all(x[n]%2==0 for n in range(d) if n!=mu) else 'free'
fixed=set()
for nodd in [1,2,3]:
    for x in sites:
        if sum(c%2 for c in x)!=nodd: continue
        mu=[n for n in range(d) if x[n]%2][0]; y=step(x,mu,-1)
        g[sidx(x)]=qmul(g[sidx(y)],Q[lid(y,mu)]); fixed.add(lid(y,mu))
for x in sites:
    for mu in range(d):
        Q[lid(x,mu)]=qmul(qmul(g[sidx(x)],Q[lid(x,mu)]),qconj(g[sidx(step(x,mu))]))
assert max(abs(Q[l,0]-1) for l in fixed)<1e-9
# box [0,4]^3; free box links: kind free, not gauge fixed, endpoints in box, not both on one face
inbox=lambda x: all(0<=c<=4 for c in x)
def onface_same(x,y): return any((x[n]==y[n]) and x[n] in (0,4) for n in range(d))
box=[]
for x in itertools.product(range(5),repeat=d):
    for mu in range(d):
        y=list(x); y[mu]+=1; y=tuple(y)
        if not inbox(y): continue
        l=lid(x,mu)
        if kind(x,mu)=='free' and l not in fixed and not onface_same(x,y): box.append(l)
boxset=set(box)
# boundary links y: share a plaquette with a box link, not in box, not gauge-fixed (path first halves are gauge-fixed to 1 too)
firsthalf=set(lid(x,mu) for x in sites for mu in range(d) if all(c%2==0 for c in x))
bnd=sorted({m for l in box for p in plaqs_of[l] for m in P[p] if m not in boxset and m not in fixed and m not in firsthalf})
print(f"box free links |Λ| = {len(box)}, boundary links |∂Λ| = {len(bnd)}",flush=True)
bcols=colour(box)
# perturbations of a boundary link: q -> r q, r = rotation by theta about axes
rots=[]
for th in [np.pi/2, np.pi]:
    for ax in range(3):
        r=np.zeros(4); r[0]=np.cos(th/2); r[1+ax]=np.sin(th/2); rots.append(r)
        if th<np.pi: r2=r.copy(); r2[1+ax]*=-1; rots.append(r2)
rots=np.array(rots)
# for each boundary y: plaquettes containing y and some box link
ypl=[[p for p in plaqs_of[yv] if any(m in boxset for m in P[p])] for yv in bnd]
NS=int(sys.argv[3]) if len(sys.argv)>3 else 6000
for s in range(300): heatbath(Q,box,bcols)
U=np.zeros((NS,len(box),4),np.float32); LW=np.zeros((NS,len(bnd),len(rots)),np.float32)
for s in range(NS):
    heatbath(Q,box,bcols)
    U[s]=Q[box]
    for i,yv in enumerate(bnd):
        # Re(plaq) = Re(q_y * S_p); perturbed: Re(r q_y S_p)
        tot0=0; tot=np.zeros(len(rots))
        for p in ypl[i]:
            S=plaq_staple(Q,p,yv); qs=qmul(Q[yv],S)
            tot0+=qs[0]; tot+=qmul(rots,qs[None,:])[:,0]
        LW[s,i]=beta*(tot-tot0)
    if s%1000==0: print(f"  sample {s} ({time.time()-t0:.0f}s)",flush=True)
    if s>0 and s%10000==0: np.savez_compressed(f"ds_b{beta}_s{sys.argv[2]}.npz",U=U[:s],LW=LW[:s],box=np.array(box),bnd=np.array(bnd))
np.savez_compressed(f"ds_b{beta}_s{sys.argv[2] if len(sys.argv)>2 else 1}.npz",U=U,LW=LW,box=np.array(box),bnd=np.array(bnd))
print("saved",time.time()-t0)
