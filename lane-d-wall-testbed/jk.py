import sys, math
def jk(vals, f=None, nb=8):
    n=len(vals); nb=min(nb,n); bs=n//nb; vals=vals[:nb*bs]
    if f is None: f=lambda rows: sum(r for r in rows)/len(rows)
    full=f(vals); est=[f(vals[:i*bs]+vals[(i+1)*bs:]) for i in range(nb)]
    m=sum(est)/nb; return full, math.sqrt((nb-1)/nb*sum((e-m)**2 for e in est))
for fn in sys.argv[1:]:
    F=[list(map(float,l.split()[1:])) for l in open(fn) if l.startswith('F ')]
    col=lambda i: [r[i] for r in F]
    d,de=jk(col(0)); ua,uae=jk(col(1)); um,ume=jk(col(2)); dfc,dfe=jk(col(5)); chi,chie=jk(col(7))
    ratio,re_=jk(F, lambda rows: 2*sum(r[2] for r in rows)/sum(r[5] for r in rows))
    imp,ie=jk(F, lambda rows: 1-sum(r[2] for r in rows)/sum(r[1] for r in rows))
    mx=max(r[8] for r in F)
    print(f"{fn.split('/')[-1]:18s} n={len(F):2d} delta={d:.4f}({de:.4f}) Uact={ua:.5f}({uae:.5f}) Umin<={um:.5f}({ume:.5f}) "
          f"SA_gain={100*imp:.1f}%({100*ie:.1f}) 2Umin/(1-|t|)={ratio:.3f}({re_:.3f}) chi={chi:.1f}({chie:.1f}) maxC={mx:.0f}")
