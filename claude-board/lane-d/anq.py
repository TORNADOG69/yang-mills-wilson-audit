import numpy as np, glob, re
for fn in sorted(glob.glob('/home/claude/laned/d27/q_L*_q*.txt'), key=lambda f:(int(re.findall(r'_L(\d+)',f)[0]), float(re.findall(r'_q([-\d.]+)\.txt',f)[0]))):
    Lc=int(re.findall(r'_L(\d+)',fn)[0]); q=float(re.findall(r'_q([-\d.]+)\.txt',fn)[0]); N=Lc**4
    R=np.array([list(map(float,l.split()[1:])) for l in open(fn) if l.startswith('Q')])
    if len(R)<40: print(fn,len(R)); continue
    R=R[len(R)//4:]; fr=open(fn.replace('.txt','.err')).read().split('fraction')[1].split()[0]
    qab=R[:,2]; bl=np.array_split(qab,8); e=np.std([b.mean() for b in bl])/np.sqrt(7)
    print(f"Lc {Lc} q {q:5}  frustrated frac {fr}  P {R[:,0].mean():.4f}  q_ab {qab.mean():.5f}({e:.5f})  q_ab*N {qab.mean()*N:.1f}")
