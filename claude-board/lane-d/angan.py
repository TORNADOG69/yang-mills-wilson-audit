import numpy as np, sys
def acf(x,K):
    x=x-x.mean(); v=np.mean(x*x); return np.array([np.mean(x[:len(x)-k]*x[k:])/v for k in range(K)])
for fn in sys.argv[1:]:
    d=np.loadtxt(fn); P,O,Ek=d[:,0],d[:,1],d[:,2]
    rp,ro=acf(P,201) if P.var()>0 else np.ones(201),acf(O,201)
    half=lambda r: next((k for k in range(len(r)) if r[k]<0.5), '>200')
    re=acf(Ek,801); tau=1+2*np.sum(re[1:][re[1:]>0.05]) 
    print(f"   energy mode sin*sin: acf(1,10,100,400)={re[1]:.3f},{re[10]:.3f},{re[100]:.3f},{re[400]:.3f} half@{half(re)}")
    print(f"{fn}: plaq var={P.var():.2e} acf(1,10,100)={rp[1]:.3f},{rp[10]:.3f},{rp[100]:.3f} half@{half(rp)} | shear acf(1,10,100)={ro[1]:.3f},{ro[10]:.3f},{ro[100]:.3f} half@{half(ro)}")
