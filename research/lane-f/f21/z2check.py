# exact check of F21 Theorems A and B: Z2 gauge theory, d=2, fine 4x4 torus, L=2, coarse 2x2, random-face soft blocking
import numpy as np, itertools, sys
b,kb=float(sys.argv[1]),float(sys.argv[2]); N=4
# links (x,y,mu); cell of coarse X = {2X,2X+1}^2, root = (2X,2Y). plane crossing fine link starts at odd coordinate.
idx={(x,y,m):2*(x*N+y)+m for x in range(N) for y in range(N) for m in range(2)}
# reflection-covariant roots: use cell-internal paths from a root that is mirror symmetric -> attach coarse site to ALL sites? use frame links instead:
# coarse site variable sits at an extra root vertex joined to the 4 cell sites by gauge "spokes" fixed to 1 (tree), so the cell is mirror symmetric.
free=[i for i in range(32)]
# gauge fix: spokes =1 uses up all 16 site gauges, so all 32 links stay free: too many. Integrate by transfer over cells instead.
# cell X has 4 internal links; crossing links 2 per coarse link (8 coarse links -> 16 crossing links).
# For given crossing links c(16 bits) and v (8 bits): weight = prod_e k(v_e|c) * prod_cells Zint(c) * corner plaquettes(c).
C=np.arange(1<<16,dtype=np.int64); bit=lambda j:1-2*((C>>j)&1)
cr={};j=0
for X in range(2):
  for Y in range(2):
    for m in range(2):
      for t in range(2): cr[(X,Y,m,t)]=bit(j).astype(float); j+=1
def corner(X,Y): # plaquette at the corner of cells (X,Y),(X+1,Y),(X,Y+1),(X+1,Y+1)
  return cr[(X,Y,0,1)]*cr[((X+1)%2,Y,1,0)]*cr[(X,(Y+1)%2,0,0)]*cr[(X,Y,1,1)]
def run(marks): # marks: dict of plaquette -> reduced coupling
  g=lambda key:marks.get(key,b)
  # internal links h[(X,Y,m,t)]: m direction, t transverse; edge plaquettes couple internal link pairs across a face
  # enumerate internal links 16 bits together with crossing: do it cell-column wise via tensor of size 2^16 crossing x transfer over 4 cells is a 2x2 torus: brute force internal 2^16 by vectorised pairs
  W=np.ones(len(C))
  for X in range(2):
    for Y in range(2): W*=np.exp(g(("c",X,Y))*(corner(X,Y)-1))
  # face plaquette between (X,Y) and (X+1,Y): links cr(X,Y,0,0)*h(X+1,Y,1,left t=0)*cr(X,Y,0,1)*h(X,Y,1,right t=1)
  I=np.zeros(len(C))
  s0={}
  for (X,Y) in itertools.product(range(2),range(2)):
    s0[(X,Y,0)]=cr[(X,Y,0,0)]*cr[(X,Y,0,1)]; s0[(X,Y,1)]=cr[(X,Y,1,0)]*cr[(X,Y,1,1)]
  # the face factor depends on crossing only through s0 (8 signs): tabulate over 2^8 s and 2^16 internal
  S=np.arange(256); sb=[1-2*((S>>k)&1) for k in range(8)]; H=np.arange(1<<16); hb=[1-2*((H>>k)&1) for k in range(16)]
  hid=lambda X,Y,m,t:4*(2*(X%2)+(Y%2))+2*m+t
  E0=np.zeros(1<<16); 
  for X in range(2):
    for Y in range(2): E0+=g(("i",X,Y))*(hb[hid(X,Y,0,0)]*hb[hid(X,Y,1,1)]*hb[hid(X,Y,0,1)]*hb[hid(X,Y,1,0)]-1)
  P=[];key=[]
  for X in range(2):
    for Y in range(2):
      P.append((hb[hid(X+1,Y,1,0)]*hb[hid(X,Y,1,1)],g(("f",X,Y,0)))); P.append((hb[hid(X,Y+1,0,0)]*hb[hid(X,Y,0,1)],g(("f",X,Y,1))))
  T=np.zeros(256)
  for s in range(256):
    e=E0.copy()
    for k in range(8): e+=P[k][1]*(sb[k][s]*P[k][0]-1)
    T[s]=np.exp(e).sum()
  code=np.zeros(len(C),dtype=int);k=0
  for X in range(2):
    for Y in range(2):
      for m in range(2): code+=((1-s0[(X,Y,m)])/2).astype(int)<<k; k+=1
  W*=T[code]
  # kernel: v_e ~ mixture over the two crossing links (paths via spokes = the crossing link itself)
  n=1/(np.exp(kb)+np.exp(-kb)); rho=np.zeros(256)
  ks=[(X,Y,m) for X in range(2) for Y in range(2) for m in range(2)]
  K=[[0.5*n*(np.exp(kb*v*cr[(*e,0)])+np.exp(kb*v*cr[(*e,1)])) for v in (1,-1)] for e in ks]
  M=W[None,:]
  for e in range(8): M=np.concatenate([M*K[e][0],M*K[e][1]])
  return M.sum(1)
r=run({}); print("beta",b,"kappa beta",kb,"max rho(v)/rho(1)",r.max()/r[0],"min",r.min()/r[0])
# Theorem B with half coupling on a marked plaquette set F: Phi(v;F) <= prod_x Phi(1;F_x reflected)^(1/4)
def sym(kind): # pattern F_x reflected into every cell
  return kind
allf={("f",X,Y,m):b/2 for X in range(2) for Y in range(2) for m in range(2)}
F1={("i",0,0):b/2}; F1s={("i",X,Y):b/2 for X in range(2) for Y in range(2)}
F2={("c",0,0):b/2}; F2s={("c",X,Y):b/2 for X in range(2) for Y in range(2)}
F3={("f",0,0,0):b/2}; 
a=run(F1);s=run(F1s);print("internal: max Phi(v;F)",a.max()," bound",s[0]**.25*r[0]**.75, a.max()<=s[0]**.25*r[0]**.75*(1+1e-12))
a=run(F2);s=run(F2s);print("corner:   max Phi(v;F)",a.max()," bound",s[0], a.max()<=s[0]*(1+1e-12), "(touches all 4 cells)")
F3s={("f",X,Y,0):b/2 for X in range(2) for Y in range(2)}
a=run(F3);s=run(F3s);print("face:     max Phi(v;F)",a.max()," bound",(s[0]*r[0])**.5, a.max()<=(s[0]*r[0])**.5*(1+1e-12))
