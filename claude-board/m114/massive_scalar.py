"""M114 item 2(b): massive free lattice scalar (periodic, mass m, positive transfer, gap w0 = 2 asinh(m/2)). z^(1/2)(n) at slice (n/2)^3, time n.
Per mode with x = e^{-t w}: d = log((1+x)/(1-x)); modes are independent, so z = sum over spatial momenta (all >= 0). Run: python3 massive_scalar.py"""
import numpy as np, math
def zk(n, k, m):
    l = int(round(k*n))
    ks = np.meshgrid(*[2*np.pi*np.arange(l)/l]*3, indexing="ij")
    w = 2*np.arcsinh(np.sqrt(sum(4*np.sin(q/2)**2 for q in ks).ravel() + m*m)/2)
    x = np.exp(-n*w); d = np.log1p(x) - np.log1p(-x)
    return d.sum(), d[0]
for n in (8, 32, 128):
    row = []
    for nm in (0.01, 0.1, 1, 3, 6, 10):
        z, z0 = zk(n, 0.5, nm/n)
        row.append(f"nm={nm}: z={z:.3e} (zero mode {z0:.3e})")
    print(f"n={n}: " + "; ".join(row))
print("Lemma check: z <= eps forces x0 = e^{-n w0} <= tanh(eps/2), i.e. n*w0 >= log(1/tanh(eps/2)) ~ log(2/eps):")
for eps in (0.022, 1e-3, 3e-4):
    print(f"  eps={eps}: n*gap >= {math.log(1/math.tanh(eps/2)):.3f}")
