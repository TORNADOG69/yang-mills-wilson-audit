# M170: test CutDensity's scope inequality  2 l_t - l_2t <= 2 I_t(X_0; X_{t/2})  on random positive transfer matrices.
# l_t = log Tr T^t (Perron-normalized), I_t = mutual information of slices 0 and t/2 on a ring of length t.
import numpy as np
rng=np.random.default_rng(1)
def mi(T,t):
    K=np.linalg.matrix_power(T,t//2)          # T^(t/2), symmetric, entrywise >= 0 if T is
    Z=np.trace(K@K); P=K*K.T/Z                # joint law of (X_0, X_{t/2}) on the ring
    px=P.sum(1); py=P.sum(0); m=P>0
    return float((P[m]*np.log(P[m]/np.outer(px,py)[m])).sum())
worst=-1e9; n=0
for trial in range(4000):
    d=rng.integers(2,9); X=rng.random((d,d))**rng.integers(1,6); T=X@X.T  # positive entries, PSD (reflection positive)
    T/=np.linalg.eigvalsh(T).max()
    for t in [2,4,6,8,12]:
        lt=np.log(np.trace(np.linalg.matrix_power(T,t))); l2t=np.log(np.trace(np.linalg.matrix_power(T,2*t)))
        gap=(2*lt-l2t)-2*mi(T,t); worst=max(worst,gap); n+=1
print("cases",n," max of (2l_t - l_2t) - 2 I_t :",worst,"(<= 0 means the inequality held in every case)")
