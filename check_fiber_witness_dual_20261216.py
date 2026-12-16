"""Checker for Fiber-Witness-Dual-2026-12-16.md: a sharper bad-block action cost from dual witnesses on box sets.
1. Geometry on 8^4: the box set S(Y) (plaquettes with all corners in Y + [0,1]^3 x [0,3] in some direction) has 168
   plaquettes, contains #93's 62 swap plaquettes N(Y), and each plaquette lies in at most 5 blocks' sets.
2. Linear witnesses (scalar flat curl, pivots solved; exact rational certificate in 3): with #159's free set (block coordinates only) the LP gives 3.0;
   with every coordinate of #159's kept set free the link is unbounded (a near-gauge direction through the pivots);
   with every coordinate of S free the best l1 witness is K = 4.5. Joint LP: witnesses y^l (l1 <= Kcap) and weights
   z >= |y^l| minimizing the class sum M; 2 Kcap M = 6.40 at Kcap = 5.0 (#93's cost constant 576).
3. Pivot multipliers kappa (exact identity v_l = sum y_p curl_p + sum kappa_e G_e) and the remainder constant
   Gamma_l = 12 |y^l|_1 + sum_e |kappa_e| (1/16) sum_r n_r (n_r + 1) <= 106.
4. Nonlinear lemma (exact quaternions, pivots from the block-spin constraint at a block spin V0): around random
   backgrounds of size up to 0.03, |vec U_l - vec U*_l| <= sum_p |y_p| |vec U_p - vec U*_p| + d T Gamma_l, and the
   box-link chord over the largest S-plaquette deviation is <= 12.
5. Sanity floor: exact single-coordinate minimal action gives cost constant >= 2 max (H^-1)_ll = 2.06 < 6.40.
6. Background size: Newton minimizer at a random coarse field (4^4 blocks), max link chord vs 5 omega + 4 |V0 - 1|.
7. Costs: Case B (all S plaquettes within eps1) and Case A, the negative Bregman terms (#159's constants with the new
   cost), eps1 and eta self-consistent, the one-step route rerun (#155's twisted choice), Lemma H' (direct grad H bound)
   and #159's Lemma G share.
Run: python3 check_fiber_witness_dual_20261216.py   (numpy/scipy, about 6 minutes; 10 lines)."""
import sys, os, math, time, itertools
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla
from scipy.optimize import linprog
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_fiber_background_large_field_20261216 as BL
import check_fiber_background_bregman_20261216 as BR
FAIL = []
def report(ok, msg):
    print(("PASS " if ok else "FAIL ") + msg); sys.stdout.flush()
    if not ok: FAIL.append(msg)
THETA = 1e-4
KCAP = 5.0

# ---------------- 1. geometry ----------------
L = 8; s = BL.RS(L); A = s.A.tocsr(); Pm = s.Pm.tocsr()
sid = {x: i for i, x in enumerate(s.sites)}
def lid(x, m): return 4*sid[tuple(c % L for c in x)] + m
add = s.add
def comb(Y, r):
    out, x = [], Y
    for i in range(4):
        if r[i]: out.append((x, i)); x = add(x, i)
    return out
def walk(x, dirs):
    st = []
    for d in dirs: st.append((x, d)); x = add(x, d)
    return st
def swaps(x, Adirs, Bdirs):
    """#93: the plaquettes used to bubble-sort the direction word Adirs into Bdirs, starting at x"""
    Aw = list(Adirs); out = []
    for target in range(len(Bdirs)):
        j = target
        while Aw[j] != Bdirs[target]: j += 1
        while j > target:
            pre = walk(x, Aw[:j - 1]); c = add(pre[-1][0], pre[-1][1]) if pre else x
            a, b = Aw[j - 1], Aw[j]
            if a != b: out.append((tuple(c), min(a, b), max(a, b)))
            Aw[j - 1], Aw[j] = Aw[j], Aw[j - 1]; j -= 1
    assert Aw == list(Bdirs)
    return out
Y = (0, 0, 0, 0)
def dirs(r): return [i for i in range(4) if r[i]]
N93 = set()
for r in itertools.product(range(2), repeat=4):
    for i in range(4):
        if r[i] == 0: N93 |= set(swaps(Y, dirs(r) + [i], dirs(tuple(r[k] + (k == i) for k in range(4)))))
        elif r != tuple(int(k == i) for k in range(4)):
            rm = tuple(r[k] - (k == i) for k in range(4)); N93 |= set(swaps(Y, dirs(r) + [i], [i, i] + dirs(rm)))
    for m in range(4): N93 |= set(swaps(Y, dirs(r) + [m, m], [m, m] + dirs(r)))
pidx = {(tuple(x), m, nu): q for q, (x, m, nu) in enumerate(s.prow)}
N93i = sorted(pidx[(tuple(c % L for c in x), m, nu)] for (x, m, nu) in N93)
def corners(q):
    x, m, nu = s.prow[q]
    return [tuple(((c + 4) % 8) - 4 for c in cc) for cc in (x, add(x, m), add(x, nu), add(add(x, m), nu))]
def inbox(c, i): return all(0 <= c[k] <= (3 if k == i else 1) for k in range(4))
S = np.array([q for q in range(len(s.prow)) if any(all(inbox(c, i) for c in corners(q)) for i in range(4))])
def overlap(Sidx):
    cl = {}
    for q in Sidx:
        x, m, nu = s.prow[q]; key = (tuple(c % 2 for c in x), m, nu); cl[key] = cl.get(key, 0) + 1
    return max(cl.values()), cl
ovS, _ = overlap(S); ov93, _ = overlap(N93i)
report(len(N93i) == 62 and set(N93i) <= set(S.tolist()) and len(S) == 168 and ov93 == 2 and ovS == 5,
       f"geometry on 8^4: box set S(Y) has {len(S)} plaquettes; #93's swap set N(Y) rebuilt ({len(N93i)} plaquettes, overlap {ov93}) "
       f"lies inside S; a plaquette lies in at most {ovS} blocks' box sets")

# ---------------- 2. linear witnesses ----------------
blk = lambda x: tuple(c//2 for c in x)
fb = np.array([blk(s.sites[l//4]) for l in s.fiber]); ycols = np.where(np.all(fb == 0, 1))[0]
links = [s.fiber[c] for c in ycols] + [lid(add(Y, m), m) for m in range(4)]
def link_lp(rows, freecols, l):
    JP = A[rows][:, freecols].toarray(); JL = Pm[l][:, freecols].toarray().ravel()
    best = 0.0
    for sg in (1, -1):
        res = linprog(-sg*JL, A_ub=np.vstack([JP, -JP]), b_ub=np.ones(2*len(JP)), bounds=(None, None), method='highs')
        if res.status == 3: return math.inf
        best = max(best, -res.fun)
    return best
P1 = np.unique(A[:, ycols].tocoo().row)
k159 = max(link_lp(P1, ycols, l) for l in links)
P1free = np.unique(A[P1].tocoo().col); kp1 = [link_lp(P1, P1free, l) for l in links]; k_p1 = max(kp1); n_unb = sum(v == math.inf for v in kp1)
free = np.union1d(np.unique(A[S].tocoo().col), ycols)
assert set(Pm[links].tocoo().col.tolist()) <= set(free.tolist())   # the links depend only on free coordinates
JP = A[S][:, free].toarray(); JL = Pm[links][:, free].toarray()
nS, nf, nl = len(S), len(free), len(links)
cls = {}
for j, q in enumerate(S):
    x, m, nu = s.prow[q]; cls.setdefault((tuple(c % 2 for c in x), m, nu), []).append(j)
def joint(Kcap):
    """witnesses y^l with |y^l|_1 <= Kcap, y^l JP = JL_l; weights z_j >= |y^l_j|; minimize M = max_class sum z"""
    nv = 2*nl*nS + nS + 1
    Aeq = sp.lil_matrix((nl*nf, nv)); beq = np.zeros(nl*nf)
    Aub = sp.lil_matrix((nl + nl*nS + len(cls), nv)); bub = np.zeros(Aub.shape[0]); JPT = sp.csr_matrix(JP.T); r = 0
    for i in range(nl):
        o = i*nS
        Aeq[i*nf:(i + 1)*nf, o:o + nS] = JPT; Aeq[i*nf:(i + 1)*nf, nl*nS + o:nl*nS + o + nS] = -JPT; beq[i*nf:(i + 1)*nf] = JL[i]
        Aub[r, o:o + nS] = 1; Aub[r, nl*nS + o:nl*nS + o + nS] = 1; bub[r] = Kcap; r += 1
    for i in range(nl):
        o = i*nS
        for j in range(nS): Aub[r, o + j] = 1; Aub[r, nl*nS + o + j] = 1; Aub[r, 2*nl*nS + j] = -1; r += 1
    for c, js in cls.items():
        for j in js: Aub[r, 2*nl*nS + j] = 1
        Aub[r, -1] = -1; r += 1
    cst = np.zeros(nv); cst[-1] = 1
    res = linprog(cst, A_ub=Aub.tocsr(), b_ub=bub, A_eq=Aeq.tocsr(), b_eq=beq, bounds=(0, None), method='highs')
    if res.status != 0: return res.status, None, None
    y = (res.x[:nl*nS] - res.x[nl*nS:2*nl*nS]).reshape(nl, nS)
    return 0, res.fun, y
st_lo, _, _ = joint(4.49); st_hi, _, _ = joint(4.5)
_, Mv, y = joint(KCAP)
z = np.abs(y).max(0); Mchk = max(z[js].sum() for js in cls.values())
resid = np.abs(y @ JP - JL).max(); K1 = np.abs(y).sum(1).max()
report(abs(k159 - 3.0) < 1e-6 and k_p1 == math.inf and st_lo == 2 and st_hi == 0 and resid < 1e-12 and Mchk <= Mv + 1e-9,
       f"witness LPs: #159's free set (block coordinates only) gives {k159:.3f}; all {len(P1free)} coordinates of #159's kept set "
       f"({len(P1)} plaquettes) free: {n_unb} of the {nl} links unbounded (a near-gauge direction through the pivots); all {nf} coordinates of S free: best l1 witness 4.5 (infeasible at 4.49); "
       f"joint LP at Kcap {KCAP}: class sum M = {Mv:.5f}, 2 K M = {2*K1*Mv:.4f} (#93: 576), witness residual {resid:.0e}")
CW = 2*K1*Mv

# ---------------- 3. pivot multipliers and Gamma ----------------
nlinks = 4*len(s.sites)
Jl = sp.lil_matrix((len(s.prow), nlinks))
for q, (x, m, nu) in enumerate(s.prow):
    Jl[q, lid(x, m)] += 1; Jl[q, lid(add(x, m), nu)] += 1; Jl[q, lid(add(x, nu), m)] -= 1; Jl[q, lid(x, nu)] -= 1
Jl = Jl.tocsr()
paths = {}
for m in range(4):
    acc = {}; plist = []
    for r in itertools.product(range(2), repeat=4):
        x = tuple(Y[i] + r[i] for i in range(4)); Y2 = add(Y, m, 2)
        path = [(lid(*st), 1) for st in comb(Y, r)] + [(lid(x, m), 1), (lid(add(x, m), m), 1)] + [(lid(*st), -1) for st in reversed(comb(Y2, r))]
        plist.append(path)
        for l, sg in path: acc[l] = acc.get(l, 0) + sg/16
    paths[m] = (acc, plist)
tree = set(range(nlinks)) - set(s.fiber) - set(s.piv)
def kappa(l, yl):
    R = np.zeros(nlinks); R[l] += 1; R -= Jl[S].T @ yl; kap = {}
    for m in range(4):
        acc, _ = paths[m]; p = lid(add(Y, m), m); kap[m] = R[p]/acc[p]
        for ll, w in acc.items(): R[ll] -= kap[m]*w
    for t in tree: R[t] = 0
    return kap, np.abs(R).sum()
KAP, G, kres = [], [], 0.0
for i, l in enumerate(links):
    kap, res = kappa(l, y[i]); KAP.append(kap); kres = max(kres, res)
    G.append(np.abs(y[i]).sum()*12 + sum(abs(kap[m])*sum((len(pa) + 1)*len(pa) for pa in paths[m][1])/16 for m in range(4)))
G = np.array(G); kmax = max(max(abs(v) for v in k.values()) for k in KAP); ksum = max(sum(abs(v) for v in k.values()) for k in KAP)
report(kres < 1e-12 and G.max() <= 106 + 1e-9,
       f"pivot multipliers: identity v_l = sum_S y_p curl_p(v) + sum_e kappa_e G_e(v) exact to {kres:.0e} (tree links gauge-fixed); "
       f"max |kappa| {kmax:.3f}, max sum_e |kappa_e| {ksum:.3f}; path lengths {sorted({len(pa) for m in range(4) for pa in paths[m][1]})}; "
       f"Gamma_l <= {G.max():.1f}")
GMAX = G.max()

# exact rational certificate for the witnesses (the LP output rounded to fractions, then everything checked exactly)
from fractions import Fraction as Fr
JPq = [[Fr(v).limit_denominator(1000) for v in row] for row in JP]; JLq = [[Fr(v).limit_denominator(1000) for v in row] for row in JL]
mat_exact = all(float(JPq[i][j]) == JP[i][j] for i in range(nS) for j in range(nf)) and all(float(JLq[i][j]) == JL[i][j] for i in range(nl) for j in range(nf))
yq = [[Fr(v).limit_denominator(10**5) for v in row] for row in y]
JPcols = [[(k, JPq[k][j]) for k in range(nS) if JPq[k][j]] for j in range(nf)]
ident = all(sum(yq[i][k]*c for k, c in JPcols[j]) == JLq[i][j] for i in range(nl) for j in range(nf))
Kq = max(sum(abs(v) for v in row) for row in yq)
zq = [max(abs(yq[i][k]) for i in range(nl)) for k in range(nS)]
Mq = max(sum(zq[j] for j in js) for js in cls.values())
Jrows = {}
for q in S:
    x, m, nu = s.prow[q]; Jrows[q] = [(lid(x, m), 1), (lid(add(x, m), nu), 1), (lid(add(x, nu), m), -1), (lid(x, nu), -1)]
accq = {m: {} for m in range(4)}
for m in range(4):
    for pa in paths[m][1]:
        for l, sg in pa: accq[m][l] = accq[m].get(l, Fr(0)) + Fr(sg, 16)
Gq, kq_ok = [], True
for i, l in enumerate(links):
    R = {l: Fr(1)}
    for k, q in enumerate(S):
        if yq[i][k]:
            for ll, sg in Jrows[q]: R[ll] = R.get(ll, Fr(0)) - yq[i][k]*sg
    kap = {}
    for m in range(4):
        p = lid(add(Y, m), m); kap[m] = R.get(p, Fr(0))/accq[m][p]
        for ll, w in accq[m].items(): R[ll] = R.get(ll, Fr(0)) - kap[m]*w
    kq_ok &= all(v == 0 for ll, v in R.items() if ll not in tree)
    Gq.append(12*sum(abs(v) for v in yq[i]) + sum(abs(kap[m])*Fr(sum((len(pa) + 1)*len(pa) for pa in paths[m][1]), 16) for m in range(4)))
Gqm = max(Gq)
report(mat_exact and ident and kq_ok and 2*Kq*Mq <= Fr(6399, 1000) and Gqm <= 106,
       f"exact rational certificate: curl and link maps have entries in (1/2)Z (exactly representable), witnesses rounded to "
       f"fractions (denominators up to {max(v.denominator for row in yq for v in row)}) satisfy y A = P exactly; |y|_1 <= {Kq}, "
       f"class sum M = {Mq}, so 2KM = {2*Kq*Mq} = {float(2*Kq*Mq):.6f}; pivot multipliers exact, tree remainder exactly 0, Gamma <= {Gqm} = {float(Gqm):.2f}")
CW = float(2*Kq*Mq)

# ---------------- 4. nonlinear lemma ----------------
def qm(a, b):
    return np.concatenate([[a[0]*b[0] - a[1:] @ b[1:]], a[0]*b[1:] + b[0]*a[1:] + np.cross(a[1:], b[1:])])
def cj(q): return np.concatenate([[q[0]], -q[1:]])
def qexp(a):
    n = np.linalg.norm(a); return np.concatenate([[np.cos(n)], (np.sin(n)/n if n > 0 else 1.0)*a])
ONE = np.array([1., 0, 0, 0])
piv = {m: lid(add(Y, m), m) for m in range(4)}; fibset = set(s.fiber)
boxlinks = set()
for q in S:
    x, m, nu = s.prow[q]; boxlinks |= {lid(x, m), lid(add(x, m), nu), lid(add(x, nu), m), lid(x, nu)}
for m in range(4):
    for pa in paths[m][1]: boxlinks |= {l for l, _ in pa}
other_piv = (boxlinks & set(s.piv)) - set(piv.values())
def pathprod(U, pa):
    h = ONE
    for l, sg in pa: h = qm(h, U[l] if sg > 0 else cj(U[l]))
    return h
def fix_pivots(U, V0):
    for m in range(4):
        a = sum(pathprod(U, pa) for pa in paths[m][1] if piv[m] not in [l for l, _ in pa])
        ap = qm(cj(V0[m]), a); va = ap[1:]
        Q = np.concatenate([[math.sqrt(4 - va @ va)/2], -va/2])
        U[piv[m]] = qm(cj(U[lid(Y, m)]), qm(V0[m], Q))
    return U
def plaq(U, q):
    x, m, nu = s.prow[q]
    return qm(qm(U[lid(x, m)], U[lid(add(x, m), nu)]), qm(cj(U[lid(add(x, nu), m)]), cj(U[lid(x, nu)])))
rng = np.random.default_rng(7)
def qe(sc): return qexp(sc*rng.normal(size=3)/math.sqrt(3))
worst = wchord = cres = 0.0; ncfg = 0
for mu in (0.0, 1e-9, 1e-5, 1e-3, 3e-2):
    for sc in np.logspace(-9, -1.5, 7):
        for mode in (0, 1, 2):
            for t in range(2):
                V0 = [qe(mu) for m in range(4)]
                Ub = fix_pivots({l: (qe(mu) if l in fibset else ONE) for l in boxlinks}, V0)
                U = dict(Ub)
                for l in boxlinks:
                    if l in fibset and (mode == 0 or (mode == 1 and blk(s.sites[l//4]) == Y)): U[l] = qm(Ub[l], qe(sc))
                if mode == 2:
                    l = s.fiber[rng.choice(ycols)]; U[l] = qm(Ub[l], qe(sc))
                U = fix_pivots(U, V0)
                for m in range(4):
                    for W in (U, Ub):
                        cres = max(cres, np.linalg.norm(qm(cj(V0[m]), sum(pathprod(W, pa) for pa in paths[m][1]))[1:]))
                dvec = np.array([np.linalg.norm(plaq(U, q)[1:] - plaq(Ub, q)[1:]) for q in S])
                dch = np.array([np.linalg.norm(plaq(U, q) - plaq(Ub, q)) for q in S])
                d = max(np.linalg.norm(U[l] - Ub[l]) for l in boxlinks)
                T = max([np.linalg.norm(W[l] - ONE) for l in boxlinks for W in (U, Ub)] + [np.linalg.norm(v - ONE) for v in V0])
                for i, l in enumerate(links):
                    b = np.abs(y[i]) @ dvec + d*T*G[i]
                    if b > 0: worst = max(worst, np.linalg.norm(U[l][1:] - Ub[l][1:])/b)
                if dch.max() > 0: wchord = max(wchord, d/dch.max())
                ncfg += 1
report(not other_piv and cres < 1e-12 and worst <= 1 and wchord <= 12,
       f"nonlinear lemma, exact quaternions, {ncfg} configurations (backgrounds up to 0.03 with a random block spin V0, "
       f"moves 1e-9..0.03 of all box fiber links / the block's / one link): block-spin constraint to {cres:.0e}; "
       f"max |vec U_l - vec U*_l| / (sum |y_p| |vec dU_p| + d T Gamma_l) = {worst:.8f} <= 1; box-link chord over the largest "
       f"S-plaquette chord <= {wchord:.2f} (proved 12); no other block's pivot lies in the box")

# ---------------- 5. sanity floor ----------------
Hs = (A.T @ A).tocsc(); lu = sla.splu(Hs); dd = []
for c in ycols:
    e = np.zeros(Hs.shape[0]); e[c] = 1; dd.append(lu.solve(e)[c])
dd = np.array(dd)
report(2*dd.max() <= CW, f"sanity floor: single-coordinate minimal action, (H^-1)_ll in [{dd.min():.3f}, {dd.max():.3f}] over the "
       f"block's {len(ycols)} fiber coordinates, so no witness bound can beat 2 max (H^-1)_ll = {2*dd.max():.2f}; ours {CW:.2f}")
del lu, Hs

# ---------------- 6. background size ----------------
import check_fiber_background_minimizer_20261216 as M
import check_flat_harmonic_parity_20261213 as F
v = M.Vec(4); H4, _ = F.build(4, 0.0, sparse_out=True); lu4 = sla.splu(H4.tocsc()); rat = 0.0
for t in (1e-4,):
    X = t*np.random.default_rng(1).uniform(-1, 1, (len(v.edges), 3)); a = np.zeros((v.nf, 3)); g = v.grad(a, X)
    for _ in range(4): a = a - lu4.solve(g).reshape(-1, 3); g = v.grad(a, X)
    U4 = v.links(a[None].astype(complex), X[None])[0].real; q4 = BR.quats(v, U4[None])[0].real
    om4 = np.sqrt(((q4 - ONE)**2).sum(1)).max(); mu4 = np.sqrt(((U4 - ONE)**2).sum(1)).max(); x4 = math.sqrt(3)*np.abs(X).max()
    rat = max(rat, mu4/(5*om4 + 4*x4))
report(rat <= 1, f"background size (Newton minimizer, 4^4 blocks, coarse field 1e-4): max link chord {mu4:.2e} vs plaquette size "
       f"{om4:.2e}: ratio to 5 omega + 4 |V0 - 1| is {rat:.3f}")

# ---------------- 7. costs and route ----------------
def delta_neg(C, K, om, d0s):
    """#159's negative Bregman terms over a bad block's cost delta^2/C (Lie units): corridor + best kept split"""
    corr = C*0.5*om*K['c20']*BR.NC_96; best = None
    for d0, c2 in d0s.items():
        tay = C*0.5*om*c2*(2*K['nB'] + K['nout'])*(1/(1 - d0**2/24))**2
        lin = (576*om*K['nlk']*math.pi/2 + C*om*K['c1']*(K['nB'] + K['nout']*1e-11/d0))/d0 if d0 > 1e-6 else math.inf
        kept = tay if lin == math.inf else max(tay, lin)
        if best is None or kept < best[0]: best = (kept, d0, tay, lin)
    return corr, best
base = BR.route(1.0)
out = None
for xi in sorted(BR.OMEGA):
    om = BR.OMEGA[xi]; K = BR.check_constants(xi, BR.USTAR[xi])
    mu = (5*om + ksum*math.sqrt(3)*xi)/(1 - 7.4e-4)
    CA = 1440*1.0002*math.pi**2/4                       # Case A: delta_ch^2/1440, overlap 5, Lie
    cA, kA = delta_neg(CA, K, om, K['tab']); dA = cA + kA[0]
    eta = 1e-12; f = None
    for it in range(30):
        e1 = (-1272*mu + math.sqrt((1272*mu)**2 + 4*12.0001*1272*THETA*eta))/(2*12.0001*1272)   # 12.0001 e1 T Gamma = theta eta
        T = mu + 12.0001*e1
        CB0 = CW*(1 + 1e-6)/(math.cos(T) - THETA)**2
        cB, kB = delta_neg(CB0, K, om, {12.0001*e1: K['c20']*1.0001})
        dBB = cB + kB[0]; CB = CB0/(1 - dBB)
        r = BR.route(CB/BR.C_BAD); eta_new = r[2]/math.sqrt(10**r[1])
        if abs(eta_new - eta) < 1e-6*eta: break
        eta = eta_new
    netA = (1 - dA)*e1**2/10
    out = (xi, om, mu, dA, e1, T, CB, dBB, r, eta, netA)
    if 10*eta <= xi: break
xi, om, mu, dA, e1, T, CB, dBB, r, eta, netA = out
report(dA < 1 and netA >= eta**2/CB and 10*eta <= xi and dBB < 0.01,
       f"costs at |x| <= {xi:.1e} (omega {om:.2e}, background links <= {mu:.2e}): Case B threshold eps1 = {e1/eta:.1f} eta, "
       f"cost >= delta^2 (cos T - theta)^2 / {CW:.3f}, negative Bregman share {dBB:.2e}, so C_bad = {CB:.3f} (Lie; #159: 1421 x 1.482); "
       f"Case A negative share {dA:.3f}, net cost >= {netA/eta**2:.0f} eta^2 > eta^2/{CB:.2f}")
# The coarse radius condition 10 rho_c/sqrt(beta) <= xi binds the flat (untwisted seam) route too, with its own rho_c
# (correction: the first version reported the flat route's 10^38.81, where 10 eta = 2.5e-12 > 1.8e-12).
import check_fiber_multistep_interface_20261216 as MI_
_b = MI_.S.C_bad; MI_.S.C_bad = _b*CB/BR.C_BAD; rcf = MI_.route_dt(0.04, 0.0, 0.0345)[0]['rc']; MI_.S.C_bad = _b
lf = max(r[0], 2*math.log10(10*rcf/xi))
report(r[1] < base[1] and 10*eta <= xi and 10*rcf/math.sqrt(10**lf) <= xi*(1 + 1e-9),
       f"one step: 10^{lf:.2f} flat / 10^{r[1]:.2f} twisted (flat route alone 10^{r[0]:.2f}, raised to meet the coarse radius; "
       f"#159: 10^41.34 / 10^41.64; base 10^{base[0]:.2f} / 10^{base[1]:.2f}); eta {eta:.2e}, needed coarse radius {10*eta:.2e} <= {xi:.1e}")
# Lemma H': direct bound on |grad H(u*)| (replaces #159's Cauchy sketch). H = sum_links -2 log(sin s/s) + sum_edges
# (-3 log x + 1/2 log D) (#92's Haar weight and pivot weight x^3/(4 sqrt D)). Non-pivot paths carry at most 2 fiber links
# (the rest are axial-tree links = 1), and every fiber link lies on at most 2 non-pivot paths over all edges.
fibset_ = set(s.fiber); occ = {}; maxf = 0
for m in range(4):
    for pa in paths[m][1]:
        ls = [l for l, _ in pa]
        if piv[m] in ls: continue
        fl = [l for l in ls if l in fibset_]; maxf = max(maxf, len(fl))
        for l in fl:
            key = (tuple(c % 2 for c in s.sites[l//4]), l % 4); occ[key] = occ.get(key, 0) + 1
Nocc = max(occ.values())
ust = max(BR.USTAR.values()); Tf = math.sqrt(3)*ust; ev = math.sqrt(3)*max(BR.OMEGA)     # fiber link angle, |V0 - 1|
c1 = 2*Tf + ev; wmax = 14*c1; a0min = 14*(1 - c1**2/2); Dmin = 4 - wmax**2; xmin = a0min + math.sqrt(Dmin)
haar = 2*(Tf/3 + Tf**3/45)*1.001                                     # 2 |1/s - cot s| <= 2 (s/3 + s^3/45 + ...)
edge = Nocc*((3/xmin)*(Tf + ev) + wmax*(3/(xmin*math.sqrt(Dmin)) + 1/Dmin))
gradH_proved = haar + edge
report(maxf <= 2 and Nocc == 2 and gradH_proved <= 1e3,
       f"Lemma H' (direct, replaces #159's sketch): fiber links per non-pivot path <= {maxf}, paths per fiber link over all "
       f"edges <= {Nocc}; at |u*|_inf <= {ust:.1e}, |V0 - 1| <= {ev:.1e}: |grad H(u*)| <= Haar {haar:.1e} + pivot weights "
       f"{edge:.1e} = {gradH_proved:.1e} per link (#159 needed 1e3)")
# #159's Lemma G share (corridor gradient of the rest integral) with the new cost and threshold, flat/twisted RW1 (#151/#152)
lam = 0.1047 - 0.0063; half = 0.5*K['c3']/lam; gradH = gradH_proved; sqb = math.sqrt(10**r[1])
nsum = 1.0 + sum(((2*dd_ + 1)**4 - (2*dd_ - 1)**4)*math.exp(-0.07*dd_) for dd_ in range(1, 40000))
kapD = 135*nsum*155.9; ga = gradH + 176*kapD*(gradH + half) + half
shareG = CB*BR.NC_96*math.sqrt(3)*ga/sqb/r[2]
report(shareG < 0.01, f"#159's Lemma G share at the new cost and threshold: {shareG:.1e} (#159: 2.2e-3), with Lemma H' in place of the 1e3 sketch")
print(f"{'ALL PASS' if not FAIL else 'FAILURES: ' + str(len(FAIL))}")
