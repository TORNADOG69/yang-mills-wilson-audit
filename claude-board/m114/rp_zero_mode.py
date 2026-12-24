"""M114 item 1: is the zero-mode-deleted massless Gaussian (scalar, and Maxwell holonomies) reflection positive on the periodic torus?
(a) Reflection form on linear functions: for a Gaussian measure, RP <=> M[x,y] = C(theta x, y) is positive semidefinite on x, y in the
    half-lattice Lambda_+ (Glimm-Jaffe Thm 6.2.2 style; linear functions generate). C0 = (-Lap)^{-1} on nonzero modes. Control: massive C_m.
(b) Maxwell (Feynman gauge, constant modes deleted): gauge-invariant holonomy h(x_perp) = sum_{x1} A_1(x1, x_perp), reflected in axis 0.
(c) Hypothesis (T) test: d(t) = 2 log Z(t) - log Z(2t) at fixed slice for Z = Gaussian integral over mean-zero fields; (T) forces d >= 0.
Run: python3 rp_zero_mode.py"""
import numpy as np, itertools, math
def green(shape, m2, delete_zero):
    ks = np.meshgrid(*[2*np.pi*np.arange(L)/L for L in shape], indexing="ij")
    ph2 = sum(4*np.sin(k/2)**2 for k in ks) + m2
    with np.errstate(divide="ignore"):
        g = 1.0/ph2
    if delete_zero: g[(0,)*len(shape)] = 0.0
    G = np.real(np.fft.ifftn(g))  # G[x] = (1/V) sum_p e^{ipx}/ph2
    return G
def refl_matrix(G, shape):
    L0 = shape[0]
    half = [x for x in itertools.product(*[range(L) for L in shape]) if x[0] <= L0//2]
    th = lambda x: ((-x[0]) % L0,) + tuple(x[1:])
    M = np.empty((len(half), len(half)))
    for a, x in enumerate(half):
        tx = th(x)
        for b, y in enumerate(half):
            M[a, b] = G[tuple((tx[i]-y[i]) % shape[i] for i in range(len(shape)))]
    return M
print("(a) scalar, site reflection x0 -> -x0, linear functions on Lambda_+ (x0 = 0..L0/2)")
for shape in [(8,), (8, 4), (8, 4, 4), (8, 4, 4, 4)]:
    for m2, dz, lab in [(1e-2, False, "massive m^2=1e-2"), (0.0, True, "zero-mode-deleted")]:
        G = green(shape, m2, dz); M = refl_matrix(G, shape)
        ev = np.linalg.eigvalsh((M + M.T)/2)
        x = (shape[0]//4,) + (0,)*(len(shape)-1)
        print(f"  shape {shape}, {lab:18s}: min eig = {ev.min(): .4e}, max eig = {ev.max():.3e}, single-site <theta phi(x) phi(x)> at x0=L0/4: {G[(shape[0]//2,)+(0,)*(len(shape)-1)]: .4e}")
print("(b) Maxwell holonomy h(x_perp) = sum_{x1} A_1, constant modes deleted, reflection in axis 0, shape (L0,L1,L2,L3)")
for shape in [(8, 4, 4, 4), (8, 6, 4, 4), (12, 4, 4, 4)]:
    G = green(shape, 0.0, True)
    H = G.sum(axis=1) * shape[1]   # <h(x)h(y)> = sum_{x1,y1} G = L1 * sum_{dx1} G  (function of x_perp - y_perp, axes 0,2,3)
    sh3 = (shape[0], shape[2], shape[3])
    M = refl_matrix(H, sh3); ev = np.linalg.eigvalsh((M + M.T)/2)
    print(f"  shape {shape}: min eig = {ev.min(): .4e}; <theta h h> at x0 = L0/4: {H[(shape[0]//2, 0, 0)]: .4e}")
print("(c) (T) test at fixed slice S = (4,4,4) for the zero-mode-deleted massless scalar: Z(t) = (2pi)^{(V-1)/2} det'(-Lap)^{-1/2} * V^{a/2}")
print("    (a = 0: orthonormal mean-zero coordinates; a = 1: pinned site). Extensive parts cancel exactly in d.")
def logdetp(shape):
    ks = np.meshgrid(*[2*np.pi*np.arange(L)/L for L in shape], indexing="ij")
    ph2 = sum(4*np.sin(k/2)**2 for k in ks).ravel()
    return np.sum(np.log(ph2[ph2 > 1e-12]))
for a in (0, 1):
    row = []
    for t in (2, 4, 8, 16, 32, 64):
        def B(tt):
            V = tt*64
            return 0.5*(V-1)*math.log(2*math.pi) - 0.5*logdetp((tt, 4, 4, 4)) + 0.5*a*math.log(V)
        row.append(f"t={t}: d={2*B(t)-B(2*t): .4f}")
    print(f"    a={a}: " + "; ".join(row))
print("(d) the one symmetric normalization that is a positive trace in every direction: Z = V * det'(-Lap)^{-1/2} (times c^V):")
print("    in direction t it equals vol_S * (Fock trace over p_s != 0) = a vol_S-fold degenerate vacuum, so d -> log vol_S (here log 64 = 4.159)")
row = []
for t in (2, 4, 8, 16, 32, 64):
    def B(tt):
        V = tt*64
        return 0.5*(V-1)*math.log(2*math.pi) - 0.5*logdetp((tt, 4, 4, 4)) + math.log(V) + 0.5*math.log(2*math.pi)
    row.append(f"t={t}: d={2*B(t)-B(2*t): .4f}")
print("    " + "; ".join(row))
