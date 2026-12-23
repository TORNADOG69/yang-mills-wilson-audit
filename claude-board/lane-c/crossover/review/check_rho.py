import numpy as np
from scipy.special import iv
from scipy.optimize import brentq
from scipy.integrate import quad
# correct a_j = I_{2j+1}/I_1 ; rho_W = sum d_j^2 a_j = f(1) = beta e^beta/(2 I_1) - 1
def rho_series(b, jmax=60):
    return sum((2*j+1)**2*iv(2*j+1,b)/iv(1,b) for j in [k/2 for k in range(1,2*jmax+1)])
def rho_closed(b): return b*np.exp(b)/(2*iv(1,b)) - 1
def rho_script(b, jmax=40):
    return sum((2*j+1)**2*iv(2*j+2,b)/iv(1,b) for j in [k/2 for k in range(1,2*jmax+1)])
# direct sup|f| numerically: f(theta)=e^{b cos th}/c0 - 1, c0 = Haar avg
def rho_direct(b):
    c0 = quad(lambda t: (2/np.pi)*np.sin(t)**2*np.exp(b*np.cos(t)), 0, np.pi)[0]
    th = np.linspace(0, np.pi, 20001)
    return np.max(np.abs(np.exp(b*np.cos(th))/c0 - 1))
rs = 1/(24*np.e + 20*np.e**2)
print("rho*", rs)
for b in [0.0047,0.164,0.5,1.0,1.12,1.886,2.3,2.5,4.0,10.0]:
    print(f"b={b:6.4f} series={rho_series(b):9.4f} closed={rho_closed(b):9.4f} direct={rho_direct(b):9.4f} script={rho_script(b):9.4f}")
bs = brentq(lambda b: rho_closed(b)-rs, 1e-6, 1)
print("correct Wilson beta* =", bs, " I2/I1 there =", iv(2,bs)/iv(1,bs))
# a_1/2 threshold for r small corresponding to rho*: r ~ rho/4
print("D10/D11 r<0.1 -> beta", brentq(lambda b: iv(2,b)/iv(1,b)-0.1,1e-6,5), "rho_W there", rho_closed(brentq(lambda b: iv(2,b)/iv(1,b)-0.1,1e-6,5)))
