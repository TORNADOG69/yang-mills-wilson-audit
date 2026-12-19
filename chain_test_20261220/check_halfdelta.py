"""omega with delta/2 and delta/4 (B x, q = 2pi/3; C zz q = 2pi/L) to separate 'near-threshold' from 'small-Delta' weight."""
import numpy as np
from ip_core import Chain
from ip_atoms import collect, lowest_in_support, flatten, analyse
for (name, pars, tau, op, qmode, Ls) in [('B', (1, 1.5, 0, 0), 0.5, 'x', '2pi3', [9, 12]), ('C', (1, 2.0, 0, 0.3), 0.44, 'zz', 'min', [8, 10, 12, 14])]:
    for L in Ls:
        n = L // 3 if qmode == '2pi3' else 1
        ch = Chain(L, *pars); info = collect(ch, n, op, tau); eps = lowest_in_support(info); fl = flatten(info)
        for P in [16, 64]:
            row = [analyse(fl, P, eps / 2 / f)['om0'] for f in (1, 2, 4)]
            print(f'{name} {op} {qmode} L={L:2d} P={P:2d}  om0(delta, delta/2, delta/4) = ' + ' '.join(f'{v:.3e}' for v in row), flush=True)
