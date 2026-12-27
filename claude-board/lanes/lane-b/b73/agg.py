# B73 aggregate: per (L, beta, k) weighted mean of log(Z_k/Z) over replicas; error = max(1.3*formal, replica scatter).
import glob,re,collections,math
from mpmath import besseli
d=collections.defaultdict(list)
for f in glob.glob('lane-b/b73/runs/L*_b*_t*_r*.txt'):
    L=int(re.search(r'/L(\d+)_',f).group(1)); s=open(f).read()
    m=re.search(r'beta ([\d.]+) twisted_axes (\d)\s+Z_m/Z = [\d.]+\s+log = (-?[\d.]+) \+- ([\d.]+)',s)
    if m: d[(L,float(m.group(1)),int(m.group(2)))].append((float(m.group(3)),float(m.group(4))))
res={}
for k in sorted(d):
    v=d[k]; w=[1/e**2 for _,e in v]; mu=sum(x*wi for (x,_),wi in zip(v,w))/sum(w); err=1/math.sqrt(sum(w))
    sc=math.sqrt(sum((x-mu)**2 for x,_ in v)/(len(v)-1))/math.sqrt(len(v)) if len(v)>1 else 0
    E=max(1.3*err,sc); res[k]=(1-math.exp(mu), math.exp(mu)*E)
    print("L=%d beta %.2f k=%d n=%2d eta=%.4f +- %.4f"%(k[0],k[1],k[2],len(v),res[k][0],res[k][1]))
for (L,b) in sorted(set((k[0],k[1]) for k in res)):
    u=float(besseli(2,b)/besseli(1,b))
    if all((L,b,k) in res for k in (1,2,3)):
        S=3*res[(L,b,1)][0]+3*res[(L,b,2)][0]+res[(L,b,3)][0]; eS=math.sqrt(9*res[(L,b,1)][1]**2+9*res[(L,b,2)][1]**2+res[(L,b,3)][1]**2); tag="S from k=1,2,3"
    else:
        S=4*res[(L,b,1)][0]; eS=4*res[(L,b,1)][1]; tag="rigorous S >= 4 eta1"
    print("L=%d beta %.2f  S/8 %s %.4f +- %.4f ; estimate 12eta1/8 = %.4f ; LO 3L^2 u^(2L) = %.5f"%(L,b,">=" if "rig" in tag else "=",S/8,eS/8,1.5*res[(L,b,1)][0],3*L*L*u**(2*L)))
