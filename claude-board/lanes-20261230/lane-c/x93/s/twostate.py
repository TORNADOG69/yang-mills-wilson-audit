import sympy as sp, numpy as np
lam,H,d=sp.symbols('lambda H d',positive=True)
al=lam**(H-d); be=lam**(H+d); Z=1+lam**(2*H)
F=1/Z
Eabv=(sp.Rational(1,2)*((1+al)/(1+be)+(1-al)/(1-be)))/Z
D=sp.simplify(F-Eabv)
print('symmetric 2-state D/F =',sp.factor(sp.simplify(D/F)))
print('Dot formula minus ours:',sp.simplify(D/F-lam**(2*H)*(1-lam**(2*d))/(1-lam**(2*H+2*d))))
# numeric: asymmetric Omega, and realistic odd insertion source
mp=np.linalg.matrix_power
def run(th,l,H,d,src):
    Om=np.array([np.cos(th),np.sin(th)]); ph=np.array([np.sin(th),-np.cos(th)])
    T=np.outer(Om,Om)+l*np.outer(ph,ph); Z=1+l**(2*H)
    O2=np.outer(Om,Om); sq=np.sqrt(Z); pp=np.outer(Om**2,Om**2)
    M=src(T,Om,ph,H)
    u=M/(sq*O2); v=mp(T,d)@M/(sq*O2); a=mp(T,H-d)/(sq*O2); b=mp(T,H+d)/(sq*O2)
    F=(pp*u*u).sum(); D=F-(pp*a/b*v*v).sum(); L=np.trace(M.T@(np.eye(2)-mp(T,2*d))@M)/Z
    return D/F,L/F
l=0.6;Hh=4;dd=2
print('Dot abstract M=Om phi^T: sym',run(np.pi/4,l,Hh,dd,lambda T,O,p,H:np.outer(O,p)),' formula',l**(2*Hh)*(1-l**(2*dd))/(1-l**(2*Hh+2*dd)))
print('  asym theta=0.5:',run(0.5,l,Hh,dd,lambda T,O,p,H:np.outer(O,p)))
for k in [0,1,2,3,4]:
    src=lambda T,O,p,H,k=k: mp(T,k)@np.diag([1.,-1.])@mp(T,H-k)
    r=run(np.pi/4,l,Hh,dd,src); print(f'  realistic odd insertion depth k={k}: D/F={r[0]:.4e} L/F={r[1]:.4e} D/L={r[0]/r[1]:.4f}')
# realize M=Om phi^T exactly by two interior insertions k1,k2 (no inverse pads)
Hh=4;dd=2;l=0.6
k1,k2=1,3
A=np.array([[l**(Hh-k1),l**(Hh-k2)],[l**k1,l**k2]]); al_=np.linalg.solve(A,[1,0])
src=lambda T,O,p,H: al_[0]*mp(T,k1)@np.diag([1.,-1.])@mp(T,H-k1)+al_[1]*mp(T,k2)@np.diag([1.,-1.])@mp(T,H-k2)
print('two interior odd insertions k=1,3 combined:',run(np.pi/4,l,Hh,dd,src),'coeffs',al_)
