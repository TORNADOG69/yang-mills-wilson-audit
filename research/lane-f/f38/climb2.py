# worst GOOD wall. Signs on the crossing links in the frozen layer; next layer outward unflipped.
# Cost of a 2^4 cell = action of its frozen plaquettes, cells = every 2x2 square of a face: 2 per odd plaquette, in-face plaquettes shared half/half between their two links.
import subprocess,random,sys,itertools,json,time
L=int(sys.argv[1]);be=sys.argv[2];G=float(sys.argv[3]);seed=int(sys.argv[4]);T=float(sys.argv[5]);start=sys.argv[6]
t0=time.time();random.seed(seed);S=L+2;E=(0,S-1)
W={p for p in itertools.product(range(S),repeat=3) if any(c in E for c in p)};wall=sorted(W)
def nbr(p):
    for a in range(3):
        for d in(-1,1):
            q=list(p);q[a]+=d;yield tuple(q)
nb={p:[q for q in nbr(p) if q in W] for p in wall}
out={p:sum(1 for q in nbr(p) if min(q)<0 or max(q)>=S) for p in wall}
sq=[]
for a in range(3):
    for z in E:
        for u,v in itertools.product(range(S-1),repeat=2):
            c=[]
            for i,j in itertools.product((0,1),repeat=2):
                r=[u+i,v+j];r.insert(a,z);c.append(tuple(r))
            sq.append(c)
by={p:[c for c in sq if p in c] for p in wall}
def cost(neg,c): return sum(sum((p in neg)!=(q in neg) for q in nb[p])+2*out[p]*(p in neg) for p in c)
def ok(neg,ch):
    pts={x for y in ch for x in [y]+nb[y]}
    return all(cost(neg,c)<=G for y in pts for c in by[y])
tag="c2_%d_%s_%g_%d_%s"%(L,be,G,seed,start)
def low(neg,n,s):
    open(tag+".txt","w").write("\n".join("%d %d %d"%p for p in neg))
    o=subprocess.check_output(["./wallf",str(L),be,str(n),str(s),tag+".txt"],text=True);return float(o.split("mean over cut ")[1].split("(")[0])
neg=set()
if start=="dense":
    for p in random.sample(wall,len(wall)):
        if ok(neg|{p},{p}): neg.add(p)
n0={3:2500,4:1500,5:800,6:500}[L];first=cur=low(neg,4*n0,1);k=tried=acc=0
while time.time()-t0<T:
    k+=1;ch={random.choice(wall)};m=random.choice([1,1,2,2,3,4,6])
    while len(ch)<m: ch.add(random.choice(nb[random.choice(sorted(ch))]))
    new=neg^ch
    if not ok(new,ch): continue
    tried+=1;v=low(new,n0,k)
    if v>cur*1.005:
        v=low(new,4*n0,k+7777)
        if v>cur: neg,cur,acc=new,v,acc+1
json.dump(sorted(neg),open(tag+".json","w"))
print("L",L,"beta",be,"G",G,start,"seed",seed,"measured",tried,"acc",acc,"flips",len(neg),"/",len(wall),"max cost",max(cost(neg,c) for c in sq),"start",round(first,3),"LOW final",low(neg,20*n0,99991),flush=True)
