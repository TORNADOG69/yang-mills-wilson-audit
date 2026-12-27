import numpy as np,sys
sys.path.insert(0,'lane-d/d42'); from rd import loadb, depth
R='lane-d/d42-raw'
for n in (2,3,4):
  for bc in ('cold','center','hash','flux3.14159265','hot','axis'):
    pc,jc,C,E,mF,vF,nb=loadb(f'{R}/A_n{n}_{bc}.bin')
    z=C/E
    # also chi2 using pooled error per (p,j) (avoid t-dist heavy tail)
    zp=C/np.sqrt((E**2).mean())
    print(f"n{n} {bc:15s} nbat {nb} rms z {np.sqrt((z**2).mean()):.3f} (t9 expect 1.134)  rms C/pooledE {np.sqrt((zp**2).mean()):.3f}  frac|z|>4 {np.mean(np.abs(z)>4):.4f}")
