import sys; sys.path.insert(0,'intermediate_coupling_20261220')
import ic_count as ic, math, time
ic.CL=('h',); ic.STATES={lt: ic.all_states(lt) for lt in ('T','S')}
def feas(x,D,bT,bS):
    z={('t','h'):2*x,('s','h'):2*x*math.exp(-D)}
    r=ic.feasible_fixedB(z,bT,bS); return r[0], r
def xmax(D):
    # coordinate search over (bT,bS) maximizing x
    bT,bS=1.25,1.25; x=0.03
    step=0.08
    while step>0.004:
        improved=False
        for (dT,dS) in ((0,0),(step,0),(-step,0),(0,step),(0,-step),(step,step),(-step,-step)):
            cT,cS=bT+dT,bS+dS
            if min(cT,cS)<1: continue
            # largest x feasible at (cT,cS) by bisection
            lo,hi=x*0.9,x*1.3
            if not feas(lo,D,cT,cS)[0]: continue
            for _ in range(14):
                mid=(lo+hi)/2
                if feas(mid,D,cT,cS)[0]: lo=mid
                else: hi=mid
            if lo>x*1.0001: x,bT,bS,improved=lo,cT,cS,True
        if not improved: step/=2
    return x,bT,bS
for D in (0.0,1.0,3.0,50.0):
    t=time.time(); x,bT,bS=xmax(D); ok,r=feas(x*0.999,D,bT,bS)
    print(f"Delta={D} x_max={x:.6f} c=log(1/x)={math.log(1/x):.4f} bT={bT:.4f} bS={bS:.4f} ea={r[1]} ok(0.999x)={ok} t={time.time()-t:.0f}s",flush=True)
