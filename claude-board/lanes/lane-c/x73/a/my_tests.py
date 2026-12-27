"""Independent X73 tests (1D product factor suffices: multipliers factor over axes)."""
import numpy as np, math
rng = np.random.default_rng(7)

def MD(p, D):
    p = np.asarray(p, float)
    out = np.ones_like(p)
    nz = np.abs(np.sin(p/(2*D))) > 1e-14
    out[nz] = np.sin(p[nz]/2)/(D*np.sin(p[nz]/(2*D)))
    # removable points: p in 2*pi*D*Z -> limit +-1 ; only p=0 occurs in principal zone
    return out

def chi(p, c, C):
    a = np.clip((np.abs(p)-c)/(C-c), 0, 1)
    th = (np.pi/2)*(a*a*(3-2*a))          # C^1 ramp, enough for tests
    return np.cos(th)

# ---- 1. alias contraction |R_D|<=1 on the whole fine zone, R_D=1 on |p|<=c
worst = 0
for D in (3, 5, 7, 9, 15, 31):
    for P in (4, 8, 12):
        N = P*D
        k = np.arange(-(N//2)+1, N//2+1) if N % 2 == 0 else np.arange(-(N//2), N//2+1)
        p = 2*np.pi*k/P                      # physical momenta, fine zone (-pi D, pi D]
        p0 = (p+np.pi) % (2*np.pi) - np.pi
        R = chi(p0, 1.0, 2.5)*MD(p, D)/MD(p0, D)
        worst = max(worst, np.max(np.abs(R)))
        assert np.all(np.abs(R) <= 1+1e-12)
        assert np.allclose(R[np.abs(p) <= 1.0], 1)
print("1. |R_D|<=1 on all fine modes; max", round(worst, 12))

# ---- 2. end-to-end 1D finite ring: random PSD translation-invariant Gram on N=P*D sites
def ring_test(D, P, c=1.0, C=2.5):
    N = P*D
    k = np.arange(N); kk = np.where(k > N//2, k-N, k)
    p = 2*np.pi*kk/P
    w = rng.random(N)**3                  # nonnegative Fourier weights
    w = (w + w[(-k) % N])/2               # real even
    g = np.real(np.fft.ifft(w))*N/N       # g(z) = (1/N) sum w e^{ipz}
    G = np.array([[g[(i-j) % N] for j in range(N)] for i in range(N)])
    def recon(xi):
        # grid offset xi (fine units 0..D-1): cell centres at D*j+xi ; target site 0
        # containing cell: centre nearest 0 within (D-1)/2
        h = (D-1)//2
        cen = [(D*j+xi) for j in range(-P, P+1)]
        c0 = [q for q in cen if abs(q) <= h][0]
        x = (0-c0)/D                       # signed offset, physical units
        # (sign: amplitude convention sum_z v_z e^{-ipz}) coefficients of e^{i p0 x} chi(p0)/M_D(p0) on coarse ring Z_P
        q = 2*np.pi*np.arange(P)/P; q = np.where(q > np.pi, q-2*np.pi, q)
        f = np.exp(-1j*q*x)*chi(q, c, C)/MD(q, D)
        a = np.fft.ifft(f)                 # a_j with sum_j a_j e^{i q j} = f
        vec = np.zeros(N, complex)
        for j in range(P):
            centre = (c0 + D*j) % N
            for s in range(-h, h+1):
                vec[(centre+s) % N] += a[j]/D
        return vec
    vecs = [recon(xi) for xi in range(D)]
    cross = np.mean([np.vdot(v2, G@v1) for v1 in vecs for v2 in vecs]).real
    same = np.mean([np.vdot(v, G@v) for v in vecs]).real
    p0 = (p+np.pi) % (2*np.pi) - np.pi
    principal = np.abs(p) <= np.pi + 1e-12
    pred_cross = np.sum(w*chi(p, c, C)**2*principal)/N
    R = chi(p0, c, C)*MD(p, D)/MD(p0, D)
    pred_same = np.sum(w*np.abs(R)**2)/N
    total = np.sum(w)/N
    return cross, pred_cross, same, pred_same, total
for D, P in ((3, 8), (5, 8), (7, 12), (9, 4)):
    cr, pc, sa, ps, tot = ring_test(D, P)
    assert abs(cr-pc) < 1e-10 and abs(sa-ps) < 1e-10 and 0 <= cr <= sa <= tot+1e-12
    print(f"2. D={D} P={P}: two-grid cross {cr:.6f} = sum w chi^2 {pc:.6f}; "
          f"same-grid {sa:.6f} = sum w|R|^2 {ps:.6f} (aliases kept); total {tot:.6f}")

# ---- 3. pointwise f(r1) <= 3e^2 f(r2), r1<=delta/T, r2 in [1/T,2/T], T>=4b
def f(r, m, T, b):
    E = np.sqrt(m*m+r*r)
    with np.errstate(divide='ignore', invalid='ignore'):
        v = np.exp(-T*E)*(1-np.exp(-b*E))**2/E
    return np.where(E > 0, v, 0.0)
worst = 0; worst_bad = 0
for b in (0.1, 0.5, 1, 2, 5):
    for Tfac in (4, 5, 10, 100):
        T = Tfac*b
        for m in np.concatenate(([0], np.logspace(-4, 2, 60)/T)):
            r1 = np.linspace(0, 1/T, 200); r2 = np.linspace(1/T, 2/T, 200)
            ratio = f(r1, m, T, b).max()/f(r2, m, T, b).min()
            worst = max(worst, ratio)
    for T in (0.5*b, 1*b, 2*b):            # outside hypothesis T>=4b
        for m in np.concatenate(([0], np.logspace(-4, 2, 60)/T)):
            r1 = np.linspace(0, 1/T, 200); r2 = np.linspace(1/T, 2/T, 200)
            worst_bad = max(worst_bad, f(r1, m, T, b).max()/f(r2, m, T, b).min())
print(f"3. max f-ratio for T>=4b: {worst:.4f} vs 3e^2={3*math.e**2:.4f}; for T<4b up to {worst_bad:.4f}")
assert worst <= 3*math.e**2

# band probability with mixed shells and r^alpha dE densities
from numpy import trapezoid as trap
worstp = 0
for trial in range(300):
    b = rng.choice([0.2, 1, 3]); T = b*rng.uniform(4, 200)
    ms = rng.exponential(1/T, 4)*rng.choice([0, 1, 30], 4); ws = rng.random(4)
    for delta in (0.1, 0.5, 1.0):
        r = np.linspace(0, 60/T, 40001)
        num = den = 0
        for m, wt in zip(ms, ws):
            for al, ca in ((1, rng.random()), (3, rng.random()), (5, rng.random())):
                dens = wt*ca*r**(al+1)*f(r, m, T, b)
                den += trap(dens, r); num += trap(dens*(r <= delta/T), r)
        worstp = max(worstp, (num/den)/delta**3)
print(f"3b. max Pr(|p|<=delta/T)/delta^3 over 900 mixtures: {worstp:.4f} vs 3e^2/7={3*math.e**2/7:.4f}")

# a profile depending on (E,r) along the shell breaks the pointwise step if it dips on [1/T,2/T]
T, b, m = 40.0, 1.0, 0.0
prof = lambda r: (r-1.5/T)**2*T*T + 1e-6       # smooth, zero-ish at r = 1.5/T
r1 = np.linspace(0, 1/T, 200); r2 = np.linspace(1/T, 2/T, 200)
print("3c. profile with near-zero at 1.5/T: pointwise ratio",
      f"{(f(r1,m,T,b)*prof(r1)).max()/(f(r2,m,T,b)*prof(r2)).min():.3e}")

# ---- 4. CellAverages tilt bound on a toy measure with zero edge
E = np.linspace(0, 8, 80001); pmax = 3.0
# massless shell: momentum r=E; error weight where r>c
c = 1.0; dens = E**5*(1-np.exp(-E))**2/np.maximum(E, 1e-300)
for t0 in (5.0,):
    nu0 = dens*np.exp(-(t0-1)*E)
    for rr in (0.3, 0.6, 0.9):
        mass = trap(nu0*(E <= rr), E)/trap(nu0, E)
        for t in (10, 20, 40, 80):
            G = trap(dens*np.exp(-(t-1)*E), E); err = trap(dens*np.exp(-(t-1)*E)*(E > c), E)
            assert err/G <= math.exp(-(c-rr)*(t-t0))/mass*(1+1e-9)
print("4. CellAverages tilt bound holds on massless toy (12 cases)")
