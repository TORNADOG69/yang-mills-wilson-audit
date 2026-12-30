from e import *
def K2(L,k,kap):
    n,p,d,lam,sm,W,Es,D=setup(L,k)
    G=np.diag((abs(W)**2/lam).sum(1)); u=D/np.linalg.norm(D); T=np.linalg.svd(np.eye(4)-np.outer(u,u.conj()))[0][:,:3]
    w,vv=np.linalg.eigh(np.linalg.inv(np.eye(3)/kap+T.conj().T@G@T)); k2=(abs(D)**2).sum(); out=[]
    j0=np.where(abs(n).sum(0)==0)[0][0]
    for i in range(3):
        v=T@vv[:,i]; X=(W.conj()*(w[i]*v)[:,None])/lam; dv=abs((d.conj()*X).sum(0)).max()
        cu=lam*(abs(X)**2).sum(0); ex=np.delete(cu*(1+np.log(1+(p**2).sum(0)*L*L)),j0).sum()
        out.append(tuple(float(x) for x in np.round([(w[i]/k2-1)/k2,(cu.sum()/k2-1)/k2,ex/k2**2],4)))
    return out
for kap in (1.,.1):
  for k in ([.05,.02,0,0],[.2,.1,.3,0],[1,2,.5,3],[np.pi]*4):
    print(kap,k); [print('  ',L,K2(L,k,kap)) for L in (3,5,7,9,11)]
