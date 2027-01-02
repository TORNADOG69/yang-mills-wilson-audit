# (PIN), all abelian surface fields at once: box of side 4 (free inside) against the same box cut into side-2 cubes with pinned walls.
# usage: cut.py d K4_seed1 K4_seed2 K2file ; the top direction is found with one seed and measured with the other.
import numpy as np,sys,itertools
d=int(sys.argv[1]); L=4; h=2
def load(f):
    f=open(f,'rb'); nb,nl=np.fromfile(f,np.int32,2); return np.fromfile(f,float,nb*nb).reshape(nb,nb)
def links(L):
    N=L+1; out=[]; 
    for x in itertools.product(range(N),repeat=d):
        x=x[::-1]  # x[0] fastest
        for m in range(d):
            if x[m]<L and any(x[k] in(0,L) for k in range(d) if k!=m): out.append((x,m))
    return out
B=links(4); s=links(2); K2=load(sys.argv[4]); idx={l:i for i,l in enumerate(B)}
big=dict(idx)
loc=[]
for o in itertools.product(range(2),repeat=d):
    row=[]
    for (x,m) in s:
        y=(tuple(x[k]+h*o[k] for k in range(d)),m)
        if y not in big: big[y]=len(big)
        row.append(big[y])
    loc.append(row)
n=len(big); KT=np.zeros((n,n))
K2=(K2+K2.T)/2
for r in loc: KT[np.ix_(r,r)]+=K2
nb=len(B); A,Bm,D=KT[:nb,:nb],KT[:nb,nb:],KT[nb:,nb:]
S=A-Bm@np.linalg.pinv(D,hermitian=True,rcond=1e-4)@Bm.T; S=(S+S.T)/2
# gauge projector: image of boundary links coboundary
sites=sorted({x for x,m in B}|{tuple(x[k]+(k==m) for k in range(d)) for x,m in B}); si={x:i for i,x in enumerate(sites)}
G=np.zeros((nb,len(sites)))
for i,(x,m) in enumerate(B): G[i,si[tuple(x[k]+(k==m) for k in range(d))]]+=1; G[i,si[x]]-=1
u,sv,_=np.linalg.svd(G,full_matrices=True); P=u[:,(sv>1e-9).sum():]
S=P.T@S@P; w,v=np.linalg.eigh(S); W=v/np.sqrt(w)
R=[]
for f in sys.argv[2:4]:
    K=load(f); K=P.T@((K+K.T)/2)@P; R.append(W.T@K@W)
for a,b in((0,1),(1,0)):
    e,q=np.linalg.eigh(R[a]); m=min(20,len(e)); print('fields',len(e),'same-seed top %.4f  cross-checked top5'%e[-1],[round(float(q[:,-j]@R[b]@q[:,-j]),4) for j in range(1,6)],' min eig S/b %.4f'%w[0])
e=np.linalg.eigvalsh((R[0]+R[1])/2); print('mean of both: top %.4f'%e[-1],'bottom %.4f'%e[0])
