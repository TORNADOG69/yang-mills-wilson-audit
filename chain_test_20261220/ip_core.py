"""Exact momentum-sector diagonalisation of an Ising-type chain, and the shear-lane
spectral atoms for a momentum-q local source.

H = -J sum Z_j Z_{j+1} - J2 sum Z_j Z_{j+2} - g sum X_j - hz sum Z_j   (periodic, L sites)
K = exp(-tau H), tau = 1 (so b = 1 step = 1 unit of 1/energy).
Source S = sum_j sin(q j + s) o_j, o_j in {zz: Z_j Z_{j+1}, z: Z_j, x: X_j}, q = 2 pi n / L, 2q != 0 mod 2pi.
Then |S_ab|^2 = (|<a|O_q|b>|^2 + |<a|O_q^dag|b>|^2)/4 (s drops out) and
B(H-x) = (1/(2Z)) sum_{O_q pairs (a<-b)} |M_ab|^2 e^{-H(E_a+E_b)} cosh(Delta x).
Translation T: (T s)_j = s_{j-1} (rotate bits left).  |r,k> = sqrt(R_r)/L sum_n e^{-ikn} T^n |r>.
"""
import numpy as np


def rotl(s, n, L):
    n %= L
    mask = (1 << L) - 1
    return ((s << n) | (s >> (L - n))) & mask if n else s


class Chain:
    def __init__(self, L, J=1.0, g=1.5, hz=0.0, J2=0.0):
        self.L, self.J, self.g, self.hz, self.J2 = L, J, g, hz, J2
        N = 1 << L
        s = np.arange(N, dtype=np.int64)
        rots = np.empty((L, N), dtype=np.int64)
        for n in range(L):
            rots[n] = rotl(s, n, L)
        nstar = np.argmin(rots, axis=0)
        self.rep_of = rots[nstar, s]
        self.shift_of = (L - nstar) % L            # s = T^shift rep
        reps = np.unique(self.rep_of)
        self.reps = reps
        R = np.full(len(reps), L)
        for n in range(L - 1, 0, -1):
            R[rots[n, reps] == reps] = n
        self.R = R
        self.rep_index = -np.ones(N, dtype=np.int64)
        self.rep_index[reps] = np.arange(len(reps))
        bits = ((reps[:, None] >> np.arange(L)[None, :]) & 1)
        self.z = 1 - 2 * bits                       # z_j = +1 for bit 0
        z = self.z
        zz = z * np.roll(z, -1, axis=1)
        zz2 = z * np.roll(z, -2, axis=1)
        self.Ediag = -J * zz.sum(1) - J2 * zz2.sum(1) - hz * z.sum(1)
        # flips
        flips = reps[:, None] ^ (1 << np.arange(L))[None, :]
        self.flip_rep = self.rep_index[self.rep_of[flips]]
        self.flip_shift = self.shift_of[flips]
        self.sectors = {}

    def allowed(self, kappa):
        return np.nonzero((kappa * self.R) % self.L == 0)[0]

    def solve(self, kappa):
        if kappa in self.sectors:
            return self.sectors[kappa]
        L = self.L
        idx = self.allowed(kappa)
        n = len(idx)
        loc = -np.ones(len(self.reps), dtype=np.int64)
        loc[idx] = np.arange(n)
        k = 2 * np.pi * kappa / L
        Hm = np.zeros((n, n), dtype=complex)
        Hm[np.arange(n), np.arange(n)] = self.Ediag[idx]
        cols = np.repeat(np.arange(n), L)
        rp = self.flip_rep[idx].ravel()
        sh = self.flip_shift[idx].ravel()
        rows = loc[rp]
        ok = rows >= 0          # |r',k> = 0 when r' is not allowed at this k
        val = -self.g * np.exp(1j * k * sh) * np.sqrt(self.R[idx][cols] / self.R[rp])
        np.add.at(Hm, (rows[ok], cols[ok]), val[ok])
        herm = np.abs(Hm - Hm.conj().T).max()
        assert herm < 1e-10, herm
        E, V = np.linalg.eigh(Hm)
        self.sectors[kappa] = (idx, E, V)
        return self.sectors[kappa]

    def dq(self, n, op):
        """d_q(r) = sum_j e^{iqj} o_j(r) for diagonal ops."""
        q = 2 * np.pi * n / self.L
        ph = np.exp(1j * q * np.arange(self.L))
        if op == 'zz':
            o = self.z * np.roll(self.z, -1, axis=1)
        elif op == 'z':
            o = self.z
        else:
            raise ValueError
        return o @ ph

    def source_block(self, kappa, n, op):
        """M = <a in kappa-n | O_q | b in kappa>, returns (E_out, E_in, M)."""
        L = self.L
        idx_in, E_in, V_in = self.solve(kappa % L)
        idx_out, E_out, V_out = self.solve((kappa - n) % L)
        if op in ('zz', 'z'):
            d = self.dq(n, op)
            # O_q |r,k> = d(r) |r,k-q>; d(r) = 0 if r not allowed in k-q
            loc_out = -np.ones(len(self.reps), dtype=np.int64)
            loc_out[idx_out] = np.arange(len(idx_out))
            pos = loc_out[idx_in]
            bad = pos < 0
            assert np.abs(d[idx_in][bad]).max(initial=0) < 1e-9
            A = np.zeros((len(idx_out), len(idx_in)), dtype=complex)
            good = ~bad
            A[pos[good], np.nonzero(good)[0]] = d[idx_in][good]
        elif op == 'x':
            # O_q = sum_j e^{iqj} X_j.  X_j T^m |r> = T^m X_{j-m} |r>; sum_j e^{iqj} X_j T^m|r>
            # = e^{iqm} T^m sum_j e^{iqj} X_j |r>.  So O_q|r,k> = c_r sum_m e^{-i(k-q)m} T^m sum_j e^{iqj} X_j |r>
            # and X_j r = T^{l} r'  gives  e^{iqj} e^{i(k-q) l} sqrt(R_r/R_r') |r',k-q>.
            q = 2 * np.pi * n / L
            k = 2 * np.pi * kappa / L
            loc_out = -np.ones(len(self.reps), dtype=np.int64)
            loc_out[idx_out] = np.arange(len(idx_out))
            nin = len(idx_in)
            cols = np.repeat(np.arange(nin), L)
            jj = np.tile(np.arange(L), nin)
            rp = self.flip_rep[idx_in].ravel()
            sh = self.flip_shift[idx_in].ravel()
            rows = loc_out[rp]
            val = np.exp(1j * q * jj) * np.exp(1j * (k - q) * sh) * np.sqrt(self.R[idx_in][cols] / self.R[rp])
            ok = rows >= 0
            A = np.zeros((len(idx_out), nin), dtype=complex)
            np.add.at(A, (rows[ok], cols[ok]), val[ok])
            # entries with rows<0 must cancel when summed (checked against brute force)
        M = V_out.conj().T @ A @ V_in
        return E_out, E_in, M


def brute(L, J, g, hz, J2, n, op, s, P, t):
    """Full-space check of B(t) up to normalisation-free constant (returns B(t) with Z)."""
    N = 1 << L
    st = np.arange(N)
    bits = (st[:, None] >> np.arange(L)[None, :]) & 1
    z = 1 - 2 * bits
    zz = z * np.roll(z, -1, axis=1)
    zz2 = z * np.roll(z, -2, axis=1)
    Hm = np.diag((-J * zz.sum(1) - J2 * zz2.sum(1) - hz * z.sum(1)).astype(float))
    for j in range(L):
        Hm[st ^ (1 << j), st] += -g
    q = 2 * np.pi * n / L
    f = np.sin(q * np.arange(L) + s)
    if op == 'zz':
        S = np.diag(zz @ f)
    elif op == 'z':
        S = np.diag(z @ f)
    else:
        S = np.zeros((N, N))
        for j in range(L):
            S[st ^ (1 << j), st] += f[j]
    E, V = np.linalg.eigh(Hm)
    E0 = E[0]
    E = E - E0
    Sm = V.T @ S @ V
    w = np.exp(-(P - t) * E)[:, None] * np.exp(-t * E)[None, :]
    return (w * Sm ** 2).sum() / np.exp(-P * E).sum(), E0
