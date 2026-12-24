import sys, numpy as np
from scipy.optimize import brentq
NOP=16; W=3
def parse(fns):
    A=[];K=[];X=[]
    for fn in fns:
        a=[];k=[];x=[]
        for l in open(fn):
            if l[0]=='A': a.append(np.array(l.split()[1:],float))
            elif l[0]=='K': k.append(np.array(l.split()[1:],float))
            elif l[0]=='X': x.append(float(l.split()[1]))
        n=min(len(a),len(k)); A+=a[:n]; K+=k[:n]; X+=x[:n]
    return np.array(A),np.array(K),np.array(X)
def corr(A,K,T,ops):
    D=W-1; Tm=T//2; A=A.reshape(len(A),NOP,T); K=K.reshape(len(K),NOP,T,D); inter=[t for t in range(T) if t%W]
    c=np.zeros(Tm+1)
    for o in ops:
        mu=A[:,o,inter].mean(); dA=A[:,o,:]-mu; cc=np.zeros(Tm+1); n=np.zeros(Tm+1); cs=np.zeros(Tm+1); ns=np.zeros(Tm+1)
        for t in inter:
            for d in range(D):
                if t+d<T and (t+d)%W and t//W==(t+d)//W: cs[d]+=K[:,o,t,d].mean()+(dA[:,t]*dA[:,t+d]).mean(); ns[d]+=1
        for i,t1 in enumerate(inter):
            for t2 in inter[i+1:]:
                if t1//W==t2//W: continue
                s=min(t2-t1,T-(t2-t1)); cc[s]+=(dA[:,t1]*dA[:,t2]).mean(); n[s]+=1
        c+=np.array([cc[s]/n[s] if n[s] else cs[s]/ns[s] for s in range(Tm+1)])
    return c
def mcosh(c,T):
    out=[]
    for t in range(len(c)-1):
        r=c[t+1]/c[t]
        try: out.append(brentq(lambda m: np.cosh(m*(t+1-T/2))/np.cosh(m*(t-T/2))-r,1e-6,30))
        except Exception: out.append(np.nan)
    return np.array(out)
def mdiff(c,T):  # removes a constant (sector-mixing) term: D(t)=C(t)-C(t+1), D(t) ~ cosh(m(t-T/2)) - cosh(m(t+1-T/2))
    D=c[:-1]-c[1:]; out=[]
    g=lambda m,t: np.cosh(m*(t-T/2))-np.cosh(m*(t+1-T/2))
    for t in range(len(D)-1):
        r=D[t+1]/D[t]
        try: out.append(brentq(lambda m: g(m,t+1)/g(m,t)-r,1e-4,30))
        except Exception: out.append(np.nan)
    return np.array(out)
def jk(A,K,f,nb=20):
    n=len(A)//nb*nb; bs=n//nb; full=f(A[:n],K[:n]); reps=[]
    for i in range(nb):
        m=np.ones(n,bool); m[i*bs:(i+1)*bs]=False; reps.append(f(A[:n][m],K[:n][m]))
    reps=np.array(reps); return full,np.sqrt((nb-1)*np.nanvar(reps,axis=0))
for fn in sys.argv[1:]:
    A,K,X=parse([fn]); T=A.shape[1]//NOP; import re; L=int(re.search(r'_L(\d+)',fn).group(1))
    tau=A.reshape(len(A),NOP,T)[:,15,[t for t in range(T) if t%W]]
    print(f"{fn}: nouter={len(A)} plaq={X.mean():.5f} L={L} T={T} <tau>={tau.mean():.3f} <|tau|>={np.abs(tau).mean():.3f} frac(tau>0)={(tau>0).mean():.3f} sign changes along MC time (slice 1)={int((np.diff(np.sign(tau[:,0]))!=0).sum())}")
    for name,ops in (('e=0 A1',[0]),('e=0 E',[1,2]),('flux',list(range(3,15))),('tau',[15])):
        c,ce=jk(A,K,lambda a,k: corr(a,k,T,ops)/corr(a,k,T,ops)[0])
        m,me=jk(A,K,lambda a,k: mcosh(corr(a,k,T,ops),T))
        print(f"  {name:7s} C/C0: "+" ".join(f"{x:.4f}({y:.4f})" for x,y in zip(c[:6],ce[:6])))
        print(f"  {name:7s} E*P (=m_cosh*L): "+" ".join(f"{x*L:.2f}({y*L:.2f})" for x,y in zip(m[:6],me[:6])))
        if name=='e=0 A1':
            m,me=jk(A,K,lambda a,k: mdiff(corr(a,k,T,ops),T))
            print(f"  {name:7s} E*P constant-removed: "+" ".join(f"{x*L:.2f}({y*L:.2f})" for x,y in zip(m[:5],me[:5])))
