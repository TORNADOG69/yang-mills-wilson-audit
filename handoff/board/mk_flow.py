# Migdal-Kadanoff (b=2, d=4) flow of the plaquette weight for SU(2) and U(1), Wilson start at beta.
# Step: move b^(d-2)=4 plaquettes onto one (pointwise power 4), then decimate a 2x2 plaquette block in 2D
# (convolution: character coefficients raised to b^2=4). Tracks c_f = leading character coefficient.
import numpy as np, sys
from numpy.polynomial.legendre import leggauss
N=3000; t,w=leggauss(N); th=(t+1)*np.pi/2; wt=w*np.pi/2
haar=(2/np.pi)*np.sin(th)**2*wt
J=400
chi=np.array([np.sin((j+1)*th)/np.sin(th) for j in range(J)])   # j index = 2*spin, dim j+1
def su2_coeffs(rho):
    z=(rho*haar).sum(); return np.array([(rho*chi[j]*haar).sum()/((j+1)*z) for j in range(J)])
def su2_rho(c): return (c[:,None]*(np.arange(J)+1)[:,None]*chi).sum(0)
phi=np.linspace(0,2*np.pi,8192,endpoint=False); M=200
def u1_coeffs(rho):
    z=rho.mean(); return np.array([(rho*np.cos(n*phi)).mean()/z for n in range(M)])
def u1_rho(c): return c[0]+2*(c[1:,None]*np.cos(np.arange(1,M)[:,None]*phi)).sum(0)
def flow(group,beta,steps=10):
    if group=='su2':
        rho=np.exp(beta*np.cos(th)); out=[]
        for s in range(steps):
            c=su2_coeffs(rho); out.append(c[1])
            r1=np.maximum(rho,0)**4; r1/=r1.max(); c1=su2_coeffs(r1); c2=np.sign(c1)*np.abs(c1)**4; c2[0]=1
            rho=su2_rho(c2); rho=np.maximum(rho,1e-300)
        return out
    else:
        rho=np.exp(beta*np.cos(phi)); out=[]
        for s in range(steps):
            c=u1_coeffs(rho); out.append(c[1])
            r1=np.maximum(rho,0)**4; r1/=r1.max(); c1=u1_coeffs(r1); c2=np.sign(c1)*np.abs(c1)**4; c2[0]=1
            rho=u1_rho(c2); rho=np.maximum(rho,1e-300)
        return out
for g in ['su2','u1']:
    for beta in [float(b) for b in sys.argv[1].split(',')]:
        f=flow(g,beta)
        print(g,f"beta={beta}", ' '.join(f"{x:.4f}" for x in f))
