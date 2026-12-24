# X38: d=3 SU(2) pivot fiber over the fully frustrated center-valued coarse field; SO(3) axis correlations.
import numpy as np, sys
beta=float(sys.argv[1]); Lx=int(sys.argv[2]); NS=int(sys.argv[3]); GROUP=sys.argv[4] if len(sys.argv)>4 else 'SU2'
src=open('/home/claude/lc/x36/x36_fiber_ds.py').read()
src=src[:src.index("t0=time.time()")].replace("L=8; d=3",f"L={Lx}; d=3")
sys.argv=['x',str(beta),'5']
exec(src)
if GROUP=='U1':
    def sample_vmf(Kc,kap):
        th=rng.vonmises(0.0,kap); a=np.zeros((len(kap),4)); a[:,0]=np.cos(th); a[:,1]=np.sin(th)
        return qmul(a,Kc)
import time; t0=time.time()
Q=np.zeros((NL,4)); Q[:,0]=1
# gauge-fixed fiber: first halves = 1, pivots = V(X,mu) = +-1 (center), face/body-centre fixed links = 1
def Vsign(X,mu):
    X=[c//2 for c in X]
    return [1,(-1)**X[0],(-1)**(X[0]+X[1])][mu]
fixed=set(); piv=set(); first=set()
for x in sites:
    for mu in range(d):
        if all(x[n]%2==0 for n in range(d)): first.add(lid(x,mu))
        elif x[mu]%2==1 and all(x[n]%2==0 for n in range(d) if n!=mu):
            l=lid(x,mu); piv.add(l); Q[l]=np.array([Vsign(step(x,mu,-1),mu),0,0,0])
for x in sites:
    if sum(c%2 for c in x)>=2:
        mu=[n for n in range(d) if x[n]%2][0]; fixed.add(lid(step(x,mu,-1),mu))
free=[l for l in range(NL) if l not in fixed and l not in piv and l not in first]
# random start
q=rng.normal(size=(len(free),4))
if GROUP=='U1': q[:,2:]=0
Q[free]=q/np.linalg.norm(q,axis=1,keepdims=True)
cols=colour(free)
# check frustration: coarse plaquette product of V
# observables: at each coarse site X and plane (mu,nu): fine plaquette loop based at X
obs=[]
for X in sites:
    if any(c%2 for c in X): continue
    for mu in range(d):
        for nu in range(mu+1,d):
            obs.append((X,mu,nu,[lid(X,mu),lid(step(X,mu),nu),lid(step(X,nu),mu),lid(X,nu)]))
def loopvec(Q):
    out=[]
    for X,mu,nu,(a,b,c,e) in obs:
        w=qmul(qmul(qmul(Q[a],Q[b]),qconj(Q[c])),qconj(Q[e])); out.append(w)
    return np.array(out)
for s in range(400): heatbath(Q,free,cols)
Lc=Lx//2
pos=np.array([[c//2 for c in X] for X,mu,nu,_ in obs]); pl=np.array([3*mu+nu for X,mu,nu,_ in obs])
dvv=np.abs(pos[:,None,:]-pos[None,:,:]); dvv=np.minimum(dvv,Lc-dvv); dvv=np.sort(dvv,axis=2)
same=(pl[:,None]==pl[None,:])
keys=sorted({tuple(k) for k in dvv[same]})
kid=np.full(same.shape,-1)
for t,k in enumerate(keys): kid[same & (dvv==np.array(k)).all(2)]=t
series=[]; W0=[]
for s in range(NS):
    for k in range(5): heatbath(Q,free,cols)
    w=loopvec(Q); W0.append(w[:,0].mean()); n=w[:,1:] if GROUP=='SU2' else np.sign(w[:,1:2])
    G=n@n.T
    series.append([G[kid==t].mean() for t in range(len(keys))])
print(f"{GROUP} beta3={beta} L={Lx} NS={NS}: <1/2 tr loop> = {np.mean(W0):.3f} ({time.time()-t0:.0f}s)")
S=np.array(series); nblk=10
for t,key in enumerate(keys):
    a=S[:,t]; m=a[:len(a)//nblk*nblk].reshape(nblk,-1).mean(1)
    print(f"  coarse sep {key}: <n.n> = {a.mean():+.4f} ± {m.std()/np.sqrt(nblk):.4f}   normalised: {a.mean()/S[:,0].mean():+.3f}")
