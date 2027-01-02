# candidate: freeze the inner core (links between interior sites) to 1. Then the free links are O(4) spins (spokes ending on the surface).
# the outer angle acts on the left index of the spokes, the core link on the right one, so the angle sits on the OUTER pinned slot only (marker -1; core = -2)
import numpy as np, subprocess
exec(open("box4.py").read().split("# theta bound")[0])
inner=lambda l: all(1<=l[0][k]<=3 for k in range(4)) and l[0][l[1]]<=2
spoke=lambda l: not g["outer"](l) and not inner(l)
Th=(D*of)[:,of].astype(float); Th[~act]=0
L={}; rows=[[L.setdefault(l,len(L)) if spoke(l) else (-2 if inner(l) else -1) for l,_ in f[3]] for f in faces]
for b in(.5,1.,2.2):
  fn="lay_%s.txt"%b; open(fn,"w").write("%d %d\n"%(len(L),864)+"\n".join(" ".join(map(str,r)) for r in rows))
  subprocess.run(["st",fn,str(b),"50000","31",fn+".o"],check=True); m=np.fromfile(fn+".o").reshape(864,864); Q=Th.T@((m+m.T)/2)@Th
  e,V=np.linalg.eigh(Q); k=e>.03*b; W=V[:,k]/np.sqrt(e[k]); A=[]
  for sd in(21,22):
    m=np.fromfile("b4_%d_%s.txt.o"%(sd,b)).reshape(864,864); A.append(Th.T@((m+m.T)/2)@Th)
  ee,vv=np.linalg.eigh(W.T@A[0]@W); x=W@vv[:,-1]; z=V[:,~k]
  print("beta",b,"fields",k.sum(),"smallest kept/b %.3f largest dropped/b %.3f"%(e[k][0]/b,e[~k].max()/b),"max K_f/K_core1: same seed %.3f other seed %.3f"%(ee[-1],x@A[1]@x),"K_f/b on dropped %.3f"%(np.linalg.eigvalsh(z.T@A[1]@z)[-1]/b),flush=True)
print("difference test: direction from one pair of runs, value from an independent pair")
for b in(.5,1.,2.2):
  fn="lay_%s.txt"%b; subprocess.run(["st",fn,str(b),"30000","32",fn+".o2"],check=True)
  rd=lambda f:(lambda m:Th.T@((m+m.T)/2)@Th)(np.fromfile(f).reshape(864,864))
  q=[rd(fn+".o"),rd(fn+".o2")]; A=[rd("b4_%d_%s.txt.o"%(sd,b)) for sd in(21,22)]
  e,v=np.linalg.eigh(q[0]-A[0]); print("beta",b,"lowest (K_core1-K_f)/b",round(e[0]/b,4),"independent, lowest 4 directions",[round(float(v[:,i]@(q[1]-A[1])@v[:,i])/b,4) for i in range(4)],flush=True)
