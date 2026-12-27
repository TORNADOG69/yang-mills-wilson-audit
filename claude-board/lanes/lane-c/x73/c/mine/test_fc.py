# Independent numeric test of FullCircle's E_v bound (tau=1) on random finite models.
import numpy as np
rng=np.random.default_rng(7)
worst=0;cnt=0
for trial in range(400):
    n=rng.integers(3,9); r=rng.integers(1,n)
    ev=np.sort(rng.uniform(0.05,1,n))[::-1]; ev[0]=1
    O=np.linalg.qr(rng.normal(size=(n,n)))[0]
    K1=O@np.diag(ev)@O.T
    V=np.linalg.qr(rng.normal(size=(n,r)))[0]; Pi=V@V.T
    X=rng.normal(size=(n,n)); X=X+X.T
    P=4*rng.integers(3,8)
    Kp=lambda t: O@np.diag(ev**t)@O.T
    Z=np.trace(Kp(P)); rho=np.trace((np.eye(n)-Pi)@Kp(P))/Z
    al=min(1,P*rho)
    m=P//2; C=np.trace(np.linalg.matrix_power(X,m))/Z
    Q=Pi@K1@Pi
    for v in range(0,P-6):
        a,c=v+2,P-v-6
        B=np.trace(Kp(a)@X@Kp(c)@X)/Z
        Bc=np.trace(np.linalg.matrix_power(Q,a)@X@np.linalg.matrix_power(Q,c)@X)/Z
        slots=[]
        for t in (a,c): slots+=([t] if 2*t<=P else [P//2,t-P//2])
        E=2*C**(4/P)*sum(al**(t/P) for t in slots)
        worst=max(worst,abs(B-Bc)/E); cnt+=1
print(cnt,"cases; max |B-Bc|/E_v =",worst)
