# Independent census + pin sums for the 2x2 periodic multigraph (V=4, E=8).
# Written from scratch (not ported from Dot's JS); uses mpmath floats at 50 digits.
import itertools, mpmath as mp
mp.mp.dps = 50

# vertices (x,y), x,y in {0,1}; link (v, dir): from (x,y) to (x+1,y) or (x,y+1)
V = [(x, y) for y in range(2) for x in range(2)]
vid = {v: i for i, v in enumerate(V)}
links = []  # (tail, head, dir, crosses_boundary)
for (x, y) in V:
    links.append((vid[(x, y)], vid[((x+1) % 2, y)], 'x', x == 1))
    links.append((vid[(x, y)], vid[(x, (y+1) % 2)], 'y', y == 1))
E = len(links)
assert E == 8

def deg(S):
    d = [0]*4
    for e in S:
        d[links[e][0]] += 1; d[links[e][1]] += 1
    return d

subsets = [frozenset(c) for r in range(E+1) for c in itertools.combinations(range(E), r)]
noleaf = [S for S in subsets if 1 not in deg(S)]
eulerian = [S for S in subsets if all(d % 2 == 0 for d in deg(S))]
print("no-leaf supports:", len(noleaf), " Eulerian (cycle space):", len(eulerian))

def charge(P):
    cx = sum(1 for e in P if links[e][2] == 'x' and links[e][3]) % 2
    cy = sum(1 for e in P if links[e][2] == 'y' and links[e][3]) % 2
    return cx + 2*cy

# path decomposition of a no-leaf support
def paths(S):
    d = deg(S)
    inc = {v: [e for e in S if v in links[e][:2]] for v in range(4)}
    # note: an edge is never a self loop here
    used = set(); out = []
    for a in range(4):
        if d[a] > 2:
            for e0 in inc[a]:
                if e0 in used: continue
                m = []; z = a; e = e0
                while True:
                    used.add(e); m.append(e)
                    t, h = links[e][:2]; z = h if t == z else t
                    if d[z] != 2: break
                    e = [f for f in inc[z] if f != e][0]
                out.append(dict(edges=m, ends=(a, z), cycle=False))
    for e0 in S:
        if e0 in used: continue
        a = links[e0][0]; m = []; z = a; e = e0
        while True:
            used.add(e); m.append(e)
            t, h = links[e][:2]; z = h if t == z else t
            if z == a: break
            e = [f for f in inc[z] if f != e][0]
        out.append(dict(edges=m, ends=(a, a), cycle=True))
    assert used == set(S)
    return out, d

# Bessel
def r(beta, n): return mp.besseli(n+1, beta)/mp.besseli(1, beta)

# L^q norms of SU(2) characters
def chinorm(n, q):
    f = lambda th: abs(mp.sin((n+1)*th))**q * abs(mp.sin(th))**(2-q)
    pts = [mp.pi*k/(n+1) for k in range(n+2)]
    return (2/mp.pi*mp.quad(f, pts))**(1/mp.mpf(q))

def run(beta, NMAX=60, verbose=False):
    beta = mp.mpf(beta)
    pairs = 0; pin = [mp.mpf(0)]*4
    r24 = r(4*beta, 2)
    for S in noleaf:
        ps, d = paths(S)
        for P in eulerian:
            if not P <= S: continue
            # P must be union of whole paths (automatic); check
            for p in ps:
                k = len(set(p['edges']) & P)
                assert k == 0 or k == len(p['edges'])
            pairs += 1
            val = mp.mpf(1)
            isolated = (len(ps) == 1)
            for p in ps:
                L = len(p['edges']); odd = set(p['edges']) <= P and len(p['edges']) > 0 and (set(p['edges']) & P)
                a, z = p['ends']
                s = mp.mpf(0)
                for n in range(1 if odd else 2, NMAX, 2):
                    dn = n+1
                    if p['cycle'] and isolated and n == 1:
                        kk = 2 if L == 2 else 1
                        f = 1 + 3*r24**kk
                    elif p['cycle'] or a == z:
                        f = mp.mpf(dn)**2
                    else:
                        tmax = max(d[a], d[z])
                        alpha = mp.mpf(1)/6 if tmax == 3 else mp.mpf(1)/4
                        f = mp.mpf(dn)**(1+alpha)
                    s += f*r(beta, n)**(2*L)
                val *= s
            pin[charge(P)] += val
    pin[0] -= 1
    return pairs, pin

if __name__ == "__main__":
    # structure checks
    from collections import Counter
    print("Eulerian charges:", Counter(charge(P) for P in eulerian))
    cyc_lengths = Counter(len(P) for P in eulerian if P and all(x == 2 for x in deg(P) if x) )
    print("Eulerian sets that are single cycles? by size:", Counter(len(P) for P in eulerian))
    junction_types = Counter()
    for S in noleaf:
        ps, d = paths(S)
        for p in ps:
            a, z = p['ends']
            junction_types[('cycle' if p['cycle'] else ('selfloop' if a == z else f"deg{d[a]}-deg{d[z]}"), len(p['edges']))] += 1
    print("path types (type,length):", dict(junction_types))
    print("max degree:", max(max(deg(S)) for S in noleaf))
    for n in range(1, 13):
        n3 = chinorm(n, 3); n4 = chinorm(n, 4)
        print(f"n={n:2d} d={n+1:2d} ||chi||_3={mp.nstr(n3,10)} d^(1/6)={mp.nstr(mp.mpf(n+1)**(mp.mpf(1)/6),10)} ok={n3<=mp.mpf(n+1)**(mp.mpf(1)/6)}  ||chi||_4^4={mp.nstr(n4**4,10)}")
    for b in ['1', '1.2', '1.24']:
        pairs, pin = run(b)
        print(b, "pairs", pairs, "pins", [mp.nstr(x, 12) for x in pin])
