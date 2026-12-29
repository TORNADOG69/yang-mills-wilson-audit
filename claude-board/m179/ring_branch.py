"""Branch points of the N=oo O(N) finite-ring gap: d beta/d(M^2)=0 with Re M>0. If one lies in |Im beta|<1/4 for every l, (D) fails there for every l."""
import numpy as np
def run(l,seeds):
    p=4*np.sin(np.pi*np.arange(l)/l)**2
    f=lambda M:np.mean((p+M*M)**-.5*(p+M*M+4)**-.5)
    def g(w): a=p+w; return np.sum((a+2)*(a**-.5*(a+4)**-.5)**3)   # ~ d beta/dM^2
    out=set()
    for G in seeds:
        w=(G/l)**2; ok=False
        for _ in range(200):
            h=1e-5*abs(w); s=g(w)/((g(w+h)-g(w-h))/(2*h)); s*=min(1,.1*abs(w)/abs(s)); w-=s
            if abs(s)<1e-11*abs(w): ok=True;break
        M=np.sqrt(w); 
        if ok and M.real*l>1e-3 and abs(M*l)<60 and M.imag>0: b=f(M); out.add((round(M.real*l,3),round(M.imag*l,3),round(b.real,4),round(abs(b.imag),4)))
    return sorted(out,key=lambda t:t[1])
S=[a+1j*b for a in (.5,1,2,3,4) for b in np.arange(1,46,1.)]
for l in (32,128,512,2048):
    r=run(l,S); print("l",l,"n",len(r)); [print("   G=%.3f+%.3fi  Re beta=%.4f |Im beta|=%.4f  arg z/(pi/2)=%.3f"%(t+(t[3]*4,))) for t in r[:8]]
