"""M147 item 3 (own code). Independent re-evaluation of Dot's H=.009 rectangular-grid DAG
(2026-12-25-r7-odd3-backward-binary-escort-grid.md; DAG node list read as DATA from the JSON literal inside
check_r7_odd3_grid_backward_h2_009.js, which is NOT executed). Every edge value is recomputed here with
mpmath interval arithmetic (outward), from my own reading of each rule:

 node (Y,a,b): Y = multiset of 4 sides, b in Y is the distinguished axis i; value u bounds
   d_{b/a}^i at the shape Y with side i set to a:  d = (b/a) log Z(.., a, ..) - log Z(Y)   (>= 0).
 t0 base  (transverse 3^3): d = (b/a)log(1+h_a) - log(1+h_b) <= (b/a) log(1+H^{a/2})  (h_a <= h_2^{a/2}).
 t1 first cross Y=[3,3,3,k], a=2,b=3: cross identity + isotropy => d <= (k/2) log(1+H).
 t2 forward binary escort: from d_{a/c}(c) <= U pick t<1 with (a/c)log(1+t^c)-log(1+t^a) > U
    (needs U < (a/c - 1) log 2), then d_{b/a}(a) <= (b/a)log(1+t^a) - log(1+t^b).
 t6 backward interior escort: from d_{b/c}(c) <= U (c<a<b) same root t, then d_{b/a}(a) <= env(t,a,b).
 t3 shorten: d_{b/a}(a) <= d_{b/c}(c) for c<a  ((1+h_n)^{1/n} decreasing).
 t4 lengthen: d_{b/a}(a) = (b/a') d_{a'/a}(a)[shape side a'] + d_{b/a'}(a'),  b/a' = V(Y)/V(X).
 t5 commute (cross identity, axes i != j): d^i(Y) <= d^j_p(Y) + (V(Y)/V(X)) d^i(X).
Terminal: cube Y = [b]^4, b/a = 2: z(a,2a) = value.
Run: python3 -I grid_dag_verify.py <path to check_r7_odd3_grid_backward_h2_009.js> [H ...]
"""
import sys, json
import mpmath as mp
from mpmath import iv
mp.mp.dps = 80
iv.dps = 80

def load_dag(path):
    txt = open(path).read()
    i = txt.index('const dat=') + len('const dat=')
    j = txt.index(';\nconsole', i)
    return json.loads(txt[i:j])

def up(x):  # upper endpoint of interval
    return mp.mpf(x.b)

def L1(x):  # interval log(1+x)
    return iv.log(1 + x)

def root(c, a, U):
    """smallest-ish t<1 (verified) with (a/c)log(1+t^c) - log(1+t^a) > U."""
    U = mp.mpf(U)
    assert U < (mp.mpf(a) / c - 1) * mp.log(2), "purity guard fails"
    g = lambda t: mp.mpf(a) / c * mp.log(1 + t ** c) - mp.log(1 + t ** a) - U
    lo, hi = mp.mpf(0), mp.mpf(1) - mp.mpf(10) ** -40
    assert g(hi) > 0, "no root below 1"
    for _ in range(300):
        mid = (lo + hi) / 2
        if g(mid) > 0: hi = mid
        else: lo = mid
    t = hi * (1 + mp.mpf(10) ** -60)
    T = iv.mpf(t)
    val = iv.mpf(a) / c * L1(T ** c) - L1(T ** a)
    assert mp.mpf(val.a) > U, "root not certified"
    assert t < 1
    return t

def env(t, a, b):
    T = iv.mpf(t)
    return up(iv.mpf(b) / a * L1(T ** a) - L1(T ** b))

def V(Y):
    p = 1
    for y in Y: p *= y
    return p

def rep(Y, b, a):
    x = list(Y); x[x.index(b)] = a; return sorted(x)

def run(dat, H):
    Hi = iv.mpf(H)
    vals = []
    for i, z in enumerate(dat['dag']):
        Y, a, b, t, deps = z['Y'], z['a'], z['b'], z['t'], z['deps']
        assert len(Y) == 4 and sorted(Y) == Y and b in Y and a < b and all(d < i for d in deps)
        if t == 0:
            tr = list(Y); tr.remove(b); assert tr == [3, 3, 3] and not deps
            u = up(iv.mpf(b) / a * L1(Hi ** (iv.mpf(a) / 2)))
        elif t == 1:
            assert a == 2 and b == 3 and Y.count(3) >= 3 and Y[:3] == [3, 3, 3] and not deps
            u = up(iv.mpf(Y[3]) / 2 * L1(Hi))
        elif t == 2:
            p = dat['dag'][deps[0]]; assert len(deps) == 1 and p['b'] == a and p['Y'] == rep(Y, b, a)
            u = env(root(p['a'], a, vals[deps[0]]), a, b)
        elif t == 6:
            p = dat['dag'][deps[0]]; assert len(deps) == 1 and p['Y'] == Y and p['b'] == b and p['a'] < a
            u = env(root(p['a'], b, vals[deps[0]]), a, b)
        elif t == 3:
            p = dat['dag'][deps[0]]; assert len(deps) == 1 and p['Y'] == Y and p['b'] == b and p['a'] < a
            u = vals[deps[0]]
        elif t in (4, 5):
            assert len(deps) == 2
            p, q = dat['dag'][deps[0]], dat['dag'][deps[1]]
            X = rep(p['Y'], p['b'], p['a'])
            assert p['Y'] == Y and q['Y'] == X
            if t == 4:
                assert p['b'] == b and p['a'] > a and q['b'] == p['a'] and q['a'] == a
            else:
                assert q['b'] == b and q['a'] == a and (p['b'] != b or Y.count(b) >= 2)
            u = up(iv.mpf(vals[deps[0]]) + iv.mpf(V(Y)) * iv.mpf(vals[deps[1]]) / V(q['Y']))
        else:
            raise ValueError('type')
        vals.append(u)
    z = dat['dag'][dat['target']]
    assert all(y == z['b'] for y in z['Y']) and z['b'] == 2 * z['a']
    return z, vals[dat['target']], vals

if __name__ == '__main__':
    dat = load_dag(sys.argv[1])
    Hs = sys.argv[2:] or ['0.009']
    from collections import Counter
    print('nodes:', len(dat['dag']), ' edge types:', dict(Counter(n['t'] for n in dat['dag'])))
    for Hs_ in Hs:
        H = mp.mpf(Hs_)
        z, u, vals = run(dat, H)
        n0 = z['a']
        print(f"H={Hs_}: terminal z({z['a']},{z['b']}) <= {mp.nstr(u, 13)}  (< .022: {u < mp.mpf('0.022')})")
        for C in ('43', '43.04'):
            q = mp.mpf(C) * u
            m = mp.log(1 / q) / n0
            print(f"    q = {C}*z = {mp.nstr(q, 10)},  m_* = log(1/q)/{n0} = {mp.nstr(m, 8)} (lattice units)")
