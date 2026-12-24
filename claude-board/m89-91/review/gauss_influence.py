# M89 (b2): for a Gaussian (noncompact) fiber, covariance is independent of boundary data, but the sup-norm
# boundary-INFLUENCE form |E_xi f - E_xi' f| <= C||f|| e^{-tau d} fails, since the conditional mean is affine in unbounded data.
# Toy: massive Gaussian chain x_1..x_n, weight exp(-1/2 sum (x_{i+1}-x_i)^2 - m2/2 sum x_i^2), boundary x_0 = xi, x_{n+1} = 0.
import numpy as np
n, m2 = 60, 0.5
A = np.diag(np.full(n, 2 + m2)) - np.diag(np.ones(n-1), 1) - np.diag(np.ones(n-1), -1)
C = np.linalg.inv(A)
for d in (5, 10, 20, 40):
    k = d - 1; mean_per_xi = C[k, 0]; var = C[k, k]   # mean of x_d = xi * C[d,1]
    xi = np.pi/mean_per_xi                              # shift the mean of x_d by pi
    diff = abs(np.cos(0)*np.exp(-var/2) - np.cos(np.pi)*np.exp(-var/2))   # f = cos(x_d), ||f|| = 1
    print(f"d={d:3d}: cov decay C[d,1]={C[k,0]:.2e}; boundary datum needed |xi|={xi:.2e}; |E_xi f - E_0 f| = {diff:.3f} (no decay in d)")
