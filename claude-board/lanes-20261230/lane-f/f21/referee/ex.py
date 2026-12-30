# exact: d=2, 2x2 torus, L=1 cells, group S3 or Q8-like; Phi(V)=sum_U e^{beta plaq} prod k(V|U)
import numpy as np, itertools
P=list(itertools.permutations(range(3)));ix={p:i for i,p in enumerate(P)}
mul=np.array([[ix[tuple(a[b[i]] for i in range(3))] for b in P] for a in P]);inv=np.array([list(r).index(ix[(0,1,2)]) for r in mul]);e=ix[(0,1,2)]
fix=np.array([sum(p[i]==i for i in range(3)) for p in P]);Sc=(fix-1)/2.
G=6;I=np.indices((G,)*8).reshape(8,-1)
l=lambda x,y,m:4*(x%2)+2*(y%2)+m
def pl(x,y):
  return Sc[mul[mul[I[l(x,y,0)],I[l(x+1,y,1)]],inv[mul[I[l(x,y,1)],I[l(x,y+1,0)]]]]]
pls=[pl(x,y) for x in range(2) for y in range(2)]
def Phi(bs,kb):
  T=np.exp(sum(b*(p-1) for b,p in zip(bs,pls))).reshape((G,)*8)
  K=np.exp(kb*Sc[mul[inv][:, :]]);K/=K.sum(1,keepdims=True)
  for a in range(8): T=np.moveaxis(np.tensordot(K,T,(1,a)),0,a)
  return T
for b,kb in[(.5,1),(2,1),(4,3),(1,6)]:
  A=Phi([b]*4,kb);z=A[(e,)*8]
  m=np.sort((A/z).ravel())
  print(b,kb,"max/Phi1",m[-1],"count at 1",(m>1-1e-9).sum())
  for F in([0],[0,1],[0,3]):
    B=Phi([b/2 if i in F else b for i in range(4)],kb);s=Phi([b/2]*4,kb)[(e,)*8]
    print("  marks",F,B.max()/s)  # every plaq touches all 4 cells
