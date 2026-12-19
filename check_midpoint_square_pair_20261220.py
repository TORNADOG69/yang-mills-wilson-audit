#!/usr/bin/env python3
"""Explicit pair of PSD reversible models with identical same-period readings B(t), t=0..P,
but different omega_delta(0).  P=4 (H=2), b=1, delta=1.  Each model: diagonal K, vacuum E=0
(even), odd states |a> with E_a = Delta_a, S = sum_a s_a(|0><a| + |a><0|) (odd under the
reflection, <0|S|0> = 0). Then B(H-x) = sum_a 2 rho_a cosh(Delta_a x), rho_a = e^{-H E_a} s_a^2/Z,
so any positive atoms (Delta_a, rho_a) are realised by choosing s_a^2 = rho_a Z e^{H E_a}."""
import mpmath as mp
mp.mp.dps = 40
P, H, b, d = 4, 2, 1, mp.mpf(1)
a = mp.cosh(mp.mpf('1.05'))   # model B's lowest atom sits strictly above delta
# model A: z-atoms (z = cosh Delta) with weights w (w = 2 rho)
A = [(mp.mpf('1.2'), mp.mpf(1)), (mp.mpf(3), mp.mpf(1))]
m = [mp.fsum(w * z ** k for z, w in A) for k in range(3)]
c1 = m[1] - a * m[0]; c2 = m[2] - 2 * a * m[1] + a * a * m[0]
t = a + c2 / c1; w2 = c1 ** 2 / c2; w1 = m[0] - w2
Bm = [(a, w1), (t, w2)]
assert w1 > 0 and w2 > 0
def realise(atoms):  # energies and |S_0a|^2
    E = [mp.acosh(z) for z, _ in atoms]
    Z = 1 + mp.fsum(mp.e ** (-P * e) for e in E)
    s2 = [w / 2 * Z * mp.e ** (H * e) for (z, w), e in zip(atoms, E)]
    return E, s2, Z
def readings(atoms):
    E, s2, Z = realise(atoms)
    return [mp.fsum(s * (mp.e ** (-(P - tt) * e) + mp.e ** (-tt * e)) for e, s in zip(E, s2)) / Z
            for tt in range(P + 1)]
def omega(atoms):
    nu = [(mp.acosh(z), w * 2 * (mp.cosh(b * mp.acosh(z)) - 1)) for z, w in atoms]
    return mp.fsum(v for D, v in nu if D < d) / mp.fsum(v for D, v in nu)
def MP(atoms):
    R = readings(atoms); BH = R[H]; FH = 2 * (R[H - b] - R[H])
    return 2 * (mp.cosh(b * d) - 1) * BH / FH
for name, at in (('A', A), ('B', Bm)):
    print(name, 'Deltas', [mp.nstr(mp.acosh(z), 8) for z, _ in at],
          'B(t)', [mp.nstr(v, 20) for v in readings(at)], 'omega0', mp.nstr(omega(at), 8), 'MP', mp.nstr(MP(at), 8))
print('max |B_A(t)-B_B(t)| =', mp.nstr(max(abs(x - y) for x, y in zip(readings(A), readings(Bm))), 3))
