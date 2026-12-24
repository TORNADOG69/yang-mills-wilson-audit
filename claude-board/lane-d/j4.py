import numpy as np
exec(open('purity.py').read().split('B={n:inv_basis')[0])
def spin_gens(j):
  d=int(2*j+1); m=np.arange(j,-j-1,-1); Jz=np.diag(m)
  Jp=np.zeros((d,d)); 
  for k in range(1,d): Jp[k-1,k]=np.sqrt(j*(j+1)-m[k]*(m[k]+1))
  return [(Jp+Jp.T)/2, (Jp-Jp.T)/(2j), Jz]
def inv_basis2(types,dims):
  D=int(np.prod(dims)); J=[np.zeros((D,D),complex) for _ in range(3)]
  for p,(t,d) in enumerate(zip(types,dims)):
    G=spin_gens((d-1)/2)
    for g in range(3):
      gm=G[g] if t=='V' else -G[g].T; op=np.array([[1]])
      for q,dq in enumerate(dims): op=np.kron(op, gm if q==p else np.eye(dq))
      J[g]+=op
  C=sum(j.conj().T@j for j in J); w,v=np.linalg.eigh(C); Bm=v[:,w<1e-9]; return Bm.reshape(list(dims)+[Bm.shape[1]])
def Jv(dirty):
  dimc={ci:(4 if ci==dirty else 2) for ci in range(24)}
  Bs={n:inv_basis2([t for _,t in legs[n]],[dimc[ci] for ci,_ in legs[n]]) for n in nodes}
  open_c=[]; ells=0; S=None
  for n in nodes:
    cs=[ci for ci,_ in legs[n]]; Bn=Bs[n]; shared=[c for c in cs if c in open_c]
    if S is None: S=Bn.copy(); open_c=cs[:]; ells=1; continue
    S=np.tensordot(S,Bn,axes=([open_c.index(c) for c in shared],[cs.index(c) for c in shared]))
    ro=[c for c in open_c if c not in shared]; new=[c for c in cs if c not in shared]; nro,nn=len(ro),len(new)
    S=np.transpose(S,list(range(nro))+list(range(nro+ells,nro+ells+nn))+list(range(nro,nro+ells))+[nro+ells+nn])
    open_c=ro+new; ells+=1
  return np.sum(np.abs(S)**2), [Bs[n].shape[-1] for n in nodes]
J4,dims=Jv(0); JH,_=Jv(-1)
print('J_H',JH,'J4',J4,'dims',dims,'ratio J4/J_H =',J4/JH,' Dot:',347432878080/857841500160)
