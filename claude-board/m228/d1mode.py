# One Gaussian (OU) mode: normalized Mehler kernels a = k_{H-d}(z,y), b = k_{H+d}(z,y) w.r.t. standard normal pi x pi.
# Report the source-free marked discrepancy E[a|b-a|]/E[ab]: the relative size of Dot's book-ratio term (1 - a/b) under the moved marginal ab.
import numpy as np
def mehler(r, z, y):
    return np.exp(-(r*r*(z*z + y*y) - 2*r*z*y)/(2*(1 - r*r)))/np.sqrt(1 - r*r)
g = np.linspace(-9, 9, 1201); Z, Y = np.meshgrid(g, g); dz = g[1] - g[0]
pi = np.exp(-(Z**2 + Y**2)/2)/(2*np.pi)
def disc(wH, dH=0.25):
    r1 = np.exp(-wH*(1 - dH)); r2 = np.exp(-wH*(1 + dH))
    a = mehler(r1, Z, Y); b = mehler(r2, Z, Y)
    return (pi*a*np.abs(b - a)).sum()*dz*dz/((pi*a*b).sum()*dz*dz)
for wH in (0.25, 0.5, 1, 2, 4, 8):
    print("omega*H =", wH, " relative marked term =", round(disc(wH), 4), "  e^{-omega H} =", round(np.exp(-wH), 4))
