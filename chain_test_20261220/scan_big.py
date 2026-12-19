"""Large-L scan with rigorous pruning (valid for P >= Pmin). Same columns as scan.py.
python3 scan_big.py MODEL OP QMODE Ls Ps"""
import sys, time, numpy as np
from ip_core import Chain
from ip_atoms import collect, lowest_in_support, flatten, analyse
exec(open('scan.py').read().split('model, op, qm')[0].split('from ip_atoms')[1].split('\n', 1)[1])
model, op, qm = sys.argv[1], sys.argv[2], sys.argv[3]
Ls = [int(v) for v in sys.argv[4].split(',')]; Ps = [int(v) for v in sys.argv[5].split(',')]
J, g, hz, J2, tau = MODELS[model]
print(f'# BIG model {model} J={J} g={g} hz={hz} J2={J2} tau={tau} op={op} q={qm} (pruned, margin 50, Hmin={min(Ps)//2})')
for L in Ls:
    n = {'pi2': L // 4, '2pi3': L // 3, 'min': 1}[qm]
    t0 = time.time()
    ch = Chain(L, J, g, hz, J2)
    info = collect(ch, n, op, tau)
    print(f'#  diag+blocks {time.time()-t0:.0f}s', flush=True)
    eps = lowest_in_support(info); delta = eps / 2
    flat = flatten(info, Hmin=min(Ps) // 2, eps_ref=eps)
    del info['blocks']
    for P in Ps:
        o = analyse(flat, P, delta)
        print(f"{L:3d} {n:2d} {P:3d} | {info['gap']:.4f} {eps:.4f} {delta:.4f} | {o['om0']:.3e} {o['omb']:.3e} "
              f"{o['r_late']:.5f} {o['r_sup']:.5f} {o['x_sup']:2d} | {o['pair0']:.3e} {o['pairb']:.3e} "
              f"{o['thshare0']:.3e} {o['vacsmall0']:.1e}", flush=True)
    print(f'#  L={L} atoms_kept={len(flat["D"])} time={time.time()-t0:.1f}s', flush=True)
