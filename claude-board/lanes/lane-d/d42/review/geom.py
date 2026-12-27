import numpy as np,sys
sys.path.insert(0,'lane-d/d42'); from rd import loadb, depth
R='lane-d/d42-raw'
n=3; bc=sys.argv[1]
pc,jc,C,E,mF,vF,nb=loadb(f'{R}/A_n{n}_{bc}.bin')
M=np.sqrt((C**2).sum(2)); N=np.sqrt((E**2).sum(2))
dist=np.sqrt((((pc[:,None,:]-jc[None,:,:])/2.0)**2).sum(2))
# does link j share a plaquette with an internal link of face p? approximate: graph adjacency via "touch": link j and face p share a site
def sites_face(c):  # doubled coords: odd coords = plaquette plane dirs
    odd=[m for m in range(4) if c[m]%2]; base=[(c[m]-1)//2 if c[m]%2 else c[m]//2 for m in range(4)]
    S=set()
    for a in (0,1):
      for b in (0,1):
        x=list(base); x[odd[0]]+=a; x[odd[1]]+=b; S.add(tuple(x))
    return S,odd
def sites_link(c):
    mu=[m for m in range(4) if c[m]%2][0]; x=[c[m]//2 for m in range(4)]; y=list(x); y[mu]+=1; return {tuple(x),tuple(y)},mu
for dv in (0.866,1.118,1.5):
    m=np.abs(dist-dv)<1e-3
    idx=np.argwhere(m)
    cats={}
    for p,j in idx:
        Sf,of=sites_face(pc[p]); Sl,mu=sites_link(jc[j])
        share=len(Sf&Sl); par=mu in of
        # is link on the face's plane?
        key=(share,par)
        cats.setdefault(key,[]).append(M[p,j]**2-N[p,j]**2)
    print("d",dv, {k:(len(v), round(float(np.sign(np.mean(v))*np.sqrt(abs(np.mean(v)))),5)) for k,v in cats.items()})
# top entries
k=np.argsort(-(M/N).ravel())[:8]
for t in k:
    p,j=divmod(t,M.shape[1]); print(pc[p],jc[j],round(dist[p,j],3),round(M[p,j],4),round(N[p,j],4))
