import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from cl import *
from scipy.special import iv
from scipy.optimize import brentq
for d,L in((2,3),(3,3),(4,3),(3,4),(4,4)) if len(sys.argv)<2 else ((5,3),):
    s,f,F,rs,rf=forms(d,L)
    inn=[all(0<c<L for c in x) and x[m]+1<L for (x,m) in f]; keep=np.array([not i for i in inn])
    Q=resid(rs,rf,np.ones(len(f),bool)); Q0=resid(rs,rf,keep)
    w,v=np.linalg.eigh(Q0); g=w>1e-9*w.max(); P=v[:,g]/np.sqrt(w[g]); r=np.linalg.eigvalsh(P.T@Q@P)
    bm=lambda rho:brentq(lambda z:iv(2,z)/iv(1,z)-rho,1e-3,500)/(2*(d-1))
    # constant field in plane 01
    t=np.zeros(len(s)); 
    for (x,m),i in s.items():
        if m==1:t[i]=x[0]/L**2
    print('d',d,'L',L,'surface',len(s),'free',len(f),'rank',g.sum(),'rho=min Qcl/Qflat %.5f'%r[0],r[:4],'max',r[-1],'b0=',bm(r[0]),'const: F %.4f Qcl %.4f Qflat %.4f'%(t@F@t,t@Q@t,t@Q0@t),'null',np.linalg.norm(Q[:,:]@v[:,~g]))
