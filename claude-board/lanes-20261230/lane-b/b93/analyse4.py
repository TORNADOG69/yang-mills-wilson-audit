import glob,re,math,collections
R=collections.defaultdict(dict)
for f in glob.glob('runs4/*.out'):
    m=re.match(r'runs4/b([\d.]+)_m(\d)_e(\d)_s(\d+)\.out',f); b,mo,e,s=m.group(1),int(m.group(2)),int(m.group(3)),int(m.group(4))
    P={};W={}
    for x in open(f):
        t=x.split()
        if not t or t[0] in('#','sheet'): continue
        if t[0]=='wall': W[int(t[1])]=(float(t[2]),float(t[3]))
        elif len(t)==3: P[int(t[0])]=(float(t[1]),float(t[2]))
    R[(b,mo,s)][e]=(P,W)
for b in ['1.5','2.0','2.4']:
    for mo in [0,1]:
        ks=[k for k in R if k[0]==b and k[1]==mo and 6 in R[k] and 1 in R[k]]
        for lab,ix in [('all plaq',0),('wall plaq',1)]:
            row=[]
            for r in range(4):
                d=[R[k][6][ix][r][0]-R[k][1][ix][r][0] for k in ks]; er=[math.hypot(R[k][6][ix][r][1],R[k][1][ix][r][1]) for k in ks]
                row.append(f"{sum(d)/len(d):+.4f}({math.sqrt(sum(x*x for x in er))/len(er):.4f})")
            print(f"beta {b} mode {mo} {lab:9s} soft wall minus cold, r0..3: "+"  ".join(row))
