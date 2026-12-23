import numpy as np
exec(open('mk_flow.py').read().split("def flow")[0])
def steps_to(beta,thr=0.05,maxs=60):
    rho=np.exp(beta*np.cos(th))
    for s in range(maxs):
        c=su2_coeffs(rho)
        if c[1]<thr: return s
        r1=rho**4; r1/=r1.max(); c1=su2_coeffs(r1); c2=c1**4; c2[0]=1
        rho=np.maximum(su2_rho(c2),0)
    return None
res=[]
for beta in [1,2,3,4,5,6,7,8]:
    n=steps_to(beta); res.append((beta,n)); print(beta,n,flush=True)
b=np.array([r[0] for r in res if r[1]]); n=np.array([r[1] for r in res if r[1]])
p=np.polyfit(b[b>=3],n[b>=3],1); print("slope steps/beta",p[0]," => xi_MK ~ 2^n: exponent c_MK = slope*ln2 =",p[0]*np.log(2), " vs c0 = 3pi^2/11 =",3*np.pi**2/11)
