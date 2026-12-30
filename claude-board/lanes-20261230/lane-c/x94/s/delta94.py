import sys; sys.path.insert(0,"<home>")
import numpy as np
from gauss94 import eps_modes, logZ, analyse
def delta(L,P,d,m=0.0):
    e=eps_modes(L,m); return np.exp(logZ(e,P-2*d)-logZ(e,P))+np.exp(logZ(e,P+2*d)-logZ(e,P))-2
print('massless, d=1, L = round(2*(P/8)^(k/3))  [V ~ P^k]')
for k in [2,3,3.5,4,4.5]:
    row=[]
    for P in [8,16,32,64,128]:
        L=max(2,int(round(2*(P/8)**(k/3))));
        if L>140: row.append('   --   '); continue
        row.append(f'{delta(L,P,1):.2e}(L{L})')
    print(f' k={k}: '+'  '.join(row))
# continuum Stefan-Boltzmann prediction: f(Q)=c V/Q^3, c=pi^2/90 ; delta=exp(x((1-sig)^-3-1))+exp(x((1+sig)^-3-1))-2
print('check vs continuum formula at L=P (x=c V/P^3, sigma=2d/P):')
for P in [16,32,64]:
    L=P; x=np.pi**2/90*L**3/P**3; sig=2/P
    pred=np.exp(x*((1-sig)**-3-1))+np.exp(x*((1+sig)**-3-1))-2
    print(f'  P={P} lattice {delta(L,P,1):.3e}  continuum {pred:.3e}')
print('gapped m=0.5, L growing at fixed P=32, d=1:', [f'{delta(L,32,1,0.5):.1e}' for L in [8,16,32,64,128]])
print('thermodynamic-order E_N/D at L=96 (massless), s=1,t=2:')
for H in [5,9,17,33]:
    r=analyse(96,H); print(f"  P={r['P']:3d}  E_N/D={r['E']/r['D']:.3e}  E_N/F={r['E']/r['F']:.3e}  Bnear/D={r['Bn']/r['D']:+.3e}  delta={r['delta']:.1e}")
