# Lemma WC toy check: chain of n sites, V_a(x) = sum k/2 x_i^2 + J/2 (x_i - x_{i+1})^2 + g x_i^4/4 + h_a x_0 (boundary field differs),
# each x_i confined to [-R, R] (product convex domain, reflection). Weights w_i = e^{tau i}.
# Weighted floor: Herm(W A W^{-1}) >= lam' with lam' = k - J*(cosh(tau)-1)*2 ... computed numerically for the quadratic part (quartic adds >= 0).
import numpy as np
rng=np.random.default_rng(1)
n,k,J,g,R,tau=40,0.6,1.0,0.5,1.5,0.35
w=np.exp(tau*np.arange(n)); W=np.diag(w); Winv=np.diag(1/w)
A=np.diag(np.full(n,k+2*J)); A[0,0]-=J; A[-1,-1]-=J
for i in range(n-1): A[i,i+1]=A[i+1,i]=-J
lam=np.linalg.eigvalsh(0.5*(W@A@Winv+(W@A@Winv).T)).min()
h1,h2=1.0,-1.0
def grad(x,h):
    gx=A@x+g*x**3; gx[0]+=h; return gx
D=abs(h1-h2)*w[0]
x=rng.uniform(-1,1,n); y=x.copy(); dt=2e-3; worst=0; disp=np.zeros(n); cnt=0
for t in range(200000):
    xi=rng.standard_normal(n)*np.sqrt(2*dt)
    x=x-grad(x,h1)*dt+xi; y=y-grad(y,h2)*dt+xi
    x=np.clip(x,-R,R); y=np.clip(y,-R,R)   # projection = discrete reflection on a product of intervals
    if t>20000:
        z=np.linalg.norm(W@(x-y)); worst=max(worst,z); disp+=np.abs(x-y); cnt+=1
print("weighted floor lam' = %.4f (tau %.2f), bound D/lam' = %.4f, max |W(X-Y)| over run = %.4f"%(lam,tau,D/lam,worst))
print("mean |X_i - Y_i| at i = 0,5,10,20:", np.round(disp[[0,5,10,20]]/cnt,6), " bound e^{-tau i} D/lam':", np.round(D/lam*np.exp(-tau*np.array([0,5,10,20])),6))
