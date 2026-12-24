import numpy as np, itertools, sys
K=int(sys.argv[1]) if len(sys.argv)>1 else 4
s=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.array([[1,0],[0,-1]],complex)]
def E(v):
    t=np.linalg.norm(v)
    if t<1e-300: return np.eye(2,dtype=complex)
    n=v/t; return np.cos(t/2)*np.eye(2)+1j*np.sin(t/2)*sum(n[i]*s[i] for i in range(3))
def Ad(g,v): # g E(v) g^-1 -> rotation vector
    M=g@sum(v[i]*s[i] for i in range(3))@g.conj().T
    return np.array([np.real(np.trace(M@s[i]))/2 for i in range(3)])
def fplaq(C,mu,nu,a):  # a: 4x3 for links (x,mu),(x+mu,nu),(x+nu,mu),(x,nu)
    U1=E(C[mu]/K)@E(a[0]); U2=E(C[nu]/K)@E(a[1]); U3=E(C[mu]/K)@E(a[2]); U4=E(C[nu]/K)@E(a[3])
    P=U1@U2@U3.conj().T@U4.conj().T
    return 2-np.real(np.trace(P))
def localH(C,mu,nu,h=1e-4):
    H=np.zeros((12,12)); g=np.zeros(12); f0=fplaq(C,mu,nu,np.zeros((4,3)))
    def F(x): return fplaq(C,mu,nu,x.reshape(4,3))
    e=np.eye(12)
    for i in range(12):
        g[i]=(F(h*e[i])-F(-h*e[i]))/(2*h)
        for j in range(i,12):
            H[i,j]=H[j,i]=(F(h*e[i]+h*e[j])-F(h*e[i]-h*e[j])-F(-h*e[i]+h*e[j])+F(-h*e[i]-h*e[j]))/(4*h*h)
    return f0,g,H
sites=list(itertools.product(range(K),repeat=3)); sid={x:i for i,x in enumerate(sites)}
def lid(x,mu): return (sid[tuple(np.mod(x,K))]*3+mu)
N=3*K**3*3
def shift(x,mu): y=list(x); y[mu]=(y[mu]+1)%K; return tuple(y)
def assemble(C):
    H=np.zeros((N,N)); G=np.zeros(N); V0=0
    for mu,nu in [(0,1),(0,2),(1,2)]:
        f0,g,h=localH(C,mu,nu)
        for x in sites:
            ls=[lid(x,mu),lid(shift(x,mu),nu),lid(shift(x,nu),mu),lid(x,nu)]
            idx=np.concatenate([np.arange(3*l,3*l+3) for l in ls])
            H[np.ix_(idx,idx)]+=h; G[idx]+=g; V0+=f0
    return V0,G,H
def fiberproj(C):
    cols=[]
    for mu in range(3):
        for b in range(3):
            v=np.zeros(N)
            for x in sites: v[3*lid(x,mu)+b]=1
            cols.append(v)
    for x in sites:
        for b in range(3):
            chi=np.zeros(3); chi[b]=1; v=np.zeros(N)
            for mu in range(3):
                g=E(-C[mu]/K)
                v[3*lid(x,mu):3*lid(x,mu)+3]+=Ad(g,chi)   # chi_x term
                y=tuple(np.array(x)); 
                # -chi_{x} on link (x-mu,mu)
                xm=list(x); xm[mu]=(xm[mu]-1)%K
                v[3*lid(tuple(xm),mu):3*lid(tuple(xm),mu)+3]-=chi
            cols.append(v)
    A=np.array(cols).T
    u,sv,_=np.linalg.svd(A,full_matrices=True)
    rk=(sv>1e-8*sv[0]).sum()
    return u[:,rk:], rk
def Eq(C):
    V0,G,H=assemble(C); B,rk=fiberproj(C)
    M=B.T@H@B; ev=np.linalg.eigvalsh(M)
    return 0.5*np.sum(np.sqrt(2*np.clip(ev,0,None)))*K, ev.min(), V0, np.linalg.norm(B.T@G), B.shape[1]
if __name__=="__main__":
    e0,m0,_,_,nf=Eq(np.zeros((3,3)))
    print("K",K,"Eq(0) [P=1 units]",e0,"fiber dim",nf,"min fiber hess eig",m0)
    C=np.zeros((3,3)); C[0,2]=np.pi
    e,m,V0,gn,nf=Eq(C); print("W(pi,0,0)",e-e0,"min eig",m,"fiber grad",gn, "dim",nf)
