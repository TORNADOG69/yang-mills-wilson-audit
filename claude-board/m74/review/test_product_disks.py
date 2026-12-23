# Test B: sanity of Lemma WC on a product of 2D disks (per-site convex balls, weight constant per site),
# V_1 strictly convex in the weighted sense, V_2 = V_1 + NON-CONVEX local perturbation near site 0.
# Synchronous projected-Euler coupling (projection onto each disk = discrete reflection on the product).
import numpy as np
rng = np.random.default_rng(7)
n, k, J, R, tau = 30, 0.8, 1.0, 1.2, 0.3
dim = 2
w = np.exp(tau*np.arange(n))
# quadratic chain operator on sites (tensor I_2)
A = np.diag(np.full(n, k+2*J)); A[0,0]-=J; A[-1,-1]-=J
for i in range(n-1): A[i,i+1]=A[i+1,i]=-J
lam = np.linalg.eigvalsh(0.5*(np.diag(w)@A@np.diag(1/w) + (np.diag(w)@A@np.diag(1/w)).T)).min()
a4 = 0.3
def g1(x):  # x shape (n,2); V_1 = 1/2 x.Ax + a4/4 sum |x_i|^4  (|x|^4 convex)
    return A@x + a4*(np.sum(x**2,1)[:,None])*x
def g2(x):  # V_2 = V_1 + 2 cos(3 x_00) + 1.5 sin(2 x_01)  (non-convex, site 0 only)
    gx = g1(x).copy(); gx[0,0] += -6*np.sin(3*x[0,0]); gx[0,1] += 3*np.cos(2*x[0,1]); return gx
D = w[0]*np.sqrt(6.0**2 + 3.0**2)   # sup |W(grad V1 - grad V2)| over K
def proj(x):
    r = np.linalg.norm(x,axis=1); f = np.minimum(1.0, R/np.maximum(r,1e-300)); return x*f[:,None]
x = np.zeros((n,dim)); y = x.copy(); dt = 2e-3; worst = 0; disp = np.zeros(n); cnt = 0
for t in range(60000):
    xi = rng.standard_normal((n,dim))*np.sqrt(2*dt)
    x = proj(x - g1(x)*dt + xi); y = proj(y - g2(y)*dt + xi)
    if t > 5000:
        z = np.linalg.norm(w[:,None]*(x-y)); worst = max(worst, z); disp += np.linalg.norm(x-y,axis=1); cnt += 1
print("lam' = %.4f, D/lam' = %.4f, observed max |W(X-Y)| = %.4f" % (lam, D/lam, worst))
print("mean |X_i - Y_i| at i=0,3,6,10:", np.round(disp[[0,3,6,10]]/cnt,5), " bound:", np.round(D/lam/w[[0,3,6,10]],5))
