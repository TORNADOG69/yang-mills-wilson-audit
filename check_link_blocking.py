"""Numerical check of the analytic link-elimination bounds; not a proof."""
from math import sqrt, exp, log, gamma
from scipy.integrate import quad
from scipy.optimize import minimize_scalar
from scipy.special import ive

def log_z(t):
    if t == 0:
        return 0.
    return t + log(2*ive(1,t)/t)

def phi(beta, x):
    return log_z(beta*sqrt(2+2*x))

def exact_quad(t):
    return log(2/3.141592653589793 * quad(
        lambda x: exp(t*x)*sqrt(max(0,1-x*x)), -1, 1, epsabs=1e-11)[0])

for t in [.7,2,4.6,12]:
    assert abs(log_z(t)-exact_quad(t)) < 1e-8

C = 1.5*exp(1)*sqrt(2)*gamma(2.5)
print("beta       best sup error      error/beta       maximizer")
for beta in [.10,.20,.35,1,2.3,5,20,100,1000]:
    edge = phi(beta,1)
    def concavity_gap(x):
        return phi(beta,x) - (x+1)*edge/2
    opt=minimize_scalar(lambda x:-concavity_gap(x),bounds=(-1,1),method="bounded")
    err=-opt.fun/2
    assert err>0
    if beta>=1:
        for u in [0, .1, .5, 1, min(2.,beta)]:
            lhs=abs(phi(beta,1-u/beta) - phi(beta,1) + u/2)
            upper=(u*u/(4*sqrt(2))+C*u/2)/beta
            assert lhs <= upper + 1e-10
    print(f"{beta:7.2f} {err:20.10g} {err/beta:16.10g} {opt.x:16.9f}")
print("Haar quadrature and sampled near-alignment bounds passed.")
