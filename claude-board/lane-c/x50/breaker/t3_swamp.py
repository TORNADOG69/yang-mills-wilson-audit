import numpy as np
from core import evaluate, check_chain
b,s,r=1.0,1.0,1.0; m=1.0; M=1.0; mK=0.3
sx=np.array([[0,1.0],[1.0,0]])
def model(N):
    return [(1,np.array([0.0,M]),sx),(N,np.array([m,m+mK]),sx)]
def run(label,Nfun,Ps,As):
    print(label)
    for P in Ps:
        line=[]
        for a in As:
            o=evaluate(model(Nfun(P,a)),b,s,P,r); assert not check_chain(o),check_chain(o)
            line.append('a=%g: nu=%.3g Freg=%.4g Creg=%.4g ratio=%.4f'%(a,o['nu'],o['Freg'],o['Creg'],o['ratio']))
        print(' P=%d | '%P+' | '.join(line))
    print(' e^-bm=%.4f  e^-b mK=%.4f'%(np.exp(-b*m),np.exp(-b*mK)))
run('S1: N=a^-3 copies at energy m (gap m uniform in a; trace NOT uniform)',lambda P,a:a**-3,[12,24,48],[1e-1,1e-3,1e-6,1e-9])
run('S2: N=e^{mP} (mesh independent): nu -> const',lambda P,a:np.exp(m*P),[12,24,48,96],[1.0])
run('S3: N=P^3 (volume growth): nu->0',lambda P,a:P**3,[12,24,48,96],[1.0])
run('S4 order trap: N=a e^{(m+1)P}',lambda P,a:a*np.exp((m+1)*P),[12,24,48],[1e-2,1e-6,1e-12,1e-30])
