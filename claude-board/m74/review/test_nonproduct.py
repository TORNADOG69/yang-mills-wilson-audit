# Test A: Lemma WC needs K to be a PRODUCT with W constant on each factor.
# Counterexample on a non-product convex set (half-plane cut of a box) with W = diag(w1, w2).
# V_a = (lam/2)|x - c_a|^2 / eps, so Hess V_1 = (lam/eps) I, Herm(W A W^-1) = lam/eps =: lam',
# grad V_1 - grad V_2 = (lam/eps)(c_2 - c_1) constant, D = (lam/eps)|W(c_2 - c_1)|, bound D/lam' = |W(c_1 - c_2)|.
# Any coupling has E|W(X-Y)| >= |W(E X - E Y)| (Jensen), so if |W(m_1 - m_2)| > bound, NO coupling satisfies the a.s. bound.
import numpy as np
w = np.array([10.0, 1.0]); lam = 1.0
c1 = np.array([1.0, 0.5]); c2 = np.array([1.0, -0.5])   # differ only in x2
L = 3.0; n = 1601
g = np.linspace(-L, L, n); X1, X2 = np.meshgrid(g, g, indexing='ij')
inK = (X1 + X2 <= 0.0)                                      # K = box ∩ {x1 + x2 <= 0}: convex, not a product
bound = np.linalg.norm(w * (c1 - c2))
print("bound |W(c1-c2)| =", bound)
for eps in [1.0, 0.3, 0.1, 0.03, 0.01]:
    ms = []
    for c in (c1, c2):
        E = -(lam/2)*((X1-c[0])**2 + (X2-c[1])**2)/eps
        E = np.where(inK, E, -np.inf); E -= E.max(); p = np.exp(E); p /= p.sum()
        ms.append(np.array([(p*X1).sum(), (p*X2).sum()]))
    lb = np.linalg.norm(w*(ms[0]-ms[1]))
    print("eps %.2f: |W(m1-m2)| = %.4f  (lower bound on ess sup |W(X-Y)| for ANY coupling)  ratio to claimed bound %.2f" % (eps, lb, lb/bound))
# zero-noise limit: Euclidean projections onto the half-plane
def proj(c):
    s = c.sum()
    return c if s <= 0 else c - s/2*np.ones(2)
print("eps->0: |W(P c1 - P c2)| =", np.linalg.norm(w*(proj(c1)-proj(c2))), " vs bound", bound)

# Same failure for a single factor K_i = disk in R^2 if the weight is not constant on the factor (W = diag(10,1) on one disk)
R = 1.0
def projdisk(c):
    r = np.linalg.norm(c); return c if r <= R else c*R/r
c1 = np.array([1.5, 1.7]); c2 = np.array([1.5, 1.3])
print("disk factor, nonconstant weight: |W(P c1 - P c2)| = %.3f vs bound |W(c1-c2)| = %.3f" %
      (np.linalg.norm(w*(projdisk(c1)-projdisk(c2))), np.linalg.norm(w*(c1-c2))))
# With constant weight per factor the projection is 1-Lipschitz, so the bound holds:
wc = np.array([10.0, 10.0])
print("disk factor, constant weight: %.3f vs %.3f" % (np.linalg.norm(wc*(projdisk(c1)-projdisk(c2))), np.linalg.norm(wc*(c1-c2))))
