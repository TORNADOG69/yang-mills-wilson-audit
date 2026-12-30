# F28: one-loop shift of the coarse stiffness for F26's map at V = exp(eps*(-1)^x2 * T3) on links in direction 1.
# usage: oneloop.py L kappa eps NC (wave cos(2 pi x2/NC))   -> appends to out.txt. Action/beta: sum(1-Sc U_p) + kappa sum(1-Sc V^*Q)
import numpy as np, itertools, sys, scipy.linalg as sl, scipy.sparse as sp, scipy.sparse.linalg as spl, time
L=int(sys.argv[1]);kap=float(sys.argv[2]);eps=float(sys.argv[3]);NC=int(sys.argv[4]);h=(L-1)//2;t0=time.time()
dims=np.array([L,NC*L,L,L]);ns=int(dims.prod());n=4*ns;E=np.eye(4,dtype=int)
def site(s):  # returns site index and winding numbers (for Bloch phases)
    q=np.floor_divide(s,dims);r=s-q*dims
    return int(np.ravel_multi_index(tuple(r),dims)),q
sites=list(itertools.product(*[range(d) for d in dims]))
# tree links of each cell (root h,h,h,h): straight path in order of directions 0..3
def steps(a,b):  # list of (site,dir,sign) from a to b in fixed order
    out=[];s=np.array(a)
    for m in range(4):
        while s[m]!=b[m]:
            if b[m]>s[m]: out.append((s.copy(),m,1));s=s+E[m]
            else: s=s-E[m];out.append((s.copy(),m,-1))
    return out
tree=set()
cells=[np.array([0,c*L,0,0]) for c in range(NC)]
root=np.array([h]*4)
for c in cells:
    for z in itertools.product(range(L),repeat=4):
        for (s,m,sg) in steps(c+root,c+np.array(z)): tree.add(site(s)[0]*4+m)
free=np.array([l for l in range(n) if l not in tree]);pos=-np.ones(n,int);pos[free]=np.arange(len(free))
plq=[]
for s in sites:
    s=np.array(s)
    for m in range(4):
        for k in range(m+1,4):
            p=[]
            for (t,mm,sg) in ((s,m,1),(s+E[m],k,1),(s+E[k],m,-1),(s,k,-1)):
                i,q=site(t);p.append((i*4+mm,q,sg))
            plq.append(p)
paths={}  # coarse link (cell c, dir m) -> list of paths
for c in range(NC):
    for m in range(4):
        P=[]
        for z in itertools.product(range(L),repeat=4):
            a=cells[c]+root;b=cells[c]+np.array(z)
            st=steps(a,b)+[(b+j*E[m],m,1) for j in range(L)]
            back=[(s,mm,-sg) for (s,mm,sg) in reversed(steps(a+L*E[m],b+L*E[m]))]
            Q=[]
            for (s,mm,sg) in st+back:
                i,q=site(s);Q.append((i*4+mm,q,sg))
            # cancel immediate backtracks
            R=[]
            for x in Q:
                if R and R[-1][0]==x[0] and (R[-1][1]==x[1]).all() and R[-1][2]==-x[2]: R.pop()
                else: R.append(x)
            P.append(R)
        paths[(c,m)]=P
v={(c,m):(eps*np.cos(2*np.pi*c/NC) if m==0 else 0.) for c in range(NC) for m in range(4)}
# classical abelian minimiser (linear), periodic
r=[];cc=[];vv=[]
for i,p in enumerate(plq):
    for (l,q,sg) in p: r.append(i);cc.append(l);vv.append(sg)
C=sp.csr_matrix((vv,(r,cc)),(len(plq),n))
r=[];cc=[];vv=[]
keys=list(paths)
for i,k in enumerate(keys):
    w=1/len(paths[k])
    for P in paths[k]:
        for (l,q,sg) in P: r.append(i);cc.append(l);vv.append(w*sg)
A=sp.csr_matrix((vv,(r,cc)),(len(keys),n));ve=np.array([v[k] for k in keys])
Cf=C[:,free];Af=A[:,free];op=lambda x:Cf.T@(Cf@x)+kap*(Af.T@(Af@x))
x,info=spl.cg(spl.LinearOperator((len(free),)*2,matvec=op,dtype=float),kap*(Af.T@ve),rtol=1e-12,maxiter=20000)
th=np.zeros(n);th[free]=x
scl=.5*((C@th)**2).sum()+.5*kap*((ve-A@th)**2).sum()  # classical action/beta over this 2-cell block
def logdets(th,v,K,charged):
    N=len(free);D=np.zeros((N,N),complex if charged else complex)
    ch=2. if charged else 0.
    ph=lambda q:np.exp(1j*np.pi*(q[0]*K[0]+q[2]*K[2]+q[3]*K[3])) # Bloch, coarse momentum 0/pi
    def lin(items):  # first-order transported vectors: list of (col,coef) in order; left-multiplied variation U->e^Y U
        out=[];phase=0.
        for (l,q,sg) in items:
            if sg==1: co=np.exp(1j*ch*phase);phase+=th[l]
            else: phase-=th[l];co=-np.exp(1j*ch*phase)
            if pos[l]>=0: out.append((pos[l],co*ph(q)))
        return out,phase
    I=[];J=[];W=[]
    def add(co1,co2,w): I.append(co1[0]);J.append(co2[0]);W.append(w*np.conj(co1[1])*co2[1])
    for p in plq:
        a,phs=lin(p);c=np.cos(phs);s=np.sin(phs)
        # second variation /1: cos|X|^2 + 2 sin * k.(sum_{l<m} x_l x x_m), k.(axb)=Im(conj a b)
        for i1,u in enumerate(a):
            for i2,w in enumerate(a):
                add(u,w,c)
                if charged and i1!=i2: # 2 s Im(conj a b) for i1<i2 -> hermitian: s*(-i)(conj a b) + h.c.
                    add(u,w,s*(-1j if i1<i2 else 1j))
    D+=sp.csr_matrix((W,(I,J)),(N,N)).toarray()
    for k in keys:
        Ps=paths[k];M=len(Ps);al=[];xi=[]
        for P in Ps:
            a,phs=lin(P);al.append(phs-v[k]);xi.append(a)
        al=np.array(al);C0=np.exp(1j*al).mean();rho=abs(C0);gam=np.angle(C0)
        vec=np.zeros(N,complex)
        I=[];J=[];W=[]
        for a_,a in zip(al,xi):
            # P = avg xi e^{+-i alpha}: moving V^* phases through the perpendicular part gives factor e^{i(al)} up to common phase
            fac=np.exp(1j*(-a_ if charged else (a_-gam)))
            if charged:
                for (cidx,co) in a: vec[cidx]+=co*fac/M
            else:
                re=np.cos(a_-gam)
                for (cidx,co) in a: vec[cidx]+=co*re/(M*rho)
            s1=np.sin(gam)/rho*np.sin(a_-gam)  # from -1/2|xi|^2 : contributes to Sc
            s2=np.sin(gam)/rho*np.cos(a_-gam)  # from w_z
            if abs(gam)>1e-14:
                for i1,u in enumerate(a):
                    for i2,w in enumerate(a):
                        # Sc change = -(sin gam/rho) * [ -1/2|xi|^2 sin(a-gam) + w cos(a-gam) ] ; second variation of kap(1-Sc) = 2*(that)*kap
                        add(u,w,kap/M*(-s1))
                        if charged and i1!=i2: add(u,w,kap/M*s2*(-1j if i1<i2 else 1j))
        if W: D+=sp.csr_matrix((W,(I,J)),(N,N)).toarray()
        cg=np.cos(gam)
        if charged: D+=kap*cg/rho**2*np.outer(vec.conj(),vec)
        else: D+=kap*cg*np.outer(vec.conj(),vec)
    D=(D+D.conj().T)/2
    c=sl.cholesky(D,lower=True,overwrite_a=True,check_finite=False)
    return 2*np.log(np.abs(np.diag(c))).sum()
gn=gc=0;v0={k:0. for k in v};z=np.zeros(n)
M1=int(sys.argv[5]);M=int(sys.argv[6]);tot=0
import os,json
sv="save_%d_%g_%g_%d_%d_%d.json"%(L,kap,eps,NC,M1,M);done=json.load(open(sv)) if os.path.exists(sv) else {}
lim=float(os.environ.get("LIM","1e9"))
for a in range(M1//2+1):   # K1 -> -K1: complex conjugation combined with a half-wave shift (NC even)
    for b in range(M//2+1):
        for c_ in range(b,M//2+1):
            mult=(1 if a in (0,M1/2) else 2)*(1 if b in (0,M/2) else 2)*(1 if c_ in (0,M/2) else 2)*(1 if b==c_ else 2)
            KK={0:2*a/M1,2:2*b/M,3:2*c_/M};tot+=mult;key="%d,%d,%d"%(a,b,c_)
            if key not in done:
                if time.time()-t0>lim: print("partial",len(done));sys.exit()
                done[key]=[.5*(logdets(th,v,KK,False)-logdets(z,v0,KK,False)),logdets(th,v,KK,True)-logdets(z,v0,KK,True)];json.dump(done,open(sv,"w"))
            gn+=mult*done[key][0];gc+=mult*done[key][1]
assert tot==M1*M*M,tot
gn/=tot;gc/=tot
line="M %d %d NC %d L %d kappa %.2f eps %.3f | S_cl/eps^2 %.6f | shift of beta: U(1) %.5f  SU(2) %.5f  (charged %.5f) | %.0fs"%(M1,M,NC,L,kap,eps,scl/eps**2,gn/scl,(gn+gc)/scl,gc/scl,time.time()-t0)
print(line);open("out.txt","a").write(line+"\n")
