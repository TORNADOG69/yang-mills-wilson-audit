import time, sys
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from check_strong_coupling_z2_20261220 import sector_data
from check_midpoint_square_certificate_20261220 import run
for L in [(3,3),(4,3)]:
    t=time.time(); res=sector_data(*L,0.7); print(L,'sector_data',time.time()-t, [len(e) for e,_ in res], flush=True)
    for P in [20,40,60]:
        t=time.time(); o=run(res,P,1); print(P,o,time.time()-t,flush=True)
