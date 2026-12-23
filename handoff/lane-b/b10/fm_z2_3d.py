# FM test (N): 3D Z2 gauge, L^3 periodic, near beta_c. Conditional measure given decimation block spins V_{X,mu} = s_{2X,mu} s_{2X+mu,mu}.
# Pair updates (flip both links of a coarse-line pair, keeps V) + heatbath on fluctuation (off-line) links.
# Observable: O(t) = sum over (1,2)-plaquettes in the slice x3 = t (t odd -> all four links are fluctuation links).
# Output: connected slice correlator C(r)/C(0), r = 2,4,6, unconditional vs conditional (averaged over a few V).
import numpy as np, sys
L=int(sys.argv[1]); beta=float(sys.argv[2]); NV=int(sys.argv[3]); NS=int(sys.argv[4]); seed=int(sys.argv[5])
rng=np.random.default_rng(seed); D=3
s=np.ones((D,L,L,L),np.int8)
X=np.indices((L,L,L)); par=X.sum(0)%2
def staple(mu):
    A=np.zeros((L,L,L))
    for nu in range(D):
        if nu==mu: continue
        A+=np.roll(s[nu],-1,axis=mu)*np.roll(s[mu],-1,axis=nu)*s[nu]
        b=np.roll(s[nu],1,axis=nu)
        A+=np.roll(b,-1,axis=mu)*np.roll(s[mu],1,axis=nu)*b
    return A
line=np.zeros((D,L,L,L),bool); pairfirst=np.zeros((D,L,L,L),bool)
for mu in range(D):
    tr=np.ones((L,L,L),bool)
    for nu in range(D):
        if nu!=mu: tr&=(X[nu]%2==0)
    line[mu]=tr; pairfirst[mu]=tr&(X[mu]%2==0)
def sweep(cond):
    for mu in range(D):
        for p in (0,1):
            A=staple(mu); m=(par==p)
            if cond: m=m&~line[mu]
            pp=1/(1+np.exp(-2*beta*A)); new=np.where(rng.random(A.shape)<pp,1,-1).astype(np.int8)
            s[mu]=np.where(m,new,s[mu])
        if cond:
            A=staple(mu); Ap=np.roll(A,-1,axis=mu)        # staple of the second link of the pair (at x+mu)
            sp=np.roll(s[mu],-1,axis=mu)
            dE=-2*beta*(s[mu]*A+sp*Ap)                    # change of beta*sum(plaq) when both links flip
            acc=pairfirst[mu]&(np.log(rng.random(A.shape))<dE)
            s[mu]=np.where(acc,-s[mu],s[mu])
            sec=np.roll(acc,1,axis=mu); s[mu]=np.where(sec,-s[mu],s[mu])
def slices():
    P=s[0]*np.roll(s[1],-1,axis=0)*np.roll(s[0],-1,axis=1)*s[1]   # (1,2) plaquettes
    return P.sum(axis=(0,1))   # per x3
def corr(series):
    S=np.array(series); S=S-S.mean(0)
    out=[]
    for r in (0,2,4,6):
        c=np.mean([np.mean(S[:,t]*S[:,(t+r)%L]) for t in range(1,L,2)]); out.append(c)
    return np.array(out)
for i in range(300): sweep(False)
series=[]
for i in range(NS):
    sweep(False); series.append(slices())
cu=corr(series)
print(f"# Z2 3D L={L} beta={beta}: plaq={np.mean(series)/L**2/L:.4f}  UNCONDITIONED C(r)/C(0) r=2,4,6: {(cu[1:]/cu[0]).round(4)}",flush=True)
cc=np.zeros(4)
for v in range(NV):
    for i in range(30): sweep(False)
    s0=s.copy(); series=[]
    for i in range(100): sweep(True)
    for i in range(NS):
        sweep(True); series.append(slices())
    c=corr(series); cc+=c
    Vchk=(s[0]*np.roll(s[0],-1,axis=0))[pairfirst[0]]; V0=(s0[0]*np.roll(s0[0],-1,axis=0))[pairfirst[0]]
    print(f"  V#{v}: conditional C(r)/C(0) = {(c[1:]/c[0]).round(4)}   (V preserved: {np.all(Vchk==V0)})",flush=True)
    s[:]=s0
print(f"# CONDITIONAL average C(r)/C(0): {(cc[1:]/cc[0]).round(4)}",flush=True)
