import re,collections,sys
d=collections.defaultdict(list)
for l in open(sys.argv[1]):
    m=re.match(r"L (\d+) beta ([\d.]+) pat (\d+).*mean over cut ([\d.]+)\(([\d.]+)\)",l);d[m[2],int(m[1]),m[3]].append((float(m[4]),float(m[5])))
for k,v in sorted(d.items()):
    x=sum(a for a,_ in v)/len(v);e=sum(b*b for _,b in v)**.5/len(v);print("beta",k[0],"L",k[1],"pat",k[2],"LOW %.3f(%.3f) 6LOW/L %.2f runs"%(x,e,6*x/k[1]),[a for a,_ in v])
