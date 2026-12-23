import sys,numpy as np
fn=sys.argv[1]; L=int(sys.argv[2]); col=sys.argv[3] if len(sys.argv)>3 else 'A'
d=np.loadtxt(fn); off=3+(L if col=='A' else 0); s=d[:,off:off+L]
s=s-s.mean()
def C(x):
    return np.array([np.mean([np.mean(x[:,t]*x[:,(t+dt)%L]) for t in range(L)]) for dt in range(L//2+1)])
nb=10; n=len(s)//nb*nb; blocks=np.array_split(s[:n],nb)
full=C(s[:n]); jk=[C(np.concatenate([b for j,b in enumerate(blocks) if j!=i])) for i in range(nb)]
def meff(c): return np.array([np.arccosh((c[t-1]+c[t+1])/(2*c[t])) if t+1<len(c) and c[t]>0 and (c[t-1]+c[t+1])/(2*c[t])>1 else np.nan for t in range(1,len(c)-1)])
m=meff(full); mj=np.array([meff(c) for c in jk]); err=np.sqrt((nb-1)*np.nanmean((mj-np.nanmean(mj,0))**2,0))
print(fn,col,"C(t)/C(0):",np.round(full/full[0],4))
print("  m_eff(t=1..):",np.round(m,3),"+-",np.round(err,3))
