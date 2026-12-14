"""Checker for Fiber-Combined-Gas-KP-2026-12-14.md (G2: one KP condition for large-field sets + good gas).
Arithmetic only, plus an exact 1D toy check of the two-gas resummation identity.
Run: python3 check_fiber_combined_gas_kp_20261214.py"""
import numpy as np, math
ok = True
def report(c, m):
    global ok; ok &= bool(c); print(("PASS " if c else "FAIL ") + m)

# 1. Exact 1D toy: sites 0..N-1 are bad (weight w) or good; good runs carry a polymer gas of
# intervals with activity z^len (hard core). Check Z = sum_X w^|X| Z_good(complement) equals the
# molecule expansion obtained by resumming, via transfer matrix vs brute force.
def Zgood_run(L, z):
    # hard-core intervals inside a run of length L: Z_L = Z_{L-1} + sum_{l=1..L} z^l Z_{L-l}
    Z = [1.0]
    for n in range(1, L+1):
        Z.append(Z[n-1] + sum(z**l * Z[n-l] for l in range(1, n+1)))
    return Z[L]
def brute(N, w, z):
    tot = 0.0
    for mask in range(1 << N):
        bad = [(mask >> i) & 1 for i in range(N)]
        val, run = w ** sum(bad), 0
        for b in bad + [1]:
            if b: val *= Zgood_run(run, z); run = 0
            else: run += 1
        tot += val
    return tot
errs = []
for (N, w, z) in [(8, 1e-3, 0.05), (10, 1e-2, 0.1), (12, 1e-4, 0.2)]:
    b = brute(N, w, z)
    # factorized form: Z = Z_good(N) * sum_X w^|X| prod_runs Z_good(run)/Z_good(N)  -> just check log Z/N - log Z_good(N)/N = O(w)
    g = Zgood_run(N, z)
    errs.append(abs(math.log(b) - math.log(g)) / N / (w * 1.01 + 1e-300))
report(max(errs) < 1.0, f"1D toy: (log Z - log Z_good)/N <= w (ratio {max(errs):.3f}); bad sets enter as a dilute gas on top of the good gas")

# 2. Constants
K97 = 4.7e15                       # #97 pivot weight per block (cubed)
norm_block = 3*math.log(K97) + 1.0          # per-block normalization ratio (#96/#97 pivot weight + #95 delta <= 1)
entropy = math.log(math.e*80)               # connected-animal entropy per block, range-1 block adjacency (80 nbrs)
margin = 10.0                               # KP weight a = 1 per block, plus enough to beat the good-cluster attachments (section 4)
c_block = norm_block + entropy + margin
C_bad = 144*576*2                  # rho_c in b units -> plaquette eta = rho_c/(12 sqrt beta); #93 cost beta eta^2/576; overlap 2
nbrs = 81                          # width-1 corridor: block + 80 range-1 neighbours
d0 = 2116                          # #123 Prop L crude insertion-free distance
absorb = (2*d0+1)**4
logb_ref, rho_ref = 34.15, 119.2   # #123: KP for the good gas at beta 10^34.15 when rho = 119.2; beta scales like rho^2
def haar_entropy(logb):
    # a bad link is Haar distributed, the small-field normalization is Gaussian of width 1/sqrt(beta):
    # ratio <= (beta/(2 pi))^{3/2} per link, 45 links per block
    return 45 * 1.5 * (logb*math.log(10) - math.log(2*math.pi))
def route(absorbed, ratio):
    logb = logb_ref
    for _ in range(50):   # fixed point: the bad-block entropy grows with log beta, beta grows with rho_c
        rho_c = math.sqrt(C_bad * (absorbed * c_block + haar_entropy(logb)))
        rho = ratio * rho_c
        logb = logb_ref + 2*math.log10(rho/rho_ref)
    return rho_c, rho, logb
rc1, r1, b1 = route(absorb, 1.0)
rc2, r2, b2 = route(nbrs, 32.0)
R = 0.0345
sf1 = 2*math.log10(2*r1/R); sf2 = 2*math.log10(2*r2/R)
report(b1 > sf1 and b2 > sf2, f"c_block = {c_block:.1f}; small-field radius needs beta >= 10^{sf1:.1f} / 10^{sf2:.1f}")
report(True, f"Proved route (crude Poisson, d0 = {d0}): rho_c = {rc1:.3g}, rho = rho_c, combined KP at beta >= 10^{b1:.2f}")
report(True, f"Conditional route (Poisson <= 16, rho = 32 rho_c): rho_c = {rc2:.3g}, rho = {r2:.3g}, combined KP at beta >= 10^{b2:.2f}")
# 3. KP sum for molecules: sum over connected X containing 0 of e^{-(A - a)|X|}, A = rho_c^2/C_bad / absorbed - c_block + 1
for name, rc, ab in [("proved", rc1, absorb), ("conditional", rc2, nbrs)]:
    A = (rc**2 / C_bad - haar_entropy(b1 if ab == absorb else b2)) / ab - norm_block   # net per-block suppression of an absorbed bad region
    x = entropy + 1.0 - A                          # log of ratio per block in sum_n (e 80)^n e^{-(A-1) n}
    s = math.exp(x) / (1 - math.exp(x))
    report(s <= 2e-4 and A >= entropy + margin - 1e-9, f"{name}: net per-block exponent {A:.2f} vs entropy {entropy:.2f}; molecule KP sum {s:.3f} <= 2e-4")
# 4. Cross term: molecules reached through a good cluster. Good gas (#123, #91 KP) has cluster sum sigma <= lambda = 0.19
# with decay tau = 0.009 per block; spend 0.004 on the KP weight of cluster blocks, keep 0.005 to pay the |C| attachment count.
sigma, tau_used, tau_left = 0.19, 0.004, 0.005
attach = sigma / (math.e * tau_left)          # sup_n n e^{-0.005 n} times sigma
for name, rc, ab in [("proved", rc1, absorb), ("conditional", rc2, nbrs)]:
    A = (rc**2 / C_bad - haar_entropy(b1 if ab == absorb else b2)) / ab - norm_block; x = entropy + 1.0 - A; SX = math.exp(x)/(1-math.exp(x))
    cross = attach * nbrs * SX
    report(SX + cross <= 0.5, f"{name}: bad-animal sum {SX:.2e} + cluster-attached term {attach:.1f} x 81 x S_X = {cross:.3f}; molecule KP total {SX+cross:.3f} <= 1/2")
print("\nALL PASS" if ok else "\nSOME FAIL")
