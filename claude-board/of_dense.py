import numpy as np, sys, scipy.linalg as la
sys.argv=['x','8','2']; exec(open('oneform_sparse.py').read().split('W=1e4')[0])
Cd=C.toarray(); _,_,Vt=np.linalg.svd(Cd,full_matrices=True); N=Vt[Cd.shape[0]:].T
for tw in (0,1):
    Q=build(tw).toarray(); ev=la.eigvalsh(N.T@Q@N,subset_by_index=[0,2])
    print(f"L=8 M=2 {'twist' if tw else 'trivial'} 1-form constrained floor*M^2 = {ev[0]*4:.4f}",flush=True)
