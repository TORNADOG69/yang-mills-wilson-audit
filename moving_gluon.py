"""E55: order g^(2/3) shift of the lowest gluon with momentum 2 pi/l in a small periodic SU(2) box.
H0 = 1/2 pi^2 + 1/4 sum_ij |c_i x c_j|^2 (Luescher), 9 constant modes c_i^b. l E_const = g^(2/3) (eps - eps0).
One gluon with momentum k (unit vector 3): l E = 2 pi + g^(2/3) (eps' - eps0) + ..., eps' = lowest eigenvalue of
H0 + c_3^b T^b on wave functions psi_a(c) (a = colour of the gluon), total colour 0. Variational, all states with <= N quanta."""
import numpy as np,scipy.sparse as sp,scipy.sparse.linalg as sl,itertools,sys
def basis(N,m=9):
    out=[];
    def rec(pre,left,k):
        if k==0: out.append(tuple(pre));return
        for n in range(left+1): rec(pre+[n],left-n,k-1)
    rec([],N,m); return out
def main(N,w):
    B0=basis(N);B1=basis(N+1);B2=basis(N+2);i0={b:i for i,b in enumerate(B0)};i1={b:i for i,b in enumerate(B1)};i2={b:i for i,b in enumerate(B2)}
    A0=np.array(B0);A1=np.array(B1)
    def xop(BA,A,idx,al):  # x_al from space BA into bigger space idx
        r,c,v=[],[],[]
        for j,b in enumerate(BA):
            n=b[al]; l=list(b); l[al]=n+1; r.append(idx[tuple(l)]);c.append(j);v.append(np.sqrt((n+1)/(2*w)))
            if n>0: l[al]=n-1; r.append(idx[tuple(l)]);c.append(j);v.append(np.sqrt(n/(2*w)))
        return sp.csr_matrix((v,(r,c)),shape=(len(idx),len(BA)))
    X01=[xop(B0,A0,i1,a) for a in range(9)]; X12=[xop(B1,A1,i2,a) for a in range(9)]
    id_=lambda i,b:3*i+b
    D=len(B0); V=sp.csr_matrix((D,D))
    for i in range(3):
        for j in range(i+1,3):
            for a in range(3):
                b,c=(a+1)%3,(a+2)%3
                Q=X12[id_(i,b)]@X01[id_(j,c)]-X12[id_(i,c)]@X01[id_(j,b)]; V=V+0.5*(Q.T@Q)
    P=sp.vstack([sp.identity(D,format='csr')]) ; emb=sp.csr_matrix((np.ones(D),([i1[b] for b in B0],range(D))),shape=(len(B1),D))
    X2=sum(x.T@x for x in X01); num=sp.diags((A0.sum(1)+4.5)*w)      # 1/2 p^2 + 1/2 w^2 x^2
    H0=(num-0.5*w*w*X2+V).tocsr()
    # colour generators g_a (real antisym), G_a=-i g_a : g_a = sum_i eps_abc adag_ib a_ic
    def hop(p,q):
        r,c,v=[],[],[]
        for j,b in enumerate(B0):
            if b[q]>0:
                l=list(b); f=np.sqrt(l[q]); l[q]-=1; f*=np.sqrt(l[p]+1); l[p]+=1; r.append(i0[tuple(l)]);c.append(j);v.append(f)
        return sp.csr_matrix((v,(r,c)),shape=(D,D))
    g=[]
    for a in range(3):
        b,c=(a+1)%3,(a+2)%3; m=sp.csr_matrix((D,D))
        for i in range(3): m=m+hop(id_(i,b),id_(i,c))-hop(id_(i,c),id_(i,b))
        g.append(m)
    pen=20.
    C0=-sum(m@m for m in g); e0=sl.eigsh(H0+pen*C0,k=3,which='SA',return_eigenvectors=False)
    t=[np.zeros((3,3)) for _ in range(3)]
    for a in range(3): b,c=(a+1)%3,(a+2)%3; t[a][b,c]=1;t[a][c,b]=-1
    par=A0.sum(1)%2; I=sp.identity(D,format='csr'); 
    X=[(emb.T@X01[id_(2,a)]).tocsr() for a in range(3)]
    sgn=sp.diags(np.where(par==0,1.,-1.))   # real form after the phase i^parity
    L=sum(sp.kron(sgn@X[a],sp.csr_matrix(t[a])) for a in range(3)); assert abs(L-L.T).max()<1e-10
    # phase does not touch g (conserves parity)
    J=[sp.kron(g[a],sp.identity(3))+sp.kron(I,sp.csr_matrix(t[a])) for a in range(3)]; CJ=-sum(m@m for m in J)
    H=sp.kron(H0,sp.identity(3)); 
    e1=sl.eigsh((H+L+pen*CJ).tocsr(),k=3,which='SA',return_eigenvectors=False); e2=sl.eigsh((H+pen*CJ).tocsr(),k=1,which='SA',return_eigenvectors=False)
    # two gluons, total colour 0. 'opp': momenta +k,-k on axis 3, coupling c_3.(T1-T2); 'perp': momenta along axes 1 and 2, c_1.T1+c_2.T2
    I3=np.eye(3); e3=None
    XX=[[(emb.T@X01[id_(i,a)]).tocsr() for a in range(3)] for i in range(3)]
    if PAIR:
        Lp=sum(sp.kron(sgn@X[a],sp.csr_matrix(np.kron(t[a],I3)-np.kron(I3,t[a]))) for a in range(3)) if PAIR=='opp' else sum(sp.kron(sgn@XX[0][a],sp.csr_matrix(np.kron(t[a],I3)))+sp.kron(sgn@XX[1][a],sp.csr_matrix(np.kron(I3,t[a]))) for a in range(3)); assert abs(Lp-Lp.T).max()<1e-10
        Jp=[sp.kron(g[a],sp.identity(9))+sp.kron(I,sp.csr_matrix(np.kron(t[a],I3)+np.kron(I3,t[a]))) for a in range(3)]
        CJp=-sum(m@m for m in Jp)
        e3=sorted(sl.eigsh((sp.kron(H0,sp.identity(9))+Lp+pen*CJp).tocsr(),k=3,which='SA',return_eigenvectors=False,tol=1e-7))
    return D,sorted(e0),sorted(e1),e2,e3
for PAIR in('opp','perp'):
  for N,w in((4,1.6),(5,1.7),(6,1.7),(7,1.8)):
    D,e0,e1,e2,e3=main(N,w); print(PAIR,N,w,D,'eps0 %.4f 2+ %.4f | one gluon %.4f shift %+.4f | pair'%(e0[0],e0[1],e1[0],e1[0]-e0[0]),np.round(e3,4),'shift %+.4f'%(e3[0]-e0[0]),flush=True)
