import subprocess,random,sys,itertools,os,json
L=int(sys.argv[1]);be=sys.argv[2];G=float(sys.argv[3]);seed=int(sys.argv[4]);T=float(sys.argv[5]);import time;t0=time.time();random.seed(seed);S=L+2
wall=[p for p in itertools.product(range(S),repeat=3) if any(c in(0,S-1) for c in p) and sum(c in(0,S-1) for c in p)<=3]
W=set(wall)
# wall plaquettes joining neighbouring crossing links that are both frozen: action 2 if signs differ (1-(-1)), else 0
nb={p:[q for q in ((p[0]+1,p[1],p[2]),(p[0]-1,p[1],p[2]),(p[0],p[1]+1,p[2]),(p[0],p[1]-1,p[2]),(p[0],p[1],p[2]+1),(p[0],p[1],p[2]-1)) if q in W] for p in wall}
# cells: all 2^3 cubes of crossing links (every offset). A 2^4 lattice cell counts plaquettes meeting it: 24 per cut for a full cell; here frozen ones only, scaled to 24
cells=[]
for c in itertools.product(range(S-1),repeat=3):
    ps=[q for q in itertools.product(*[(a,a+1) for a in c]) if q in W]
    if len(ps)>=4:
        e=[(p,q) for p in ps for q in nb[p] if q>p or q not in ps]; cells.append((ps,e))
bycell={}
for i,(ps,e) in enumerate(cells):
    for x in {a for y in e for a in y}: bycell.setdefault(x,[]).append(i)
def ok(neg,ch):
    for i in {i for x in ch for i in bycell.get(x,[])}:
        e=cells[i][1]; d=sum((p in neg)!=(q in neg) for p,q in e)
        if 48.*d/len(e)> G: return False   # 24 cut plaquettes per 2^4 cell, action 2 for each odd one
    return True
def low(neg,n,s):
    fn="w_%d_%s_%g_%d.txt"%(L,be,G,seed);open(fn,"w").write("\n".join("%d %d %d"%p for p in neg));o=subprocess.check_output(["./wallf",str(L),be,str(n),str(s),fn],text=True);return float(o.split("mean over cut ")[1].split("(")[0])
n0={3:2500,4:1500,5:800,6:500}[L];neg=set();cur=low(neg,4*n0,1);k=0;acc=0
while time.time()-t0<T:
    k+=1;m=random.choice([1,2,3,4,6]);p=random.choice(wall);ch={p}
    while len(ch)<m: ch.add(random.choice(nb[random.choice(list(ch))]))
    new=set(neg)^ch
    if not ok(new,ch): continue
    v=low(new,n0,k)
    if v>cur*1.01:
        v=low(new,4*n0,k+7777)
        if v>cur: neg,cur,acc=new,v,acc+1
json.dump(sorted(neg),open("best_%d_%s_%g_%d.json"%(L,be,G,seed),"w"));print("odd frac",sum((p in neg)!=(q in neg) for p in wall for q in nb[p])/sum(len(nb[p]) for p in wall),"L",L,"beta",be,"G",G,"seed",seed,"moves",k,"accepted",acc,"flips",len(neg),"/",len(wall),"LOW final",low(neg,20*n0,99991),flush=True)
