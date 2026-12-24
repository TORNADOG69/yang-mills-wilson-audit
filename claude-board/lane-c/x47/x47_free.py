# X47 check: ||M|| / V_s with M = e^{-dH/2} D e^{-sH} D^* e^{-dH/2}, D = [T^b, X], for a quadratic X in free modes:
# one soft mode omega = 2 pi / P (field-strength coefficient ~ sqrt(omega)) and one hard mode omega_h = 3, coupled by pair and number-conserving terms.
# Also checks ||M|| = lim_n (Tr M^n)^{1/n}.
import numpy as np
def build(P, nsoft, nh, b=0.5, s=1.0, dl=0.5):
    ws=2*np.pi/P; wh=3.0
    a1=lambda n: np.diag(np.sqrt(np.arange(1,n)),1)
    As=np.kron(a1(nsoft),np.eye(nh)); Ah=np.kron(np.eye(nsoft),a1(nh))
    H=ws*As.T@As+wh*Ah.T@Ah
    fs=np.sqrt(ws); fh=np.sqrt(wh)*np.exp(-2*np.sqrt(wh))     # field-strength factor sqrt(omega); stretched-exp UV damping from the smooth bump
    X=(fs*As+fh*Ah).T@(fs*As+fh*Ah)+((fs*As+fh*Ah)@(fs*As+fh*Ah)+((fs*As+fh*Ah)@(fs*As+fh*Ah)).T)   # :F^2:-type, Hermitian
    E=np.diag(H); e=lambda x: np.diag(np.exp(-x*E))
    D=e(b)@X-X@e(b); M=e(dl/2)@D@e(s)@D.T@e(dl/2)
    Vs=(D@e(s)@D.T)[0,0]; nm=np.linalg.eigvalsh(M).max()
    tr=[np.trace(np.linalg.matrix_power(M/nm,n))**(1/n)*nm for n in (5,20,80)]
    return nm/Vs, tr, nm
for P in [4,8,16,32,64]:
    for ns in [30,60]:
        r,tr,nm=build(P,ns,6)
        print(f"P={P:2d} nsoft={ns}: ||M||/V_s = {r:.4f}   (Tr M^n)^(1/n) for n=5,20,80: {[round(t/nm,4) for t in tr]} x ||M||")
