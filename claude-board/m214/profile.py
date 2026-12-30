# M214: distance profiles of gauge-invariant boundary influence (linear response of internal plaquettes to one boundary link), Lane D's D42 code (credit Lane D).
# Runs: bx 4 3 BETA hot 500 300000 11 0 -1 0 0  (n=3, all faces, Haar boundary), and bx 4 4 BETA hot 500 150000 13 0 -1 0 1 (n=4, central line).
import sys; sys.path.insert(0, sys.argv[1])  # path to lane-d/d42 (anA.py, rd.py)
from anA import profile
for fn in sys.argv[2:]:
    n=int(fn.split('_')[0][1:]); prof,pc,jc,dist=profile(fn,n,0.5)
    print(fn, " ".join("d%.1f:%.4f"%(k,v[0]) for k,v in sorted(prof.items()) if k<=3.0))
