#!/usr/bin/env python3
"""Checker for Lemma VF (cone filling of vortex components) and Prop VS (sqrt-sharpness without cluster input),
plus a dilute random test. Z2 cochains on a 3D torus Z_L1 x Z_L2 x Z_L3.
1-cochain a[mu][x]: bond from vertex x in direction mu. 2-cochain f[k][x], k indexes (mu,nu) in PAIRS, face at x.
Dual: face (mu,nu) at x = dual edge between cube x - e_kap and cube x (kap = third direction); cube y has lower corner y.
Dual plaquette at corner cube y spanned by (i,k) = primal bond at vertex y + e_i + e_k in direction l (the third)."""
import numpy as np, sys
PAIRS = [(0, 1), (0, 2), (1, 2)]
KIDX = {p: n for n, p in enumerate(PAIRS)}
def sh(arr, mu): return np.roll(arr, -1, axis=mu)          # value at x + e_mu
def delta1(a): return np.stack([(a[m] + sh(a[n], m) + sh(a[m], n) + a[n]) % 2 for (m, n) in PAIRS]).astype(np.int8)
def delta0(s): return np.stack([(s + sh(s, m)) % 2 for m in range(3)]).astype(np.int8)
def third(i, k): return 3 - i - k
def face_of_dual_edge(y, kap, L):
    # dual edge from cube y to cube y + e_kap  <->  face with normal kap at x = y + e_kap
    m, n = sorted([d for d in range(3) if d != kap]); x = list(y); x[kap] += 1
    return KIDX[(m, n)], tuple(v % L[t] for t, v in enumerate(x))
def dual_edge_of_face(k, x, L):
    m, n = PAIRS[k]; kap = third(m, n); y = list(x); y[kap] -= 1
    return tuple(v % L[t] for t, v in enumerate(y)), kap
def components(f, L):
    faces = [(k,) + tuple(int(v) for v in x) for k in range(3) for x in zip(*np.nonzero(f[k]))]
    par = {}
    def find(u):
        par.setdefault(u, u)
        while par[u] != u:
            par[u] = par[par[u]]; u = par[u]
        return u
    ends = {}
    for fc in faces:
        y, kap = dual_edge_of_face(fc[0], fc[1:], L)
        z = list(y); z[kap] = (z[kap] + 1) % L[kap]; z = tuple(z)
        ends[fc] = (y, z); par[find(y)] = find(z)
    comp = {}
    for fc in faces:
        comp.setdefault(find(ends[fc][0]), []).append(fc)
    return list(comp.values()), ends
def cone_fill(comp, ends, L):
    """Lemma VF construction: base cube v0, ordered dual paths (coordinates 0,1,2), ladder filling per dual edge."""
    cubes = sorted({c for fc in comp for c in ends[fc]})
    v0 = cubes[0]
    def unwrap(c): return tuple(v0[i] + ((c[i] - v0[i] + L[i] // 2) % L[i]) - L[i] // 2 for i in range(3))
    c = np.zeros((3,) + tuple(L), dtype=np.int8)
    diam = 0
    for fc in comp:
        u, w = (unwrap(z) for z in ends[fc])
        diam = max(diam, max(abs(u[t] - v0[t]) for t in range(3)), max(abs(w[t] - v0[t]) for t in range(3)))
        i = [t for t in range(3) if u[t] != w[t]][0]
        lo = u if u[i] < w[i] else w            # the ladder joins the two ordered paths, which differ only at coordinate i
        # walk the common trailing moves (coordinates k > i) from the point where both paths have done coords < i
        p = list(v0)
        for t in range(i): p[t] = u[t]
        p[i] = lo[i]
        for k in range(i + 1, 3):
            st = 1 if u[k] > v0[k] else -1
            while p[k] != u[k]:
                q = list(p); q[k] += st
                y = list(p) if st > 0 else list(q)  # corner cube of the dual plaquette spanned by (i,k): lower corner
                l = third(i, k)
                x = [y[t] + (1 if t in (i, k) else 0) for t in range(3)]
                c[(l,) + tuple(x[t] % L[t] for t in range(3))] ^= 1
                p = q
    return c, diam
def check_lemma(L, trials, rng, maxbox):
    worst = 0.0; nc = 0
    for _ in range(trials):
        a = np.zeros((3,) + tuple(L), dtype=np.int8)
        # random local defects: flip random bonds inside random small boxes, so components are small and unwinding
        for _ in range(rng.integers(1, 5)):
            corner = [rng.integers(0, L[t]) for t in range(3)]; side = rng.integers(1, maxbox + 1)
            for _ in range(rng.integers(1, 2 * side + 2)):
                mu = rng.integers(0, 3); x = tuple((corner[t] + rng.integers(0, side)) % L[t] for t in range(3))
                a[(mu,) + x] ^= 1
        f = delta1(a)
        comps, ends = components(f, L)
        for comp in comps:
            fc = np.zeros_like(f)
            for (k, *x) in comp: fc[(k,) + tuple(x)] = 1
            c, diam = cone_fill(comp, ends, L)
            if not np.array_equal(delta1(c), fc):
                return None
            nc += 1
            worst = max(worst, c.sum() / (2 * len(comp) * max(diam, 1)))
    return nc, worst
if __name__ == "__main__":
    rng = np.random.default_rng(7); ok = True
    r = check_lemma((16, 16, 16), 300, rng, 3)
    print("Lemma VF: delta(cone fill) = component exactly for all components:", r is not None)
    if r is not None:
        print(f"  components checked {r[0]}, max |c| / (2 |comp| diam_inf) = {r[1]:.3f} (claim <= 1)")
        ok &= r[1] <= 1.0
    else: ok = False
    # Prop VS: vortex lines along x3 at (2i s, j s) and ((2i+1) s, j s), joined by Dirac strings along x1 in rows x2 = j s
    for s in (2, 4, 6):
        L = (4 * s, 4 * s, 4)
        a = np.zeros((3,) + L, dtype=np.int8)
        for j in range(0, L[1], s):
            for i0 in range(0, L[0], 2 * s):
                for x1 in range(i0, i0 + s):
                    for x3 in range(L[2]):
                        a[(1, x1, j, x3)] = 1   # bond in direction 1 (x2) at (x1, j): crossing the row
        f = delta1(a); B = int(f.sum()); Ne = 3 * np.prod(L)
        # lower bound: concentric disjoint (0,1)-plane squares around each vortex point, half-side r = 1..floor((s-1)/2),
        # each with odd holonomy, so each carries an unsatisfied bond for every gauge sigma (holonomy is gauge invariant)
        pts = [(k, x) for k, x in [(int(k), tuple(int(v) for v in xx)) for k in range(3) for xx in zip(*np.nonzero(f[k]))] if k == KIDX[(0, 1)]]
        def holonomy(cx, cy, z, r):   # square with corners (cx-r, cy-r) .. (cx+r, cy+r) in plane x3 = z (vertex coords)
            h = 0
            for x in range(cx - r, cx + r): h ^= a[0, x % L[0], (cy - r) % L[1], z] ^ a[0, x % L[0], (cy + r) % L[1], z]
            for y in range(cy - r, cy + r): h ^= a[1, (cx - r) % L[0], y % L[1], z] ^ a[1, (cx + r) % L[0], y % L[1], z]
            return h
        nloops = 0; good = True
        for (k, x) in pts:
            cx, cy, z = x  # face (0,1) at vertex x: the square loop centred on the face centre needs half-integer centre;
            # use squares with corners (x-r+1 .. x+r) around the face [x, x+1]^2: centre x + 1/2
            for r in range(1, (s + 1) // 2):
                h = 0
                X0, X1, Y0, Y1 = cx - r + 1, cx + r, cy - r + 1, cy + r
                for xx in range(X0, X1): h ^= a[0, xx % L[0], Y0 % L[1], z] ^ a[0, xx % L[0], Y1 % L[1], z]
                for yy in range(Y0, Y1): h ^= a[1, X0 % L[0], yy % L[1], z] ^ a[1, X1 % L[0], yy % L[1], z]
                good &= (h == 1); nloops += 1
        upper = int(a.sum())
        delta_density = B / Ne
        print(f"Prop VS s={s}: bad faces B={B}, density {delta_density:.4f}; disjoint odd loops (lower bound) {nloops},"
              f" Dirac strings (upper) {upper}; lower/N_e = {nloops/Ne:.4f}, sqrt(density) = {np.sqrt(delta_density):.4f}, all odd: {good}")
        ok &= good and nloops <= upper
    # dilute regime: iid bond flips with probability p; frustration from cone fills is O(p), not O(sqrt p)
    L = (20, 20, 20)
    for p in (0.002, 0.005, 0.01):
        tot = 0; Bt = 0; reps = 3
        for _ in range(reps):
            a = (rng.random((3,) + L) < p).astype(np.int8)
            f = delta1(a); comps, ends = components(f, L); Bt += f.sum()
            for comp in comps:
                c, diam = cone_fill(comp, ends, L); tot += c.sum()
        Ne = 3 * np.prod(L)
        print(f"dilute p={p}: cone-fill frustration / N_e = {tot/reps/Ne:.5f}, bad-face density {Bt/reps/Ne:.5f}, sqrt = {np.sqrt(Bt/reps/Ne):.4f}")
    print("ALL PASS" if ok else "FAIL")
