# F28 split: logdet(tree gauge) = [logdet M - 2 logdet Lap] (no pin: universal) + PIN(small matrices).  usage: pin.py L kappa eps NC [dense]
# M = H + d d^* (Feynman, no pin), Lap = d^* d, all in the abelian background theta (charged components, Bloch momentum K)
import os, numpy as np, itertools, sys, scipy.sparse as sp, scipy.sparse.linalg as spl, time
L=int(sys.argv[1]);kap=float(sys.argv[2]);eps=float(sys.argv[3]);NC=int(sys.argv[4]);dense=len(sys.argv)>5;h=(L-1)//2;t0=time.time()
ORDER=[int(c) for c in os.environ.get("ORD","0123")]
dims=(L,NC*L,L,L);ns=int(np.prod(dims));n=4*ns
X=np.array(np.unravel_index(np.arange(ns),dims))            # 4 x ns
def idx(S): # S 4 x m -> index, windings
    q=np.array([np.floor_divide(S[m],dims[m]) for m in range(4)]);r=S-q*np.array(dims)[:,None]
    return np.ravel_multi_index(tuple(r),dims),q
E=np.eye(4,dtype=int)
# plaquettes: columns (link index, winding, sign)
PL=[]
for m in range(4):
    for k in range(m+1,4):
        PL.append([(m,X,1),(k,X+E[m][:,None],1),(m,X+E[k][:,None],-1),(k,X,-1)])
Pl=[np.concatenate([idx(p[j][1])[0]*4+p[j][0] for p in PL]) for j in range(4)]
Pq=[np.concatenate([idx(p[j][1])[1] for p in PL],axis=1) for j in range(4)]
Ps=[1,1,-1,-1];NP=len(Pl[0])
C=sp.csr_matrix((np.concatenate([np.full(NP,s*1.) for s in Ps]),(np.tile(np.arange(NP),4),np.concatenate(Pl))),(NP,n))
# paths of coarse link (c,m), vectorised over z: list of steps as arrays (link, winding, sign) with zero-length padding
Z=np.array(list(itertools.product(range(L),repeat=4))).T;NZ=1;Z=np.full((4,1),h);tf=float(os.environ.get('TF','0.0625'))*L*L;Nt=int(np.ceil(tf/.1));dt=tf/max(Nt,1)
def walk(c,m):
    out=[];base=np.array([0,c*L,0,0])[:,None]
    def tree(shift):
        st=[];cur=np.full((4,NZ),h)
        for d in ORDER:
            for j in range(h+1):   # up to h or L-1-h steps, up / down
                for sg in (1,-1):
                    mask=(Z[d]-h)*sg>j
                    S=cur.copy();S[d]=h+j if sg==1 else h-j-1
                    st.append((S+base+shift,d,sg,mask))
            cur[d]=Z[d]
        return st
    T=tree(0*E[0][:,None]);out+=T
    for j in range(L): out.append((Z+j*E[m][:,None]+base,m,1,np.ones(NZ,bool)))
    # note: within one direction up and down masks are exclusive, so order is a genuine path
    out+= [(S,d,-sg,mk) for (S,d,sg,mk) in reversed(tree(L*E[m][:,None]))]
    return [(idx(S)[0]*4+d,idx(S)[1],sg,mk) for (S,d,sg,mk) in out]
W={(c,m):walk(c,m) for c in range(NC) for m in range(4)};keys=list(W)
v=np.array([eps*np.cos(2*np.pi*c/NC) if m==0 else 0. for (c,m) in keys])
r=[];cc=[];vv=[]
for i,k in enumerate(keys):
    for (l,q,sg,mk) in W[k]: r.append(np.full(mk.sum(),i));cc.append(l[mk]);vv.append(np.full(mk.sum(),sg/NZ))
A=sp.csr_matrix((np.concatenate(vv),(np.concatenate(r),np.concatenate(cc))),(len(keys),n)).toarray()
for _ in range(Nt): A=A-dt*((C.T@(C@A.T)).T)
op=lambda x:C.T@(C@x)+kap*(A.T@(A@x))
# gauge-fix theta to d^*theta=0 off centres is not needed; CG from 0 on consistent singular system
print('|A|1',abs(A[0]).sum(),'sum',A[0].sum());th,info=spl.cg(spl.LinearOperator((n,n),matvec=op,dtype=float),kap*(A.T@v),rtol=1e-12,maxiter=20000)
scl=.5*((C@th)**2).sum()+.5*kap*((v-A@th)**2).sum()
cent=np.array([idx(np.array([[h],[c*L+h],[h],[h]]))[0][0] for c in range(NC)])
def ops(th,v,K):
    ph=lambda q:np.exp(1j*np.pi*(q[0]*K[0]+q[2]*K[2]+q[3]*K[3]))
    # plaquette part
    phase=np.zeros(NP);cols=[];cos_=[]
    for j in range(4):
        l=Pl[j]
        if Ps[j]==1: co=np.exp(2j*phase);phase=phase+th[l]
        else: phase=phase-th[l];co=-np.exp(2j*phase)
        cols.append(l);cos_.append(co*ph(Pq[j]))
    c=np.cos(phase);s=np.sin(phase);H=sp.csr_matrix((n,n),dtype=complex)
    for i in range(4):
        for j in range(4):
            w=c+0j if i==j else c+s*(-1j if i<j else 1j)
            H=H+sp.csr_matrix((w*cos_[i].conj()*cos_[j],(cols[i],cols[j])),(n,n))
    # covariant derivative: a_l = om_x - e^{2 i th} om_y
    r=[];cc=[];vv=[]
    for m in range(4):
        y,q=idx(X+E[m][:,None]);l=np.arange(ns)*4+m
        r+=[l,l];cc+=[np.arange(ns),y];vv+=[np.ones(ns,complex),-np.exp(2j*th[l])*ph(q)]
    d=sp.csr_matrix((np.concatenate(vv),(np.concatenate(r),np.concatenate(cc))),(n,ns))
    # pin rows
    rows=[];rowsDT=[];ew=[];ei=[];ej=[];extra=sp.csr_matrix((n,n),dtype=complex)
    ths=[th]
    fl=[]
    for _ in range(Nt):
        t0_=ths[-1];r=[];cc=[];vv=[];zf=np.zeros(n);l0=np.arange(n);ds=[]
        for m in range(4):
            l=np.arange(ns)*4+m
            for k2 in range(4):
                if k2==m: continue
                e1=E[m][:,None];e2=E[k2][:,None]
                for loop in ([(X,m,1),(X+e1,k2,1),(X+e2,m,-1),(X,k2,-1)],[(X,m,1),(X+e1-e2,k2,-1),(X-e2,m,-1),(X-e2,k2,1)]):
                    phase=np.zeros(ns);tmp=[]
                    for (S,d_,sg) in loop:
                        i_,q=idx(S);l_=i_*4+d_
                        if sg==1: co=np.exp(2j*phase);phase=phase+t0_[l_]
                        else: phase=phase-t0_[l_];co=-np.exp(2j*phase)
                        tmp.append((l_,co*ph(q)))
                    zf[l]+=np.sin(phase)
                    for (l_,co) in tmp: r.append(l);cc.append(l_);vv.append(co*np.exp(-1j*phase))
        J_=sp.csr_matrix((np.concatenate(vv),(np.concatenate(r),np.concatenate(cc))),(n,n))
        rot=np.exp(-2j*dt*zf);fac=np.where(abs(zf)>1e-13,(1-rot)/(2j*np.where(abs(zf)>1e-13,zf,1)),dt)
        fl.append((sp.diags(rot)-sp.diags(fac)@J_).tocsr());ths.append(t0_-dt*zf)
    thf=ths[-1];dts=[]
    for t_ in ths:
        r=[];cc=[];vv=[]
        for m in range(4):
            y,q=idx(X+E[m][:,None]);l=np.arange(ns)*4+m
            r+=[l,l];cc+=[np.arange(ns),y];vv+=[np.ones(ns,complex),-np.exp(2j*t_[l])*ph(q)]
        dts.append(sp.csr_matrix((np.concatenate(vv),(np.concatenate(r),np.concatenate(cc))),(n,ns)))
    for i,k in enumerate(keys):
        phase=np.zeros(NZ);st=[]
        for (l,q,sg,mk) in W[k]:
            if sg==1: co=np.exp(2j*phase);phase=phase+thf[l]*mk
            else: phase=phase-thf[l]*mk;co=-np.exp(2j*phase)
            st.append((l[mk],(co*ph(q))[mk],mk))
        al=phase-v[i];C0=np.exp(1j*al).mean();rho=abs(C0);gam=np.angle(C0);f=np.exp(-1j*al)/NZ
        row=np.zeros(n,complex)
        for (l,co,mk) in st: np.add.at(row,l,co*f[mk])
        row0=row.copy()
        for J_ in reversed(fl): row=J_.T@row
        for i_ in reversed(range(Nt)): row0=fl[i_].T@row0-dt*(dts[i_].conj()@(dts[i_+1].T@row0))
        rowsDT.append(row0*np.sqrt(np.cos(gam))/rho)
        if os.environ.get('CHK') and i<2: rr=row@d.toarray();rr[cent]=0;print('gauge check',abs(rr).max(),abs(row).max())
        rows.append(row*np.sqrt(np.cos(gam))/rho)
        if dense and abs(gam)>1e-14:
            s1=np.sin(gam)/rho*np.sin(al-gam);s2=np.sin(gam)/rho*np.cos(al-gam)
            for a_,(l1,c1,m1) in enumerate(st):
                F1=np.zeros(NZ,complex);F1[m1]=c1;L1=np.zeros(NZ,int);L1[m1]=l1
                for b_,(l2,c2,m2) in enumerate(st):
                    mk=m1&m2
                    if not mk.any(): continue
                    F2=np.zeros(NZ,complex);F2[m2]=c2;L2=np.zeros(NZ,int);L2[m2]=l2
                    w=-s1+ (0 if a_==b_ else s2*(-1j if a_<b_ else 1j))
                    ew.append((kap/NZ*w*F1.conj()*F2)[mk]);ei.append(L1[mk]);ej.append(L2[mk])
    if ew: extra=sp.csr_matrix((np.concatenate(ew),(np.concatenate(ei),np.concatenate(ej))),(n,n))
    global WDT;WDT=np.array(rowsDT)
    return H,d,np.array(rows),extra
def fft_prec(K):
    sh=[(K[0] if a==0 else 0 if a==1 else K[a])*np.pi/dims[a] for a in range(4)]
    phs=np.exp(-1j*sum(sh[a]*X[a] for a in range(4))).reshape(dims)
    lam=sum((2-2*np.cos(2*np.pi*np.arange(dims[a])/dims[a]+sh[a])).reshape([-1 if b==a else 1 for b in range(4)]) for a in range(4))
    def app(x,nc):
        y=x.reshape(dims+(nc,))
        return (np.fft.ifftn(np.fft.fftn(y*phs[...,None],axes=(0,1,2,3))/lam[...,None],axes=(0,1,2,3))*phs.conj()[...,None]).reshape(-1)
    return app
def solve(Mop,b,app,nc):
    x=app(b,nc);r=b-Mop@x;z=app(r,nc);p=z.copy();rz=np.vdot(r,z);b2=np.linalg.norm(b)
    for it in range(200):
        if np.linalg.norm(r)<1e-11*b2: break
        q=Mop@p;a=rz/np.vdot(p,q);x+=a*p;r-=a*q;z=app(r,nc);rn=np.vdot(r,z);p=z+rn/rz*p;rz=rn
    return x
def parts(th,v,K):
    H,d,w,extra=ops(th,v,K);M=(H+d@d.conj().T).tocsr();Lap=(d.conj().T@d).tocsr();app=fft_prec(K)
    B=d.conj().T.tocsr()[cent].toarray()
    U=np.concatenate([w,B]);J=np.diag([1/kap]*len(w)+[-1.]*len(B))
    GU=np.array([solve(M,u.conj(),app,4) for u in U]).T
    S=J+U@GU;pinA=np.linalg.slogdet(S)[1]+len(w)*np.log(kap)
    e=np.zeros((len(cent),ns),complex);e[np.arange(len(cent)),cent]=1
    G=np.array([solve(Lap,x,app,1)[cent] for x in e]).T
    pinG=np.linalg.slogdet(G)[1]
    ex=None
    Dc=(w@d.toarray())[:,cent]
    GW=np.array([solve(M,u.conj(),app,4) for u in WDT]).T;S2=np.eye(len(WDT))/kap+WDT@GW
    global ALT;ALT=np.linalg.slogdet(S2)[1]+np.linalg.slogdet(Dc.conj().T@np.linalg.solve(S2,Dc))[1]
    if dense:
        R=np.delete(d.toarray(),cent,axis=1);D=H.toarray()+kap*w.conj().T@w
        import scipy.linalg as sl
        ld=lambda A:2*np.log(np.abs(np.diag(sl.cholesky(A,lower=True,overwrite_a=True,check_finite=False)))).sum()
        gh=2*np.linalg.slogdet((R.conj().T@R))[1];RR=R@R.conj().T
        full=lambda D:ld(D+RR)-gh
        De=D+extra.toarray()
        free=ld(M.toarray())-2*np.linalg.slogdet(Lap.toarray())[1]
        ex=np.array([full(De),0,free])
    return pinA-2*pinG,ex
z=np.zeros(n);res=[];exs=[]
if os.environ.get('T0'):
    for K in ({0:.25,2:.5,3:.5},{0:.75,2:.5,3:.5},{0:.4,2:.9,3:.2}):
        p,_=parts(z,0*v,K);print('theta 0',p,ALT,p-ALT)
    sys.exit()
for a in (0,1):
    K={0:2*(a+.5)/4,2:.5,3:.5}
    p1,e1=parts(th,v,K);A1=ALT;p0,e0=parts(z,0*v,K);res.append(p1-p0);print('smooth form',(A1-ALT)/scl,'original',(p1-p0)/scl)
    if dense: exs.append(e1-e0)
s="FLOW t/L^2="+os.environ.get("TF","0.0625")+" L %d kappa %g eps %g NC %d | Scl/eps^2 %.5f | PIN %.5f"%(L,kap,eps,NC,scl/eps**2,np.mean(res)/scl)
if dense: x=np.mean(exs,axis=0)/scl;s+=" | exact charged %.5f, free %.5f, lambda part %.5f"%(x[0],x[2],x[0]-x[2]-np.mean(res)/scl)
print(s+" | %.0fs"%(time.time()-t0));open("pin.txt","a").write(s+"\n")
