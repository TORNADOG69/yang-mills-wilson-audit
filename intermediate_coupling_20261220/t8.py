import sys; sys.path.insert(0,'intermediate_coupling_20261220')
import ic_count as ic, math, time, mpmath as mp
from ic_rate_helpers import zmap, weights
beta=mp.mpf(sys.argv[1])
u,Whp,Wi,_=weights(beta); print("u",u,"Whp/u",Whp/u,"Wi/u",Wi/u)
for name,(D,xh,bT,bS) in {'uniform':(0.0,0.034843,1.19,1.19),'time':(3.0,0.042136,1.42,1.155)}.items():
    for bnh in (1.0,1.5,2.0,3.0,5.0,8.0):
        ic.BNH=bnh; t=time.time()
        r=ic.feasible_fixedB(zmap(beta,xh*0.98,D),bT,bS)
        print(name,bnh,r[0],r[4],{k:round(v,5) for k,v in r[1].items()},round(time.time()-t),flush=True)
        if r[0]: break
