# X18 estimates for Lane D's D2(ii) shear masses (beta 2.3, L=T=6, a*sqrt(sigma) ~ 0.37 from P sqrt(sigma) ~ 2.2).
import numpy as np
asig=2.2/6
mT=0.60                     # measured torelon energy, lattice units (D2(i), beta 2.3, L=6)
k=2*np.pi/6
print("a sqrt(sigma)=%.3f"%asig)
print("two-torelon A1+E threshold (zero rel. momentum): %.2f sqrt(sigma)"%(2*mT/asig))
for name,disp in [("continuum",lambda kk: np.sqrt(mT**2+kk)),("lattice",lambda kk: 2*np.arcsinh(np.sqrt(np.sinh(mT/2)**2+kk/4)))]:
    kk=2*k**2 if name=="continuum" else 2*(2*np.sin(k/2))**2
    print("two-torelon T2 threshold, shell (1,1,0), %s dispersion: %.2f sqrt(sigma)"%(name,2*disp(kk)/asig))
print("lit. SU(2) large-volume: 0++ ~3.7, 2++ ~5.3-5.5, 2*0++ ~7.4 sqrt(sigma) (C, literature)")
# thermal-pair weight in a periodic time extent T=P=6: a one-torelon state in the thermal trace weighs ~ (number of flux states) e^{-E_T T}
for nst in [3,6]:
    print("thermal weight of single-torelon states, %d states: %.3f"%(nst, nst*np.exp(-mT*6)))
# Nambu-Goto closed string winding length L (D=4): E(N,Nt,q) = sigma L sqrt(1 + 8pi/(sigma L^2) ((N+Nt)/2 - 1/12) + (2pi q/(sigma L^2))^2), q = N - Nt = 0 here
sL=2.2  # L sqrt(sigma)
def ENG(n): return sL*np.sqrt(1+8*np.pi/sL**2*(n/2-1/12))
E0,E2=ENG(0),ENG(2)   # N = Nt = 1 -> N + Nt = 2
print("NG: E0 = %.3f sqrt(sigma) = %.3f lattice; E(N=Nt=1) = %.3f sqrt(sigma) = %.3f lattice; Delta = %.2f sqrt(sigma)"%(E0,E0*asig,E2,E2*asig,E2-E0))
print("thermal weight, sector e3 only (SU(2): Z2 flux, one orientation): %.3f"%np.exp(-0.60*6))
