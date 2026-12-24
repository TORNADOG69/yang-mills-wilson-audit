import numpy as np
from core import evaluate, check_chain
b,s,r=1.0,1.0,1.0; M=1.0; eta=0.1
def model(g,h):
    E=np.array([0.0,M,M+eta]); X=np.zeros((3,3)); X[0,1]=X[1,0]=g; X[1,2]=X[2,1]=h
    return [(1,E,X)]
print('G: g=e^{-P/4} (X Omega->0), h=e^{P/4}: vacuum 4-pt O(1), Freg->0')
for P in [12,24,48,96,160]:
    o=evaluate(model(np.exp(-P/4),np.exp(P/4)),b,s,P,r); assert not check_chain(o)
    print(' P=%d Freg=%.3g Creg=%.4g nu=%.3g ratio=%.4f bound=%.4g e^-bm=%.4f'%(P,o['Freg'],o['Creg'],o['nu'],o['ratio'],o['bound'],o['ebm']))
print('G0: same with g=1,h=1 (all hypotheses): ')
for P in [12,48,160]:
    o=evaluate(model(1.0,1.0),b,s,P,r); print(' P=%d Freg=%.4g Creg=%.4g ratio=%.4f'%(P,o['Freg'],o['Creg'],o['ratio']))
