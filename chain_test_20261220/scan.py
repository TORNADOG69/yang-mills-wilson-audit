"""Scan: python3 scan.py MODEL OP QMODE Ls Ps   e.g. scan.py A zz pi2 8,12 4,8,16
MODEL: A = PM nonint (g=1.5,hz=0.1); A3 = (g=1.5,hz=0.3); B = PM free fermion (g=1.5,hz=0);
       C = PM Z2-symmetric nonint (g=2,J2=0.3); D = FM + field (g=0.6,hz=0.3)
QMODE: pi2 (q = pi/2), 2pi3 (q = 2pi/3), min (q = 2pi/L), n<k> (q = 2pi k/L)."""
import sys, time, numpy as np
from ip_core import Chain
from ip_atoms import collect, lowest_in_support, flatten, analyse
# (J, g, hz, J2, tau); tau chosen so that tau * gap ~ 0.5 (as m = 0.495 in the free-field test)
MODELS = dict(A=(1, 1.5, 0.1, 0.0, 0.39), A3=(1, 1.5, 0.3, 0.0, 0.22), B=(1, 1.5, 0.0, 0.0, 0.5),
              C=(1, 2.0, 0.0, 0.3, 0.44), D=(1, 0.6, 0.3, 0.0, 0.14))
model, op, qm = sys.argv[1], sys.argv[2], sys.argv[3]
Ls = [int(v) for v in sys.argv[4].split(',')]
Ps = [int(v) for v in sys.argv[5].split(',')]
J, g, hz, J2, tau = MODELS[model]
print(f'# model {model} J={J} g={g} hz={hz} J2={J2} tau={tau} op={op} q={qm}')
print('# cols: L n P | m eps_lo delta | om(0) om(b) r_late r_sup x_sup | pair(0) pair(b) thermalshare(0) vacsmall(0)')
for L in Ls:
    if qm == 'pi2':
        if L % 4: continue
        n = L // 4
    elif qm == '2pi3':
        if L % 3: continue
        n = L // 3
    elif qm == 'min':
        n = 1
    else:
        n = int(qm[1:])
    t0 = time.time()
    ch = Chain(L, J, g, hz, J2)
    info = collect(ch, n, op, tau)
    eps = lowest_in_support(info)
    delta = eps / 2
    flat = flatten(info)
    for P in Ps:
        o = analyse(flat, P, delta)
        print(f"{L:3d} {n:2d} {P:3d} | {info['gap']:.4f} {eps:.4f} {delta:.4f} | {o['om0']:.3e} {o['omb']:.3e} "
              f"{o['r_late']:.5f} {o['r_sup']:.5f} {o['x_sup']:2d} | {o['pair0']:.3e} {o['pairb']:.3e} "
              f"{o['thshare0']:.3e} {o['vacsmall0']:.1e}", flush=True)
    print(f'#  L={L} gs_sector={info["gs_sector"]} gs_deg={info["gs_deg"]} atoms={len(flat["D"])} time={time.time()-t0:.1f}s', flush=True)
