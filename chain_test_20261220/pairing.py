"""Pairing ratios (mu-weights rho = e^{-H(Ea+Eb)}|M|^2/Z, midpoint x = 0) and F-weights.
python3 pairing.py MODEL OP QMODE Ls Ps
Columns: L P | Wth_mu/L  Wv_mu/L  Wv2_mu/L | K_mu = Wth_mu/Wv2_mu  Kall_mu = Wth_mu/Wv_mu | K_F = Fth/Fv2  Kall_F = Fth/Fv
Wth: thermal (no ground-state leg) atoms with |Delta| < delta; Wv: vacuum row (one leg = ground state);
Wv2: vacuum row with Delta >= 2m (m = gap) - 1e-9 = multi-particle part (the free-field 'crossing partner' part).
Free field (Prop FF1): Wth_mu (all thermal, not only small) = Wv_mu exactly."""
import sys, numpy as np
from ip_core import Chain
from ip_atoms import collect, lowest_in_support, flatten
exec(open('scan.py').read().split('model, op, qm')[0].split('from ip_atoms')[1].split('\n', 1)[1])  # MODELS
model, op, qm = sys.argv[1], sys.argv[2], sys.argv[3]
Ls = [int(v) for v in sys.argv[4].split(',')]; Ps = [int(v) for v in sys.argv[5].split(',')]
J, g, hz, J2, tau = MODELS[model]
print(f'# pairing model {model} J={J} g={g} hz={hz} J2={J2} tau={tau} op={op} q={qm}')
print('# L n P | m eps_lo | Wth/L Wv/L Wv2/L Wthall/L | K_mu Kall_mu Kthall_mu | K_F Kall_F')
for L in Ls:
    n = {'pi2': L // 4 if L % 4 == 0 else None, '2pi3': L // 3 if L % 3 == 0 else None, 'min': 1}.get(qm, None)
    if n is None and qm.startswith('n'): n = int(qm[1:])
    if n is None: continue
    ch = Chain(L, J, g, hz, J2)
    info = collect(ch, n, op, tau)
    eps = lowest_in_support(info); delta = eps / 2; m = info['gap']
    fl = flatten(info, Hmin=min(Ps) // 2, eps_ref=eps) if L >= 15 else flatten(info)
    del info['blocks']
    lr = fl['lA'] - np.log(2 * (np.cosh(fl['D']) - 1))   # log |M|^2
    Eall = np.concatenate([ch.sectors[k][1] for k in range(L)]); Eall = tau * (Eall - Eall.min()); ch.sectors = {}
    small = fl['D'] < delta; vac = fl['vac']; vac2 = vac & (fl['D'] >= 2 * m - 1e-9)
    for P in Ps:
        H = P // 2
        lZ = np.log(np.exp(-P * Eall).sum())
        rho = np.exp(lr - H * fl['Es'] - lZ)
        phi = rho * 2 * (np.cosh(fl['D']) - 1)
        Wth = rho[small & ~vac].sum(); Wv = rho[vac].sum(); Wv2 = rho[vac2].sum(); Wtha = rho[~vac].sum()
        Fth = phi[small & ~vac].sum(); Fv = phi[vac].sum(); Fv2 = phi[vac2].sum()
        sd = lambda a, b_: a / b_ if b_ > 0 else np.inf
        print(f'{L:3d} {n:2d} {P:3d} | {m:.4f} {eps:.4f} | {Wth/L:.3e} {Wv/L:.3e} {Wv2/L:.3e} {Wtha/L:.3e} | '
              f'{sd(Wth,Wv2):.3e} {sd(Wth,Wv):.3e} {sd(Wtha,Wv):.3e} | {sd(Fth,Fv2):.3e} {sd(Fth,Fv):.3e}', flush=True)
