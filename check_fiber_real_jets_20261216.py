"""Real-domain jets for #169's Taylor constant c_q2(d0) (Fiber-Real-Jets-2026-12-16.md).

#169 bounds the second-derivative row sums of the plaquettes around a block with complex majorant series. The pivot's
majorant (#92) diverges near d0 = 0.02 and is loose even at the centre (1041 against a true 366). The Taylor remainder
only needs real points, so here the same jet algebra is run with sup bounds of real derivatives:
  - a link U = exp(a), |a| <= rho: ||D exp|| <= 1, |d_c d_c' exp(a)| <= delta_cc' + rho e^rho;
  - a pivot depends only on v = Im(V0^-1 A)/2 (A = sum of the 14 pivot-free paths), as Q(v) = (sqrt(1 - |v|^2), -v);
    |v| <= V on the domain, ||DQ|| <= 1/g, ||D^2 Q|| <= 1/g^3, g = sqrt(1 - V^2);
  - products and compositions of jets bound the Taylor coefficients at every real point (Leibniz, Faa di Bruno).
Checks:
  1. exact row sums at the flat centre (complex step + central differences): max 366; real jets 552; majorant 1041
  2. derivative facts used by the jets (sampled): ||D exp|| <= 1, |D^2 exp(a) - D^2 exp(0)| <= rho e^rho, ||D^2 Q|| <= 1/g^3
  3. the real-jet bound dominates sampled true row sums at random real points up to r = 0.03
  4. #169's route with the real-jet table: background step 10^33.41 -> 10^32.84 (p <= eta), 10^36.25 at p <= 50.2 eta
  5. Case A chord factor: every Case A charge is bounded through min(delta, d0) <= 0.035, so the chord conversion
     pi^2/4 in C_A can be (1 - d0^2/24)^-2: C_A 3553 -> 1440.4, background step 10^32.30 (p <= eta)
Runtime about 2.5 minutes.
"""
import sys, os, math, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_fiber_background_minimizer_20261216 as M
import check_fiber_case_a_split_20261216 as SP
import check_fiber_covariant_reference_20261216 as CR
import check_fiber_lemma_g_cs_20261216 as G

FAIL = []
def report(ok, msg):
    print(("PASS " if ok else "FAIL ") + msg, flush=True)
    if not ok: FAIL.append(msg)

qm, qe, CONJ, jc, jmul = M.qmulv, M.qexpv, M.CONJ, M.jc, M.jmul
st = M.Struct(8); blk, bpp, bnp = M.block_tables(st)
V = M.Vec(8); lat = V.lat
eidx = {p: i for i, p in enumerate(V.pidx)}

# ---------------- local evaluator (plaquettes depending on one block link) ----------------
class Local:
    def __init__(s, l):
        pdep = set(g for g in eidx if any(li == l for li in V.pl[eidx[g]].ravel()))
        s.P = [q for q, pl in enumerate(lat.plaq) if any(g == l or g in pdep for g, _ in pl)]
        Js = set()
        for q in s.P:
            for g, _ in lat.plaq[q]:
                if g in st.fib: Js.add(g)
                if g in eidx: Js |= set(int(x) for x in V.pl[eidx[g]].ravel() if x != V.ID and x in st.fib)
        s.J = sorted(Js); s.loc = {g: k for k, g in enumerate(s.J)}
    def plaqs(s, a):
        B = a.shape[0]; Ul = qe(a); one = np.zeros((B, 4), complex); one[:, 0] = 1
        get = lambda g: Ul[:, s.loc[g]] if g in s.loc else one
        piv = {}
        def link(g):
            if g not in eidx: return get(g)
            if g not in piv:
                e = eidx[g]; A = 0
                for j in range(14):
                    pr = one
                    for k in range(V.pl.shape[2]):
                        li = V.pl[e, j, k]
                        if li == V.ID: continue
                        u = get(li); pr = qm(pr, u*CONJ if V.ps[e, j, k] < 0 else u)
                    A = A + pr
                D = 4 - np.sum(A[:, 1:]*A[:, 1:], -1); x = A[:, 0] + np.sqrt(D)
                Q = -A; Q[:, 0] += x; piv[g] = qm(get(V.Ut[e])*CONJ, Q/2)
            return piv[g]
        res = []
        for q in s.P:
            pr = None
            for g, sg in lat.plaq[q]:
                u = link(g); u = u*CONJ if sg < 0 else u
                pr = u if pr is None else qm(pr, u)
            res.append(pr)
        return np.stack(res, 1)

def exact_row(l, a0, h=1e-5):
    """max over the 3 coordinates of l of sum_p sum_j |d_i d_j U_p| at the real point a0 (flat coarse field)"""
    L = Local(l); n = len(L.J); il = L.loc[l]; out = []
    for c in range(3):
        B = 6*n; a = np.repeat(a0[None].astype(complex), B, 0); a[:, il, c] += 1j*h
        idx = np.arange(3*n); a.reshape(B, -1)[idx, idx] += h; a.reshape(B, -1)[3*n + idx, idx] -= h
        F = L.plaqs(a).imag; H = (F[:3*n] - F[3*n:])/(2*h*h)
        out.append(np.linalg.norm(H, axis=-1).sum())
    return max(out), L

# ---------------- real jets ----------------
def J(c00=0., c10=0., c01=0., c20=0., c11=0., c02=0.):
    A = np.zeros((4, 4)); A[0, 0], A[1, 0], A[0, 1], A[2, 0], A[1, 1], A[0, 2] = c00, c10, c01, c20, c11, c02; return A
def deg2(A):
    B = A.copy()
    for a in range(4):
        for b in range(4):
            if a + b > 2: B[a, b] = 0
    return B
def link_rj(own, rho):
    """sup over |a| <= rho of the Taylor-coefficient sums of exp(a); s = one coordinate of the own link, t = the rest"""
    k = rho*math.exp(rho)
    if own: return J(1, 1, 2, (1 + k)/2, 2*k, 1 + 2*k)
    return J(1, 0, 3, 0, 0, 3*(1 + k)/2 + 3*k)
def pivot_rj(e, l, rho, xi):
    paths = [[int(x) for x in V.pl[e, j] if x != V.ID and x in st.fib] for j in range(14)]
    Vb = (14*math.sin(math.sqrt(3)*xi) + sum(len(p) for p in paths)*rho)/2      # |v| <= Vb on the domain
    if Vb >= 1: return None, Vb
    A = jc(0.0)
    for p in paths:
        pr = jc(1.0)
        for li in p: pr = deg2(jmul(pr, link_rj(li == l, rho)))
        pr[0, 0] = 0.0; A = A + pr
    W = A/2; g = math.sqrt(1 - Vb*Vb)
    return jc(1.0) + W/g + 0.5*deg2(jmul(W, W))/g**3, Vb
def c2_rj(l, r, xi):
    """real-jet bound on sup over the real box |coord| <= r of max_i sum_p sum_j |d_i d_j U_p| (i a coordinate of l)"""
    rho = math.sqrt(3)*r; L = Local(l); tot = 0.0; Vm = 0.0
    for q in L.P:
        pr = jc(1.0)
        for g, _ in lat.plaq[q]:
            if g in eidx:
                pj, Vb = pivot_rj(eidx[g], l, rho, xi); Vm = max(Vm, Vb)
                if pj is None: return math.inf, Vb
            elif g in st.fib: pj = link_rj(g == l, rho)
            else: continue
            pr = deg2(jmul(pr, pj))
        tot += 2*pr[2, 0] + pr[1, 1]
    return tot, Vm
def c2_maj(l, r, xi):
    return (sum(M.rowvals(M.plaq_maj(P, l, r, r, xi, st.fib))[1] for P in bpp[l])
            + sum(M.rowvals(M.np_maj(P, l, r, r))[1] for P in bnp[l]))

# ---------------- 1. the centre ----------------
def check_centre():
    ex = {}
    for l in blk:
        L = Local(l); ex[l] = exact_row(l, np.zeros((len(L.J), 3)))[0]
    rj = max(c2_rj(l, 0.0, 0.0)[0] for l in blk); mj = max(c2_maj(l, 0.0, 0.0) for l in blk)
    lw = max(ex, key=ex.get)
    report(abs(ex[lw] - 366) < 1e-3 and rj >= ex[lw] and rj < 600 and abs(mj - 1041) < 1e-6,
           f"row sums at the flat centre over the 45 block links: exact max {ex[lw]:.3f} (min {min(ex.values()):.3f}), "
           f"real jets {rj:.1f}, #169 majorant {mj:.1f}")
    return lw

# ---------------- 2. derivative facts ----------------
def check_facts(rng):
    def Dexp(a, h=1e-6):
        return np.stack([(qe(a + h*np.eye(3)[c]) - qe(a - h*np.eye(3)[c])).real/(2*h) for c in range(3)], 1)
    def D2exp(a, h=1e-4):
        out = np.zeros((4, 3, 3))
        for c in range(3):
            for d in range(3):
                ec, ed = h*np.eye(3)[c], h*np.eye(3)[d]
                out[:, c, d] = (qe(a + ec + ed) - qe(a + ec - ed) - qe(a - ec + ed) + qe(a - ec - ed)).real/(4*h*h)
        return out
    w1 = w2 = 0.0
    D20 = D2exp(np.zeros(3))
    for _ in range(300):
        rho = rng.uniform(0.0, 0.2); a = rng.normal(size=3); a *= rho/np.linalg.norm(a)
        w1 = max(w1, np.linalg.norm(Dexp(a), 2))
        d = np.abs(np.linalg.norm(D2exp(a) - D20, axis=0)).max()
        w2 = max(w2, d/(rho*math.exp(rho) + 1e-12))
    # Q(v) = (sqrt(1 - |v|^2), -v): ||D^2 Q|| = ||D^2 g|| <= 1/g^3
    w3 = 0.0
    for _ in range(300):
        v = rng.normal(size=3); v *= rng.uniform(0, 0.95)/np.linalg.norm(v); g = math.sqrt(1 - v @ v)
        H = -np.eye(3)/g - np.outer(v, v)/g**3
        w3 = max(w3, np.linalg.norm(H, 2)*g**3)
    report(w1 <= 1 + 1e-6 and w2 <= 1 + 1e-3 and w3 <= 1 + 1e-12,
           f"jet inputs (sampled): max ||D exp(a)|| {w1:.6f} <= 1; max |d_c d_c' exp(a) - d_c d_c' exp(0)|/(rho e^rho) {w2:.3f} <= 1; "
           f"max ||D^2 Q|| g^3 {w3:.6f} <= 1")

# ---------------- 3. domination at random real points ----------------
def check_domination(lw, rng):
    worst = 0.0; lines = []
    for r in (0.005, 0.01, 0.02, 0.03):
        bound = c2_rj(lw, r, 0.0)[0]; L = Local(lw); vals = []
        for t in range(4):
            a = rng.choice([-1, 1], size=(len(L.J), 3))*r if t < 2 else rng.uniform(-r, r, size=(len(L.J), 3))
            vals.append(exact_row(lw, a)[0])
        worst = max(worst, max(vals)/bound); lines.append(f"r {r}: true <= {max(vals):.1f}, jets {bound:.1f}")
    report(worst < 1, "real jets dominate sampled true row sums at the worst link (box corners and interior): " + "; ".join(lines))

# ---------------- 4. the route ----------------
D0 = (0.005, 0.0075, 0.01, 0.0125, 0.015, 0.0175, 0.02, 0.0225, 0.025, 0.0275, 0.03, 0.0325, 0.035)
def check_route(K=None, chord=False):
    if K is None:
        K = SP.constants(SP.P1); q = CR.pieces(SP.P1, *G.LIN); old = dict(K['tab2'])
        K['tab2'] = {d0: max(c2_rj(l, d0 + q['ust'], q['xi'])[0] for l in blk) for d0 in D0}
    else: old = {}
    if chord:
        ca_old = SP.CA.CA
        SP.CA.CA = 1440*1.0002/(1 - max(D0)**2/24)**2
        report(SP.CA.CA < 1440.5 and abs(ca_old - 1440*1.0002*math.pi**2/4) < 1e-9 and
               all(2*math.sin(x/2) >= x*(1 - x*x/24)*(1 - 1e-14) for x in [i*max(D0)/1000 for i in range(1, 1001)]),
               f"Case A chord factor: 2 sin(x/2) >= x (1 - x^2/24) (alternating series, next term x^5/1920 > 0) on (0, {max(D0)}], chord increasing on [0, pi], so C_A "
               f"{ca_old:.1f} -> {SP.CA.CA:.1f} for charges bounded through min(delta, d0)")
    if old: report(all(K['tab2'][d] < old[d] for d in old if d in K['tab2']),
           "c_q2(d0), #169 majorant -> real jets: " + ", ".join(f"{d}: {old[d]:.0f} -> {K['tab2'][d]:.0f}" for d in old if d in K['tab2'])
           + "; new radii " + ", ".join(f"{d}: {K['tab2'][d]:.0f}" for d in D0 if d not in old))
    KD = SP.kappa_at(SP.P1)
    ga, out = SP.route(K, KD)
    f = lambda k: out[k][1]
    t1, t5, w5 = f((1.0, 0.1, 'twisted')), f((1.0, 0.5, 'twisted')), f((29*math.sqrt(3), 0.5, 'twisted'))
    good = all(o for o, _ in out.values())
    lim = (32.35, 35.75) if chord else (32.9, 36.3)
    report(good and t5['lb'] < lim[0] and t1['lb'] < lim[0] and w5['lb'] < lim[1],
           ("#169's route with the real-jet table and C_A 1440.4: " if chord else "#169's route with the real-jet table: ") + "; ".join(
           f"p <= {pf:.1f} eta, Case B cap {cb}: 10^{f((pf, cb, 'flat'))['lb']:.2f} flat / 10^{f((pf, cb, 'twisted'))['lb']:.2f} twisted "
           f"(Case A kept {f((pf, cb, 'twisted'))['kA']:.3f} at d0 {f((pf, cb, 'twisted'))['d0']}, Case B {f((pf, cb, 'twisted'))['dBB']:.3f}, "
           f"theta {f((pf, cb, 'twisted'))['th']:.0e}, eps1 {f((pf, cb, 'twisted'))['e1']:.0f} eta, C_bad {f((pf, cb, 'twisted'))['C']:.2f})"
           for pf in (1.0, 29*math.sqrt(3)) for cb in (0.01, 0.1, 0.5)) + ". #169: 10^33.41 at p <= eta")
    return K

def main():
    t0 = time.time(); rng = np.random.default_rng(20261216)
    lw = check_centre()
    check_facts(rng)
    check_domination(lw, rng)
    K = check_route()
    check_route(K, chord=True)
    print(f"{'ALL PASS' if not FAIL else str(len(FAIL)) + ' FAIL'} ({time.time() - t0:.0f} s)")
    sys.exit(1 if FAIL else 0)

if __name__ == "__main__":
    main()
