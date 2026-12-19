#!/usr/bin/env python3
"""Finite check (Lemma N2 of N.md): on every torus Z_L1 x Z_L2 x Z_L3 x Z_P with L_i in {3..7}, P in {4..7}
(7 stands for every side >= 7 and for Z, see N.md), every set S of <= KMAX plaquettes containing the spatial plaquette
A = p(0) in plane (1,2) such that every link of S lies in >= 2 plaquettes of S, and that is produced by the complete
partner-DFS, is the boundary of a unit 3-cube.  Prints PASS/FAIL and the counts.
Usage: python3 gamma_sets.py [KMAX=8]"""
import sys, itertools
KMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 8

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
    return plaq, links_of, plaqs_of_link

def is_unit_cube(S, links_of):
    # boundary of a unit 3-cube: 6 plaquettes, 12 links each covered exactly twice, spanning exactly 3 directions
    if len(S) != 6: return False
    dirs = set()
    cnt = {}
    for p in S:
        dirs |= {p[1], p[2]}
        for l in links_of(p): cnt[l] = cnt.get(l, 0) + 1
    return len(dirs) == 3 and len(cnt) == 12 and all(c == 2 for c in cnt.values())

def search(sides):
    plaq, links_of, plaqs_of_link = make(sides)
    A = plaq((0, 0, 0, 0), 0, 1)
    found = set(); nodes = [0]
    def rec(S, order, cnt):
        nodes[0] += 1
        under = [l for p in order for l in links_of(p) if cnt[l] == 1]
        if not under:
            found.add(frozenset(S)); return
        if len(set(under)) > 4 * (KMAX - len(S)): return     # each new plaquette covers <= 4 links
        l = under[0]
        for q in plaqs_of_link(l):
            if q in S: continue
            S.add(q); order.append(q)
            for m in links_of(q): cnt[m] = cnt.get(m, 0) + 1
            rec(S, order, cnt)
            for m in links_of(q): cnt[m] -= 1
            S.discard(q); order.pop()
    cnt = {}
    for m in links_of(A): cnt[m] = 1
    rec({A}, [A], cnt)
    # the 4 unit cubes through A: 3-spaces (1,2,r) with r in {3, t}, on either side of A
    cubes = set()
    for r in (2, 3):
        for s0 in (0, -1):
            o = [0, 0, 0, 0]; o[r] = s0 % sides[r]; o = tuple(o)
            def e(y, d):
                z = list(y); z[d] = (z[d] + 1) % sides[d]; return tuple(z)
            C = {plaq(o, 0, 1), plaq(e(o, r), 0, 1), plaq(o, 0, r), plaq(e(o, 1), 0, r), plaq(o, 1, r), plaq(e(o, 0), 1, r)}
            cubes.add(frozenset(C))
    assert all(is_unit_cube(C, links_of) and A in C for C in cubes) and len(cubes) == 4
    bad = [S for S in found if S not in cubes]
    if not bad and found != cubes: bad = ['missing cube']
    return found, bad, nodes[0]

ok = True; tot = 0; ncubes = set()
for L1, L2, L3, P in itertools.product(range(3, 8), range(3, 8), range(3, 8), range(4, 8)):
    if L1 > L2: continue           # axes 1,2 (the plane of A) are interchangeable
    found, bad, nodes = search((L1, L2, L3, P))
    tot += 1; ncubes.add(len(found))
    if bad:
        ok = False; print("non-cube Gamma-set", (L1, L2, L3, P), sorted(len(S) for S in bad)[:5])
print(f"[gamma_sets] KMAX={KMAX}: {tot} tori checked; Gamma-sets found per torus: {sorted(ncubes)};"
      f" found sets == the 4 unit cubes through A: {'PASS' if ok else 'FAIL'}")
