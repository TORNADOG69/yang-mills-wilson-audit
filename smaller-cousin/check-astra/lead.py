# exact (integer/rational) referee check of Astra's leading comparison, 4^4 box -> side 2. own code.
import itertools as I, numpy as np, scipy.linalg as sl, sys
from fractions import Fraction as Fr
from collections import Counter,defaultdict
L=int(sys.argv[1]) if len(sys.argv)>1 else 4; n=int(sys.argv[2]) if len(sys.argv)>2 else 2; d=4
def add(x,i): y=list(x); y[i]+=1; return tuple(y)
links={}
for x in I.product(range(L+1),repeat=d):
  for i in range(d):
    if x[i]<L: links[(x,i)]=len(links)
outer=lambda l: any(l[0][k] in(0,L) for k in range(d) if k!=l[1])
wall=lambda l: any(l[0][k]%n==0 for k in range(d) if k!=l[1])
faces=[];
for x in I.product(range(L+1),repeat=d):
  for i,j in I.combinations(range(d),2):
    if x[i]<L and x[j]<L and not any(x[k] in(0,L) for k in range(d) if k not in(i,j)):
      faces.append((x,i,j,[((x,i),1),((add(x,i),j),1),((add(x,j),i),-1),((x,j),-1)]))
print("nonouter faces",len(faces))
iswall=[any(f[0][k]%n==0 for k in range(d) if k not in f[1:3]) for f in faces]
ff=[frozenset(l for l,s in f[3] if not outer(l)) for f in faces]
fc=[frozenset(l for l,s in f[3] if not wall(l)) for f in faces]
print("free-set sizes uncut",Counter(map(len,ff)),"cut",Counter(map(len,fc)),"on walls",sum(iswall))
def triples(fs):
  by={s:k for k,s in enumerate(fs) if len(s)==2}; inc=defaultdict(list)
  for s,k in by.items():
    for l in s: inc[l].append(k)
  T=set()
  for l,ks in inc.items():
    for a,b in I.combinations(ks,2):
      c=by.get(fs[a]^fs[b])
      if c is not None: T.add(tuple(sorted((a,b,c))))
  # no other triple (any sizes) may exist: brute parity test over all faces
  allinc=defaultdict(list); byall=defaultdict(list)
  for k,s in enumerate(fs):
    if s: byall[s].append(k)
    for l in s: allinc[l].append(k)
  T2=set()
  for a in range(len(fs)):
    if not fs[a]: continue
    for l in fs[a]:
      for b in allinc[l]:
        if b!=a:
          for c in byall.get(fs[a]^fs[b],[]): T2.add(tuple(sorted((a,b,c))))
  assert T==T2,(len(T),len(T2)); return sorted(T)
Tf,Tc=triples(ff),triples(fc); print("triples uncut",len(Tf),"cut",len(Tc), "uncut ones on walls",sum(all(iswall[k] for k in t) for t in Tf))
def orient(fs,t):
  # signs so that every free link cancels
  a=t[0]; sg={a:1}
  for _ in range(2):
    for p in t:
      for q in t:
        if p in sg and q not in sg:
          l=next(iter(fs[p]&fs[q])); sp=dict(faces[p][3])[l]; sq=dict(faces[q][3])[l]; sg[q]=-sg[p]*sp*sq
  tot=Counter()
  for p in t:
    for l,s in faces[p][3]:
      if l in fs[p]: tot[l]+=sg[p]*s
  assert all(v==0 for v in tot.values()); return sg
def mat(fs,T):
  M=np.zeros((len(T),len(faces)),int)
  for r,t in enumerate(T):
    for p,s in orient(fs,t).items(): M[r,p]=s
  return M
TF,TC=mat(ff,Tf),mat(fc,Tc)
D=np.zeros((len(faces),len(links)),int)
for k,f in enumerate(faces):
  for l,s in f[3]: D[k,links[l]]+=s
# flux must only see pinned links
of=np.array([outer(l) for l in links]); wa=np.array([wall(l) for l in links])
assert not (TF@D)[:,~of].any() and not (TC@D)[:,~wa].any(); print("fluxes depend on pinned links only: ok")
W=np.diag([int(b) for b in iswall])
np.savez("forms_%d_%d.npz"%(L,n),TF=TF,TC=TC,D=D,iswall=np.array(iswall),of=of,wa=wa)
# space = curls of pinned (outer+wall) links; g = curl of star faces modulo free-link shifts
Dp=D[:,wa]; Dfree=D[:,~wa]
Q,_=np.linalg.qr(np.hstack([Dfree.astype(float)])) if Dfree.shape[1] else (None,None)
u,s,vt=np.linalg.svd(Dfree.astype(float),full_matrices=False); u=u[:,s>1e-9]
P=np.eye(len(faces))-u@u.T; Pg=P@Dp                     # minimal extension field strengths (w part untouched)
E=Pg.T@Pg; ev,V=np.linalg.eigh(E); keep=ev>1e-9; B=V[:,keep]/np.sqrt(ev[keep]); print("dim of fields with nonzero E",keep.sum())
F=B.T@(Dp.T@TF.T@TF@Dp)@B; C=B.T@(Dp.T@TC.T@TC@Dp)@B; WW=B.T@(Dp.T@W@Dp)@B
print("rank T_f",np.linalg.matrix_rank(F,1e-8),"rank T_c",np.linalg.matrix_rank(C,1e-8),"rank w",np.linalg.matrix_rank(WW,1e-8),"rank (w,T_c)",np.linalg.matrix_rank(WW+C,1e-8))
G=np.eye(len(WW))-WW
if (L,n)==(4,2): print("min eig of T_c-T_f-(g^2-6w^2):",np.linalg.eigvalsh(C-F-G+6*WW)[:3], " with 3w^2:",np.linalg.eigvalsh(C-F-G+3*WW)[0])
e,v=np.linalg.eigh(WW); N=v[:,e<1e-9]; Cn=N.T@C@N; Fn=N.T@F@N
ec,vc=np.linalg.eigh(Cn); k=ec>1e-9; print("w=0 space dim",N.shape[1],"T_c kernel there",(~k).sum(), "T_f on that kernel",np.abs(np.linalg.eigvalsh(vc[:,~k].T@Fn@vc[:,~k])).max() if (~k).any() else 0)
X=vc[:,k]/np.sqrt(ec[k]); print("beta->0 limit of max K_f/K_c (free parts, w=0):",np.linalg.eigvalsh(X.T@Fn@X)[-1]," min T_c/g^2:",ec[k][0])
