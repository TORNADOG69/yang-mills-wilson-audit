import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from cl import *
def load(f):
    f=open(f,'rb'); nb,nl=np.fromfile(f,np.int32,2); return np.fromfile(f,float,nb*nb).reshape(nb,nb)
for d,L,b,fn in((3,2,1,'m_3_2_1_200000_0'),(3,2,2,'m_3_2_2_200000_0'),(3,3,3,'m_3_3_3_200000_0'),(4,2,1,'m_4_2_1_100000_0'),(4,2,2.3,'m_4_2_2.3_100000_0'),(4,2,4,'m_4_2_4_100000_0')):
    s,f,F,rs,rf=forms(d,L);Q=b*resid(rs,rf,np.ones(len(f),bool));K=load(''+fn);K=(K+K.T)/2-b*F
    w,v=np.linalg.eigh(Q);g=w>1e-9*w.max();P=v[:,g]/np.sqrt(w[g]);r=np.linalg.eigvalsh(P.T@K@P);print(d,L,b,'informative',g.sum(),'top (free part)/(classical free part) %.4f bottom %.4f'%(r[-1],r[0]))
