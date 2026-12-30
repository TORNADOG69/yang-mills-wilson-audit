import re,collections,math,sys
d=collections.defaultdict(list)
for l in open('j1.out'):
    m=re.search(r'(D\d L\d+ b\S+ g\d st\d).* t(\S+) r.*?lam1 (\S+) .*?raw (\S+) force2beta (\S+)',l)
    if not m: continue
    s=re.search(r'slice lam1 (\S+)',l); d[m[1]+' '+m[2]].append([float(m[3]),float(m[4]),float(m[5])]+([float(s[1])] if s else []))
for k,a in d.items():
    n=len(a); print(k,n,*["%.3f(%.3f) neg%d"%(sum(c)/n,(sum((x-sum(c)/n)**2 for x in c)/max(1,n-1)/n)**.5,sum(x<-1e-4 for x in c)) for c in zip(*a)])
