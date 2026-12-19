"""Check sector atoms against full-space brute force B(t)."""
import numpy as np, sys
from ip_core import Chain, brute
from ip_atoms import collect
for (L, J, g, hz, J2, n, op) in [(6,1,1.5,0.3,0,1,'zz'),(8,1,1.5,0.3,0,2,'zz'),(8,1,0.6,0.3,0,1,'x'),
                                 (7,1,1.5,0.0,0.3,2,'z'),(8,1,1.5,0.0,0,3,'x'),(8,1,1.5,0.3,0,1,'z')]:
    ch = Chain(L, J, g, hz, J2)
    info = collect(ch, n, op)
    for P, t in [(8, 3), (12, 1), (10, 5)]:
        Bb, E0 = brute(L, J, g, hz, J2, n, op, 0.37, P, t)
        num = 0.0; Z = 0.0
        for Eo, Ei, A2 in info['blocks']:
            Ea = Eo[:, None]; Eb = Ei[None, :]
            num += (A2 * (np.exp(-(P - t) * Ea - t * Eb) + np.exp(-(P - t) * Eb - t * Ea))).sum() / 4
        for k in range(L):
            Z += np.exp(-P * (ch.sectors[k][1] - info['E0'])).sum()
        print(L, op, n, hz, J2, P, t, 'brute', Bb, 'sector', num / Z, 'rel', abs(num / Z / Bb - 1), 'E0diff', E0 - info['E0'])
