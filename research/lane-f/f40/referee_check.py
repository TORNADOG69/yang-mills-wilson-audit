import numpy as np, itertools
def build(R):
    S=list(itertools.product(range(R),repeat=4)); L={};Pq=[]
    e=np.eye(4,dtype=int)
    for x in S:
        for m in range(4):
            if x[m]<R-1: L[(x,m)]=len(L)
    for x in S:
        for m in range(4):
            for k in range(m+1,4):
                if x[m]<R-1 and x[k]<R-1:
                    xm=tuple(np.add(x,e[m]));xk=tuple(np.add(x,e[k]))
                    Pq.append((L[(x,m)],L[(xm,k)],L[(xk,m)],L[(x,k)]))
    return S,L,np.array(Pq)
for R in (3,4):
    S,L,P=build(R); d=np.zeros((len(P),len(L)))
    for i,(a,b,c,f) in enumerate(P): d[i,a]+=1;d[i,b]+=1;d[i,c]-=1;d[i,f]-=1
    w=np.linalg.eigvalsh(d.T@d); w=np.sort(w[w>1e-8])
    mu=[2-2*np.cos(np.pi*k/R) for k in range(R)]
    # coexact 1-forms: multiplicity (#nonzero k)-1 for each k!=0
    t=np.sort([sum(mu[j] for j in k) for k in itertools.product(range(R),repeat=4) for _ in range(max(0,sum(j>0 for j in k)-1))])
    print(R,len(w),len(t),abs(w-t).max() if len(w)==len(t) else None,w.max())
for R in (32,64,128,256):
    N=R//16; k=np.arange(R); mu=2-2*np.cos(np.pi*k/R)
    m2=np.add.outer(mu,mu).ravel()
    h,ed=np.histogram(m2,bins=4000,range=(0,8)); c=np.arange(4000)*8/4000
    lam=np.add.outer(c,c); W=np.outer(h,h)
    print(R,N,3*(W*np.clip(1-lam/16,0,1)**(2*N)).sum()/R**2)
# SU(2) descent, free box, rough field
def mul(a,b):
    return np.concatenate([a[:,:1]*b[:,:1]-(a[:,1:]*b[:,1:]).sum(1,keepdims=True), a[:,:1]*b[:,1:]+b[:,:1]*a[:,1:]+np.cross(a[:,1:],b[:,1:])],1)
con=lambda a:a*np.array([1,-1,-1,-1])
S,L,P=build(4); rng=np.random.default_rng(1)
def H(U):
    a,b,c,f=[U[P[:,i]] for i in range(4)]
    return (1-mul(mul(a,b),mul(con(c),con(f)))[:,0]).sum()
def step(U):
    a,b,c,f=[U[P[:,i]] for i in range(4)]; Z=np.zeros((len(U),3))
    q=mul(mul(a,b),mul(con(c),con(f))); np.add.at(Z,P[:,0],q[:,1:])
    q2=mul(mul(b,con(c)),mul(con(f),a)); np.add.at(Z,P[:,1],q2[:,1:])
    q3=mul(mul(c,con(b)),mul(con(a),f)); np.add.at(Z,P[:,2],q3[:,1:])
    q4=mul(mul(f,c),mul(con(b),con(a))); np.add.at(Z,P[:,3],q4[:,1:])
    Z=-Z/16; n=np.linalg.norm(Z,axis=1,keepdims=True)+1e-300
    return mul(np.concatenate([np.cos(n),np.sin(n)*Z/n],1),U), (Z*16)
mn=9
for t in range(20):
    U=rng.normal(size=(len(L),4))+rng.choice([0,1,3,10])*np.array([1,0,0,0]); U/=np.linalg.norm(U,axis=1,keepdims=True)
    for i in range(10):
        h0=H(U);V,Z=step(U);h1=H(V); mn=min(mn,(h0-h1)/((Z**2).sum()/16)); U=V
print('min descent ratio (>=.25 needed)',mn)
