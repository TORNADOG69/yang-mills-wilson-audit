# 4^4 box against side-2 cells at medium coupling, all abelian surface and wall values at once (own code)
import numpy as np, subprocess, sys, io, contextlib, runpy
sys.argv=["lead.py","4","2"]
with contextlib.redirect_stdout(io.StringIO()): g=runpy.run_path("lead.py")
faces,links,D,of,wa,isw,ff,fc,B=[g[k] for k in("faces","links","D","of","wa","iswall","ff","fc","B")]
Dp=D[:,wa].astype(float); Th=(D*of)[:,wa].astype(float); act=np.array([2<=len(s)<=3 for s in ff]); Th[~act]=0
# theta bound: sup over fields of min over boundary gauge |theta|^2/E
sites={}
for (x,i) in links:
  for y in(x,g["add"](x,i)): sites.setdefault(y,len(sites))
ll=[l for l,w in zip(links,wa) if w]; olx=[l for l in ll if g["outer"](l)]
Gm=np.zeros((len(ll),len(sites)))
for r,(x,i) in enumerate(ll):
  if g["outer"]((x,i)): Gm[r,sites[x]]-=1; Gm[r,sites[g["add"](x,i)]]+=1
bd=np.array([any(c in(0,4) for c in y) for y in sites]); TG=Th@Gm[:,bd]; u,s,_=np.linalg.svd(TG,full_matrices=False); u=u[:,s>1e-9]
T=Th@B; T=T-u@(u.T@T); print("sup min_gauge |theta|^2/E = %.4f (claimed bound 2.5)"%np.linalg.eigvalsh(T.T@T)[-1],flush=True)
def run(idx,free,b,n,seed):
  L={}; rows=[]
  for k in idx: rows.append([L.setdefault(l,len(L)) if free(l) else -1 for l,_ in faces[k][3]])
  fn="b4_%d_%s.txt"%(seed,b); open(fn,"w").write("%d %d\n"%(len(L),len(rows))+"\n".join(" ".join(map(str,r)) for r in rows))
  subprocess.run(["st",fn,str(b),str(n),str(seed),fn+".o"],check=True); m=np.fromfile(fn+".o").reshape(len(rows),-1)
  M=np.zeros((864,864)); M[np.ix_(idx,idx)]=(m+m.T)/2; return M
cell=lambda f: tuple(min(f[0][k],3)//2 if k in f[1:3] else (f[0][k]-1)//2 for k in range(4))
star=[k for k in range(864) if not isw[k]]; cid=np.array([hash(cell(f)) for f in faces]); same=cid[:,None]==cid[None,:]
old=[k for k in star if len(ff[k])==2]
fo=lambda l: not g["outer"](l); fw=lambda l: not g["wall"](l)
def avg(M,idx):  # average the 16 equal cells by translation+nothing: only drop off-cell noise
  return M*same
def top(A,Q):
  e,v=np.linalg.eigh(Q); W=v/np.sqrt(np.maximum(e,1e-12)); return W,np.linalg.eigh(W.T@A@W)
b=float(sys.argv[1]) if False else None
for b,n in((.5,60000),(1.,60000),(2.2,60000)):
  w2=b*(Dp.T*np.array(isw,float))@Dp
  Kc=B.T@(w2+Dp.T@avg(run(star,fw,b,40000,11),star)@Dp)@B; Ko=B.T@(w2+Dp.T@avg(run(old,fw,b,40000,12),old)@Dp)@B
  K1,K2=[B.T@(Th.T@run(list(range(864)),fo,b,n,sd)@Th)@B for sd in(21,22)]
  W,(e,v)=top(K1,Kc); x=W@v[:,-1]; r1=x@K2@x
  # old-corner-only comparison: most negative direction of K_old+b w^2 - K_f, found with run 1, measured with run 2
  eo,vo=np.linalg.eigh(Ko-K1); y=vo[:,0]; 
  print("beta",b,"max K_f/K_c same seed %.3f, other seed %.3f"%(e[-1],r1)," | corner triangles only: min eig (K_old+b w^2-K_f)/b %.4f, other seed %.4f"%(eo[0]/b,y@(Ko-K2)@y/b),flush=True)
