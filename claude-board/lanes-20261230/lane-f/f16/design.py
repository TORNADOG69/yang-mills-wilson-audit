# F16 designed boundaries. kinds: cluster (normal links of half a face form a region R, rim couplings cancel), checker rim everywhere (all faces), sheet (centre vortex through the block),
# sheetnoise. prints file for orb16; last line of stderr: a rim boundary link to use as BB.
import sys,itertools,random,math
L=int(sys.argv[1]);kind=sys.argv[2];random.seed(int(sys.argv[3]));S=L+2;c=(L+1)//2 if L>1 else 1
def vid(x): return ((x[0]*S+x[1])*S+x[2])*S+x[3]
def inn(x): return all(1<=t<=L for t in x)
bb=None
for x in itertools.product(range(S),repeat=4):
    for d in range(4):
        if x[d]==S-1: continue
        y=list(x);y[d]+=1
        if inn(x) or inn(y): continue
        s=1;q=(1.,0.,0.,0.)
        if kind in('cluster','rim'):
            faces=[(0,0)] if kind=='cluster' else [(k,e) for k in range(4) for e in(0,S-1)]
            for k,e in faces:
                r=(k+1)%4
                if x[k]==e and y[k]==e and d==r and x[r]==c:
                    o=[t for t in range(4) if t not in(k,r)]
                    s=-1 if (x[o[0]]+x[o[1]])%2 else 1
                    if kind=='cluster' and all(1<=x[t]<=L for t in o) and s==1 and bb is None: bb=vid(x)*4+d
            if kind=='cluster' and not(x[0]==0 and y[0]==0): # other faces disordered so that nothing else orders the block
                g=[random.gauss(0,1) for _ in range(4)];n=math.sqrt(sum(t*t for t in g));q=tuple(t/n for t in g);s=1
        if kind.startswith('sheet'):
            if d==1 and x[0]>=S//2 and x[1]==0: s=-1
            if kind=='sheetnoise':
                g=[2.,random.gauss(0,1),random.gauss(0,1),random.gauss(0,1)];n=math.sqrt(sum(t*t for t in g));q=tuple(t/n for t in g)
        print(vid(x)*4+d,*[s*t for t in q])
print(bb if bb is not None else -1,file=sys.stderr)
