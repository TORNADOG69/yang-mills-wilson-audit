# B93: Delta(r) = <P>_ext(r) - <P>_thermal(r), same beta/mode/seed (same thermal start and same coarse data V); averaged over seeds.
import glob,re,math,collections
D=collections.defaultdict(dict)
for f in glob.glob('runs/*.out'):
    m=re.match(r'runs/b([\d.]+)_m(\d)_e(\d)_s(\d+)\.out',f); b,mo,e,s=m.group(1),int(m.group(2)),int(m.group(3)),int(m.group(4))
    D[(b,mo,s)][e]={int(x.split()[0]):(float(x.split()[1]),float(x.split()[2])) for x in open(f) if not x.startswith('#')}
names={1:'cold',2:'hot',4:'vortex',5:'gauge-ctl'}
for b in ['1.5','2.0','2.4']:
  for mo in [0,1]:
    seeds=[k for k in D if k[0]==b and k[1]==mo and 0 in D[k]]
    if not seeds: continue
    for e in [1,2,4,5]:
      ss=[k for k in seeds if e in D[k]]
      if not ss: continue
      out=[]
      for r in range(5):
        if r not in D[ss[0]][0]: continue
        d=[D[k][e][r][0]-D[k][0][r][0] for k in ss]; er=[math.hypot(D[k][e][r][1],D[k][0][r][1]) for k in ss]
        out.append(f"r{r} {sum(d)/len(d):+.4f}({math.sqrt(sum(x*x for x in er))/len(er):.4f})")
      print(f"beta {b} {'COND' if mo else 'free'} {names[e]:9s} [{len(ss)} seeds] "+"  ".join(out))
