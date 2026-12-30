import sys,numpy as np
NOB=7;L=16;H=8;names=['P','Sh','T2','S2','T4','S4','C2ctl']
def load(fn):
    recs=[];cur={}
    for line in open(fn):
        t=line.split();tag=t[0];v=np.array([float(x) for x in t[1:]])
        if tag=='F' and cur: recs.append(cur);cur={}
        cur[tag]=v
    if 'A3' in cur: recs.append(cur)
    n=len(recs);F=np.array([r['F'] for r in recs]).reshape(n,NOB,L);M=np.array([[r['M%d'%i] for i in range(4)] for r in recs]).reshape(n,4,NOB,L)
    A=np.array([[r['A%d'%i] for i in range(4)] for r in recs]).reshape(n,4,NOB,2,H);return n,F,M,A
def cross(X,Y):
    out=np.zeros(X.shape[:-1]+(2,H))
    for par in (0,1):
        for d in range(H): out[...,par,d]=np.mean([X[...,t]*Y[...,(t+d)%L] for t in range(par,L,2)],axis=0)
    return out.mean(-2)  # parity average
def jk(fun,n,nb=8):
    idx=np.array_split(np.arange(n),nb);full=fun(np.arange(n));js=np.array([fun(np.setdiff1d(np.arange(n),i)) for i in idx])
    return full,np.sqrt((nb-1)/nb*((js-js.mean(0))**2).sum(0)),js
res={}
for b in sys.argv[1:]:
    n,F,M,A=load(f'runs2/b{b}.out')
    full=lambda s:cross(F[s],F[s]).mean(0)-cross(F[s].mean(0),F[s].mean(0))
    ca=0.5*(A[:,0]+A[:,1]).mean(-2)-0.5*(cross(M[:,0],M[:,1])+cross(M[:,1],M[:,0]))
    cond=lambda s:ca[s].mean(0)
    Cf,Cfe,Cfj=jk(full,n);Cc,Cce,Ccj=jk(cond,n)
    eq=[(M[:,0,ob].mean(),M[:,1,ob].mean(),M[:,2,ob].mean(),M[:,0,ob].mean(1).std()/np.sqrt(n)) for ob in range(NOB)]
    res[b]=(n,Cf,Cfe,Cfj,Cc,Cce,Ccj,eq)
    print(f"=== beta {b}, nV {n}")
    for ob in range(NOB):
        e=eq[ob]; print(f" {names[ob]:6s} eq U {e[0]:+.4f} U'(Haar) {e[1]:+.4f} U''(cold) {e[2]:+.4f} (+-{e[3]:.4f})")
        print("   full: "+" ".join(f"{Cf[ob,d]:+.2e}({Cfe[ob,d]:.0e})" for d in range(7)))
        print("   cond: "+" ".join(f"{Cc[ob,d]:+.2e}({Cce[ob,d]:.0e})" for d in range(7)))
