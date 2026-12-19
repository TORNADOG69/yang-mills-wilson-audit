#!/usr/bin/env python3
"""Potential-function (BFS-on-links) bound for SU(2) Gamma-polymer sums, with Fernandez-Procacci closure.

Model (IC.md §2-§4):
  plaquette types  t (time-like), s (spatial);  label classes  h (j=1/2), hp (half-integer j>=3/2), i (integer j>=1).
  link types  T (temporal: 6 time-like plaquettes), S (spatial: 2 time-like + 4 spatial).
  per-plaquette weight z[ty,c] (activity x tilt), per-link factor e^{alpha_lt} * LF(composition):
     pure-h link with k plaquettes: sqrt(Catalan(k/2))   (Frobenius bound, Lemma H)
     otherwise: 2^{n_h (k-2)/(2k)}  (the d_j^{1/3}-per-incidence part of non-h plaquettes is in z[ty,hp], z[ty,i])
  admissible: k >= 2 and #half-integer plaquettes at the link even (centre symmetry, Lemma Z).
Queued-link states sigma = discovered composition. Potentials M_sigma, position factors B[ty,c,lt].
Conditions (Lemma P): M_sigma >= RHS_sigma(B, alpha); B[ty,c,lt] >= M_{fresh(ty,c),lt}; B[ty,c,lt] >= M_{sigma+(ty,c)}/M_sigma.
FP: 1 + M_empty(lt) <= e^{alpha_lt}.
Exact arithmetic option: pass mp.mpf values; all operations are + * / sqrt pow.
"""
import itertools, math
import mpmath as mp

CL = ('h', 'hp', 'i')
HALF = {'h': 1, 'hp': 1, 'i': 0}
CAT = {1: 1, 2: 2, 3: 5}
CAP = {'T': {'t': 6, 's': 0}, 'S': {'t': 2, 's': 4}}

def LF(comp, num):
    # comp: dict (ty,c)->count, final composition at the link
    k = sum(comp.values())
    if k < 2: return None
    nh = sum(v for (ty, c), v in comp.items() if c == 'h')
    nhalf = sum(v for (ty, c), v in comp.items() if HALF[c])
    if nhalf % 2: return None
    if nh == k:
        return num(CAT[k // 2]) ** num('0.5') if k // 2 in CAT else None
    return num(2) ** (num(nh) * (k - 2) / (2 * k))

def keys_for(lt):
    return [(ty, c) for ty in ('t', 's') for c in CL if CAP[lt][ty] > 0]

def all_states(lt):
    ks = keys_for(lt)
    out = []
    ranges = [range(CAP[lt][ty] + 1) for (ty, c) in ks]
    for v in itertools.product(*ranges):
        comp = dict(zip(ks, v))
        if any(sum(comp[(ty, c)] for c in CL if (ty, c) in comp) > CAP[lt][ty] for ty in ('t', 's')): continue
        out.append(tuple(v))
    return ks, out

STATES = {lt: all_states(lt) for lt in ('T', 'S')}

def multinom(n, parts):
    r = math.factorial(n)
    for p in parts: r //= math.factorial(p)
    return r // math.factorial(n - sum(parts))

def Zp(ty, c, via, z, B):
    if ty == 't':
        return z[(ty, c)] * (B[(ty, c, 'T')] * B[(ty, c, 'S')]**2 if via == 'T' else B[(ty, c, 'T')]**2 * B[(ty, c, 'S')])
    return z[(ty, c)] * B[(ty, c, 'S')]**3

def rhs(lt, sigma, z, B, ea, num, minsize=0):
    ks, _ = STATES[lt]
    comp0 = dict(zip(ks, sigma))
    avail = {ty: CAP[lt][ty] - sum(comp0[(ty, c)] for c in CL if (ty, c) in comp0) for ty in ('t', 's')}
    Z = {(ty, c): Zp(ty, c, lt, z, B) for (ty, c) in ks}
    tot = num(0)
    # choose counts per (ty, c)
    per_ty = {}
    for ty in ('t', 's'):
        opts = []
        if CAP[lt][ty] == 0: opts = [(tuple([0] * len(CL)), 1)]
        else:
            for v in itertools.product(range(avail[ty] + 1), repeat=len(CL)):
                if sum(v) <= avail[ty]: opts.append((v, multinom(avail[ty], v)))
        per_ty[ty] = opts
    for (vt, mt) in per_ty['t']:
        for (vs, ms) in per_ty['s']:
            add = {('t', c): vt[j] for j, c in enumerate(CL)}
            add.update({('s', c): vs[j] for j, c in enumerate(CL)})
            if sum(add.values()) < minsize: continue
            comp = {k_: comp0.get(k_, 0) + add[k_] for k_ in add}
            f = LF(comp, num)
            if f is None: continue
            term = num(mt * ms) * f * ea
            for k_, n_ in add.items():
                if n_: term *= Z[k_]**n_
            tot += term
    return tot

def potentials(z, B, ea, num):
    M = {}
    for lt in ('T', 'S'):
        ks, sts = STATES[lt]
        sts = sorted(sts, key=lambda s: -sum(s))
        Ml = {}
        for s in sts:
            if sum(s) == 0: continue
            val = rhs(lt, s, z, B[lt] if False else B, ea[lt], num)
            for j, (ty, c) in enumerate(ks):
                s2 = list(s); s2[j] += 1; s2 = tuple(s2)
                if s2 in Ml: val = max(val, Ml[s2] / B[(ty, c, lt)])
            Ml[s] = val
        M[lt] = Ml
    return M

def required_B(z, B, ea, num):
    """B' = max(fresh, ratios) implied by the potentials built from B; also link-root sums."""
    M = potentials(z, B, ea, num)
    Bn = {}
    for lt in ('T', 'S'):
        ks, sts = STATES[lt]
        for j, (ty, c) in enumerate(ks):
            fresh = tuple(1 if i == j else 0 for i in range(len(ks)))
            v = M[lt][fresh]
            for s, Ms in M[lt].items():
                s2 = list(s); s2[j] += 1; s2 = tuple(s2)
                if s2 in M[lt] and Ms > 0: v = max(v, M[lt][s2] / Ms)
            Bn[(ty, c, lt)] = v
    F = {lt: rhs(lt, tuple([0] * len(STATES[lt][0])), z, B, ea[lt], num, minsize=2) for lt in ('T', 'S')}
    return Bn, F, M

def solve(z, num=float, iters=400, B0=None):
    """Fixed-point iteration for (B, alpha). Returns (ok, B, ea, F, M)."""
    B = dict(B0) if B0 else {(ty, c, lt): num(1) for lt in ('T', 'S') for (ty, c) in keys_for(lt)}
    ea = {'T': num(1), 'S': num(1)}
    for _ in range(iters):
        Bn, F, M = required_B(z, B, ea, num)
        ean = {lt: 1 + F[lt] for lt in F}
        big = max(list(Bn.values()) + list(ean.values()))
        if big > 1e6: return False, B, ea, F, M
        diff = max(abs(Bn[k] - B[k]) / B[k] for k in B) + max(abs(ean[k] - ea[k]) for k in ea)
        B = {k: max(Bn[k], num(1e-30)) for k in Bn}; ea = ean
        if diff < 1e-12: break
    else:
        return False, B, ea, F, M
    return True, B, ea, F, M

def verify(z, B, ea, num, infl='1.000001'):
    """Rigorous check (in num arithmetic) of all Lemma P / FP inequalities with B, ea inflated slightly."""
    Bi = {k: num(B[k]) * num(infl) for k in B}
    eai = {k: num(ea[k]) * num(infl) for k in ea}
    Bn, F, M = required_B(z, Bi, eai, num)
    okB = all(Bn[k] <= Bi[k] for k in Bi)
    okF = all(1 + F[lt] <= eai[lt] for lt in F)
    return okB and okF, Bi, eai, F, M

def plaquette_root(ty, c, z, B, ea, M, num):
    """Sum over labelled polymers through a given plaquette of class c, type ty: z * prod over its 4 links of M_fresh."""
    tot = z[(ty, c)]
    lts = ('T', 'T', 'S', 'S') if ty == 't' else ('S',) * 4
    for lt in lts:
        ks, _ = STATES[lt]
        j = ks.index((ty, c)); fresh = tuple(1 if i == j else 0 for i in range(len(ks)))
        tot *= M[lt][fresh]
    return tot

BNH = 1.0   # multiplier on position factors of non-h classes (set by caller)
def Bdict(bT, bS, num=float):
    return {(ty, c, lt): num(bT if lt == 'T' else bS) * (num(1) if c == 'h' else num(BNH)) for lt in ('T', 'S') for (ty, c) in keys_for(lt)}

def feasible_fixedB(z, bT, bS, num=float, iters=200):
    global BNH
    """For fixed position factors, iterate alpha (monotone). Returns (ok, ea, F, M, slack) where slack>=0 means
    every fresh potential <= its B (ratio constraints hold by the top-down construction)."""
    B = Bdict(bT, bS, num)
    ea = {'T': num(1), 'S': num(1)}
    for _ in range(iters):
        M = potentials(z, B, ea, num)
        F = {lt: rhs(lt, tuple([0] * len(STATES[lt][0])), z, B, ea[lt], num, minsize=2) for lt in ('T', 'S')}
        ean = {lt: 1 + F[lt] for lt in F}
        if max(ean.values()) > 50: return False, ea, F, M, None
        if max(abs(ean[k] - ea[k]) for k in ea) < 1e-13: ea = ean; break
        ea = ean
    else:
        return False, ea, F, M, None
    ea = {k: v * (1 + num(10)**-8) for k, v in ea.items()}          # step above the fixed point
    F = {lt: rhs(lt, tuple([0] * len(STATES[lt][0])), z, B, ea[lt], num, minsize=2) for lt in ('T', 'S')}
    if any(1 + F[lt] > ea[lt] for lt in F): return False, ea, F, None, None   # FP condition 1+F <= e^alpha, exact check
    M = potentials(z, B, ea, num)
    slack = min(B[(ty, c, lt)] - M[lt][tuple(1 if i == j else 0 for i in range(len(STATES[lt][0])))]
                for lt in ('T', 'S') for j, (ty, c) in enumerate(STATES[lt][0]))
    return slack >= 0, ea, F, M, slack

def best_B(z, grid=None, num=float):
    grid = grid or [1 + 0.02 * k for k in range(0, 60)]
    best = None
    for bT in grid:
        for bS in grid:
            ok, ea, F, M, sl = feasible_fixedB(z, bT, bS, num)
            if ok and (best is None or sl > best[0]): best = (sl, bT, bS, ea, F, M)
    return best
