#!/usr/bin/env python3
"""Complete enumeration (with memo) of link-connected Gamma-sets Sigma (every link of Sigma in >= 2 plaquettes of Sigma)
with |Sigma| <= KMAX containing the spatial plaquette A = p(0) in plane (1,2) at time 0, on tori Z_L1 x Z_L2 x Z_L3 x Z_P.
Completeness: from S = {A}, if S has a once-covered link, branch over its partners (Sigma contains one); if S is a
Gamma-set and S != Sigma, branch over all plaquettes sharing a link with S (Sigma link-connected contains one).
Prune: #once-covered links > 4*(KMAX-|S|).  Checks: every found set containing a parallel plaquette B at time 1 is a unit cube, or has size 10 and every link in exactly
2 of its plaquettes (closed surface); counts (Sigma, B) pairs of the latter kind.
Usage: python3 gamma_sets_pair.py KMAX Lmin Lmax"""
import sys, itertools, time
KMAX = int(sys.argv[1]); LMIN = int(sys.argv[2]); LMAX = int(sys.argv[3])
T = 3  # time axis index

def make(sides):
    def plaq(x, mu, nu): return (x, min(mu, nu), max(mu, nu))
    def sh(y, d, s=1):
        z = list(y); z[d] = (z[d] + s) % sides[d]; return tuple(z)
    def links_of(p):
        x, mu, nu = p
        return ((x, mu), (x, nu), (sh(x, mu), nu), (sh(x, nu), mu))
    def plaqs_of_link(l):
        x, mu = l; out = []
        for nu in range(4):
            if nu == mu: continue
            out.append(plaq(x, mu, nu)); out.append(plaq(sh(x, nu, -1), mu, nu))
        return out
    return plaq, links_of, plaqs_of_link, sh

def classify(S, links_of):
    cnt = {}
    dirs = set()
    for p in S:
        dirs |= {p[1], p[2]}
        for l in links_of(p): cnt[l] = cnt.get(l, 0) + 1
    closed2 = all(c == 2 for c in cnt.values())
    if len(S) == 6 and len(dirs) == 3 and len(cnt) == 12 and closed2: return 'cube'
    if len(S) == 10 and len(dirs) == 3 and len(cnt) == 20 and closed2: return 'box' + ''.join(map(str, sorted(dirs)))
    return 'other'

def search(sides):
    plaq, links_of, plaqs_of_link, sh = make(sides)
    A = plaq((0, 0, 0, 0), 0, 1)
    seen = set(); found = []
    def rec(S, cnt):
        key = frozenset(S)
        if key in seen: return
        seen.add(key)
        under = [l for l, c in cnt.items() if c == 1]
        if not under:
            found.append(key)
            if len(S) >= KMAX: return
            cand = set()
            for l in cnt:
                for q in plaqs_of_link(l):
                    if q not in S: cand.add(q)
            branch = cand
        else:
            if len(under) > 4 * (KMAX - len(S)): return
            l = min(under)
            branch = [q for q in plaqs_of_link(l) if q not in S]
        for q in branch:
            S.add(q)
            for m in links_of(q): cnt[m] = cnt.get(m, 0) + 1
            rec(S, cnt)
            for m in links_of(q):
                cnt[m] -= 1
                if cnt[m] == 0: del cnt[m]
            S.discard(q)
    cnt = {m: 1 for m in links_of(A)}
    rec({A}, cnt)
    bad = []; kinds = {}; pairs = {}
    for S in found:
        # contains a parallel plaquette at time 1 ?
        hasB = any(p[1] == 0 and p[2] == 1 and p[0][T] == 1 % sides[T] for p in S)
        k = classify(S, links_of)
        kinds[(k, hasB, len(S))] = kinds.get((k, hasB, len(S)), 0) + 1
        if hasB and k != 'cube':
            cnt2 = {}
            for p in S:
                for l in links_of(p): cnt2[l] = cnt2.get(l, 0) + 1
            nB = sum(1 for p in S if p[1] == 0 and p[2] == 1 and p[0][T] == 1 % sides[T])
            pairs[len(S)] = pairs.get(len(S), 0) + nB
            if len(S) < 10 or any(c != 2 for c in cnt2.values()):
                bad.append((len(S), k))
    return kinds, bad, len(seen), pairs

ok = True; t0 = time.time(); tot = 0; allk = {}; maxpairs = {}
for L1, L2, L3, P in itertools.product(range(LMIN, LMAX + 1), repeat=4):
    if L1 > L2: continue
    kinds, bad, ns, pairs = search((L1, L2, L3, P)); tot += 1
    for k, v in pairs.items(): maxpairs[k] = max(maxpairs.get(k, 0), v)
    for k, v in kinds.items(): allk[k] = max(allk.get(k, 0), v)
    if bad:
        ok = False; print("FAIL", (L1, L2, L3, P), sorted(bad)[:6], flush=True)
print(f"[gamma_sets_pair] KMAX={KMAX} sides {LMIN}..{LMAX}: {tot} tori, {time.time()-t0:.0f}s; max counts per (kind, has time-1 parallel B, size): {sorted(allk.items())}")
print("max #(non-cube Sigma, time-1 parallel B in Sigma) pairs per size:", maxpairs)
print("RESULT:", "PASS (every Gamma-set of size <= KMAX containing A and a time-1 parallel plaquette is a unit cube or has size 10 with every link in exactly 2 plaquettes)" if ok else "FAIL")
