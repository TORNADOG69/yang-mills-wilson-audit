exec(open('proxy.py').read().split("for name,kw in variants.items():")[0])
def xcross(a,**kw):
    ns=np.arange(2,90); zs=np.array([z(n,a,**kw) for n in ns]); i=np.where(zs<=0.022)[0][0]
    n=ns[i-1]+(np.log(zs[i-1])-np.log(0.022))/(np.log(zs[i-1])-np.log(zs[i])); return n*a
V={'masses +5%':dict(gb=[(M*1.05,g) for M,g in GB_full]),'masses -5%':dict(gb=[(M*0.95,g) for M,g in GB_full]),
   'min set':dict(gb=GB_min),'+Hagedorn tail Mc 6.5':dict(gb=GB_full,hag=(0.8,0.72,6.5)),'torelon sigma L only (no -pi/3L)':None}
for k,kw in V.items():
    if kw is None: continue
    print(f"{k:24s} "+"  ".join(f"b{b}: {xcross(a,**kw):.3f}" for b,a in asqs.items()))
for f in (0.97,1.03):
    print(f"a sqrt(sigma) x{f}: "+"  ".join(f"b{b}: {xcross(a*f,gb=GB_full)/f:.3f} (phys with true a)" for b,a in asqs.items()))
