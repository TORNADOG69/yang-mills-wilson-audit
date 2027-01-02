# star = O(4) spins on K_{2,2,2,2}: is its stiffness matrix monotone in the set of bonds?  face (u,v): angle rides between spokes u and v
import numpy as np, subprocess, itertools as I, random
V=[(a,s) for a in range(4) for s in(1,-1)]; Ed=[(u,v) for u,v in I.combinations(range(8),2) if V[u][0]!=V[v][0]]
def K(bonds,b,n,seed):
  fn="star_%d.txt"%seed
  open(fn,"w").write("8 %d\n"%len(bonds)+"\n".join("%d -1 %d -1"%(Ed[e][0],Ed[e][1]) for e in bonds))
  subprocess.run(["st",fn,str(b),str(n),str(seed),fn+".o"],check=True); m=np.fromfile(fn+".o").reshape(len(bonds),-1)
  M=np.zeros((24,24)); M[np.ix_(bonds,bonds)]=(m+m.T)/2; return M
d0=np.zeros((24,8)); 
for k,(u,v) in enumerate(Ed): d0[k,u]=-1; d0[k,v]=1
P=np.linalg.svd(d0)[0][:,7:]   # modulo shifts
full=list(range(24)); old=[k for k,(u,v) in enumerate(Ed) if V[u][1]==V[v][1]==1]; random.seed(5)
rs=[random.sample(full,12) for _ in range(3)]
if __name__=="__main__":
 for b in(.5,1,2.2,4,8):
  F=K(full,b,1000000,1); out=[]
  for i,B in enumerate([old]+rs):
    X=P.T@(F-K(sorted(B),b,1000000,2+i))@P; out.append(round(np.linalg.eigvalsh(X)[0]/b,4))
  print("beta",b,"min eig K_full/b %.4f"%(np.linalg.eigvalsh(P.T@F@P)[0]/b),"min eig (K_full-K_sub)/b: corner K4",out[0],"random halves",out[1:],flush=True)
