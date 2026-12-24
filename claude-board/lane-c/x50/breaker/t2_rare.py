import numpy as np
from scipy.linalg import expm, eigh
from core import evaluate, check_chain
np.set_printoptions(precision=5)

def six_state(eps,tau=1.0):
    # counting basis order: c+,c-,r+,r-,t+,t-
    He=np.array([[2*eps**2,-eps,-eps],[-eps,1+eps,-eps],[-eps,-eps,1+eps]])
    Ho=3*np.eye(3)
    B=np.zeros((6,6))
    for k in range(3):
        B[2*k,k]=B[2*k+1,k]=1/np.sqrt(2)      # even e_k
        B[2*k,3+k]=1/np.sqrt(2); B[2*k+1,3+k]=-1/np.sqrt(2)  # odd o_k
    Hblk=np.zeros((6,6)); Hblk[:3,:3]=He; Hblk[3:,3:]=Ho
    Hc=B@Hblk@B.T
    sgn=np.array([1,-1,1,-1,1,-1])
    S=np.zeros((6,6))
    for i in range(6):
        for j in range(6):
            pi,pj=i//2,j//2
            if {pi,pj}=={0,1}: S[i,j]=sgn[i] if pi==1 else sgn[j]
            if {pi,pj}=={1,2}: S[i,j]=sgn[i] if pi==2 else sgn[j]
    X=expm(-tau*Hc)*S/eps
    return Hc,X

def four_state(eps,tau=1.0):
    He=np.array([[eps**2,-eps],[-eps,1.0]])   # eigen 0, 1+eps^2
    Ho=3*np.eye(2)
    B=np.zeros((4,4))
    for k in range(2):
        B[2*k,k]=B[2*k+1,k]=1/np.sqrt(2); B[2*k,2+k]=1/np.sqrt(2); B[2*k+1,2+k]=-1/np.sqrt(2)
    Hblk=np.zeros((4,4)); Hblk[:2,:2]=He; Hblk[2:,2:]=Ho
    Hc=B@Hblk@B.T
    sgn=np.array([1,-1,1,-1]); S=np.zeros((4,4))
    for i in range(4):
        for j in range(4):
            if {i//2,j//2}=={0,1}: S[i,j]=sgn[i] if i//2==1 else sgn[j]
    X=expm(-tau*Hc)*S/eps
    return Hc,X

def to_blocks(Hc,X):
    E,U=eigh(Hc); E=E-E[0]; E[0]=0.0
    return [(1,E,U.T@X@U)]

b,s,r=1.0,1.0,1.0
for name,mk in [('six',six_state),('four',four_state)]:
    print('==',name)
    for P in [10,20,40,80]:
        row=[]
        for eps in [1e-1,1e-2,1e-3,1e-4]:
            o=evaluate(to_blocks(*mk(eps)),b,s,P,r)
            assert not check_chain(o), check_chain(o)
            row.append((o['ratio'],o['bound'],o['Creg'],o['Freg']))
        print('P',P,' '.join('[ratio %.5f bnd %.5f Creg %.4g Freg %.4g]'%t for t in row))
    print('e^-bm ~', np.exp(-b*1.0))
