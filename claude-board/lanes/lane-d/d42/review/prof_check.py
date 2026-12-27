import numpy as np,sys
sys.path.insert(0,'lane-d/d42'); from rd import loadb, depth
from anA import profile
R='lane-d/d42-raw'
for n in (3,4):
  for bc in sys.argv[1:]:
    prof,pc,jc,dist=profile(f'{R}/A_n{n}_{bc}.bin',n)
    pc_,jc_,C,E,mF,vF,nb=loadb(f'{R}/A_n{n}_{bc}.bin')
    # honest bin error: treat each face as unit? use batch-level resampling of noise: compare with null = E-only
    s=" ".join(f"{k:.1f}:{v[0]:.5f}({v[1]:.5f},{v[2]})" for k,v in prof.items())
    print(f"n{n} {bc}: {s}")
