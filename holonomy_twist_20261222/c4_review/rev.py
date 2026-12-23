import numpy as np
from scipy.special import iv
# (A) f0 >= w0 e^{-u D0} counterexample: sector-0 with many uncoupled low states
P=8; E=np.array([0.0,0.2,0.2,0.2,0.2,0.2]); n=len(E)
O=np.zeros((n,n)); O[0,1]=O[1,0]=1.0
Z0=np.exp(-P*E).sum()
def f0(u):
    c=lambda v: sum(np.exp(-(P-v)*E[i]-v*E[j])*O[i,j]**2 for i in range(n) for j in range(n))
    return (c(u-1)+c(u+1)-2*c(u))/Z0
w0=(2*np.cosh(E[1]-E[0])-2)*O[0,1]**2
for u in range(1,P//2+1): print("u",u,"f0",f0(u),"w0 e^-uD0",w0*np.exp(-u*0.2), "ok" if f0(u)>=w0*np.exp(-u*.2) else "FAIL")
# (B) S unweighted diverges: single SU(2) link, class functions chi_j, kinetic K eigenvalues c_j = I_{2j+1}(beta)/I_1(beta)
beta=2.4
js=np.arange(0,40)/2
c=np.array([iv(2*j+1,beta)/iv(1,beta) for j in js]); Ej=-np.log(c)
S=np.cumsum([2*(2*np.cosh(Ej[i+1]-Ej[i])-2) for i in range(len(js)-1)])
print("partial sums of S (O=chi_1/2 mult, |O_{j,j+1/2}|=1):", S[[2,5,10,20,30,38]])
print("omega_{j,j+1/2}:", np.diff(Ej)[[0,5,10,20,30]])
# weighted version finite: sum e^{-t1(a_n+a_m)}(2cosh-2)
for t1 in [1,2]:
    a=Ej-Ej[0]; Sw=sum(np.exp(-t1*(a[i]+a[i+1]))*2*(2*np.cosh(a[i+1]-a[i])-2) for i in range(len(js)-1)); print("weighted t1",t1,Sw)
# (C) NG checks
def e0(x): return np.sqrt(np.clip(x*x-2*np.pi/3,0,None))
def e1(x): return np.sqrt(x*x+8*np.pi-2*np.pi/3)
for b,L,aE,s in [(2.3,6,.60,.369),(2.3,8,.92,.369),(2.3,10,1.2,.369),(2.5,6,.14,.188),(2.5,8,.15,.188),(2.5,10,.21,.188),(2.5,10,.21,.1836)]:
    x=L*s; print(b,L,"x",round(x,3),"NG aE",round(s*e0(x),3),"lat aE",aE)
xs=np.linspace(1.5,8,6501)
ng=3*np.exp(-xs*e0(xs))*np.exp(xs/2*np.clip(3.7-(e1(xs)-e0(xs)),0,None)); wc=3*np.exp(-xs*e0(xs))*np.exp(xs/2*3.7)
print("monotone NG after 1.6:",np.all(np.diff(ng[xs>1.6])<0),"worst monotone:",np.all(np.diff(wc[xs>1.6])<0))
# thresholds with Delta0 = min(3.7, 2 e0) (ditorelon in e=0)
D0=np.minimum(3.7,2*e0(xs)); wc2=3*np.exp(-xs*e0(xs))*np.exp(xs/2*D0)
for thr in [.1,.01]: print(thr,"worst w/ ditorelon D0:",xs[np.argmax(wc2<thr)])
print("x where 2e0=3.7:",xs[np.argmax(2*e0(xs)>3.7)])
# with +b (b_phys sqrt(sigma)=0.5) midpoint factor (P/2+b)
for bb in [0.25,0.5]:
    wc3=3*np.exp(-xs*e0(xs))*np.exp((xs/2+bb)*3.7); print("worst with +b",bb,[xs[np.argmax(wc3<t)] for t in (.1,.01)])
# single-twist r torus vs W, x=2.14
x=8*.268; print("x",x,"W",3*np.exp(-x*e0(x)),"r_k~",np.exp(-x*e0(x)))
# sum_k DeltaF_k vs 8W, toy
import itertools
E3=list(itertools.product((0,1),repeat=3)); w=np.exp(-3*e0(3.0))
Ze={e:(1 if e==(0,0,0) else (w if sum(e)==1 else w**np.sqrt(sum(e)))) for e in E3}; Z=sum(Ze.values())
sgn=lambda e,k:(-1)**sum(a*b for a,b in zip(e,k))
dF=sum(-np.log(sum(sgn(e,k)*Ze[e] for e in E3)/Z) for k in E3 if k!=(0,0,0)); W=sum(v for e,v in Ze.items() if e!=(0,0,0))
print("x=3: sum_k dF_k",dF,"8W",8*W,"3e^{-x^2}",3*np.exp(-9))
# momentum-state undercount of Z_e/Z_0 at x=3 (transverse momenta, units sqrt sigma)
x=3.0; E0=e0(x); tot=sum(np.exp(-x*(np.sqrt(E0**2+(2*np.pi/x)**2*(n1*n1+n2*n2))-E0)) for n1 in range(-4,5) for n2 in range(-4,5))
print("transverse-momentum multiplicity factor at x=3:",tot)
