# E[S''] as a quadratic form in (surface theta, a_U, c_E): inner links shifted left/right by frames carried from the surface through one free link. Needs ep.py's update code.
import sys; src=open(__import__('os').path.join(sys.path[0],'ep.py')).read().split("_,_,F,rs,rf=")[0]; exec(src)
_,_,F,rs,rf=forms(d,L); ii=lambda y:all(0<c<L for c in y); e=lambda x,m,g=1:tuple(x[k]+g*(k==m) for k in range(d))
inv_ix={i:l for l,i in ix.items()}
# params: surface theta first
par=[('t',l) for l in s]; ins={ix[l]:[(i,'R' if 0 else 'L','X',None)] for i,l in enumerate(s)}
for l,i in f.items():
    x,m=l; y=e(x,m)
    if ii(x) and ii(y):
        lst=[]
        for side,z in(('L',x),('R',y)):
            for k in range(d):
                if k==m: continue
                for g in(1,-1):
                    w=e(z,k,g)
                    if not ii(w):
                        lst.append((len(par),side,'up' if g>0 else 'dn',ix[(z,k)] if g>0 else ix[(w,k)])); par.append(('c',l,side,k))
        ins[i]=lst
    else:
        ins[i]=[(len(par),'L' if not ii(x) else 'R','X',None)]; par.append(('a',l))
n=len(par); ns_=len(s); sg=[1,1,-1,-1]
def rot(q,v): # q v q*, v 3-vector arrays
    return mul(mul(q,np.concatenate([0*v[...,:1],v],-1)),cj(q))[...,1:]
def meas(U,ax):
    X=np.zeros((M,3));X[:,ax]=1; H={} 
    for q in pq:
        run=np.zeros((M,4));run[:,0]=1; V=[];
        for pos,(l,g) in enumerate(zip(q,sg)):
            u=U[:,l]; 
            if g<0:u=cj(u)
            nxt=mul(run,u)
            for (p,side,kind,w) in ins[l]:
                Y=X if kind=='X' else rot(U[:,w],X) if kind=='up' else rot(cj(U[:,w]),X)
                # factor e^{tY}l e^{tY'} ; for inverse link: e^{-tY'} l* e^{-tY}
                first=(side=='L')==(g>0); V.append((2*pos+(0 if first else 1),p,g*rot(run if first else nxt,Y)))
            run=nxt
        p0,pv=run[:,0],run[:,1:]
        for i,(o1,p1,v1) in enumerate(V):
            for (o2,p2,v2) in V[i:]:
                # quaternions: Y1 Y2 P real part, Yi pure: (-v1.v2, v1xv2)*P -> real = -(v1.v2)p0-(v1xv2).pv
                r=(v1*v2).sum(-1)*p0
                if o1!=o2: r=r+(np.cross(v1,v2)*pv).sum(-1)*(1 if o1<o2 else -1)
                r=r.mean(); k=(p1,p2); H[k]=H.get(k,0)+r
                if (i2:=0) or (v1 is not v2): H[(p2,p1)]=H.get((p2,p1),0)+r
    A=np.zeros((n,n)); 
    for (a,b),r in H.items():A[a,b]+=r
    return A
Qcl=resid(rs,rf,np.ones(nf,bool)); w,v=np.linalg.eigh(Qcl); g=w>1e-9*w.max(); P=v[:,g]/np.sqrt(w[g]); Z=v[:,~g]
groups_=[np.flatnonzero(col==c) for c in range(col.max()+1)]
T=int(sys.argv[3])
def red(H,c=None):
    A,B,D=H[:ns_,:ns_],H[:ns_,ns_:],H[ns_:,ns_:]
    if c is None: c=-np.linalg.pinv(D,hermitian=True,rcond=1e-6)@B.T
    return A+B@c+c.T@B.T+c.T@D@c,c
for b in map(float,sys.argv[4:]):
    U=np.zeros((M,nl,4));U[...,0]=1; Hs=[0,0]
    for it in range(20+2*T):
        for ls in groups_: U[:,ls]=hb(staple(U,ls),b)
        if it>=20 and it%2==0: Hs[(it//2)%2]=Hs[(it//2)%2]+meas(U,(it//4)%3)/(T/2)
    R0,c=red(Hs[0]); R1,_=red(Hs[1],c); R1=(R1+R1.T)/2
    e0=np.linalg.eigvalsh(P.T@R0@P); e1=np.linalg.eigvalsh(P.T@R1@P)
    print('d',d,'L',L,'b',b,'E[S\'\'] optimal shift / classical: top same sample %.4f independent %.4f bottom %.3f blind %.4f'%(e0[-1],e1[-1],e1[0],abs(Z.T@R0@Z).max()),flush=True)
