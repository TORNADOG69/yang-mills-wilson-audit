import glob,re,math,collections
def load(folder):
    R=collections.defaultdict(dict)
    for f in glob.glob(folder+'/*.out'):
        m=re.match(folder+r'/b([\d.]+)_m(\d)_e(\d)_s(\d+)\.out',f)
        if not m: continue
        b,mo,e,s=m.group(1),int(m.group(2)),int(m.group(3)),int(m.group(4))
        prof={}; sheet=None
        for x in open(f):
            t=x.split()
            if not t or t[0]=='#': continue
            if t[0]=='sheet': sheet=(float(t[1]),float(t[2])); continue
            if len(t)==3: prof[int(t[0])]=(float(t[1]),float(t[2]))
        R[(b,mo,s)][e]=(prof,sheet)
    return R
names={1:'cold',2:'hot',4:'vortex',5:'puregauge'}
for folder,b in [('runs','2.4'),('runs3','2.4')]:
    R=load(folder)
    for mo in [0,1,2,3]:
        ks=[k for k in R if k[0]==b and k[1]==mo]
        if not ks: continue
        print(f"{folder} beta {b} mode {mo}: P0(thermal ext) = {sum(R[k][0][0][0][0] for k in ks)/len(ks):.4f}")
        for e in [1,2,4,5]:
            row=[]
            for r in range(4):
                d=[R[k][e][0][r][0]-R[k][0][0][r][0] for k in ks if e in R[k]]
                er=[math.hypot(R[k][e][0][r][1],R[k][0][0][r][1]) for k in ks if e in R[k]]
                row.append(f"{sum(d)/len(d):+.4f}({math.sqrt(sum(x*x for x in er))/len(er):.4f})")
            sh=[R[k][0][1][0]-R[k][e][1][0] for k in ks if e in R[k] and R[k][e][1]]
            print(f"   {names[e]:9s} r0..3: "+"  ".join(row)+(f"   sheet dW {sum(sh)/len(sh):+.4f}" if sh else ""))
