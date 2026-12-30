import re,glob,collections,sys
d=collections.defaultdict(list)
for f in sys.argv[1:]:
    for l in open(f):
        h=re.match(r"g (\d) L (\d+) beta ([\d.]+) theta ([\d.]+)",l)
        if h[1]=='2': d[float(h[3]),int(h[2]),float(h[4])].append({int(a):(float(b),float(c)) for a,b,c in re.findall(r" (\d+):(-?[\d.]+)\(([\d.]+)\)",l)})
A={2.2:.21,2.3:.165,2.4:.12,2.5:.085}
for k,v in sorted(d.items()):
    m={z:(sum(r[z][0] for r in v)/len(v),sum(r[z][1]**2 for r in v)**.5/len(v)) for z in v[0]}
    z=.33/A[k[0]];i=int(z+1e-9);w=z-i;s=""
    if i+1 in m: s="D(.33 fm) %.3f(%.3f)"%((1-w)*m[i][0]+w*m[i+1][0],(((1-w)*m[i][1])**2+(w*m[i+1][1])**2)**.5)
    print("beta",k[0],"side",k[1],"= %.2f fm"%(k[1]*A[k[0]]),"theta",k[2],"runs",len(v)," ".join("%d:%.3f(%.3f)"%(z,*m[z]) for z in m if m[z][1]<.1),s)
