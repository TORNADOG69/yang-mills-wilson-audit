"""Is thermal/vacuum-row F-weight intensive?  Compare with Z(P) = Tr K^P (E_0 = 0) and the ratio over Z(P) - 1
(the many-body vacuum row shrinks like 1/Z once L e^{-mP} is not small)."""
import numpy as np
from ip_core import Chain
from ip_atoms import collect, lowest_in_support, flatten
M = dict(A=((1, 1.5, 0.1, 0), 0.39), D=((1, 0.6, 0.3, 0), 0.14), B=((1, 1.5, 0, 0), 0.5))
print('# model op L P | logZ(P)  Kall_F=Fth/Fvac  Fthall/Fvac  (Fthall/Fvac)/(Z-1)  om(0)')
for name, op in [('D', 'zz'), ('A', 'zz'), ('B', 'zz')]:
    pars, tau = M[name]
    for L in [6, 9, 12]:
        ch = Chain(L, *pars); info = collect(ch, L // 3, op, tau); eps = lowest_in_support(info); fl = flatten(info)
        E = np.concatenate([ch.sectors[k][1] for k in range(L)]); E = tau * (E - E.min())
        lr = fl['lA']; vac = fl['vac']; small = fl['D'] < eps / 2
        for P in [2, 4, 6, 8, 12]:
            H = P // 2
            w = np.exp(lr - H * fl['Es'] + H * fl['Es'].min())   # F-weights at x = 0 (common factor dropped)
            Z = np.exp(-P * E).sum()
            Fv = w[vac].sum(); Ft = w[small & ~vac].sum(); Fa = w[~vac].sum()
            print(f'{name} {op} {L:2d} {P:2d} | {np.log(Z):8.4f} {Ft/Fv:.4e} {Fa/Fv:.4e} {Fa/Fv/(Z-1):.4e} {w[small].sum()/w.sum():.4e}', flush=True)
