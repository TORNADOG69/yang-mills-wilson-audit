import re, sys, numpy as np, collections
D = collections.defaultdict(dict)
for line in open(sys.argv[1]):
    m = re.search(r'^beta=([\d.]+) L=(\d+) T=\d+ alpha=([\d.]+)\s+dlogZ/dalpha=([-\d.]+) \+- ([\d.]+)', line)
    if m: D[(float(m[1]), int(m[2]))][float(m[3])] = (float(m[4]), float(m[5]))
w = np.array([1,4,2,4,2,4,2,4,1])*(np.pi/8)/3          # Simpson on 9 points over [0, pi]
for k in sorted(D):
    a = sorted(D[k]); y = np.array([D[k][x][0] for x in a]); e = np.array([D[k][x][1] for x in a])
    if len(a) != 9: print(k, 'incomplete'); continue
    dF = -(w*y).sum(); err = np.sqrt(((w*e)**2).sum())
    # half path: F(pi/2)
    w2 = np.array([1,4,2,4,1])*(np.pi/8)/3; dF2 = -(w2*y[:5]).sum(); e2 = np.sqrt(((w2*e[:5])**2).sum())
    curv = (y[1]-y[0])/(np.pi/8)
    print(f"beta={k[0]} L={k[1]}:  dF(pi) = -log Z(pi)/Z(0) = {dF:7.3f} +- {err:.3f}   dF(pi/2) = {dF2:7.3f} +- {e2:.3f}   Z(pi)/Z(0) ~ {np.exp(-dF):.3f}   max|y| {np.abs(y).max():.3f}")
