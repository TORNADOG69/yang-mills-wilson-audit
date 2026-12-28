# B76 check of M158 §2: zero-momentum leading term of Cov(S_0, S_t) for S = cos(phi_{x+e1+e2}-phi_x) - cos(phi_{x+e1-e2}-phi_x),
# massless Gaussian in d = 4, time axis 0, e1, e2 spatial. C_uv(r) ~ -u_i v_j d_i d_j G, G ~ 1/r^2: d_i d_j r^-2 = -2 delta_ij r^-4 + 8 r_i r_j r^-6,
# so C_uv ∝ (u.v - 4 (u.rhat)(v.rhat)) r^-4. Leading term (1/2) e^{-sigma^2} sum_ab s_a s_b C_ab^2 = const*[8 - 32(rh1^2+rh2^2) + 256 rh1^2 rh2^2] r^-8.
# Sum over spatial x at time t: 4 pi t^-5 * int_0^{pi/2} sin^2 cos^4 [8 - (64/3) sin^2 + (256/15) sin^4] dtheta (angular averages <w1^2>=1/3, <w1^2 w2^2>=1/15).
import math; from scipy.integrate import quad
f=lambda th: math.sin(th)**2*math.cos(th)**4*(8-64/3*math.sin(th)**2+256/15*math.sin(th)**4)
v=quad(f,0,math.pi/2)[0]; print("angular integral =",v,"(pi/10 =",math.pi/10,") -> zero-momentum correlator ~ +const * t^-5, no cancellation")
