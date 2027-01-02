# side L, all pinned =1, free links heat bath SU(2); e_p = <1/2 tr U_p> for plaquettes touching; then min_a sum e_p(..)^2 <= Qcl ?
import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from cl import *
d,L=int(sys.argv[1]),int(sys.argv[2]); rng=np.random.default_rng(5)
s,f,pl=geo(d,L); fp=[q for q,w in pl if any(l in f for l in q)]
nl=len(s)+len(f); ix={**{l:i+len(f) for l,i in s.items()},**f}; nf=len(f)
pq=np.array([[ix[l] for l in q] for q in fp]); M=64
def mul(x,y): 
    a,A=x[...,0],x[...,1:];c,B=y[...,0],y[...,1:]
    return np.concatenate([(a*c-(A*B).sum(-1))[...,None],a[...,None]*B+c[...,None]*A+np.cross(A,B)*1.],-1)
cj=lambda x:x*np.array([1,-1,-1,-1.])
# staples per free link
st=[[] for _ in range(nf)]
for a,b_,c,e in pq:
    for j,l in enumerate((a,b_,c,e)):
        if l<nf: st[l].append(((a,b_,c,e),j))
# colour: links with no common plaquette
col=-np.ones(nf,int)
for l in range(nf):
    nb={col[k] for q,_ in st[l] for k in q if k<nf and k!=l}; c=0
    while c in nb:c+=1
    col[l]=c
ns=max(len(x) for x in st); assert all(len(x)==ns for x in st)
Sidx=np.array([[ (q,j) [0] for q,j in x] for x in st]); Sj=np.array([[j for q,j in x] for x in st])
def staple(U,ls):
    A=np.zeros((M,len(ls),4))
    for t in range(ns):
        q=Sidx[ls,t]; j=Sj[ls,t]
        W=[U[:,q[:,i]] for i in range(4)]
        for J in range(4):
            g=j==J
            if not g.any(): continue
            a,b_,c,e=[w[:,g] for w in W]
            # tr(a b c* e*) ; write as tr(U_l A)
            A[:,g]+= {0:lambda:mul(mul(b_,cj(c)),cj(e)),1:lambda:mul(mul(cj(c),cj(e)),a),2:lambda:cj(mul(mul(cj(e),a),b_)),3:lambda:cj(mul(mul(a,b_),cj(c)))}[J]()
    return A
def hb(A,b):
    r=np.linalg.norm(A,axis=-1);z=b*r+1e-12; x0=np.zeros(r.shape);todo=np.ones(r.shape,bool)
    while todo.any():
        n=todo.sum();u=rng.random(n);zz=z[todo];x=1+np.log(np.exp(-2*zz)+u*(1-np.exp(-2*zz)))/zz; ok=rng.random(n)<np.sqrt(np.clip(1-x*x,0,1))
        i=np.argwhere(todo)[ok]; x0[tuple(i.T)]=x[ok]; todo[tuple(i.T)]=False
    v=rng.normal(size=r.shape+(3,));v/=np.linalg.norm(v,axis=-1)[...,None]
    w=np.concatenate([x0[...,None],np.sqrt(np.clip(1-x0**2,0,1))[...,None]*v],-1)
    return mul(w,cj(A/r[...,None]))
_,_,F,rs,rf=forms(d,L); inn=[all(0<c<L for c in x) and x[m]+1<L for (x,m) in f]; keep=np.array([not i for i in inn])
Qcl=resid(rs,rf,np.ones(nf,bool)); w,v=np.linalg.eigh(Qcl); g=w>1e-9*w.max(); P=v[:,g]/np.sqrt(w[g])
groups=[np.flatnonzero(col==c) for c in range(col.max()+1)]
for b in map(float,sys.argv[3:]):
    U=np.zeros((M,nl,4));U[...,0]=1; E=0;n=0
    for it in range(120):
        for ls in groups: U[:,ls]=hb(staple(U,ls),b)
        if it>=30:
            p=mul(mul(U[:,pq[:,0]],U[:,pq[:,1]]),cj(mul(U[:,pq[:,3]],U[:,pq[:,2]])))[...,0]; E=E+p.mean(0);n+=1
    E/=n; touch=np.abs(rf[:,keep]).sum(1)>0; rt=np.sqrt(np.clip(E,0,1))[:,None]; rt2=np.where(touch[:,None],rt,0)
    Qe=resid(rs*rt2,rf*rt2,keep); r=np.linalg.eigvalsh(P.T@Qe@P)
    print('d',d,'L',L,'b',b,'plaq seen by shift min/max %.4f %.4f inner %s'%(E[touch].min(),E[touch].max(),round(float(E[~touch].mean()),4) if (~touch).any() else '-'),'max Q_e/Q_cl %.4f'%r[-1])
