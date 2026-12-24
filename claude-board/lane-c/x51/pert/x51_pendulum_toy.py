# X51 task 3 toy (exact up to grid truncation): compact U(1) "pendulum chain" in Euclidean time,
#   S = sum_i (1/(g^2 a)) (1 - cos(th_{i+1}-th_i)) + sum_i (m^2 a/g^2)(1 - cos th_i),  a = 1/N, m = 1.
# Continuum: (1/g^2) int [thdot^2/2 + m^2 (1-cos th)], Gaussian at g -> 0 (harmonic oscillator, canonical phi = th/g).
# Composite: q_i = phidot^2 ~ (2/(g^2 a^2)) (1 - cos dth_i)  (kinetic density: the 1D analogue of F^2 -- Riesz-bounded,
# contact-divergent variance ~ 1/a, nonzero separated correlation from the mass).  X = sum_i a h_i q_i,
# h = mass-one bump of physical radius R = 1/4.  e^{lam X} turns link i's coupling into beta_i = (1 - 2 lam h_i)/(g^2 a),
# so zeta(lam) = <Omega| prod_i T_i(lam) |Omega> / Lambda^n is ENTIRE.  We count its zeros in |lam| < rho * r_ref
# (r_ref = 1/(2 max h)) by the argument principle, and compute the filtered separated two-point V_s = G(s)-2G(s+b)+G(s+2b)
# (G(u): connected correlation of two slabs with gap u).  Gaussian reference: exact harmonic lattice chain.
import numpy as np, sys, time

def bump(N, R=0.25):
    a = 1.0 / N; n = int(round(2 * R / a))
    x = (np.arange(n) + 0.5) * a - R                     # link midpoints across the support
    u = np.abs(x) / R
    h = np.where(u < 1, np.exp(-1 / np.clip(1 - u * u, 1e-300, None)), 0.0)
    h /= h.sum() * a
    return h

class Chain:
    def __init__(s, N, g2, m=1.0, R=0.25, Ng=None):
        s.N, s.g2, s.a, s.m = N, g2, 1.0 / N, m
        s.h = bump(N, R); s.beta0 = 1 / (g2 * s.a)
        bmax = s.beta0 * 2.5
        s.Ng = Ng or int(2 ** np.ceil(np.log2(max(2048, 4 * bmax))))
        s.th = 2 * np.pi * np.arange(s.Ng) / s.Ng
        s.one_m_cos = 1 - np.cos(s.th)
        s.Phalf = np.exp(-(m * m * s.a / g2) / 2 * s.one_m_cos)
        s.L0 = s.linkhat(s.beta0)
        s.ground()
    def linkhat(s, beta):                               # Fourier multiplier of convolution with e^{-beta(1-cos x)}
        return np.fft.fft(np.exp(-beta * s.one_m_cos)) / s.Ng
    def T(s, v, Lhat):
        v = v * s.Phalf
        v = np.fft.ifft(np.fft.fft(v) * Lhat) * s.Ng / s.Ng
        return v * s.Phalf
    def ground(s):
        v = np.exp(-s.one_m_cos / s.g2).astype(complex); v /= np.linalg.norm(v)
        lam_old = 0
        for it in range(40 * s.N + 400):
            w = s.T(v, s.L0); lam = np.vdot(v, w).real; v = w / np.linalg.norm(w)
            if it > 50 and abs(lam - lam_old) < 1e-15 * abs(lam): break
            lam_old = lam
        s.Om, s.Lam = v, lam
    def zeta(s, lam):
        v = s.Om.copy(); logn = 0.0
        for hi in s.h:
            v = s.T(v, s.linkhat(s.beta0 * (1 - 2 * lam * hi)))
            nv = np.linalg.norm(v); v /= nv; logn += np.log(nv / s.Lam)
        z = np.vdot(s.Om, v)
        return z, logn                                   # zeta = z * exp(logn)
    def winding(s, rho_abs, n0=256, maxjump=0.6, nmax=20000):
        phis = np.linspace(0, 2 * np.pi, n0, endpoint=False)
        vals = {p: s.zeta(rho_abs * np.exp(1j * p))[0] for p in phis}
        while True:
            ps = sorted(vals); ps2 = ps + [ps[0] + 2 * np.pi]
            ang = [np.angle(vals[ps2[(k + 1) % len(ps)]] / vals[ps[k]]) for k in range(len(ps))]
            bad = [k for k, d in enumerate(ang) if abs(d) > maxjump]
            if not bad or len(vals) > nmax: break
            for k in bad:
                p = (ps2[k] + ps2[k + 1]) / 2; vals[p % (2 * np.pi)] = s.zeta(rho_abs * np.exp(1j * p))[0]
        minabs = min(abs(v) for v in vals.values())
        return sum(ang) / (2 * np.pi), len(vals), minabs
    def slab(s, reverse=False):
        hs = s.h[::-1] if reverse else s.h
        v = s.Om.copy(); dv = np.zeros_like(v); sc = 1.0
        for hi in hs:
            Lp = np.fft.fft((2 * hi * s.beta0) * s.one_m_cos * np.exp(-s.beta0 * s.one_m_cos)) / s.Ng   # d/dlam of link kernel
            v, dv = s.T(v, s.L0) / s.Lam, (s.T(dv, s.L0) + s.T(v, Lp)) / s.Lam
        return v, dv                                     # dv = S Omega / Lambda^n
    def twopoint(s, gaps):
        v, dv = s.slab(); vr, dvr = s.slab(reverse=True)
        mean = np.vdot(s.Om, dv).real
        out = {}; w = dv.copy(); k = 0
        for u in sorted(gaps):
            kk = int(round(u / s.a))
            while k < kk: w = s.T(w, s.L0) / s.Lam; k += 1
            out[u] = np.vdot(dvr, w).real - mean ** 2
        return mean, out

def gaussian_ref(N, m=1.0, R=0.25, L=8.0, gaps=()):
    a = 1.0 / N; n = int(round(L / a)); h = bump(N, R); ns = len(h)
    # harmonic chain, canonical phi: S = sum (phi_{i+1}-phi_i)^2/(2a) + m^2 a phi_i^2/2  (periodic)
    k = 2 * np.pi * np.fft.fftfreq(n, d=a); khat2 = (2 / a * np.sin(k * a / 2)) ** 2
    Cg = np.real(np.fft.ifft(1 / (khat2 + m * m))) / a          # <phi_i phi_0>
    # gradient covariance Cd(i-j) = <(dphi_i/a)(dphi_j/a)>
    Cd = (2 * Cg - np.roll(Cg, 1) - np.roll(Cg, -1)) / a ** 2
    idx = np.arange(ns)
    M = Cd[(idx[:, None] - idx[None, :]) % n]
    # Whitened B: eigenvalues of M^{1/2} diag(a h) M^{1/2}  (X = sum a h_i (dphi_i/a)^2)
    w, U = np.linalg.eigh(M); Sq = U @ np.diag(np.sqrt(np.clip(w, 0, None))) @ U.T
    B = Sq @ np.diag(a * h) @ Sq
    nB = np.abs(np.linalg.eigvalsh(B)).max()
    var = 2 * np.sum((a * h)[:, None] * (a * h)[None, :] * M ** 2)
    G = {}
    for u in gaps:
        sh = ns + int(round(u / a))
        M12 = Cd[((idx[:, None] + sh) - idx[None, :]) % n]
        G[u] = 2 * np.sum((a * h)[:, None] * (a * h)[None, :] * M12 ** 2)
    return nB, var, G, h.max()

if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'traj'
    s_, b_ = 0.25, 0.25; gaps = [s_, s_ + b_, s_ + 2 * b_]
    Ns = [16, 32, 64, 128, 256]
    rhos = [0.5, 0.8, 0.9, 0.95, 1.0, 1.05, 1.1]
    for N in Ns:
        nB, var, G, hmax = gaussian_ref(N, gaps=gaps)
        Vg = G[gaps[0]] - 2 * G[gaps[1]] + G[gaps[2]]; rG = 1 / (2 * nB)
        print(f"[gauss] N={N:4d}: ||B||={nB:.4f} max h={hmax:.4f} ||B||/maxh={nB/hmax:.4f} r_G={rG:.4f} a*VarX={var/N:.4f} V_s={Vg:.5e} r_G^2 V_s={rG*rG*Vg:.5e}", flush=True)
    for N in Ns:
        g2 = {'traj': 2 / np.log2(N), 'fixed': 0.5, 'strong': 1.5}[mode]
        t0 = time.time(); c = Chain(N, g2)
        rref = 1 / (2 * c.h.max())
        mean, G = c.twopoint(gaps); Vs = G[gaps[0]] - 2 * G[gaps[1]] + G[gaps[2]]
        wins = []
        for rho in rhos:
            wn, npts, mn = c.winding(rho * rref); wins.append((rho, round(wn, 2), npts))
        inside = [w for w in wins if abs(w[1]) > 0.5]
        rho0 = inside[0][0] if inside else None
        print(f"[{mode}] N={N:4d} g2={g2:.3f} Ng={c.Ng}: r_ref=1/(2max h)={rref:.4f}  V_s={Vs:.5e}  r_ref^2 V_s={rref*rref*Vs:.5e}  "
              f"windings (rho: #zeros, pts) {wins}  first circle with zeros: {rho0}  ({time.time()-t0:.0f}s)", flush=True)
