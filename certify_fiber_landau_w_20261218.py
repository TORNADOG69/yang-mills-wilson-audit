"""Certificate for the Landau supersolution W of Lemma GO (g) at every depth (Lemma WC, Dec 18).

Setting (Lemmas WS, EX, GX, GO).  At depth d the Landau transfer is m_l = (|g(k)|/|g(p_l)|) ||XL_l||, p_l = (k + 2 pi l)/2,
l in {0,1}^4, with XL_l = P_l Lam_l O exactly:
    Lam_l = diag(abar_{l,i} D_{l,i} / S_i),   S_i = sum_l' |a_{l',i}|^2 D_{l',i},   D_{l,i} = hat Delta_{d,i}(p_l),
    O = I - ghat (R ghat)^* / (ghat^* R ghat),  R = diag(1/S_i),  ||O|| = |R ghat| / (ghat^* R ghat),
a_{l,i} = 2 e_i prod_nu e_nu, e_nu = (1 + exp(i p_nu))/2, and hat Delta_d the normalized diagonal Dirichlet sum.
Hence m_l <= M_l = (|g(k)|/|g(p_l)|) max_i (|a_{l,i}| D_{l,i}/S_i) ||O||.

Three configurations cover every depth:
  '0'  d = 0: D = hat Delta_0 = 1/|g(p)|^2 (exact);
  '1'  d = 1: D = hat Delta_1 (exact, 16 terms in closed form);
  'B'  d >= 2: D in the box [L16, hat Delta_1].  Upper end: hat Delta_d <= hat Delta_1 for d >= 1 (Lemma DR monotonicity, needs
       e_0 >= 0, certified below as hat Delta_0 >= hat Delta_1).  Lower end: L16 = the 16 nearest-image continuum terms of
       hat Delta_d (each finite-N term dominates its continuum term, the images are distinct mod N for N >= 4).  On the box the
       sup of the fac factor is exact (monotone in each D) and sup ||O|| over the R-box is the max over its 16 corners
       (||O||^2 = E_w[R^2]/E_w[R]^2 is, in each R_i, decreasing then increasing).
Claim: F_c = (W - sum_l M_l W(p_l))/|g(k)| >= TGT for c = 0, 1, B on {|k| >= R0} (interval branch and bound on the
fundamental domain 0 <= k_1 <= ... <= k_4 <= pi; F is invariant under sign flips and permutations), the small ball
|k| <= R0 by the explicit Taylor lemma in smallball() (F >= 0.70 there), and 0.95 <= W <= 300.1 on the torus (wbounds()).
Interval arithmetic: second-order interval jets of ivjet2_20261218.py (value, gradient, Hessian; outward rounding by one
relative ulp per operation), lower bound on a box = max(natural enclosure, first-order and second-order centred forms).
Each max over finitely many smooth pieces is replaced by the piece that is largest at the box centre plus [0, c], c an
enclosure of how far the other pieces can exceed it (class Tape); this is an upper bound, which is the safe side because
Phi decreases in every M_l (W(p) > 0).

Usage:
  python3 certify_fiber_landau_w_20261218.py run W NW OUTDIR   worker W of NW over the 262 chunks (resumable)
  python3 certify_fiber_landau_w_20261218.py aggregate OUTDIR  summarize a finished run
  python3 certify_fiber_landau_w_20261218.py aux               e_0 >= 0, the small ball, the two-sided W bounds
  python3 certify_fiber_landau_w_20261218.py sample FRAC SEED  branch and bound on a random fraction of the cells
"""
import numpy as np, itertools, sys, time, os
os.environ.setdefault('OMP_NUM_THREADS', '1')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ivjet2_20261218 import (J, add, sub, neg, cmul, cadd, addconst, mul, sq, recip, div, sqrt, pos, const, ssum, dn, up,
                             trigp, affine, sinc2q, sel, pick, rep, grp, gsum, parts, AB)

COEF = np.array([7.603, 0.0, 0.0, 2.2495, -14.6559, 0.0, 5.7639,              # A on PARTS (cos part, no |g|)
                 17.0876, -31.7662, 15.2384, -4.7566, 9.0299, 2.3534, -3.2414])  # B on PARTS (times |g|)
AL = parts(3)
WHAT = os.environ.get('LW_WHAT', 'phi') # 'phi': Phi = W - TW - TGT|g|;  'K1': K1T - ||O|| sum_l fac_l/ratio_l, 'XL': XLT - ||O|| sum_l fac_l (Lemma GO (f) constant K_1)
K1T = 3.5
XLT = 5.0
MHT = 40.0
TGT = 1.0   # target: W - T W >= TGT |g| (Phi = W - TW - TGT |g| >= 0)
LS = np.array(list(itertools.product(range(2), repeat=4)))
NS = LS; CORN = LS

DBG = {}   # debugging hook (last evaluation's intermediate jets)
class Tape:
    """Smooth majorants of the maxima.  A max over pieces x_j is replaced on each box by x_{j*} + [0, c] with j* the
    argmax at the box center and c >= sup_box max_j (x_j - x_{j*})^+ (first-order form around the center, or natural
    enclosure).  F decreases in every max (they all enter M_l = ratio fac ||O|| >= 0 against W(p_l) > 0), so the
    F built from the majorants is a smooth lower bound for F on the box.
    Passes: 'rec' at the center (choose j*), 'box' over the box (compute c), 'play' at the center (same j*, c)."""
    def __init__(s, r): s.mode = 'rec'; s.t = []; s.pos = 0; s.r = r
    def imax(s, xs):
        if s.mode == 'rec':
            mid = np.stack([(x.lo+x.hi)/2 for x in xs]); js = np.argmax(mid, 0)
            s.t.append([js, xs, None]); return pick(xs, js)
        e = s.t[s.pos]; s.pos += 1; js, xc = e[0], e[1]
        if s.mode == 'box':
            xj = pick(xs, js); xjc = pick(xc, js); c = np.zeros(len(js))
            for j, (x, x0) in enumerate(zip(xs, xc)):
                d = sub(x, xj); d0 = sub(x0, xjc)
                G = np.maximum(np.abs(d.glo), np.abs(d.ghi))
                with np.errstate(invalid='ignore'):
                    rr = s.r if len(G) == len(s.r) else np.repeat(s.r, len(G)//len(s.r), 0)
                    mv = up(d0.hi + up((G*rr).sum(1)))
                cj = np.minimum(np.where(np.isnan(mv), np.inf, mv), d.hi)
                c = np.where(js == j, c, np.maximum(c, cj))
            c = np.maximum(c, 0); e[2] = c
            return addconst(xj, 0., c)
        return addconst(pick(xs, js), 0., e[2])

def Qvar(s2, S):
    """||O||^2 - 1 = Var_w(R)/E_w(R)^2 = sum_{i<j} s2_i s2_j ((S_i - S_j) R_i R_j)^2 / (sum_k s2_k R_k)^2, R = 1/S,
    w = s2/sum s2 (the normalisation of w cancels); written so that ||O||^2 = 1 + Q with Q small (no cancellation)"""
    R = [recip(pos(x)) for x in S]; E = ssum([mul(s2[k], R[k]) for k in range(4)])
    num = ssum([mul(mul(s2[i], s2[j]), sq(mul(sub(S[i], S[j]), mul(R[i], R[j])))) for i in range(4) for j in range(i+1, 4)])
    return pos(div(num, sq(E)))

# ---------------- the transfer bound on a batch of boxes ----------------
def Fbox(kl, kh, tape, coef=COEF, configs=('0', '1', 'B')):
    N = len(kl); na = len(AL); ca, cb = coef[:na], coef[na:]
    one = const(1., N)
    # parent quantities
    T0 = [{n: trigp(kl, kh, i, float(n), 0.) for n in (1, 2, 3)} for i in range(4)]
    Ak, Bk = AB(T0, AL, ca, cb, N)
    s2 = [cmul(.5, cadd(1., cmul(-1., T0[i][1]))) for i in range(4)]      # sin^2(k_i/2)
    Ss = pos(ssum(s2)); gk = cmul(2., sqrt(Ss))
    Wk = add(Ak, mul(gk, Bk))
    w = [div(s2[i], Ss) for i in range(4)]                                # |ghat_i|^2
    # child quantities, rows b*16 + l
    Lm = np.tile(LS, (N, 1)); kl16 = np.repeat(kl, 16, 0); kh16 = np.repeat(kh, 16, 0)
    c2 = [trigp(kl16, kh16, i, .5, 0.) for i in range(4)]                 # cos(k/2)
    c4 = [trigp(kl16, kh16, i, .25, 0.) for i in range(4)]                # cos(k/4)
    s4 = [trigp(kl16, kh16, i, .25, -np.pi/2) for i in range(4)]          # sin(k/4)
    E = [pos(sel(Lm[:, i] == 0, c4[i], s4[i])) for i in range(4)]         # |e_nu| = cos(k/4) or sin(k/4)
    Pe = mul(mul(E[0], E[1]), mul(E[2], E[3]))
    absa = [cmul(2., mul(E[i], Pe)) for i in range(4)]
    a2 = [sq(x) for x in absa]
    sp2 = [sel(Lm[:, i] == 0, cmul(.5, cadd(1., cmul(-1., c2[i]))), cmul(.5, cadd(1., c2[i]))) for i in range(4)]  # sin^2(p/2)
    G = pos(cmul(4., ssum(sp2))); gp = sqrt(G)
    # W at the children: cos(n p) = cos(n k/2) or (-1)^n cos(n k/2)
    H = [{n: trigp(kl16, kh16, i, .5*n, 0.) for n in (1, 2, 3)} for i in range(4)]
    Tc = []
    for i in range(4):
        d = {}
        for n in (1, 2, 3):
            d[n] = H[i][n] if n % 2 == 0 else sel(Lm[:, i] == 0, H[i][n], neg(H[i][n]))
        Tc.append(d)
    Ap, Bp = AB(Tc, AL, ca, cb, 16*N); Wp = add(Ap, mul(gp, Bp))
    ratio = div(rep(gk), gp)                                              # |g(k)|/|g(p_l)|
    # hat Delta_1 at the children, closed form: u(0)=cos^2(p/4), u(1)=sin^2(p/4), v(0)=u(1), v(1)=u(0)
    need1 = ('1' in configs) or ('B' in configs)
    if need1:
        u0 = [sel(Lm[:, i] == 0, cmul(.5, cadd(1., c4[i])), cmul(.5, cadd(1., cmul(-1., s4[i])))) for i in range(4)]
        u1 = [sel(Lm[:, i] == 0, cmul(.5, cadd(1., cmul(-1., c4[i]))), cmul(.5, cadd(1., s4[i]))) for i in range(4)]
        u0 = [pos(x) for x in u0]; u1 = [pos(x) for x in u1]
        D1 = [None]*4
        for n in NS:
            U = [u0[i] if n[i] == 0 else u1[i] for i in range(4)]; V = [u1[i] if n[i] == 0 else u0[i] for i in range(4)]
            pr = mul(mul(mul(U[0], U[1]), mul(U[2], U[3])), recip(pos(cmul(16., ssum(V)))))
            for i in range(4):
                t = mul(pr, U[i]); D1[i] = t if D1[i] is None else add(D1[i], t)
    if 'B' in configs:   # L16 at the children
        sq4 = [sel(Lm[:, i] == 0, sinc2q(kl16, kh16, i),
                   div(sq(c4[i]), sq(affine(kl16, kh16, i, -.25, np.pi/2)))) for i in range(4)]
        sq4 = [pos(x) for x in sq4]
        S1 = [pos(sel(Lm[:, i] == 0, div(sq(s4[i]), sq(affine(kl16, kh16, i, -.25, np.pi))),
                      div(sq(c4[i]), sq(affine(kl16, kh16, i, .25, np.pi/2))))) for i in range(4)]
        Th0 = [sel(Lm[:, i] == 0, affine(kl16, kh16, i, .5, 0.), affine(kl16, kh16, i, -.5, np.pi)) for i in range(4)]
        Th1 = [sel(Lm[:, i] == 0, affine(kl16, kh16, i, -.5, 2*np.pi), affine(kl16, kh16, i, .5, np.pi)) for i in range(4)]
        th2_0 = [pos(sq(x)) for x in Th0]; th2_1 = [pos(sq(x)) for x in Th1]
        L16 = [None]*4
        for n in NS:
            S = [sq4[i] if n[i] == 0 else S1[i] for i in range(4)]
            T2 = pos(ssum([th2_0[i] if n[i] == 0 else th2_1[i] for i in range(4)]))
            pr = div(mul(mul(S[0], S[1]), mul(S[2], S[3])), T2)
            for i in range(4):
                t = mul(pr, S[i]); L16[i] = t if L16[i] is None else add(L16[i], t)
    out = {}
    for c in configs:
        if c in ('0', '1'):
            D = [recip(G)]*4 if c == '0' else D1
            X = [mul(a2[i], D[i]) for i in range(4)]; Sx = [gsum(X[i]) for i in range(4)]
            fac = tape.imax([div(mul(absa[i], D[i]), rep(Sx[i])) for i in range(4)])
            O = sqrt(cadd(1., Qvar(s2, Sx)))
        else:
            lo, hi = L16, D1
            Xlo = [mul(a2[i], lo[i]) for i in range(4)]; Xhi = [mul(a2[i], hi[i]) for i in range(4)]
            Slo = [gsum(Xlo[i]) for i in range(4)]; Shi = [gsum(Xhi[i]) for i in range(4)]
            fac = tape.imax([div(mul(absa[i], hi[i]), pos(add(Xhi[i], sub(rep(Slo[i]), Xlo[i])))) for i in range(4)])
            cs = [Qvar(s2, [Shi[i] if cn[i] == 0 else Slo[i] for i in range(4)]) for cn in CORN]
            O = sqrt(cadd(1., tape.imax(cs))); DBG['Bx'] = dict(Slo=Slo, Shi=Shi, cs=cs, L16=L16, D1=D1, fac=fac)
        M = mul(mul(ratio, fac), rep(O))
        Tw = gsum(mul(M, Wp))
        DBG[c] = dict(ratio=ratio, fac=fac, O=O, M=M, Tw=Tw, Wp=Wp)
        if WHAT == 'XL':   # ||XL_l|| <= fac_l ||O||, so sum_l ||XL_l|| <= ||O|| sum_l fac_l; certify XLT - that >= 0
            out[c] = cadd(XLT, neg(mul(gsum(fac), O)))
        elif WHAT == 'MH':   # M_H = sum_l ||H_l|| <= ||O|| (sum_l fac_l + 3 R sum_l fac_l |g(p_l)|) + R, R = sum_l |g(p_l)|^-1/(c|g(k)|)
            cc = gsum(recip(G)); Rk = div(gsum(recip(gp)), mul(cc, gk))
            out[c] = cadd(MHT, neg(add(mul(O, add(gsum(fac), mul(cmul(3., Rk), gsum(mul(fac, gp))))), Rk)))
        elif WHAT == 'K1':   # K_1 = sum_l |g(p_l)| ||XL_l|| / |g(k)| <= ||O|| sum_l fac_l / ratio_l; certify K1T - that >= 0
            out[c] = cadd(K1T, neg(mul(gsum(div(fac, ratio)), O)))
        else:
            out[c] = sub(sub(Wk, Tw), cmul(TGT, gk))
    return out, Wk

def _nan(x, v): return np.where(np.isnan(x), v, x)
def lower(kl, kh, coef=COEF, configs=('0', '1', 'B')):
    """lower bounds per config on the boxes: max of natural enclosure, first-order and second-order centered forms"""
    c = (kl + kh)/2; r = (kh - kl)/2; tp = Tape(r)
    with np.errstate(all='ignore'):
        Fbox(c, c, tp, coef, configs); tp.mode = 'box'; tp.pos = 0
        Fn, Wn = Fbox(kl, kh, tp, coef, configs); tp.mode = 'play'; tp.pos = 0
        Fc, _ = Fbox(c, c, tp, coef, configs)
    res = {}
    for k in configs:
        G = np.maximum(np.abs(Fn[k].glo), np.abs(Fn[k].ghi)); g0 = np.maximum(np.abs(Fc[k].glo), np.abs(Fc[k].ghi))
        H = np.maximum(np.abs(Fn[k].Hlo), np.abs(Fn[k].Hhi))
        with np.errstate(invalid='ignore'):
            mv1 = dn(Fc[k].lo - up((G*r).sum(1)))
            mv2 = dn(dn(Fc[k].lo - up((g0*r).sum(1))) - up(0.5*np.einsum('nij,ni,nj->n', H, r, r)))
        lb = np.maximum(np.maximum(_nan(Fn[k].lo, -np.inf), _nan(mv1, -np.inf)), _nan(mv2, -np.inf))
        res[k] = lb
        SCORE[k] = _nan(g0*r + 0.5*np.einsum('nij,ni,nj->ni', H, r, r), np.inf)   # per-direction loss (for splitting)
    return res, Wn
SCORE = {}

def Wbox(kl, kh, coef=COEF):
    N = len(kl); na = len(AL); ca, cb = coef[:na], coef[na:]
    T0 = [{n: trigp(kl, kh, i, float(n), 0.) for n in (1, 2, 3)} for i in range(4)]
    Ak, Bk = AB(T0, AL, ca, cb, N); s2 = [cmul(.5, cadd(1., cmul(-1., T0[i][1]))) for i in range(4)]
    gk = cmul(2., sqrt(pos(ssum(s2)))); return add(Ak, mul(gk, Bk))

# ---------------- branch and bound driver (resumable, chunked) ----------------
R0 = 0.2          # |k| <= R0 is the small ball (smallball())
H0 = np.pi/32     # initial cells
MINH = np.pi/2048 # give up below this cell size (reported as failure)
def cells():
    idx = np.array(list(itertools.combinations_with_replacement(range(int(round(np.pi/H0))), 4)), float)
    return idx*H0
def far_norm(kl, kh): return np.linalg.norm(np.maximum(np.abs(kl), np.abs(kh)), axis=1)
def bb(kl, kh, cfg, batch=400):
    """certify Phi_cfg >= 0 on the boxes (outside the small ball); returns (min lb over leaves, #evals, failures)"""
    todo = [(kl, kh)]; nev = 0; mn = np.inf; fails = []
    while todo:
        a, b = todo.pop()
        keep = far_norm(a, b) > R0; a, b = a[keep], b[keep]
        for s0 in range(0, len(a), batch):
            x, y = a[s0:s0+batch], b[s0:s0+batch]
            lb = lower(x, y, configs=(cfg,))[0][cfg]; nev += len(x)
            ok = lb >= 0
            if ok.any(): mn = min(mn, lb[ok].min())
            x, y = x[~ok], y[~ok]
            if not len(x): continue
            small = (y - x).max(1) <= MINH
            if small.any(): fails.append(np.hstack([x[small], y[small]])); x, y = x[~small], y[~small]
            if not len(x): continue
            sc = SCORE[cfg][~ok]
            if small.any(): sc = sc[~small]
            fin = np.isfinite(sc).all(1)
            dsel = np.argmax(np.where(fin[:, None], sc, 0) + np.where(fin[:, None], 1e-9, 1.)*(y - x), 1)   # largest loss term, else widest
            m = (x + y)/2; e = np.eye(4, dtype=bool)[dsel]
            cl = np.concatenate([x, np.where(e, m, x)]); chh = np.concatenate([np.where(e, m, y), y])
            keep = np.all(cl[:, :-1] <= chh[:, 1:], 1)    # stay in the sorted domain k_1 <= ... <= k_4
            todo.append((cl[keep], chh[keep]))
    return mn, nev, (np.vstack(fails) if fails else np.zeros((0, 8)))

def run(worker=0, nworkers=1, chunk=200, outdir='landau_w_out'):
    os.makedirs(outdir, exist_ok=True)
    C = cells(); kl = C; kh = C + H0
    keep = far_norm(kl, kh) > R0; kl, kh = kl[keep], kh[keep]
    nch = (len(kl) + chunk - 1)//chunk
    for ci in range(worker, nch, nworkers):
        fn = os.path.join(outdir, 'chunk%05d.npz' % ci)
        if os.path.exists(fn): continue
        a, b = kl[ci*chunk:(ci+1)*chunk], kh[ci*chunk:(ci+1)*chunk]; t = time.time(); res = {}
        for cfg in ('0', '1', 'B'):
            res[cfg] = bb(a, b, cfg)
        np.savez(fn + '.tmp.npz', **{c + '_min': res[c][0] for c in res}, **{c + '_nev': res[c][1] for c in res},
                 **{c + '_fail': res[c][2] for c in res}, secs=time.time() - t)
        os.replace(fn + '.tmp.npz', fn)
        print(ci, nch, {c: (round(float(res[c][0]), 4), res[c][1], len(res[c][2])) for c in res}, round(time.time()-t, 1), flush=True)


# ---------------- monotonicity input: hat Delta_0 >= hat Delta_1 (e_0 >= 0 in Lemma DR) ----------------
def e0phi(kl, kh, i):
    """Psi_i(p) = 1 - |g(p)|^2 hat Delta_{1,i}(p)  (>= 0 iff hat Delta_0 >= hat Delta_{1,i}); p in [0, pi]^4"""
    c4 = [trigp(kl, kh, j, .25, 0.) for j in range(4)]
    u0 = [pos(cmul(.5, cadd(1., trigp(kl, kh, j, .5, 0.)))) for j in range(4)]     # cos^2(p/4)
    u1 = [pos(cmul(.5, cadd(1., cmul(-1., trigp(kl, kh, j, .5, 0.))))) for j in range(4)]   # sin^2(p/4)
    g2 = cmul(4., ssum([cmul(.5, cadd(1., cmul(-1., trigp(kl, kh, j, 1., 0.)))) for j in range(4)]))
    D = None
    for n in NS:
        U = [u0[j] if n[j] == 0 else u1[j] for j in range(4)]; V = [u1[j] if n[j] == 0 else u0[j] for j in range(4)]
        t = mul(mul(mul(mul(U[0], U[1]), mul(U[2], U[3])), U[i]), recip(pos(cmul(16., ssum(V)))))
        D = t if D is None else add(D, t)
    return sub(const(1., len(kl)), mul(g2, D))
def e0lower(kl, kh, i):
    c = (kl + kh)/2; r = (kh - kl)/2
    with np.errstate(all='ignore'):
        Fn = e0phi(kl, kh, i); Fc = e0phi(c, c, i)
    G = np.maximum(np.abs(Fn.glo), np.abs(Fn.ghi)); g0 = np.maximum(np.abs(Fc.glo), np.abs(Fc.ghi))
    H = np.maximum(np.abs(Fn.Hlo), np.abs(Fn.Hhi))
    mv1 = Fc.lo - up((G*r).sum(1)); mv2 = Fc.lo - up((g0*r).sum(1)) - up(0.5*np.einsum('nij,ni,nj->n', H, r, r))
    return np.maximum(np.maximum(_nan(Fn.lo, -np.inf), _nan(mv1, -np.inf)), _nan(mv2, -np.inf))
def e0cert(h=np.pi/16, rball=1.0):
    """B&B for Psi_i >= 0 on {p in [0,pi]^4 sorted, |p| >= rball}, all i; the ball |p| <= 1 is analytic (Lemma WC (a))"""
    C = np.array(list(itertools.combinations_with_replacement(range(int(round(np.pi/h))), 4)), float)*h
    out = {}
    for i in range(4):
        todo = [(C, C + h)]; nev = 0; mn = np.inf
        while todo:
            a, b = todo.pop(); keep = far_norm(a, b) > rball; a, b = a[keep], b[keep]
            if not len(a): continue
            lb = e0lower(a, b, i); nev += len(a); ok = lb > 0
            if ok.any(): mn = min(mn, lb[ok].min())
            a, b = a[~ok], b[~ok]
            if not len(a): continue
            assert (b - a).max() > 1e-4, 'e0 certificate stuck'
            m = (a + b)/2; d = np.argmax(b - a, 1); e = np.eye(4, dtype=bool)[d]
            cl = np.concatenate([a, np.where(e, m, a)]); ch = np.concatenate([np.where(e, m, b), b])
            k2 = np.all(cl[:, :-1] <= ch[:, 1:], 1); todo.append((cl[k2], ch[k2]))
        out[i] = (mn, nev)
    return out

# ---------------- the small ball |k| <= R0 (all depths at once) ----------------
def smallball(r0=R0, coef=COEF):
    """Lower bound for F = (W - T_d W)/|g| on 0 < |k| <= r0, valid for every depth d (Lemma WC (c)).
    M_alpha(k) = 1 - |alpha|^2 |k|^2/8 + R, 0 <= R <= |alpha|^4 |k|^4/6 (Bonferroni on prod cos); every term below is
    evaluated at r0 in the direction that makes it worse, so the bound holds for all r = |k| <= r0."""
    na = len(AL); a, b = coef[:na], coef[na:]
    al2 = np.array([sum(t*t for t in al) for al in AL], float)
    A0 = a.sum(); B0 = b.sum(); lamA = (a*al2).sum()/8; lamB = (b*al2).sum()/8
    remA = (np.abs(a)*al2**2).sum()/6; remB = (np.abs(b)*al2**2).sum()/6
    c1 = 1 - r0**2/32
    sig = 2/(2*np.pi - r0)**2 + 1/12
    CR = (np.pi**2/(4*(2*np.pi - r0)**2))*(np.exp(np.pi**2*sig*r0**2/4) - 1)/r0**2   # R_i <= CR r^4
    K1 = 1/(12 - r0**2) + CR*r0**2/(1 - r0**2/12)**2                                 # kappa - 1 <= K1 r^2
    On = np.sqrt(1 + (K1*r0**2)**2/4)                                                # ||O|| <= On
    xi = On/(2*c1**2)                                                                # ||XL_0|| <= xi
    Kxi = (1/16 + K1**2*r0**2/8)/c1**2                                               # 2 xi(r) - 1 <= Kxi r^2
    Abar = A0 + max(-lamA, 0)*r0**2/4 + remA*r0**4/16                                # A(k/2) <= Abar
    Wmax = np.abs(a).sum() + 4*np.abs(b).sum()
    S = 0.
    for j in range(1, 5):                                                            # children l != 0 with |l| = j
        al_ = 2*(r0/(4*np.sqrt(j)))**j; U = 1/(4*j*c1**2); T = (1 - r0**2/48)**2/(r0**2/4); a0sq = 4*c1**4
        S += [4, 6, 4, 1][j-1]*(r0/(2*np.sqrt(j)*c1))*(al_*U/(a0sq*T))*On
    glo = np.sqrt(1 - r0**2/12)                                                      # |g| >= r glo
    # N/|g| with every piece increasing in r: (3/4) lamA+ r^2 + remA (17/16) r^4 + Kxi r^2 Abar + S Wmax (S ~ r^4)
    Ng = (0.75*max(lamA, 0)*r0 + remA*(17/16)*r0**3 + Kxi*r0*Abar + S*Wmax/r0)/glo
    Blo = B0 - max(lamB, 0)*r0**2 - remB*r0**4; Bhi = B0 + max(-lamB, 0)*r0**2/4 + remB*r0**4/16
    F = Blo - xi*Bhi - Ng
    return F, dict(A0=A0, B0=B0, lamA=lamA, lamB=lamB, remA=remA, remB=remB, K1=K1, xi=xi, Kxi=Kxi, S=S, Ng=Ng, Wmax=Wmax)

# ---------------- two-sided bounds on W over the whole torus ----------------
def _forms(Fn, Fc, r, sign):
    """lower bound of sign*F on boxes from natural, first- and second-order centered forms"""
    if sign > 0: nat, cen = Fn.lo, Fc.lo
    else: nat, cen = -Fn.hi, -Fc.hi
    G = np.maximum(np.abs(Fn.glo), np.abs(Fn.ghi)); g0 = np.maximum(np.abs(Fc.glo), np.abs(Fc.ghi))
    H = np.maximum(np.abs(Fn.Hlo), np.abs(Fn.Hhi))
    mv1 = dn(cen - up((G*r).sum(1))); mv2 = dn(dn(cen - up((g0*r).sum(1))) - up(0.5*np.einsum('nij,ni,nj->n', H, r, r)))
    return np.maximum(np.maximum(_nan(nat, -np.inf), _nan(mv1, -np.inf)), _nan(mv2, -np.inf))
def wbounds(wlo=0.9, whi=320., h=np.pi/16):
    """B&B: wlo <= W(k) <= whi on [0, pi]^4 sorted (W is even, 2 pi periodic, permutation symmetric)"""
    C = np.array(list(itertools.combinations_with_replacement(range(int(round(np.pi/h))), 4)), float)*h
    res = {}
    for sign, tgt in ((1, wlo), (-1, -whi)):
        todo = [(C, C + h)]; nev = 0; mn = np.inf
        while todo:
            a, b = todo.pop()
            c = (a + b)/2; r = (b - a)/2
            with np.errstate(all='ignore'):
                lb = _forms(Wbox(a, b), Wbox(c, c), r, sign)
            nev += len(a); ok = lb >= tgt
            if ok.any(): mn = min(mn, lb[ok].min())
            a, b = a[~ok], b[~ok]
            if not len(a): continue
            assert (b - a).max() > 1e-4, 'W bound stuck'
            m = (a + b)/2; d = np.argmax(b - a, 1); e = np.eye(4, dtype=bool)[d]
            cl = np.concatenate([a, np.where(e, m, a)]); ch = np.concatenate([np.where(e, m, b), b])
            k2 = np.all(cl[:, :-1] <= ch[:, 1:], 1); todo.append((cl[k2], ch[k2]))
        res['lower' if sign > 0 else 'upper'] = (sign*mn, nev)
    return res

# ---------------- drivers ----------------
def sample(frac=0.002, seed=31):
    C = cells(); kl = C; kh = C + H0; keep = far_norm(kl, kh) > R0; kl, kh = kl[keep], kh[keep]
    rng = np.random.default_rng(seed); idx = np.sort(rng.choice(len(kl), max(1, int(round(frac*len(kl)))), replace=False))
    return {cfg: bb(kl[idx], kh[idx], cfg) for cfg in ('0', '1', 'B')}, len(idx)
def aggregate(outdir):
    C = cells(); kl = C; kh = C + H0; nc = int((far_norm(kl, kh) > R0).sum()); nch = (nc + 199)//200
    fs = [os.path.join(outdir, 'chunk%05d.npz' % i) for i in range(nch)]; have = [f for f in fs if os.path.exists(f)]
    out = {c: [np.inf, 0, 0] for c in ('0', '1', 'B')}; secs = 0.
    for f in have:
        z = np.load(f); secs += float(z['secs'])
        for c in out:
            out[c][0] = min(out[c][0], float(z[c + '_min'])); out[c][1] += int(z[c + '_nev']); out[c][2] += len(z[c + '_fail'])
    return dict(chunks=len(have), of=nch, cells=nc, cpu_secs=secs, **{c: tuple(out[c]) for c in out})


def smallball_mh(r0=R0):
    """Small-ball bound on the gauge-injection majorant M_H(k) <= X + R (1 + 3 |g(k)| K_1), 0 < |k| <= r0, every depth.
    R = (sum_l a_l)/(c |g(k)|), a_l = 1/|g(p_l)|, c = sum_l a_l^2 >= a_0^2. For |k_mu| <= r0: |g(p_l)|^2 >= 4 cos^2(r0/4) for l != 0,
    |g(k)| >= 2 cos(r0/4) |g(k/2)| and |g(k/2)| <= r0/2, so R <= (1 + 7.5 |g(k/2)|/cos(r0/4))/(2 cos(r0/4)); |g(k)| <= r0."""
    K1, X = smallball_k1x(r0); cs = np.cos(r0/4)
    R = (1 + 7.5*(r0/2)/cs)/(2*cs)
    return X + R*(1 + 3*r0*K1), R

def smallball_k1x(r0=R0):
    """Small-ball bounds on K_1(k) = sum_l |g(p_l)| ||XL_l|| / |g(k)| and X(k) = sum_l ||XL_l||, 0 < |k| <= r0, every depth.
    ||XL_l|| <= fac_l ||O||; l = 0: fac_0 ||O|| <= xi and |g(k)| >= 2 cos(r0/4) |g(k/2)|; |l| = j: fac_l <= f_j (as in
    smallball()), |g(p_l)|^2 <= 4 j + r0^2/4, |g(k)| >= r glo; each bound increases in r, so r = r0 covers the ball."""
    c1 = 1 - r0**2/32; sig = 2/(2*np.pi - r0)**2 + 1/12
    CR = (np.pi**2/(4*(2*np.pi - r0)**2))*(np.exp(np.pi**2*sig*r0**2/4) - 1)/r0**2
    Ks = 1/(12 - r0**2) + CR*r0**2/(1 - r0**2/12)**2; On = np.sqrt(1 + (Ks*r0**2)**2/4); xi = On/(2*c1**2)
    glo = np.sqrt(1 - r0**2/12); X = xi; K1 = xi/(2*np.cos(r0/4))
    for j in range(1, 5):
        al_ = 2*(r0/(4*np.sqrt(j)))**j; U = 1/(4*j*c1**2); T = (1 - r0**2/48)**2/(r0**2/4); f = al_*U/(4*c1**4*T)
        n = [4, 6, 4, 1][j-1]; X += n*f*On; K1 += n*np.sqrt(4*j + r0**2/4)*f*On/(r0*glo)
    return K1, X


if __name__ == '__main__':
    a = sys.argv[1:] or ['aux']
    if a[0] == 'run': run(int(a[1]), int(a[2]), outdir=a[3] if len(a) > 3 else 'landau_w_out')
    elif a[0] == 'aggregate':
        r = aggregate(a[1]); print(r)
        ok = r['chunks'] == r['of'] and all(r[c][2] == 0 and r[c][0] >= 0 for c in ('0', '1', 'B'))
        print('Phi_c >= 0 on |k| >= R0 for c = 0, 1, B:', 'CERTIFIED' if ok else 'NOT (yet) certified')
    elif a[0] == 'sample':
        r, n = sample(float(a[1]), int(a[2])); print(n, 'cells', {c: (float(r[c][0]), r[c][1], len(r[c][2])) for c in r})
    else:
        t = time.time(); e0 = e0cert(); print('e_0 >= 0 off the ball |p| <= 1:', e0, '%.0f s' % (time.time() - t))
        F, info = smallball(); print('small ball |k| <= %.2f: F >= %.4f' % (R0, F))
        print('W bounds:', wbounds(0.95, 300.1))
