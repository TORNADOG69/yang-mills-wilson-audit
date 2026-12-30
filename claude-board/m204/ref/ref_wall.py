# Referee check of M204 Lemma 2. Wall = hyperplane x0 = 0 with all its links fixed (holonomy H on wall plaquettes); free region x0 >= 0.
# (a) count cubes through a link, split into half-cubes (one face in the wall, 5 free faces) and full cubes (6 free faces);
# (b) Haar factor of the 5 free faces of a half-cube, and of a full cube, by Monte Carlo over SU(2);
# (c) the per-link sum and the KP condition averaged over the links of a half-cube polymer.
import itertools, numpy as np, math
from scipy.special import iv
u = iv(2,1.0)/iv(1,1.0)
def cubes_through(link):
    (v,d) = link; out=[]
    others=[e for e in range(4) if e!=d]
    for i,j in itertools.combinations(others,2):
        for si in (0,1):
            for sj in (0,1):
                base=list(v); base[i]-=si; base[j]-=sj
                out.append((tuple(base),tuple(sorted((d,i,j)))))
    return out
def faces(cube):
    base,dirs=cube; F=[]
    for k in dirs:
        a,b=[e for e in dirs if e!=k]
        for s in (0,1):
            p=list(base); p[k]+=s; F.append((tuple(p),(a,b)))
    return F
def in_wall(face):  # plaquette lies in x0=0 and spans no 0-direction
    p,(a,b)=face; return p[0]==0 and 0 not in (a,b)
def classify(link):
    h=f=bad=0
    for c in cubes_through(link):
        base,dirs=c
        if base[0]<0: bad+=1; continue   # outside the free region
        nw=sum(in_wall(F) for F in faces(c))
        if nw==1: h+=1
        elif nw==0: f+=1
    return h,f,bad
print("wall-leaving link (0-direction from x0=0): half, full, outside =",classify(((0,0,0,0),0)))
print("link parallel to wall at x0=1:            half, full, outside =",classify(((1,0,0,0),1)))
print("link parallel to wall at x0=2:            half, full, outside =",classify(((2,0,0,0),1)))
# (b) Haar MC. Cube [0,1]^3 in directions 0,1,2 (dir 3 unused). Links: (vertex, dir).
rng=np.random.default_rng(1)
def su2(n):
    x=rng.normal(size=(n,4)); x/=np.linalg.norm(x,axis=1)[:,None]
    a=x[:,0]+1j*x[:,3]; b=x[:,2]+1j*x[:,1]
    M=np.empty((n,2,2),complex); M[:,0,0]=a; M[:,0,1]=-np.conj(b); M[:,1,0]=b; M[:,1,1]=np.conj(a); return M
def run(n, fixed_bottom):
    L={}
    for v in itertools.product((0,1),repeat=3):
        for d in range(3):
            if v[d]==0:
                w=(v,d)
                if fixed_bottom and v[0]==0 and d!=0: L[w]=np.broadcast_to(np.eye(2),(n,2,2))
                else: L[w]=su2(n)
    def U(v,d): return L[(v,d)]
    def plaq(p,a,b):
        e=lambda k:tuple(1 if t==k else 0 for t in range(3))
        pa=tuple(x+y for x,y in zip(p,e(a))); pb=tuple(x+y for x,y in zip(p,e(b)))
        M=U(p,a)@U(pa,b)@np.conj(np.transpose(U(pb,a),(0,2,1)))@np.conj(np.transpose(U(p,b),(0,2,1)))
        return np.trace(M,axis1=1,axis2=2).real
    prod=np.ones(n)
    for k in range(3):
        a,b=[e for e in range(3) if e!=k]
        for s in (0,1):
            p=[0,0,0]; p[k]=s; p=tuple(p)
            if fixed_bottom and k==0 and s==0: continue   # wall face, constant
            prod*=plaq(p,a,b)
    return prod.mean(), prod.std()/math.sqrt(n)
for fb,name,exact in ((True,"half-cube, H=1 (expect chi(1)/16 = .125)",0.125),(False,"full cube (expect 1/16 = .0625)",0.0625)):
    m=[];e=[]
    for _ in range(8):
        a,b=run(500000,fb); m.append(a); e.append(b)
    print("%s: MC %.4f +- %.4f" % (name, np.mean(m), np.mean(e)/math.sqrt(8)))
hw=(2*u)**5*2/16; cw=4*u**6
print("half-cube |w| (H=1) = %.6f = %.3f x cube %.6f" % (hw,hw/cw,cw))
# (c) sums
for x in (0,.02,.0407,.05,.06,.062,.07):
    Sl=12*hw*math.exp(8*x)            # wall-leaving link: 12 half-cubes, 0 full cubes
    Sm=12*hw*math.exp(8*x)+0          # M204 adds 48u^6 e^{12x} here: spurious
    S1=4*hw*math.exp(8*x)+8*cw*math.exp(12*x)   # parallel link at x0=1: 4 half + 8 full
    avg=(4*Sl+4*S1)/8                  # KP for the half-cube polymer: 8 free links (4 leaving, 4 top)
    print("x=%.4f  S_leave>=%.5f  M204 value %.5f  S_top>=%.5f  half-cube-polymer average>=%.5f  vs x" % (x,Sl,Sl+48*u**6*math.exp(12*x),S1,avg))
xs=np.linspace(0,.2,200001); f=12*hw*np.exp(8*xs)-xs; print("half-cubes alone exceed x for all x <", xs[np.argmax(f<0)])
