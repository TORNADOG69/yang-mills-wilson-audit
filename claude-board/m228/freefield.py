# Loss ratio of smeared one-particle sources for the 4D massless lattice free field (transfer T = exp(-delta H)).
# loss(f)/||f||^2 = 1 - sum e^{-2 delta w(k)} |f^(k)|^2 / sum |f^(k)|^2, Gaussian smearing of width R on a 3D torus of side L.
import numpy as np
def ratio(R, L=96, delta=1.0, m=0.0):
    k = 2*np.pi*np.fft.fftfreq(L)
    kx, ky, kz = np.meshgrid(k, k, k, indexing='ij')
    w = 2*np.arcsinh(np.sqrt(m*m/4 + np.sin(kx/2)**2 + np.sin(ky/2)**2 + np.sin(kz/2)**2))
    f2 = np.exp(-(kx**2 + ky**2 + kz**2)*R*R)    # |f^|^2, smearing width R
    f2[0,0,0] = 0                                  # source orthogonal to the vacuum (zero mode removed)
    return 1 - (np.exp(-2*delta*w)*f2).sum()/f2.sum()
for m in (0.0, 0.2):
    print("mass", m, [(R, round(ratio(R, m=m), 4)) for R in (1, 2, 4, 8, 16)])
