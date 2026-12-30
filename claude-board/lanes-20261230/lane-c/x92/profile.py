# depth profile of the Gaussian response to the central boundary link of face x0=-1 (Lorenz gauge, ~= LP optimum)
import sys, runpy, numpy as np
L = int(sys.argv[1]); sys.argv = ['gauss_u1.py', str(L), '0']
g = runpy.run_path('<home>')
c = (L - 1) // 2
b = ((-1, c, c, c), 1); e = np.zeros(g['nB']); e[g['bi'][b]] = 1.0
m = g['lu'].solve(-(g['BV'].T @ (g['BB'] @ e)))
prof = {}
for l, i in g['vi'].items():
    x, mu = l; y = g['add'](x, g['E'][mu])
    d = max(x[0], y[0])  # depth of the link's far end from the face x0=-1 (0 = crossing link)
    prof[d] = prof.get(d, 0.0) + abs(m[i])
tot = sum(prof.values())
print(f"L={L} central b, total |m|_1={tot:.4f}")
for d in sorted(prof): print(f"  depth {d}: {prof[d]:.4f}")
