# classical quadratic cost: min |curl a|^2 + kap |v-Qa|^2, one cell with coarse momentum k in {0,pi}; d=4
import numpy as np, itertools
class SM:
    def __init__(o,v,rc,shape): o.v=np.array(v,float);o.r=np.array(rc[0]);o.c=np.array(rc[1]);o.s=shape
    def f(o,x): return np.bincount(o.r,o.v*x[o.c],o.s[0])
    def t(o,y): return np.bincount(o.c,o.v*y[o.r],o.s[1])
    def d(o): return np.array([o.t(e) for e in np.eye(o.s[0])])
def cg(op,b):
    x=np.zeros_like(b);r=b.copy();p=r.copy();rr=r@r;r0=rr
    for i in range(6000):
        Ap=op(p);al=rr/(p@Ap);x+=al*p;r-=al*Ap;n=r@r
        if n<1e-20*r0: return x
        p=r+n/rr*p;rr=n
    raise Exception('cg')
d=4;E=np.eye(d,dtype=int)
def run(L,kv,m0,kap,avg=True):
    h=L//2;ns=L**d;idx=lambda s:int(np.ravel_multi_index(tuple(s),(L,)*d))
    def wrap(s):
        s=np.array(s);q=s//L;return idx(s%L),(-1)**int((q*kv).sum()%2)
    r,c,v=[],[],[];row=0
    for s in itertools.product(range(L),repeat=d):
        s=np.array(s)
        for m in range(d):
            for k in range(m+1,d):
                for (t,mm,sg) in ((s,m,1),(s+E[m],k,1),(s+E[k],m,-1),(s,k,-1)):
                    i,z=wrap(t);r.append(row);c.append(i*d+mm);v.append(sg*z)
                row+=1
    C=SM(v,(r,c),(row,ns*d))
    r,c,v=[],[],[];row=0
    for s in itertools.product(range(L),repeat=d):
        if all(i==h for i in s): continue
        for m in range(d):
            i,z=wrap(s);r.append(row);c.append(i*d+m);v.append(z)
            i,z=wrap(np.array(s)-E[m]);r.append(row);c.append(i*d+m);v.append(-z)
        row+=1
    G=SM(v,(r,c),(row,ns*d))
    r,c,v=[],[],[]
    def tree(cen,t,m,wt):
        s=np.array(cen)
        for a in range(d):
            while s[a]!=t[a]:
                if t[a]>s[a]: i,z=wrap(s);r.append(m);c.append(i*d+a);v.append(wt*z);s=s+E[a]
                else: s=s-E[a];i,z=wrap(s);r.append(m);c.append(i*d+a);v.append(-wt*z)
    cen=np.array([h]*d)
    for m in range(d):
        W=list(itertools.product(range(-h,h+1),repeat=d-1)) if avg else [(0,)*(d-1)]
        for w in W:
            t=cen.copy();t[[i for i in range(d) if i!=m]]+=w;t[m]+=h
            wt=1/len(W);tree(cen,t,m,wt);i,z=wrap(t);r.append(m);c.append(i*d+m);v.append(wt*z);tree(cen+L*E[m],t+E[m],m,-wt)
    Q=SM(v,(r,c),(d,ns*d))
    Qd=Q.d();op=lambda x:C.t(C.f(x))+G.t(G.f(x))+Q.t(Q.f(x))
    X=np.array([cg(op,Qd[j]) for j in range(d)]).T
    g=Qd@X      # Q (A0+Q^TQ)^-1 Q^T ; effective: S(kap=1)=I-g ; hard S=g^-1-I
    S1=np.eye(d)-g; Sh=np.linalg.inv(g)-np.eye(d)
    S=S1 if kap==1 else Sh
    e=np.zeros(d);e[m0]=1
    curl=sum((2*kv[k])**2 for k in range(d) if k!=m0)
    return S[m0,m0]/curl
for avg in (True,False):
  for m0,kv in ((0,(0,1,0,0)),(3,(1,0,0,0)),(0,(0,1,1,1)),(3,(1,1,1,0))):
    print("avg" if avg else "onepath","dir",m0,"k",kv,[ (L,round(run(L,np.array(kv),m0,0,avg),4),round(run(L,np.array(kv),m0,1,avg),4)) for L in (3,5,7,9)],flush=True)
