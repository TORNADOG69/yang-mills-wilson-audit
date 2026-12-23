# D10: independent rebuild of the shared-edge Gram purity at a clean (all-fundamental) 4D raw vertex.
# Honest construction: 8 nodes (halfedges +-mu), each with 6 corner legs of type V or V* from the plaquette traces,
# orthonormal invariant basis per node (null space of the total su(2) generators), corners = delta pairings V<->V*.
import numpy as np, itertools
sx=np.array([[0,1],[1,0]])/2; sy=np.array([[0,-1j],[1j,0]])/2; sz=np.array([[1,0],[0,-1]])/2
gens=[sx,sy,sz]
nodes=[(m,s) for m in range(4) for s in (+1,-1)]          # (direction, sign)
legs={n:[] for n in nodes}                                 # list of (corner_id, type) ; type 'V' or 'W' (=V*)
corners=[]
for mu in range(4):
  for nu in range(mu+1,4):
    # base y=x: (x,+mu) V , (x,+nu) V*
    corners.append((((mu,1),'V'),((nu,1),'W')))
    # base y=x-mu: (x,-mu) V*, (x,+nu) V
    corners.append((((mu,-1),'W'),((nu,1),'V')))
    # base y=x-nu: (x,+mu) V*, (x,-nu) V
    corners.append((((mu,1),'W'),((nu,-1),'V')))
    # base y=x-mu-nu: (x,-nu) V*, (x,-mu) V
    corners.append((((nu,-1),'W'),((mu,-1),'V')))
for ci,(a,b) in enumerate(corners):
  legs[a[0]].append((ci,a[1])); legs[b[0]].append((ci,b[1]))
assert all(len(v)==6 for v in legs.values()) and len(corners)==24
for n in nodes: assert sorted(t for _,t in legs[n])==['V']*3+['W']*3, (n,legs[n])
def inv_basis(types):
  k=len(types); D=2**k; J=[np.zeros((D,D),complex) for _ in range(3)]
  for g in range(3):
    for p,t in enumerate(types):
      gm=gens[g] if t=='V' else -gens[g].T
      op=np.array([[1]]); 
      for q in range(k): op=np.kron(op, gm if q==p else np.eye(2))
      J[g]+=op
  C=sum(j.conj().T@j for j in J)          # Casimir-like PSD, null space = invariants
  w,v=np.linalg.eigh(C); B=v[:,w<1e-9]; return B.reshape([2]*k+[B.shape[1]])
B={n:inv_basis([t for _,t in legs[n]]) for n in nodes}
print('invariant dims',[B[n].shape[-1] for n in nodes])
# einsum: corner index ci shared by two legs (delta pairing). node ell indices 24..31
args=[]
for i,n in enumerate(nodes):
  args+= [B[n], [ci for ci,_ in legs[n]]+[24+i]]
T=np.einsum(*args,list(range(24,32)),optimize='greedy')
J=np.sum(np.abs(T)**2); print('J_full = ||T||^2 =',J,' Dot: tr M = 446792448/(3^7 2^18) =',446792448/(3**7*2**18))
for i,n in enumerate(nodes):
  Tm=np.moveaxis(T,i,0).reshape(5,-1); M=Tm@Tm.conj().T; P=np.trace(M@M).real/np.trace(M).real**2
  print('node',n,'purity',repr(P), 'eig',np.round(np.linalg.eigvalsh(M)/np.trace(M).real,5))
print('Dot exact P =',2568376107921309696/12775903461749293056)
np.save('T.npy',T)
