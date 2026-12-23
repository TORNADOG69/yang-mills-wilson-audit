# c_h: distance of a triple of unit quaternions to the twist-eater set, divided by delta = max_{i<j} |q_i q_j + q_j q_i|/2
import numpy as np
from scipy.optimize import minimize
from scipy.spatial.transform import Rotation as R
rng=np.random.default_rng(0)
def qmul(a,b):
    s1,v1=a[0],a[1:]; s2,v2=b[0],b[1:]
    return np.concatenate([[s1*s2-v1@v2], s1*v2+s2*v1+np.cross(v1,v2)])
def delta(Q): return max(np.linalg.norm(qmul(Q[i],Q[j])+qmul(Q[j],Q[i]))/2 for i in range(3) for j in range(i+1,3))
def dist(Q):
    # nearest eater: q_i = (0, sign_i * O e_i), O in O(3) via polar decomposition of V (rows v_i) -- exact nearest in Frobenius for orthogonal matrices
    V=Q[:,1:]; U,S,Wt=np.linalg.svd(V); O=U@Wt
    E=np.hstack([np.zeros((3,1)),O]); return max(np.linalg.norm(Q[i]-E[i]) for i in range(3))
worst=0
for eps in [1e-2,3e-2,1e-1]:
    w=0
    for t in range(4000):
        O=R.random(random_state=rng).as_matrix()
        Q=np.hstack([np.zeros((3,1)),O])+eps*rng.normal(size=(3,4))
        Q/=np.linalg.norm(Q,axis=1,keepdims=True)
        d=delta(Q); w=max(w,dist(Q)/d)
    print(f"perturbation {eps}: max dist/delta = {w:.3f}"); worst=max(worst,w)
