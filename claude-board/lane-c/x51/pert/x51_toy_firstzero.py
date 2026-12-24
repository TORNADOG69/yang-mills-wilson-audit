# X51 toy, lean pass: first-zero radius of the exact compact zeta by argument-principle bisection, plus V_s, along
# g^2(N) = 2/log2(N) (mimics AF: g^2 ~ 1/log(1/a)) and at fixed g^2 = 0.5; compared with the Gaussian r_G = 1/(2||B||).
import numpy as np, sys, time
sys.path.insert(0, '/home/claude/lc/x51/pert')
from x51_pendulum_toy import Chain, gaussian_ref
mode = sys.argv[1]; Ns = [int(x) for x in sys.argv[2:]]
s_, b_ = 0.25, 0.25; gaps = [s_, s_ + b_, s_ + 2 * b_]
for N in Ns:
    g2 = {'traj': 2 / np.log2(N), 'fixed': 0.5, 'strong': 1.5}[mode]
    t0 = time.time()
    nB, var, G, hmax = gaussian_ref(N, gaps=gaps); rG = 1 / (2 * nB); Vg = G[gaps[0]] - 2 * G[gaps[1]] + G[gaps[2]]
    c = Chain(N, g2); rref = 1 / (2 * c.h.max())
    mean, Gc = c.twopoint(gaps); Vs = Gc[gaps[0]] - 2 * Gc[gaps[1]] + Gc[gaps[2]]
    lo, hi = 0.85, 1.02
    wlo = c.winding(lo * rref, maxjump=0.25)[0]; whi = c.winding(hi * rref, maxjump=0.25)[0]
    if abs(wlo) > 0.5: res = f"zeros already inside {lo}"; r1 = None
    elif abs(whi) < 0.5: res = f"no zeros inside {hi}"; r1 = None
    else:
        for _ in range(7):
            mid = (lo + hi) / 2; w = c.winding(mid * rref, maxjump=0.25)[0]; print("   rho", round(mid,4), "winding", round(w,3), flush=True)
            if abs(w) > 0.5: hi = mid
            else: lo = mid
        r1 = (lo + hi) / 2 * rref; res = f"first zero |lam| in [{lo:.4f},{hi:.4f}] r_ref"
    kap = (r1 or float('nan')) ** 2 * Vs
    print(f"[{mode}] N={N:4d} g2={g2:.3f}: r_G/r_ref={rG/rref:.4f}  {res}  r1/r_G={(r1 or float('nan'))/rG:.4f}  "
          f"V_s={Vs:.5e} (gauss {Vg:.5e})  kappa=r1^2 V_s={kap:.5e}  gauss r_G^2 V_s={rG*rG*Vg:.5e}  ({time.time()-t0:.0f}s)", flush=True)
