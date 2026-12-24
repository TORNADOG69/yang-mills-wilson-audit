# X35 checks: (1) the abstract L1 x L1 product counterexample; (2) the Hoelder exponent schedule sum.
import math, random
# (1) a = b = Q*1_E, P(E) = P. ||a||_1 = ||b||_1 = QP, E[ab] = Q^2 P.
for d in [2,5,10,20]:
    c, cp = 1.0, 0.5
    Q = math.exp((c+cp)*d); P = math.exp(-(2*c+cp)*d)
    print(f"d={d:2d}  ||a||_1={Q*P:.3e} (=e^-cd {math.exp(-c*d):.3e})  E[ab]={Q*Q*P:.3e} (=e^+c'd {math.exp(cp*d):.3e})")
# Monte Carlo sanity at d=2
random.seed(1); d=2; Q=math.exp(3); P=math.exp(-5); n=10**6
s1=s2=0
for _ in range(n):
    e = random.random() < P
    s1 += Q*e; s2 += Q*Q*e
print("MC d=2:", s1/n, s2/n, "exact", Q*P, Q*Q*P)
# (2) schedule: need sum_j 1/r_j <= theta, with r_j <= c_j 2^{k-j}/tau. Minimal sum = sum_m tau 2^{-m}/c_{k-m}.
b0 = 11*2/(48*math.pi**2)
def gsq(m, g2w=2.1):  # one-loop g^2 at m binary steps finer than the coarsest window step
    return 1.0/(1.0/g2w + 2*b0*math.log(2)*m)
for cw in [0.5, 1.0, 2.0]:
    for eta in [0.5, 0.9]:
        # c_j: large-field cost, = cw in the window (first few steps), growing like (g_w^2/g_j^2)^eta at finer scales
        S = sum(2.0**(-m)/(cw*(2.1/gsq(m))**eta) for m in range(0, 200))
        print(f"c_window={cw}  eta={eta}:  sum_m 2^-m / c = {S:.3f}  -> tau_max (theta=1/3) = {1/(3*S):.3f}")
# (3) v2: M=1 hole form, schedule S<=1/2, c_j = log(1/(2d p_j)), p_j = p_w^{(g_w^2/g_j^2)^eta}
print("hole form M=1:")
for pw in [0.02,0.05,0.1]:
  for eta in [0.5,0.9]:
    S=0
    for m in range(200):
      p=pw**((2.1/gsq(m))**eta); S+=2**(-m)/math.log(1/(8*p))
    print(f"  p_window={pw} eta={eta}: tau_max(S<=1/2) = {1/(2*S):.3f}")
