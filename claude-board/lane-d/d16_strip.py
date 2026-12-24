# Independent rebuild of Dot's six-row strip transfer (all-width binary SOS, beta = 28/25).
import numpy as np, itertools, scipy.sparse as sp, scipy.sparse.linalg as sla
m=6; bit=lambda v,j:(v>>j)&1
def checker(u,v,j): a,b,c,d=bit(u,j),bit(v,j),bit(u,j+1),bit(v,j+1); return a==d and b==c and a!=b
adm=[(u,v) for u in range(64) for v in range(64) if not any(checker(u,v,j) for j in range(m-1))]
print('admissible pair states',len(adm),'(Dot: 2258)')
idx={s:i for i,s in enumerate(adm)}
ap,ap65,z15,b65,b15,c65=0.4691,0.4032,1.258,0.9461,0.9331,0.9578
def bd(u,v,j): s={bit(u,j-1),bit(v,j-1),bit(u,j),bit(v,j)}; return len(s)>1
rows=[];cols=[];vals=[]
for (u,v) in adm:
  for w in range(64):
    if (v,w) not in idx: continue
    Px=bin(v^w).count('1'); Py=sum(bit(v,j)!=bit(v,j+1) for j in range(m-1))
    Bs=0
    for j in range(1,5):
      nbrs=[bit(u,j),bit(w,j),bit(v,j-1),bit(v,j+1)]; dcount=sum(x!=bit(v,j) for x in nbrs)
      Bs+= dcount in (1,2,3)
    Ix=sum(1 for j in range(1,6) if bit(v,j-1)==bit(v,j) and bd(u,v,j) and bd(v,w,j))
    Iy=sum(1 for j in range(1,5) if bit(u,j)==bit(v,j) and bd(u,v,j) and bd(u,v,j+1))
    Ts=sum(1 for j in range(1,6) if (bit(u,j-1)+bit(v,j-1)+bit(u,j)+bit(v,j)) in (1,3))
    wgt=ap**Px*ap65**Py*z15**Bs*b65**Ix*b15**Iy*c65**Ts
    rows.append(idx[(u,v)]); cols.append(idx[(v,w)]); vals.append(wgt)
print('positive transitions',len(vals),'(Dot: 85126)')
Tm=sp.csr_matrix((vals,(rows,cols)),shape=(len(adm),len(adm)))
lam=sla.eigs(Tm,k=1,which='LM',return_eigenvectors=False); rho=abs(lam[0]); print('spectral radius rho = %.5f (Dot bound: <= 3)'%rho)
for Lx in (256,1024,10**6):
  print('Lx',Lx,' per-base bound 0.8255*(2258*rho^Lx)^(1/(6Lx)) = %.5f'%(0.8255*np.exp((np.log(2258)+Lx*np.log(rho))/(6*Lx))))
