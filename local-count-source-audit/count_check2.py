# Independent check of the count identity: graph = 4-cycle 0-1-2-3 plus chord 0-2; spins in O(nc), nc=2 (U1), 4 (SU2).
# Left: enumerate all pairings (graph expansion), count detached loops around the 4-cycle, build K and K_P order by order in alpha.
# Right: sum over n_e of f(local degrees) times the spin integral of prod H_e^n_e, done by exact quadrature over a finite group (no pairings).
import numpy as np, itertools, math, sys
nc=int(sys.argv[1]); O=8; rng=np.random.default_rng(3)
ED=[(0,1),(1,2),(2,3),(3,0),(1,4),(4,5),(5,2)]; NV=6; NE=7
def quat(q):
    a,b,c,d=q; return np.array([[a,-b,-c,-d],[b,a,-d,c],[c,d,a,-b],[d,-c,b,a]])
def rq(q):
    a,b,c,d=q; return np.array([[a,-b,-c,-d],[b,a,d,-c],[c,-d,a,b],[d,c,-b,a]])
if nc==4:
    A=rng.normal(size=(NE,4)); A/=np.linalg.norm(A,axis=1)[:,None]; B=A+.6*rng.normal(size=(NE,4)); B/=np.linalg.norm(B,axis=1)[:,None]
    # H = g_x . (A g_y B^-1): rotation M_e = L(A) R(B^-1)
    Me=[quat(A[i])@rq(B[i]*np.array([1,-1,-1,-1])) for i in range(NE)]
    def prod(X,o):
        M=np.eye(4)
        for i in o: M=M@quat(X[i])
        return M[0,0]
    sA,sB=prod(A,range(4)),prod(B,range(4))
else:
    a=rng.uniform(-1.5,1.5,NE); b=a+rng.uniform(-1,1,NE); Me=[np.array([[np.cos(t),-np.sin(t)],[np.sin(t),np.cos(t)]]) for t in (a-b)]
    sA,sB=None,None; pa,pb=a[:4].sum(),b[:4].sum()
c=sA*sB if nc==4 else np.cos(pa-pb)
Me[1]=-Me[1]; Me[3]=-Me[3]; Me[5]=-Me[5]; c=c  # center-twisted bonds (two on p, one on the neighbour)
def rise(m,j): return math.prod(nc+2*m+2*l for l in range(j))
def Aj(j,m): return nc**j/math.factorial(j)/math.prod(rise(x,j) for x in m[:4])   # times alpha^(4j)
def Hcov(m,o):  # coefficient of alpha^o in H_cov*L*... we return series of discard D=L(st)-L(s)L(t)/L(1) (SU2) or its charge analogue (U1)
    J=O//4; 
    if nc==4:
        st=[Aj(j,m)*(sA*sB)**j for j in range(J+1)]; s=[Aj(j,m)*sA**j for j in range(J+1)]; t=[Aj(j,m)*sB**j for j in range(J+1)]; one=[Aj(j,m) for j in range(J+1)]
    else: # j loops with orientations: charge q=2i-j, weight binom/2^j; feature phase e^{iq pa}
        ph=lambda th:[Aj(j,m)*sum(math.comb(j,i)*np.exp(1j*(2*i-j)*th) for i in range(j+1))/2**j for j in range(J+1)]
        st=ph(pa-pb); s=ph(pa); t=ph(-pb); one=ph(0.)
    inv=[1/one[0]]
    for k in range(1,J+1): inv.append(-sum(one[i]*inv[k-i] for i in range(1,k+1))/one[0])
    r=[]
    for k in range(J+1): r.append((st[k]-sum(s[i]*t[j]*inv[k-i-j] for i in range(k+1) for j in range(k+1-i))))
    return [np.real(x) for x in r]
def confs():
    for n in itertools.product(range(O+1),repeat=NE):
        if sum(n)<=O:
            d=[sum(n[e] for e in range(NE) if v in ED[e]) for v in range(NV)]
            if all(x%2==0 for x in d): yield n,[x//2 for x in d]
def pairings(L):
    if not L: yield []; return
    a=L[0]
    for i in range(1,len(L)):
        for r in pairings(L[1:i]+L[i+1:]): yield [(a,L[i])]+r
K=np.zeros(O+1); DL=np.zeros(O+1); cnt=0
from functools import lru_cache
for n,m in confs():
    w=1/math.prod(math.factorial(x) for x in n)/math.prod(math.prod(nc+2*l for l in range(x)) for x in m)
    legs=[(e,i) for e in range(NE) for i in range(n[e])]; o=sum(n)
    at=[[ (e,i,0 if ED[e][0]==v else 1) for (e,i) in legs if v in ED[e]] for v in range(NV)]
    for P in itertools.product(*[list(pairings(x)) for x in at]):
        nx={}; 
        for pv in P:
            for x,y in pv: nx[x]=y; nx[y]=x
        seen=set(); F=1.; k=0; 
        for l in legs:
            if l in seen: continue
            cur=(l[0],l[1],0); M=np.eye(nc); es=[]
            while True:
                e,i,sd=cur; seen.add((e,i)); es.append(e); M=M@(Me[e] if sd==0 else Me[e].T); cur=nx[(e,i,1-sd)]
                if cur==(l[0],l[1],0): break
            if sorted(es)==[0,1,2,3]: k+=1
            F*=np.trace(M)
        K[o]+=w*F; cnt+=1
        if k==0:
            # fiber over this rest graph: discard series in alpha^4
            D=Hcov(m,0)
            for j in range(len(D)):
                if o+4*j<=O: DL[o+4*j]+=w*F*D[j]
print('nc',nc,'graphs',cnt)
# right side
if nc==4:
    g=set(); phi=(1+5**.5)/2
    for s in itertools.product((1,-1),repeat=4): g.add(tuple(x/2 for x in s))
    for i in range(4):
        for s in (1,-1): v=[0.]*4; v[i]=s; g.add(tuple(v))
    from itertools import permutations
    def even(p): return sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))%2==0
    for p in permutations(range(4)):
        if even(p):
            for s in itertools.product((1,-1),repeat=3):
                v=[0.]*4; base=(phi/2*s[0],.5*s[1],s[2]/(2*phi),0.)
                for i in range(4): v[p[i]]=base[i]
                g.add(tuple(v))
    G=np.array(sorted(g)); assert len(G)==120
else: th=2*np.pi*np.arange(24)/24; G=np.stack([np.cos(th),np.sin(th)],1)
H=[G@Me[e]@G.T for e in range(NE)]  # H_e(x,y); matrices over the finite group
N=len(G)
def spin(n): # transfer: vertices 0,3 | 1,2 | 4,5
    a=(H[0]**n[0]); d=(H[3]**n[3])           # a[0,1], d[3,0]
    X=d@a/N                                    # X[3,1]
    M12=((H[2]**n[2]@X)/N).T*(H[1]**n[1])      # sum over 3 -> [2,1] -> [1,2]
    Y=(H[4]**n[4])@(H[5]**n[5])/N              # [1,5]
    Z_=Y@(H[6]**n[6])/N                        # [1,2]
    return (M12*Z_).mean()
KR=np.zeros(O+1); DR=np.zeros(O+1)
for n,m in confs():
    w=spin(n)/math.prod(math.factorial(x) for x in n); o=sum(n); KR[o]+=w
    for j in range((O-o)//4+1):
        D=Hcov([x+j for x in m[:4]]+list(m[4:]),0); aj=Aj(j,m)*(-c)**j
        for i in range(len(D)):
            if o+4*j+4*i<=O: DR[o+4*j+4*i]+=w*aj*D[i]
print('K graph ',K[::2]); print('K spin  ',KR[::2]); print('K-K_P graph     ',DL[::4]); print('K-K_P local form',DR[::4])
if nc==4: print('leading coefficient over d_A d_B:',DL[4]/(1-sA)/(1-sB),' expected',4/4**4)
