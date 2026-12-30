import sys,numpy as np
NOB=4;L=10;H=5;NW=5;WL=np.array([50,100,200,400,750]);names=['Ps(smeared plaq)','T2s(smeared 2x2 odd)','S2s(its sign)','P(plain plaq)']
def load(fn):
    recs=[];cur={}
    for line in open(fn):
        t=line.split();tag=t[0];v=np.array([float(x) for x in t[1:]])
        if tag=='F' and cur: recs.append(cur);cur={}
        cur[tag]=v
    if cur and 'A2_4' in cur: recs.append(cur)
    n=len(recs)
    M=np.array([[[r[f'M{i}_{w}'] for w in range(NW)] for i in range(3)] for r in recs]).reshape(n,3,NW,NOB,L)
    A=np.array([[[r[f'A{i}_{w}'] for w in range(NW)] for i in range(3)] for r in recs]).reshape(n,3,NW,NOB,2,H)
    return n,M,A
def cross(X,Y):
    out=np.zeros(X.shape[:-1]+(H,))
    for d in range(H): out[...,d]=np.mean([X[...,t]*Y[...,(t+d)%L] for t in range(L)],axis=0)
    return out
def jk(fun,n,nb=10):
    idx=np.array_split(np.arange(n),nb);f=fun(np.arange(n));js=np.array([fun(np.setdiff1d(np.arange(n),i)) for i in idx]);return f,np.sqrt((nb-1)/nb*((js-js.mean(0))**2).sum(0)),js
def rate(f,js,d):
    if f[d]<=0 or f[d+2]<=0 or (js[:,d]<=0).any() or (js[:,d+2]<=0).any(): return None
    r=np.log(f[d]/f[d+2]);rj=np.log(js[:,d]/js[:,d+2]);nb=len(rj);return r,np.sqrt((nb-1)/nb*((rj-rj.mean())**2).sum())
out={}
for b in sys.argv[1:]:
    n,M,A=load(f'runs3/b{b}.out'); wts=WL/WL.sum()
    mu=(M[:,0]*wts[None,:,None,None]).sum(1).mean((0,2))  # global mean per observable
    A=A-0  
    M0=(M[:,0]*wts[None,:,None,None]).sum(1); A0=(A[:,0]*wts[None,:,None,None,None]).sum(1).mean(-2)  # parity avg
    print(f"=== beta {b}  nV {n}")
    for ob in range(NOB):
        eq=" ".join(f"w{w}: B {M[:,1,w,ob].mean()-M[:,0,w,ob].mean():+.4f} C {M[:,2,w,ob].mean()-M[:,0,w,ob].mean():+.4f}" for w in range(NW))
        print(f" {names[ob]}: mean exact {M0[:,ob].mean():.4f}; offsets vs exact by window: {eq}")
        full=lambda s:A0[s,ob].mean(0)-cross(M0[s,ob].mean(0),M0[s,ob].mean(0))
        Cf,Cfe,Cfj=jk(full,n)
        print(f"   full     : "+" ".join(f"{Cf[d]:+.2e}({Cfe[d]:.0e})" for d in range(H))+"   rates d1->3, d2->4: "+" ".join(f"{x[0]:.2f}({x[1]:.2f})" if x else "n/a" for x in (rate(Cf,Cfj,1),rate(Cf,Cfj,2))))
        for r,lab in ((1,'from-U'),(2,'fresh ')):
            for w in (3,4):
                m0c=M0[:,ob]-mu[ob]; mrc=M[:,r,w,ob]-mu[ob]; one=np.ones_like(m0c)
                A0c=A0[:,ob]-mu[ob]*(cross(M0[:,ob],one)+cross(one,M0[:,ob]))+mu[ob]**2
                c=lambda s,A0c=A0c,m0c=m0c,mrc=mrc:(A0c[s]-0.5*(cross(m0c[s],mrc[s])+cross(mrc[s],m0c[s]))).mean(0)
                Cc,Cce,Ccj=jk(c,n)
                print(f"   cond {lab} w{w}: "+" ".join(f"{Cc[d]:+.2e}({Cce[d]:.0e})" for d in range(H))+"   rates: "+" ".join(f"{x[0]:.2f}({x[1]:.2f})" if x else "n/a" for x in (rate(Cc,Ccj,1),rate(Cc,Ccj,2))))
