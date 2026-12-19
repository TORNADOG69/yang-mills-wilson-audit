"""Three-reading test audit: exact checks on random reflection-positive transfer models.
R(t) = Tr(T^(P-t) O T^t O^*)/Tr T^P with T > 0 (eigenvalues e^{-E}), O any matrix (source at both ends, reflected).
Claims checked: (1) R(t) = sum_pairs a cosh(Delta (H - t)) + const, a >= 0, H = P/2;
(2) C(t) = [R(t) - R(t*)]/[(H-t)^2 - (H-t*)^2] is log-convex on t < t*;
(3) step ratio C(t+b)/C(t) is nondecreasing in t and lies in [e^{-b Dmax}, ((b Dmin/2)/sinh(b Dmin/2))^2] (Dmin, Dmax over pairs with weight);
(4) a counterexample: with different sources at the two ends (O and O2 != O^*), coefficients can be negative and log-convexity fails."""
import numpy as np
rng = np.random.default_rng(1)
def reading(E, O, O2, P, t):
    lam = np.exp(-E); A = np.diag(lam**(P - t)); B = np.diag(lam**t)
    return np.trace(A@O@B@O2).real/np.sum(lam**P)
def C(E, O, O2, P, ts, tstar, Hs=None):
    H = P/2 if Hs is None else Hs; Rs = reading(E, O, O2, P, tstar)
    return np.array([(reading(E, O, O2, P, t) - Rs)/((H - t)**2 - (H - tstar)**2) for t in ts])
ok = True; worst = 0
for trial in range(200):
    n = 6; E = np.sort(rng.uniform(0, 1.2, n)); E[0] = 0
    if trial % 3 == 0: E[2] = E[1] + 1e-3                     # near-degenerate excited pair (thermal small Delta)
    O = rng.normal(size=(n, n)) + 1j*rng.normal(size=(n, n)); O = O + O.conj().T; P = 24.0; tstar = 10.0; b = 1.0   # self-adjoint insertion
    ts = np.arange(0.0, tstar - b + 1e-9, 0.5)
    c = C(E, O, O.conj().T, P, ts, tstar)
    # (1) cosh form
    D = E[None, :] - E[:, None]; a = np.abs(O)**2*np.exp(-(E[:, None] + E[None, :])*P/2)/np.sum(np.exp(-E*P))
    H = P/2; Rm = lambda t: np.sum(a*np.cosh(D*(H - t)))
    ok &= abs(Rm(5.3) - reading(E, O, O.conj().T, P, 5.3)) < 1e-9*abs(Rm(5.3))
    # (2) log-convexity on the grid: second differences of log C >= 0
    lc = np.log(c); ok &= (np.diff(lc, 2) >= -1e-9).all()
    # (3) ratio monotone and bounds
    step = int(round(b/0.5)); r = c[step:]/c[:-step]
    ok &= (np.diff(r) >= -1e-9).all()
    w = a*(np.abs(D) > 0); Dp = np.abs(D)[w > 1e-300]
    lo, hi = np.exp(-b*Dp.max()), ((b*Dp.min()/2)/np.sinh(b*Dp.min()/2))**2
    ok &= (r >= lo - 1e-9).all() and (r <= hi + 1e-9).all(); worst = max(worst, r.max())
print('random reflection-positive models: claims (1)-(3) hold:', bool(ok), '; largest step ratio seen %.6f' % worst)
# (4) counterexample with unpaired sources
E = np.array([0, 0.5]); O = np.array([[0, 1], [1, 0]], complex); O2 = np.array([[0, 1], [-1, 0]], complex)   # O2 != O^*: odd pairing
ts = np.arange(0, 9.01, 0.5); c = C(E, O, O2, 24.0, ts, 10.0)
print('unpaired sources: C sign changes or log-convexity fails:', bool((c <= 0).any() or (np.diff(np.log(np.abs(c)), 2) < -1e-9).any()))

# (4b) non-self-adjoint insertion (random complex O, sink O^*): R is no longer symmetric about H, sinh terms appear, C can turn negative
rng = np.random.default_rng(1); bad = 0
for trial in range(60):
    E = np.sort(rng.uniform(0, 1.2, 6)); E[0] = 0; O = rng.normal(size=(6, 6)) + 1j*rng.normal(size=(6, 6))
    c = C(E, O, O.conj().T, 24.0, np.arange(0, 9.01, 0.5), 10.0); bad += (c <= 0).any()
print('non-self-adjoint insertion: C <= 0 somewhere in %d of 60 random models' % bad)
# (4c) wrong effective midpoint: true H = 12, test uses H' = 11 (offset mismatch of one lattice unit)
rng = np.random.default_rng(2); badlc = 0
for trial in range(60):
    E = np.sort(rng.uniform(0, 1.2, 6)); E[0] = 0; O = rng.normal(size=(6, 6)); O = O + O.T
    c = C(E, O, O.conj().T, 24.0, np.arange(0, 9.01, 0.5), 10.0, Hs=11.0)
    badlc += ((c <= 0).any() or (np.diff(np.log(np.abs(c)), 2) < -1e-9).any())
print('midpoint off by one: positivity or log-convexity fails in %d of 60 random models' % badlc)
