import numpy as np
from core import evaluate, check_chain
b,s,r=1.0,1.0,1.0; m=1.0; M=1.0; eta=0.1
def model(lam, Ydiag=False):
    E0=np.array([0.0,M]); X0=np.array([[0,1.0],[1.0,0]])
    E1=np.array([m,m+eta])
    Y=np.array([[1.0,0],[0,-1.0]]) if Ydiag else np.array([[0,1.0],[1.0,0]])
    return [(1,E0,X0),(1,E1,lam*Y)]
print('F1: lambda_a = 1/a at fixed P (mesh-dependent)')
for P in [12,24]:
    for a in [1e-1,1e-2,1e-3]:
        o=evaluate(model(1/a),b,s,P,r); assert not check_chain(o)
        print(' P=%d a=%g Freg=%.4g Creg=%.4g ratio=%.4f'%(P,a,o['Freg'],o['Creg'],o['ratio']))
print('F2: lambda(P)=e^{mP/2}, mesh independent')
for P in [12,24,48,96,160]:
    o=evaluate(model(np.exp(m*P/2)),b,s,P,r); assert not check_chain(o)
    print(' P=%d Freg=%.5g Creg=%.4g nu=%.3g ratio=%.5f bound=%.4g e^-bm=%.4f'%(P,o['Freg'],o['Creg'],o['nu'],o['ratio'],o['bound'],o['ebm']))
print('F2b: lambda(P)=e^{mP/4}: all hypotheses hold (Creg converges), ratio -> e^-bm')
for P in [12,24,48,96,160]:
    o=evaluate(model(np.exp(m*P/4)),b,s,P,r)
    print(' P=%d Freg=%.5g Creg=%.4g ratio=%.5f'%(P,o['Freg'],o['Creg'],o['ratio']))
print('F3: Y commuting with H, lambda=1e6')
o=evaluate(model(1e6,True),b,s,24,r); o0=evaluate(model(0.0),b,s,24,r)
print(' ratio',o['ratio'],o0['ratio'],'Freg',o['Freg'],o0['Freg'])
print('F4: kappa normalises the Y part (kappa=1/lambda), X part ->0: insertion -> Y, Y Omega=0')
for P in [12,24,48,96]:
    o=evaluate([(1,np.array([0.0,M]),np.array([[0,1e-6],[1e-6,0]])),(1,np.array([m,m+eta]),np.array([[0,1.0],[1.0,0]]))],b,s,P,r)
    print(' P=%d Freg=%.4g Creg=%.4g ratio=%.4f'%(P,o['Freg'],o['Creg'],o['ratio']))
