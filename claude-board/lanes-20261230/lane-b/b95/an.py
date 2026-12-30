import sys, numpy as np
L=int(sys.argv[2]); NOB=7; K=NOB*L; H=L//2
names=['P','Sh','T2','S2','T4','S4','C2(control)']
recs=[]; cur={}
for line in open(sys.argv[1]):
    t=line.split(); tag=t[0]; v=np.array([float(x) for x in t[1:]])
    if tag=='F' and cur: recs.append(cur); cur={}
    cur[tag]=v
if 'A3' in cur: recs.append(cur)
nV=len(recs); F=np.array([r['F'] for r in recs]).reshape(nV,NOB,L); M=np.array([[r['M%d'%i] for i in range(4)] for r in recs]).reshape(nV,4,NOB,L)
A=np.array([[r['A%d'%i] for i in range(4)] for r in recs]).reshape(nV,4,NOB,2,H); W=np.array([r['W'] for r in recs]).reshape(nV,NOB,3)
def cross(X,Y):  # per V: (1/H) sum_{t=par} X_t Y_{t+d}
    out=np.zeros(X.shape[:-1]+(2,H))
    for par in (0,1):
        for d in range(H): out[...,par,d]=np.mean([X[...,t]*Y[...,(t+d)%L] for t in range(par,L,2)],axis=0)
    return out
def stats(per,mu_sub=None):
    # per: (nV, ...) per-V quantity; jackknife over 10 blocks
    nb=min(10,nV); idx=np.array_split(np.arange(nV),nb)
    full=per.mean(0); jk=np.array([np.delete(per,i,0).mean(0) for i in idx])
    if mu_sub is not None:
        full=full-mu_sub(np.arange(nV)); jk=np.array([jk[k]-mu_sub(np.setdiff1d(np.arange(nV),idx[k])) for k in range(nb)])
    err=np.sqrt((nb-1)/nb*((jk-jk.mean(0))**2).sum(0)); return full,err,jk
# full (master, ordinary heat bath)
def musub_F(sel):
    mu=F[sel].mean(0); return cross(mu,mu)
Cf,Cfe,Cfj=stats(cross(F,F),musub_F)
# conditional, symmetrised pair (U,U')
ca=0.5*(A[:,0]+A[:,1])-0.5*(cross(M[:,0],M[:,1])+cross(M[:,1],M[:,0]))
cb=0.5*(A[:,2]+A[:,3])-0.5*(cross(M[:,2],M[:,3])+cross(M[:,3],M[:,2]))
Cc,Cce,Ccj=stats(ca)
S2,S2e,_=stats(ca*cb)
print(f"nV = {nV}")
print("equilibrium: replica means (all t) U | U'(Haar) | U''(cold) | U'''(Haar); burn windows of U' (thirds)")
for ob in range(NOB):
    mm=[M[:,i,ob].mean() for i in range(4)]; print(f"  {names[ob]:12s} "+" ".join(f"{x:+.5f}" for x in mm)+"  | burn "+" ".join(f"{x:+.5f}" for x in W[:,ob].mean(0))+f"  (err of U mean ~{M[:,0,ob].mean(1).std()/np.sqrt(nV):.5f})")
for ob in range(NOB):
    print(f"\n{names[ob]}: d, parity | C_full(err) | C_cond(err) | ratio | spread E[Cov^2]^1/2")
    for par in (0,1):
        for d in range(H):
            sp=np.sqrt(max(S2[ob,par,d],0))
            print(f"  d={d} p={par} | {Cf[ob,par,d]:+.3e}({Cfe[ob,par,d]:.1e}) | {Cc[ob,par,d]:+.3e}({Cce[ob,par,d]:.1e}) | {Cc[ob,par,d]/Cf[ob,par,d] if Cf[ob,par,d]!=0 else 0:+.3f} | {sp:.2e} (S2 {S2[ob,par,d]:+.1e}+-{S2e[ob,par,d]:.0e})")
    # rates per block ln C(d)/C(d+2), averaged over parity
    for nm,C,Cj in (('full',Cf,Cfj),('cond',Cc,Ccj)):
        row=[]
        for d in range(2,H-2):
            c=C[ob,:,d].mean(); c2=C[ob,:,d+2].mean(); j=Cj[:,ob,:,d].mean(1); j2=Cj[:,ob,:,d+2].mean(1)
            if c>0 and c2>0 and (j>0).all() and (j2>0).all():
                r=np.log(c/c2); rj=np.log(j/j2); nb=len(rj); e=np.sqrt((nb-1)/nb*((rj-rj.mean())**2).sum()); row.append(f"d{d}->{d+2}: {r:.2f}({e:.2f})")
            else: row.append(f"d{d}->{d+2}: n/a")
        print(f"  rate {nm}: "+"  ".join(row))
