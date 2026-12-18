"""Second-order forward-mode interval jets (value, gradient, Hessian) for the Landau certificate (Lemma WC, Dec 18).

A jet J holds intervals [lo,hi] (shape N), [glo,ghi] (N,4) and [Hlo,Hhi] (N,4,4) enclosing f, grad f and Hess f
over a box (or at a point when the box is degenerate).  Outward rounding by one ulp per operation plus small pads.
Used for the centered second-order form  f(k) >= f(c) - sum_i |df(c)/dk_i| r_i - 1/2 sum_ij |Hess_ij|_box r_i r_j.
"""
import numpy as np, itertools
NI, PI = -np.inf, np.inf
EPS = 2.0**-52
def dn(x):   # a float <= x - ulp(x)/... : x - |x| 2^-52 rounds to at most the next float below x (and 1e-300 covers 0/subnormals)
    return x - (np.abs(x)*EPS + 1e-300)
def up(x):
    return x + (np.abs(x)*EPS + 1e-300)
PAD = 2e-15
def _mul(al, ah, bl, bh):
    with np.errstate(invalid='ignore', over='ignore'):
        p1 = al*bl; p2 = al*bh; p3 = ah*bl; p4 = ah*bh
        lo = np.minimum(np.minimum(p1, p2), np.minimum(p3, p4)); hi = np.maximum(np.maximum(p1, p2), np.maximum(p3, p4))
        bad = np.isnan(lo) | np.isnan(hi)
        if bad.any(): lo = np.where(bad, -np.inf, lo); hi = np.where(bad, np.inf, hi)
        return dn(lo), up(hi)
class J:
    __slots__ = ('lo', 'hi', 'glo', 'ghi', 'Hlo', 'Hhi')
    def __init__(s, lo, hi, glo, ghi, Hlo, Hhi): s.lo, s.hi, s.glo, s.ghi, s.Hlo, s.Hhi = lo, hi, glo, ghi, Hlo, Hhi
def const(c, N):
    z = np.zeros((N, 4)); Z = np.zeros((N, 4, 4))
    return J(np.full(N, c, float), np.full(N, c, float), z, z.copy(), Z, Z.copy())
def add(a, b): return J(dn(a.lo+b.lo), up(a.hi+b.hi), dn(a.glo+b.glo), up(a.ghi+b.ghi), dn(a.Hlo+b.Hlo), up(a.Hhi+b.Hhi))
def sub(a, b): return J(dn(a.lo-b.hi), up(a.hi-b.lo), dn(a.glo-b.ghi), up(a.ghi-b.glo), dn(a.Hlo-b.Hhi), up(a.Hhi-b.Hlo))
def neg(a): return J(-a.hi, -a.lo, -a.ghi, -a.glo, -a.Hhi, -a.Hlo)
def cmul(c, a):
    if c >= 0: return J(dn(c*a.lo), up(c*a.hi), dn(c*a.glo), up(c*a.ghi), dn(c*a.Hlo), up(c*a.Hhi))
    return J(dn(c*a.hi), up(c*a.lo), dn(c*a.ghi), up(c*a.glo), dn(c*a.Hhi), up(c*a.Hlo))
def cadd(c, a): return J(dn(c+a.lo), up(c+a.hi), a.glo, a.ghi, a.Hlo, a.Hhi)
def addconst(a, cl, ch):   # a + [cl, ch] (array constants)
    return J(dn(a.lo+cl), up(a.hi+ch), a.glo, a.ghi, a.Hlo, a.Hhi)
def _outer(ag_l, ag_h, bg_l, bg_h):
    return _mul(ag_l[:, :, None], ag_h[:, :, None], bg_l[:, None, :], bg_h[:, None, :])
def _osq(gl, gh):   # g g^T with exact squares on the diagonal
    ol, oh = _outer(gl, gh, gl, gh)
    sl = np.where((gl <= 0) & (gh >= 0), 0., np.minimum(gl*gl, gh*gh)); sh = np.maximum(gl*gl, gh*gh)
    i = np.arange(4); ol[:, i, i] = dn(sl); oh[:, i, i] = up(sh)
    return ol, oh
def mul(a, b):
    lo, hi = _mul(a.lo, a.hi, b.lo, b.hi)
    g1l, g1h = _mul(a.lo[:, None], a.hi[:, None], b.glo, b.ghi); g2l, g2h = _mul(b.lo[:, None], b.hi[:, None], a.glo, a.ghi)
    h1l, h1h = _mul(a.lo[:, None, None], a.hi[:, None, None], b.Hlo, b.Hhi)
    h2l, h2h = _mul(b.lo[:, None, None], b.hi[:, None, None], a.Hlo, a.Hhi)
    ol, oh = _outer(a.glo, a.ghi, b.glo, b.ghi)
    Hl = dn(dn(h1l+h2l) + dn(ol+ol.transpose(0, 2, 1))); Hh = up(up(h1h+h2h) + up(oh+oh.transpose(0, 2, 1)))
    return J(lo, hi, dn(g1l+g2l), up(g1h+g2h), Hl, Hh)
def sq(a):
    lo = np.where((a.lo <= 0) & (a.hi >= 0), 0., np.minimum(a.lo**2, a.hi**2)); hi = np.maximum(a.lo**2, a.hi**2)
    gl, gh = _mul(2*a.lo[:, None], 2*a.hi[:, None], a.glo, a.ghi)
    hl, hh = _mul(2*a.lo[:, None, None], 2*a.hi[:, None, None], a.Hlo, a.Hhi)
    ol, oh = _osq(a.glo, a.ghi)
    return J(dn(lo), up(hi), gl, gh, dn(hl+2*ol), up(hh+2*oh))
def unary(a, f0l, f0h, f1l, f1h, f2l, f2h):
    """chain rule for f(a) given enclosures of f, f', f'' over the range of a"""
    gl, gh = _mul(f1l[:, None], f1h[:, None], a.glo, a.ghi)
    h1l, h1h = _mul(f1l[:, None, None], f1h[:, None, None], a.Hlo, a.Hhi)
    ol, oh = _osq(a.glo, a.ghi)
    h2l, h2h = _mul(f2l[:, None, None], f2h[:, None, None], ol, oh)
    return J(f0l, f0h, gl, gh, dn(h1l+h2l), up(h1h+h2h))
def _w(x, rel=4e-16):   # widen a positive-or-any array range outward
    return x
def recip(a):   # a > 0
    lo, hi = a.lo, a.hi
    with np.errstate(divide='ignore', invalid='ignore', over='ignore'):
        f0l, f0h = dn(dn(1/hi)*(1-1e-15)), up(up(1/lo)*(1+1e-15))
        f1l, f1h = -f0h*f0h*(1+1e-15), -f0l*f0l*(1-1e-15)
        f2l, f2h = 2*f0l**3*(1-1e-15), 2*f0h**3*(1+1e-15)
    return unary(a, f0l, f0h, f1l, f1h, f2l, f2h)
def div(a, b): return mul(a, recip(b))
def sqrt(a):   # a >= 0; derivatives meaningful only if a.lo > 0
    lo = np.maximum(a.lo, 0)
    with np.errstate(divide='ignore', invalid='ignore', over='ignore'):
        sl, sh = np.sqrt(lo)*(1-1e-15), np.sqrt(a.hi)*(1+1e-15)
        f1l, f1h = 0.5/sh*(1-1e-15), 0.5/sl*(1+1e-15)
        f2l, f2h = -0.25/(lo*sl)*(1+1e-15), -0.25/(a.hi*sh)*(1-1e-15)
    f2l = np.where(lo > 0, f2l, -np.inf); f1h = np.where(lo > 0, f1h, np.inf)
    return unary(a, sl, sh, f1l, f1h, f2l, f2h)
def pos(a): return J(np.maximum(a.lo, 0), a.hi, a.glo, a.ghi, a.Hlo, a.Hhi)
def ssum(xs):
    r = xs[0]
    for x in xs[1:]: r = add(r, x)
    return r
def _icos(a, b):
    ca, cb = np.cos(a), np.cos(b); lo = np.minimum(ca, cb); hi = np.maximum(ca, cb)
    m = np.ceil(a/(2*np.pi)); hi = np.where(2*np.pi*m <= b, 1., hi)
    m = np.ceil((a-np.pi)/(2*np.pi)); lo = np.where(np.pi+2*np.pi*m <= b, -1., lo)
    return np.maximum(lo-PAD, -1.), np.minimum(hi+PAD, 1.)
def trigp(kl, kh, i, s, phi):
    """cos(s k_i + phi) over the box (s > 0); derivatives only in coordinate i"""
    N = len(kl); a, b = s*kl[:, i]+phi, s*kh[:, i]+phi
    lo, hi = _icos(a, b); sl, sh = _icos(a-np.pi/2, b-np.pi/2)
    gl = np.zeros((N, 4)); gh = np.zeros((N, 4)); Hl = np.zeros((N, 4, 4)); Hh = np.zeros((N, 4, 4))
    gl[:, i] = -s*sh-PAD*s; gh[:, i] = -s*sl+PAD*s
    Hl[:, i, i] = -s*s*hi-PAD*s*s; Hh[:, i, i] = -s*s*lo+PAD*s*s
    return J(lo, hi, gl, gh, Hl, Hh)
def affine(kl, kh, i, s, c):
    N = len(kl); g = np.zeros((N, 4)); g[:, i] = s; Z = np.zeros((N, 4, 4))
    lo = s*kl[:, i]+c; hi = s*kh[:, i]+c
    if s < 0: lo, hi = hi, lo
    return J(dn(lo), up(hi), g, g.copy(), Z, Z.copy())
def _sinc012(u):
    """sinc(u), sinc'(u), sinc''(u) for u in [0, pi/4] (series below 1e-2)"""
    small = u < 1e-2; us = np.where(small, 1., u)
    s = np.where(small, 1-u**2/6+u**4/120, np.sin(us)/us)
    s1 = np.where(small, -u/3+u**3/30-u**5/840, (us*np.cos(us)-np.sin(us))/us**2)
    s2 = np.where(small, -1/3+u**2/10-u**4/168, -s-2*s1/us)
    return s, s1, s2
def sinc2q(kl, kh, i):
    """f(x) = sinc^2(x/4) for x = k_i in [0, pi]: f decreasing, f' = sinc sinc'/2 decreasing (f'' < 0 on [0, pi]),
    f'' = (sinc'^2 + sinc sinc'')/8 with |f'''| <= 0.0105 on [0, pi], so f'' over the box = endpoint values +- 0.011 w"""
    N = len(kl); xl, xh = kl[:, i], kh[:, i]
    a0, a1, a2 = _sinc012(xl/4); b0, b1, b2 = _sinc012(xh/4)
    e = 1e-14
    lo = np.maximum(b0*b0-e, 0); hi = np.minimum(a0*a0+e, 1)
    gl = np.zeros((N, 4)); gh = np.zeros((N, 4)); Hl = np.zeros((N, 4, 4)); Hh = np.zeros((N, 4, 4))
    gl[:, i] = b0*b1/2-e; gh[:, i] = a0*a1/2+e
    fa = (a1*a1+a0*a2)/8; fb = (b1*b1+b0*b2)/8; w = 0.011*(xh-xl)
    Hl[:, i, i] = np.minimum(fa, fb)-w-e; Hh[:, i, i] = np.maximum(fa, fb)+w+e
    return J(lo, hi, gl, gh, Hl, Hh)
def sel(mask, A, B):
    m = mask.astype(bool)
    return J(np.where(m, A.lo, B.lo), np.where(m, A.hi, B.hi), np.where(m[:, None], A.glo, B.glo),
             np.where(m[:, None], A.ghi, B.ghi), np.where(m[:, None, None], A.Hlo, B.Hlo), np.where(m[:, None, None], A.Hhi, B.Hhi))
def pick(xs, idx):   # row-wise choice xs[idx[n]]
    r = np.arange(len(idx))
    st = lambda f: np.stack([getattr(x, f) for x in xs])[idx, r]
    return J(st('lo'), st('hi'), st('glo'), st('ghi'), st('Hlo'), st('Hhi'))
def rep(A, n=16):
    return J(np.repeat(A.lo, n), np.repeat(A.hi, n), np.repeat(A.glo, n, 0), np.repeat(A.ghi, n, 0),
             np.repeat(A.Hlo, n, 0), np.repeat(A.Hhi, n, 0))
def grp(A, n=16):
    return [J(A.lo[l::n], A.hi[l::n], A.glo[l::n], A.ghi[l::n], A.Hlo[l::n], A.Hhi[l::n]) for l in range(n)]
def gsum(A, n=16): return ssum(grp(A, n))
def parts(D): return [a for a in itertools.product(range(D+1), repeat=4) if sum(a) <= D and list(a) == sorted(a, reverse=True)]
def orbit(a): return sorted(set(itertools.permutations(a)))
def Msym(trigs, a, N):
    O = orbit(a); terms = []
    for o in O:
        p = None
        for i in range(4):
            if o[i] == 0: continue
            p = trigs[i][o[i]] if p is None else mul(p, trigs[i][o[i]])
        terms.append(const(1., N) if p is None else p)
    return cmul(1/len(O), ssum(terms)) if len(O) > 1 else terms[0]
def AB(trigs, AL, ca, cb, N):
    Ms = [Msym(trigs, a, N) for a in AL]
    A = ssum([cmul(ca[j], Ms[j]) for j in range(len(AL)) if ca[j] != 0])
    B = ssum([cmul(cb[j], Ms[j]) for j in range(len(AL)) if cb[j] != 0])
    return A, B
