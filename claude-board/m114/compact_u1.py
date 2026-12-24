"""M114 item 2(a): 4D compact U(1), Villain action, monopoles dropped (integer plaquette field restricted to dn = 0).
Exact torus partition function (Hodge decomposition on the lattice; derivation in SMALL-ASPECT-FALSIFIER.md §2):
  Z(L) = c^V * (2 pi beta)^{3/2} V^{1/2} / det'(-Lap_0) * prod_{mu<nu} th(2 pi^2 beta L_rho L_sigma / (L_mu L_nu)),  th(c) = sum_{F in Z} e^{-c F^2}
(manifestly symmetric in the four axes). Hamiltonian form for time axis t, slice S = (l1, l2, l3), shown equal below to machine precision:
  Z = C_S^t * prod_{p_s != 0} (1 - e^{-t w_p})^{-2} * prod_j th(t l_j / (2 beta l_k l_m))_{Poisson-dual, i.e. electric flux e_j}
      * prod_{spatial planes} th(t 2 pi^2 beta l_c / (l_a l_b))_{magnetic flux},   cosh w = 1 + phat^2/2.
So Z(t, S) = Tr T_S^t with T_S >= 0 trace class in EVERY direction: hypothesis (T) holds exactly.
z^(k)(n) = 2 log Z(s(n)) - log Z(D s(n)), s(n) = (n; kn, kn, kn) (all axes equivalent). Run: python3 compact_u1.py"""
import numpy as np, math, itertools
def lth(c, ndual=False):
    """log sum_{F in Z} exp(-c F^2), robust for any c > 0."""
    if c >= 1.0:
        F = np.arange(-40, 41); return math.log(np.exp(-c*F*F).sum())
    F = np.arange(-40, 41)  # Poisson: th(c) = sqrt(pi/c) sum_e exp(-pi^2 e^2 / c)
    return 0.5*math.log(math.pi/c) + math.log(np.exp(-math.pi**2*F*F/c).sum())
def photon_w(S):
    ks = np.meshgrid(*[2*np.pi*np.arange(l)/l for l in S], indexing="ij")
    ph2 = sum(4*np.sin(k/2)**2 for k in ks).ravel()
    ph2 = ph2[ph2 > 1e-12]
    return 2*np.arcsinh(np.sqrt(ph2)/2)
def logdetp(L):
    ks = np.meshgrid(*[2*np.pi*np.arange(l)/l for l in L], indexing="ij")
    ph2 = sum(4*np.sin(k/2)**2 for k in ks).ravel()
    return np.sum(np.log(ph2[ph2 > 1e-12]))
def B_eucl(L, beta):
    V = np.prod(L); out = 1.5*math.log(2*math.pi*beta) + 0.5*math.log(V) - logdetp(L)
    for mu, nu in itertools.combinations(range(4), 2):
        rs = [r for r in range(4) if r not in (mu, nu)]
        out += lth(2*math.pi**2*beta*L[rs[0]]*L[rs[1]]/(L[mu]*L[nu]))
    return out
def parts(t, S, beta, w=None):
    """log Z(t,S) minus t * (vacuum energy): photon, electric, magnetic pieces."""
    if w is None: w = photon_w(S)
    ph = -2*np.sum(np.log1p(-np.exp(-t*w)))
    el = sum(lth(t*S[j]/(2*beta*S[(j+1) % 3]*S[(j+2) % 3])) for j in range(3))
    mg = sum(lth(t*2*math.pi**2*beta*S[c]/(S[(c+1) % 3]*S[(c+2) % 3])) for c in range(3))
    return ph, el, mg, np.sum(w)
def zk(n, k, beta):
    l = int(round(k*n)); S = (l, l, l); w = photon_w(S)
    a = parts(n, S, beta, w); b = parts(2*n, S, beta, w)
    d = [2*a[i] - b[i] for i in range(3)]
    return sum(d), d
if __name__ == "__main__":
    print("Check 1 (identity Euclidean = Hamiltonian trace, any direction): max |B_eucl - B_ham| over shapes/betas/axes")
    err = 0.0
    for L in [(3, 2, 4, 5), (2, 2, 2, 2), (6, 3, 3, 3), (4, 5, 2, 7), (8, 4, 4, 4)]:
        for beta in (0.159, 0.5, 2.0):
            BE = B_eucl(L, beta)
            for ax in range(4):
                t = L[ax]; S = tuple(L[i] for i in range(4) if i != ax)
                ph, el, mg, E0 = parts(t, S, beta)
                err = max(err, abs(BE - (-t*E0 + ph + el + mg)))
    print(f"   max error = {err:.2e}  (so Z(t,S) = sum of positive weights lambda^t in all 4 directions)")
    print("Check 2 (Dot's V theorem must not fire on this gapless theory): min over n, beta of z^(2), z^(4)")
    for k, thr in ((2, 0.0232), (4, 0.194)):
        m = min(zk(n, k, b)[0] for n in (2, 3, 4, 6, 8, 12) if k*n <= 48 for b in (0.05, 0.1, 1/(2*math.pi), 0.3, 0.5, 1, 2, 4, 8))
        print(f"   k={k}: min z = {m:.4f}  (threshold {thr})  {'OK' if m > thr else 'CONTRADICTION'}")
    print("Table: z^(k)(n) = photon + electric + magnetic, beta in {1/(2pi) (self-dual), 0.5, 1, 2}")
    for k, ns in ((0.25, (8, 16, 32, 64, 128)), (0.5, (4, 8, 16, 32, 64)), (1.0, (2, 4, 8, 16, 32))):
        for beta in (1/(2*math.pi), 0.5, 1.0, 2.0):
            row = []
            for n in ns:
                z, d = zk(n, k, beta)
                row.append(f"n={n}: {z:.3e} ({d[0]:.1e}/{d[1]:.1e}/{d[2]:.1e})")
            print(f"  k={k:4.2f} beta={beta:6.4f}: " + "; ".join(row))
    print("Minimum over beta (grid 0.02..4, n = 64 for k = 1/2 and 1/4... asymptotic) and the duality floor 24 e^{-pi/k}:")
    for k, n in ((0.25, 128), (0.5, 64), (1.0, 32)):
        bs = np.exp(np.linspace(math.log(0.02), math.log(4), 400))
        zs = [zk(n, k, b)[0] for b in bs]; i = int(np.argmin(zs))
        print(f"  k={k}: min_beta z^(k)({n}) = {zs[i]:.4e} at beta = {bs[i]:.4f} (1/(2pi) = 0.1592); 24 e^(-pi/k) = {24*math.exp(-math.pi/k):.4e}")
    print("Coulomb-phase values (monopoles negligible only at large beta; Villain beta_c ~ 0.64, GUESS from literature recall):")
    for beta in (0.65, 1.0, 2.0, 4.0):
        print(f"  beta={beta}: z^(1/2)(64) = {zk(64, 0.5, beta)[0]:.4f}, z^(1/4)(128) = {zk(128, 0.25, beta)[0]:.4f}")
