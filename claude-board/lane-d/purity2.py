import numpy as np, sys
exec(open('purity.py').read().split('# einsum:')[0])
# sequential contraction; state: tensor with axes = [open corner legs..., ell indices...]
order=nodes
open_c=[]; ells=0; S=np.ones([]) 
for i,n in enumerate(order):
  cs=[ci for ci,_ in legs[n]]; Bn=B[n]            # axes: 6 legs (2) + ell(5)
  shared=[c for c in cs if c in open_c]
  # contract shared corners: S axis positions and Bn axis positions
  sa=[open_c.index(c) for c in shared]; ba=[cs.index(c) for c in shared]
  S=np.tensordot(S,Bn,axes=(sa,ba)) if S.ndim else Bn.copy()
  rest_open=[c for c in open_c if c not in shared]; new=[c for c in cs if c not in shared]
  # axes now: rest_open, ells(old), new, ell_new  ; reorder to [open..., ells...]
  nro=len(rest_open); ne=ells; nn=len(new)
  perm=list(range(nro))+list(range(nro+ne,nro+ne+nn))+list(range(nro,nro+ne))+[nro+ne+nn]
  S=np.transpose(S,perm); open_c=rest_open+new; ells+=1
  print(i,n,'open',len(open_c),'size',S.size,flush=True)
T=S.reshape([5]*8)
J=np.sum(np.abs(T)**2); print('J_full =',repr(J),' Dot tr M =',446792448/(3**7*2**18))
for i,n in enumerate(nodes):
  Tm=np.moveaxis(T,i,0).reshape(5,-1); M=Tm@Tm.conj().T; P=np.trace(M@M).real/np.trace(M).real**2
  print('node',n,'purity %.12f'%P,'eigs/trace',np.round(np.linalg.eigvalsh(M)/np.trace(M).real,6))
print('Dot exact P = %.12f'%(2568376107921309696/12775903461749293056))
np.save('T.npy',T)
