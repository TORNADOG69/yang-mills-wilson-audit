"""P -> infinity at fixed L (q = 2pi n/L): which atom minimises Sigma = E_a + E_b (weight > 1e-12 x block max)?
Prints Sigma_vac_min (vacuum row = eps_lo), Sigma_th_min (both legs excited), dSigma = Sigma_vac - Sigma_th,
Delta* of the minimising thermal atom, predicted lim_{P->inf} r_late = sech(b Delta*) if dSigma > 0
(else the vacuum atom wins and lim omega = 0), and the crossover half-period H* = 1/|dSigma|.
python3 limit.py MODEL OP QMODE Ls"""
import sys, numpy as np
from ip_core import Chain
from ip_atoms import collect, lowest_in_support
exec(open('scan.py').read().split('model, op, qm')[0].split('from ip_atoms')[1].split('\n', 1)[1])
model, op, qm = sys.argv[1], sys.argv[2], sys.argv[3]
Ls = [int(v) for v in sys.argv[4].split(',')]
J, g, hz, J2, tau = MODELS[model]
print(f'# limit model {model} J={J} g={g} hz={hz} J2={J2} tau={tau} op={op} q={qm}')
print('# L n | m  Svac_min  Sth_min  dSigma  Delta*  |M*|^2/|Mvac|^2  sech(Delta*)  H*=1/|dSigma|  L^2*dSigma')
for L in Ls:
    n = {'pi2': L // 4 if L % 4 == 0 else None, '2pi3': L // 3 if L % 3 == 0 else None, 'min': 1}[qm]
    if n is None: continue
    ch = Chain(L, J, g, hz, J2); info = collect(ch, n, op, tau)
    eps = lowest_in_support(info, thr=1e-12)
    best = (np.inf, None, None); avac = 0
    for Eo, Ei, A2 in info['blocks']:
        keep = A2 > 1e-12 * A2.max()
        Ea = np.broadcast_to(Eo[:, None], A2.shape); Eb = np.broadcast_to(Ei[None, :], A2.shape)
        D = np.abs(Ea - Eb); th = keep & (Ea > 1e-10) & (Eb > 1e-10) & (D > 1e-9)
        if th.any():
            S = np.where(th, Ea + Eb, np.inf); i = np.unravel_index(np.argmin(S), S.shape)
            if S[i] < best[0] - 1e-12: best = (S[i], D[i], A2[i])
        vac = keep & ((Ea < 1e-10) | (Eb < 1e-10)) & (np.abs((Ea + Eb) - eps) < 1e-9)
        if vac.any(): avac = max(avac, A2[vac].max())
    Sth, Dst, Ast = best; dS = eps - Sth
    print(f'{L:3d} {n:2d} | {info["gap"]:.4f} {eps:.5f} {Sth:.5f} {dS:+.5f} {Dst:.5f} {Ast/avac:.3e} {1/np.cosh(Dst):.5f} {1/abs(dS):.1f} {L*L*dS:+.3f}', flush=True)
