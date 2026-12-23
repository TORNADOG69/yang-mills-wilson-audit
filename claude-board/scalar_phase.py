import numpy as np, itertools, sys
L=int(sys.argv[1]); M=int(sys.argv[2]); D=3
sites=list(itertools.product(range(L),repeat=D)); idx={s:i for i,s in enumerate(sites)}; n=len(sites)
def floor(th):
    T=np.zeros((n,n))
    for x in sites:
        for mu in range(D):
            y=list(x); y[mu]=(y[mu]+1)%L; j=idx[tuple(y)]; i=idx[x]
            ph=np.cos(th[mu]) if x[mu]==L-1 else 1.0   # th in {0,pi}: real sign
            T[i,i]+=1; T[j,j]+=1; T[i,j]-=ph; T[j,i]-=ph
    C=[]
    for b in itertools.product(range(L//M),repeat=D):
        v=np.array([1.0 if tuple(c//M for c in x)==b else 0 for x in sites]); C.append(v/np.linalg.norm(v))
    _,_,Vt=np.linalg.svd(np.array(C),full_matrices=True); N=Vt[len(C):].T
    return np.linalg.eigvalsh(N.T@T@N)[0]*M*M
for th in [(0,0,0),(0,np.pi,np.pi),(np.pi,0,np.pi),(np.pi,np.pi,0)]:
    print(L,M,np.round(th,2),round(floor(th),4))
