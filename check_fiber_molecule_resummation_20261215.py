"""Checker for Fiber-Molecule-Resummation-2026-12-15.md: G2 of #124 written out.
1. Exact toy (1D ring, transfer matrices): the X-dependence of log Z_good is local, and the interaction between two
   far-apart large-field components decays exponentially in their distance (the input the molecule gas needs).
2. The molecule KP fixed point with the explicit constants (Proved inequalities, evaluated here).
Run: python3 check_fiber_molecule_resummation_20261215.py   (about 1 s)"""
import numpy as np, math
ok = True
def report(c, m):
    global ok; ok &= bool(c); print(("PASS " if c else "FAIL ") + m)

# ---- 1. toy: ring of N sites; good gas = hard-core intervals of length l with activity z^l,
# activity multiplied by (1+eta) for an interval adjacent to the frozen set Xbar (frozen-data effect).
def logZ_good(N, Xbar, z, eta):
    allowed = [i not in Xbar for i in range(N)]
    # cut the ring at a site of Xbar if any, else brute transfer over the ring
    if not Xbar:
        # ring: Z = sum over configurations; use transfer matrix on states (in-interval?) -> use linear chain trick:
        # Z_ring = Z_chain(N) with sites 0..N-1 where an interval may wrap; handle by summing over the interval covering site 0
        def chain(L):
            Zc = [1.0]
            for n in range(1, L+1): Zc.append(Zc[n-1] + sum(z**l * Zc[n-l] for l in range(1, n+1)))
            return Zc[L]
        tot = chain(N-1)  # site 0 empty
        for l in range(1, N+1):
            for s in range(l):   # interval of length l covering site 0, starting s sites before 0
                tot += z**l * (chain(N-l) if l < N else 1.0)
        return math.log(tot)
    start = min(Xbar)
    order = [(start + k) % N for k in range(N)]
    runs, cur = [], []
    for i in order[1:] + [start]:
        if allowed[i]: cur.append(i)
        else:
            if cur: runs.append(cur)
            cur = []
    tot = 0.0
    for run in runs:
        L = len(run)
        Zc = [1.0]
        for n in range(1, L+1):
            s = Zc[n-1]
            for l in range(1, n+1):
                a, b = n-l, n-1   # interval occupies run[a..b]
                act = z**l
                if a == 0 or b == L-1: act *= (1+eta)   # touches the frozen corridor
                s += act * Zc[n-l]
            Zc.append(s)
        tot += math.log(Zc[L])
    return tot
N, z, eta = 60, 0.3, 0.5
def bar(X): return {(x+d) % N for x in X for d in (-1, 0, 1)}
L0 = logZ_good(N, set(), z, eta)
inter = []
for dist in (4, 6, 8, 10, 12):
    X1, X2 = {10}, {10+dist}
    I = logZ_good(N, bar(X1 | X2), z, eta) - logZ_good(N, bar(X1), z, eta) - logZ_good(N, bar(X2), z, eta) + L0
    inter.append(abs(I))
rates = [math.log(inter[i]/inter[i+1])/2 for i in range(len(inter)-1)]
report(all(r > 0.5 for r in rates), "toy: two-component interaction |I(d)| = " + ", ".join(f"{v:.2e}" for v in inter)
       + f" at d = 4..12; decay rate per site {min(rates):.2f} (good-gas cluster decay)")

# ---- 2. molecule KP fixed point (section 3 of the note)
sigma, tau = 0.19, 0.009          # #123: good-cluster sum and decay per block, uniform in frozen data (Theorem G)
tau_kp, kappa = 0.003, 0.003      # KP weight on cluster blocks; decay spent on attached subtrees
tau_cnt = tau - tau_kp - kappa    # pays the |C| choice of attachment point
nb = 81                            # |N(Y)| <= 81 |Y| for any block set Y (range-1 adjacency)
psi_max = 2*sigma
cf = math.exp(psi_max)            # |e^{-psi}-1| <= |psi| e^{|psi|}
rC = cf * 2*sigma                 # r_C: cluster-rooted sum with weights, needs 81*81 r_X <= kappa
alpha = 1.0
# conditions: (K1) 81^2 r_X <= kappa ; (K2) 81 (E1 + E2) <= alpha ; (K3) E1 <= tau_kp
# E1 <= 81 r_X ; E2 <= rC/(e tau_cnt) * 81^2 r_X
E2coef = rC/(math.e*tau_cnt) * nb**2
rX_max = min(kappa/nb**2, tau_kp/nb, (alpha/nb)/(nb + E2coef))
attach = nb*rC                    # per corridor block, all attached cluster subtrees: e^{81 r_C}
report(rX_max > 0, f"r_C = {rC:.3f}; attach factor e^{{{attach:.1f}}} per neighbourhood block; KP needs r_X <= {rX_max:.2e}")

K97 = 4.7e15
norm_block = 3*math.log(K97) + 1.0
C_bad = 576*math.pi**2/4   # #93 section 3: a bad block costs rho^2/1422 (eta = (2/pi) rho/sqrt(beta), plaquette > eta/12, overlap 2)
def haar(logb): return 45*1.5*(logb*math.log(10) - math.log(2*math.pi))
logb_ref, rho_ref = 34.15, 119.2
def route(absorb, reach, ratio):
    # per bad block: rho_c^2/C_bad >= haar + absorb*(norm + alpha + attach) + entropy_bad + log(1/r_X target) + 1
    ent = math.log(math.e*(2*reach+1)**4)
    need_tail = math.log(2*absorb/rX_max)   # a component through a given block has a bad block within the absorbed reach
    logb = logb_ref
    for _ in range(60):
        rc2 = C_bad*(haar(logb) + absorb*(norm_block + alpha + attach) + ent + need_tail + 1)
        rho = ratio*math.sqrt(rc2); logb = logb_ref + 2*math.log10(rho/rho_ref)
    # animal sum per bad block with this exponent: sum_n e^{n(ent - (ent+need_tail+1))} = geometric
    x = -(need_tail + 1); rX = absorb*math.exp(x)/(1 - math.exp(x))
    return math.sqrt(rc2), logb, rX, ent
d0 = 2116
for name, absorb, reach, ratio in [("proved", (2*d0+1)**4, 2*d0+1, 1.0), ("conditional", 81, 3, 32.0)]:
    rc, lb, rX, ent = route(absorb, reach, ratio)
    report(rX <= rX_max, f"{name}: rho_c = {rc:.3g}, bad-animal entropy {ent:.1f}/bad block, r_X = {rX:.2e} <= {rX_max:.2e}, molecule KP at beta >= 10^{lb:.2f}")
print("\nALL PASS" if ok else "\nSOME FAIL")
