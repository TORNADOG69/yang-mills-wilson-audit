"""Checks for Wilson-Electric-Sum-Rule-Ladder-2026-12-10.md.

Part 1 builds the exact SU(2) rotor Hamiltonian H = sum_l D_l - tau sum_p s_p on a periodic
ladder of N faces, in the gauge-invariant spin-network basis (all vertices
trivalent, so each allowed spin labelling is one state). Spins are stored as
m = 2j. Truncation: m_l <= M on every link. Basis = sector connected to the
strong-coupling vacuum by plaquette moves. Tests: pointwise plaquette
action at random link variables, gauge invariance, symmetry, second-order
vacuum energy and the free gap. Part 2 checks the electric sum rule
<psi_n,(D-b)psi_n> = Delta_n - tau dDelta_n/dtau on the ladder and in the
one-face sector of check_hamiltonian_rotor_20261210.py. Part 3 compares one-
rung and block quotients on 3 and 4 faces. Numerical checks only.
"""
import numpy as np
from functools import lru_cache
from scipy.linalg import expm, null_space
import scipy.sparse as sp
import scipy.sparse.linalg as sla
from scipy.linalg import eigh

# ---------- SU(2) representation data ----------
@lru_cache(None)
def gens(m):
    j = m / 2
    ms = j - np.arange(m + 1)
    Jz = np.diag(ms).astype(complex)
    Jp = np.zeros((m + 1, m + 1), complex)
    for k in range(1, m + 1):
        mm = ms[k]
        Jp[k - 1, k] = np.sqrt(j * (j + 1) - mm * (mm + 1))
    Jm = Jp.conj().T
    Jx = (Jp + Jm) / 2
    Jy = (Jp - Jm) / 2j
    return Jx, Jy, Jz, Jp, Jm


def Drep(m, U):
    """D^j(U) for U in SU(2), with D^{1/2}(U) = U."""
    if m == 0:
        return np.ones((1, 1), complex)
    # U = exp(-i theta n.sigma/2)
    w, v = np.linalg.eig(U)
    L = v @ np.diag(np.log(w)) @ np.linalg.inv(v)  # = -i theta n.sigma/2
    Jx, Jy, Jz, _, _ = gens(1)
    sx, sy, sz = 2 * Jx, 2 * Jy, 2 * Jz
    # L = -i (a sx + b sy + c sz)/2 * ... solve coefficients
    a = np.real(1j * np.trace(L @ sx))
    b = np.real(1j * np.trace(L @ sy))
    c = np.real(1j * np.trace(L @ sz))
    # L = -i (a sx + b sy + c sz)/2  since tr(sx sx)=2
    Gx, Gy, Gz, _, _ = gens(m)
    return expm(-1j * (a * Gx + b * Gy + c * Gz))


@lru_cache(None)
def fuse(m, h=1):
    """Isometries C^J: V_J -> V_j (x) V_h with (D^j x D^h) C = C D^J.
    Returns dict M -> matrix of shape ((m+1)(h+1), M+1)."""
    Jx1, Jy1, Jz1, Jp1, Jm1 = gens(m)
    Jx2, Jy2, Jz2, Jp2, Jm2 = gens(h)
    I1, I2 = np.eye(m + 1), np.eye(h + 1)
    Jz = np.kron(Jz1, I2) + np.kron(I1, Jz2)
    Jp = np.kron(Jp1, I2) + np.kron(I1, Jp2)
    Jm = np.kron(Jm1, I2) + np.kron(I1, Jm2)
    out = {}
    for M in range(abs(m - h), m + h + 1, 2):
        J = M / 2
        wz = np.isclose(np.real(np.diag(Jz)), J)
        P = np.eye(len(wz))[:, wz]
        ns = null_space(Jp @ P)
        assert ns.shape[1] == 1
        top = P @ ns[:, 0]
        cols = [top]
        mm = J
        for _ in range(M):
            nxt = Jm @ cols[-1] / np.sqrt(J * (J + 1) - mm * (mm - 1))
            cols.append(nxt)
            mm -= 1
        out[M] = np.array(cols).T
    return out


@lru_cache(None)
def intertwiner(ms, outs):
    """Normalized invariant tensor for a vertex with slots of spins ms
    (tuple of m=2j); outs[i] True if the vertex is the source of link i.
    Returns None if no invariant exists."""
    dims = [m + 1 for m in ms]
    tot = int(np.prod(dims))
    rows = []
    for g in range(3):
        X = np.zeros((tot, tot), complex)
        for i, (m, o) in enumerate(zip(ms, outs)):
            Gi = gens(m)[g]
            op = Gi.T if o else -Gi
            mats = [np.eye(d) for d in dims]
            mats[i] = op
            K = mats[0]
            for Mx in mats[1:]:
                K = np.kron(K, Mx)
            X += K
        rows.append(X)
    ns = null_space(np.vstack(rows), rcond=1e-10)
    if ns.shape[1] == 0:
        return None
    assert ns.shape[1] == 1, (ms, ns.shape)
    v = ns[:, 0]
    k = np.argmax(np.abs(v) > 1e-8)  # first nonzero component made real positive
    v = v * np.exp(-1j * np.angle(v[k]))
    return v.reshape(dims)


# U^{-1} = A U^T B for all U in SU(2)
EPS = np.array([[0, 1], [-1, 0]], complex)
A_INV = EPS.T
B_INV = EPS


class Ladder:
    def __init__(self, N, M):
        assert N >= 2
        self.N, self.M = N, M
        # links: rung k: 3k, top rail k: 3k+1, bottom rail k: 3k+2
        self.nl = 3 * N
        src, tgt = {}, {}
        for k in range(N):
            src[3 * k], tgt[3 * k] = ("T", k), ("B", k)
            src[3 * k + 1], tgt[3 * k + 1] = ("T", k), ("T", (k + 1) % N)
            src[3 * k + 2], tgt[3 * k + 2] = ("B", k), ("B", (k + 1) % N)
        self.src, self.tgt = src, tgt
        self.verts = [("T", k) for k in range(N)] + [("B", k) for k in range(N)]
        self.vlinks = {v: [l for l in range(self.nl) if src[l] == v or tgt[l] == v] for v in self.verts}
        # faces as cyclic (link, forward) lists
        self.faces = []
        for k in range(N):
            kp = (k + 1) % N
            self.faces.append([(3 * k + 1, True), (3 * kp, True), (3 * k + 2, False), (3 * k, False)])
        self._cache = {}
        self._build()

    def vertex_tensor(self, v, spins):
        ls = self.vlinks[v]
        return intertwiner(tuple(spins[l] for l in ls), tuple(self.src[l] == v for l in ls))

    def allowed(self, spins):
        return all(self.vertex_tensor(v, spins) is not None for v in self.verts)

    # ----- plaquette action -----
    def face_moves(self, f, spins):
        """Return list of (new_spins, coefficient) for s_p = Tr(U_p)/2 acting on
        the normalized state |spins>."""
        face = self.faces[f]
        n = len(face)
        # slot maps at each face vertex: vertex between position k and k+1
        res = []
        links = [l for l, _ in face]
        for signs in np.ndindex(*(2,) * n):
            new = list(spins)
            ok = True
            for (l, _), s in zip(face, signs):
                new[l] = spins[l] + (1 if s else -1)
                if new[l] < 0 or new[l] > self.M:
                    ok = False
            if not ok:
                continue
            new = tuple(new)
            coef = 0.5
            for k in range(n):
                lk, fk = face[k]
                lk1, fk1 = face[(k + 1) % n]
                # vertex where link k exits and link k+1 enters
                v = self.tgt[lk] if fk else self.src[lk]
                assert v == (self.src[lk1] if fk1 else self.tgt[lk1])
                exitm = np.eye(2) if fk else B_INV          # [slot of lk at v, alpha]
                enterm = np.eye(2) if fk1 else A_INV        # [alpha, slot of lk1 at v]
                K = exitm @ enterm
                coef *= self._vcoef_cached(v, spins, new, lk, lk1, K, fk, fk1)
                if coef == 0:
                    break
            if coef != 0:
                for l in links:
                    coef *= np.sqrt((spins[l] + 1) / (new[l] + 1))
                res.append((new, coef))
        return res

    def _vcoef_cached(self, v, spins, new, la, lb, K, fa, fb):
        ls = self.vlinks[v]
        key = (tuple(self.src[l] == v for l in ls), tuple(spins[l] for l in ls),
               tuple(new[l] for l in ls), ls.index(la), ls.index(lb), fa, fb)
        c = self._cache.get(key)
        if c is None:
            c = self._vertex_coef(v, spins, new, la, lb, K)
            self._cache[key] = c
        return c

    def _vertex_coef(self, v, spins, new, la, lb, K):
        ls = self.vlinks[v]
        iota = self.vertex_tensor(v, spins)
        iota_new = self.vertex_tensor(v, new)
        if iota_new is None:
            return 0.0
        T = iota
        # contract each face link slot with the fusion map
        Fs = {}
        for l in (la, lb):
            C = fuse(spins[l])[new[l]].reshape(spins[l] + 1, 2, new[l] + 1)
            Fs[l] = C if self.src[l] == v else C.conj()
        ia, ib = ls.index(la), ls.index(lb)
        ic = [i for i in range(3) if i not in (ia, ib)][0]
        # T[a0,a1,a2] -> new tensor
        letters = "abc"
        newl = "ABC"
        sub = {ia: letters[ia], ib: letters[ib], ic: letters[ic]}
        expr_in = "abc"
        Fa = f"{letters[ia]}x{newl[ia]}"
        Fb = f"{letters[ib]}y{newl[ib]}"
        out = "".join(newl[i] if i != ic else letters[ic] for i in range(3))
        Tn = np.einsum(f"{expr_in},{Fa},{Fb},xy->{out}", T, Fs[la], Fs[lb], K)
        return np.vdot(iota_new, Tn)

    def _build(self):
        vac = tuple([0] * self.nl)
        index = {vac: 0}
        states = [vac]
        rows, cols, vals = [], [], []
        i = 0
        while i < len(states):
            s = states[i]
            for f in range(len(self.faces)):
                for new, c in self.face_moves(f, s):
                    if abs(c) < 1e-14:
                        continue
                    if new not in index:
                        index[new] = len(states)
                        states.append(new)
                    rows.append(index[new]); cols.append(i); vals.append(c)
            i += 1
        self.states = np.array(states)
        self.index = index
        n = len(states)
        self.S = sp.csr_matrix((vals, (rows, cols)), shape=(n, n))
        m = self.states
        self.Dl = m * (m + 2) / 2.0  # per-link Casimir energy, shape (n, nl)
        self.D = self.Dl.sum(1)

    def H(self, tau):
        return sp.diags(self.D) - tau * self.S

    # ----- pointwise evaluation for testing -----
    def evaluate(self, spins, Us):
        """Normalized spin-network function at link variables Us."""
        # build tensor network: for each link D^j(U)_{a b}, a at source vertex
        val_tensors = []
        idx = {}
        letters = iter("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ")
        for l in range(self.nl):
            idx[(l, "s")] = next(letters)
            idx[(l, "t")] = next(letters)
        ops, terms = [], []
        for l in range(self.nl):
            ops.append(Drep(spins[l], Us[l]) * np.sqrt(spins[l] + 1))
            terms.append(idx[(l, "s")] + idx[(l, "t")])
        for v in self.verts:
            ls = self.vlinks[v]
            ops.append(self.vertex_tensor(v, spins))
            terms.append("".join(idx[(l, "s" if self.src[l] == v else "t")] for l in ls))
        return np.einsum(",".join(terms) + "->", *ops, optimize=True)


def haar(rng):
    q = rng.normal(size=4)
    q /= np.linalg.norm(q)
    a, b, c, d = q
    return np.array([[a + 1j * d, c + 1j * b], [-c + 1j * b, a - 1j * d]])




def window(L, tau, Ecut, k=30):
    H = L.H(tau)
    assert abs(H.imag).max() < 1e-12
    H = H.real
    while True:
        k = min(k, len(L.states) - 2)
        E, V = sla.eigsh(H, k=k, which="SA", tol=1e-10)
        o = np.argsort(E)
        E, V = E[o], V[:, o]
        if E[-1] - E[0] > Ecut + 1e-6 or k == len(L.states) - 2:
            break
        k *= 2
    G = E - E[0]
    idx = np.where((G > 1e-9) & (G <= Ecut))[0]
    assert G[idx[-1] + 1] - G[idx[-1]] > 1e-7  # window ends at a spectral gap
    return E, V, idx


def quotient(E, V, idx, a):
    v0 = V[:, 0]
    A = a - v0 @ (a * v0)
    W = V[:, idx]
    return max(abs(eigh(W.T @ (A[:, None] * W), np.diag(E[idx] - E[0]), eigvals_only=True)))


if __name__ == "__main__":
    from scipy.linalg import eigh
    import scipy.sparse.linalg as sla
    rng = np.random.default_rng(20261210)

    # ---- Part 1: validation ----
    for N, M in ((2, 3), (3, 2)):
        L = Ladder(N, M)
        assert abs(L.S - L.S.conj().T).max() < 1e-12
        for _ in range(2):
            Us = [haar(rng) for _ in range(L.nl)]
            g = {v: haar(rng) for v in L.verts}
            Ug = [g[L.src[l]] @ Us[l] @ np.linalg.inv(g[L.tgt[l]]) for l in range(L.nl)]
            for s in L.states[:30]:
                s = tuple(int(x) for x in s)
                v0 = L.evaluate(s, Us)
                assert abs(v0 - L.evaluate(s, Ug)) < 1e-9
                if max(s) < M:
                    for f, face in enumerate(L.faces):
                        W = np.eye(2)
                        for l, fw in face:
                            W = W @ (Us[l] if fw else np.linalg.inv(Us[l]))
                        rhs = sum(c * L.evaluate(new, Us) for new, c in L.face_moves(f, s))
                        assert abs(0.5 * np.trace(W) * v0 - rhs) < 1e-9
    for N in (2, 3):
        L = Ladder(N, 3)
        E = np.sort(sla.eigsh(L.H(0.1).real, k=3, which="SA")[0])
        assert abs(E[0] + N * 0.01 / 24) < 1e-6
        E0 = np.sort(np.linalg.eigvalsh(L.H(0.0).toarray().real))
        assert abs(E0[1] - 6) < 1e-12
    print("ladder: pointwise plaquette, gauge, symmetry, E0 and free gap checks pass")

    # ---- Part 2: sum rule ----
    L = Ladder(3, 4)
    for tau in (0.5, 2.0, 6.0):
        h = 1e-4
        sp_ = lambda t: np.sort(sla.eigsh(L.H(t).real, k=6, which="SA", tol=1e-13)[0])
        E, V, idx = window(L, tau, 13)
        Ep, Em = sp_(tau + h), sp_(tau - h)
        dgap = ((Ep[1] - Ep[0]) - (Em[1] - Em[0])) / (2 * h)
        b = V[:, 0] @ (L.D * V[:, 0])
        assert abs(E[2] - E[1]) > 1e-6  # lowest excitation simple here
        lhs = V[:, 1] @ (L.D * V[:, 1]) - b
        assert abs(lhs - ((E[1] - E[0]) - tau * dgap)) < 1e-6, (tau, lhs)
        assert quotient(E, V, idx, L.D) >= abs(lhs) / (E[1] - E[0]) - 1e-9
    face = []
    for tau in (2, 32, 512, 8192):
        def one_face(t, Mc=600):
            m = np.arange(Mc + 1)
            F = np.diag(np.full(Mc, 0.5), 1)
            return eigh(np.diag(4 * m * (m + 2) / 2) - t * (F + F.T)), 4 * m * (m + 2) / 2
        (E, S), D = one_face(tau)
        h = tau * 1e-4
        (Ep, _), _ = one_face(tau + h)
        (Em, _), _ = one_face(tau - h)
        ratio = (S[:, 1] @ (D * S[:, 1]) - S[:, 0] @ (D * S[:, 0])) / (E[1] - E[0])
        slope = ((Ep[1] - Ep[0]) - (Em[1] - Em[0])) / (2 * h) * tau / (E[1] - E[0])
        assert abs(ratio - (1 - slope)) < 1e-6
        face.append(ratio)
    assert abs(face[-1] - 0.5) < 0.01 and abs(face[0] - 0.9286) < 1e-3
    print("sum rule: ladder and one-face checks pass; one-face total ratio",
          [round(float(x), 3) for x in face])

    # ---- Part 3: one-rung and block quotients ----
    res = {}
    for N, M in ((3, 3), (3, 4), (4, 4)):
        L = Ladder(N, M)
        for tau in (1.0, 4.0):
            E, V, idx = window(L, tau, 13)
            r = [quotient(E, V, idx, L.Dl[:, 0:3 * b:3].sum(1)) for b in range(1, N + 1)]
            res[N, M, tau] = r
            print(f"N={N} M={M} tau={tau}: one rung {r[0]:.4f}, blocks {[round(float(x), 4) for x in r[1:]]}")
    for tau in (1.0, 4.0):
        assert abs(res[3, 3, tau][0] - res[3, 4, tau][0]) < 2e-3          # cutoff
        assert abs(res[3, 4, tau][0] - res[4, 4, tau][0]) < 2e-3          # N = 3 vs 4
        r = res[4, 4, tau]
        assert abs(r[1] / r[0] - 2) < 0.1 and r[3] < 1.1 * r[1]            # saturation near 2 rungs
        assert r[3] < 0.6 * 4 * r[0]                                         # triangle loses about 2x
    print("block quotients saturate near two rungs; all checks pass")
