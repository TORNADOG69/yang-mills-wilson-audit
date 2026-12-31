import re,glob,collections
d=collections.defaultdict(list)
for f in glob.glob('ol/*'):
    for l in open(f):
        m=re.match(r"g (\d) L (\d+) beta ([\d.]+) theta ([\d.]+) h (\d+).*st (\d).*R (-?[\d.]+)\(([\d.]+)\) TV>= ([\d.]+)",l)
        if m: d[m[1],m[3],int(m[2]),m[4]].append((int(m[6]),float(m[7]),float(m[8]),float(m[9])))
for k,v in sorted(d.items()):
    n=len(v);x=sum(a[1] for a in v)/n;e=sum(a[2]**2 for a in v)**.5/n;print("group",k[0],"beta",k[1],"L",k[2],"theta",k[3],"R %.3f(%.3f)"%(x,e),"TV>= mean %.4f"%(sum(a[3] for a in v)/n),[a[:3] for a in v])
