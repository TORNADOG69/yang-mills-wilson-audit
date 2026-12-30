import sys,re,collections,math
d=collections.defaultdict(list)
for l in open(sys.argv[1]):
    if not l.startswith("HELD"): continue
    w=l.split(); k=" ".join(w[1:5]+[w[6]]); d[k].append([float(x) for x in re.findall(r"(?:lam1|neg|mag|full|bf2) (\S+)",l)])
print("key n | lam1 neg | sel mag full bf2 | held mag full bf2")
for k in sorted(d):
    a=d[k];n=len(a);o=[]
    for c in zip(*a):
        m=sum(c)/n;s=math.sqrt(sum((x-m)**2 for x in c)/max(1,n-1)/n);o.append("%.3f(%.3f)"%(m,s))
    print(k,n,"|",*o)
