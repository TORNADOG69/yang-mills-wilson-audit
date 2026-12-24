import numpy as np
exec(open('claude-board/mk_flow.py').read().split("for g in ['su2','u1']")[0])
def nsteps(beta,thr=0.05,maxs=400):
    rho=np.exp(beta*(np.cos(th)-1))
    for s in range(maxs):
        c=su2_coeffs(rho)
        if c[1]<thr: return s, c[1]
        r1=np.maximum(rho,0)**4; r1/=r1.max(); c1=su2_coeffs(r1); c2=np.sign(c1)*np.abs(c1)**4; c2[0]=1
        rho=su2_rho(c2); rho=np.maximum(rho,1e-300); rho/=rho.max()
    return None,None
res=[]
for beta in [2,4,8,12,16,20,24,28,32]:
    n,c=nsteps(beta); res.append((beta,n)); print(beta,n,c,flush=True)
b=np.array([r[0] for r in res if r[1]]); n=np.array([r[1] for r in res if r[1]])
A=np.vstack([b,np.log(b),np.ones_like(b)]).T; coef=np.linalg.lstsq(A,n,rcond=None)[0]
print("fit n = a*beta + p*log beta + c:",coef, " c_MK=a*ln2=",coef[0]*np.log(2), "power p*ln2 =",coef[1]*np.log(2))
A2=np.vstack([b,np.ones_like(b)]).T; c2=np.linalg.lstsq(A2[3:],n[3:],rcond=None)[0]; print("linear fit beta>=12: slope",c2[0],"c_MK",c2[0]*np.log(2))
