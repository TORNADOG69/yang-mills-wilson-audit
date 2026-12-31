import math, itertools, numpy as np
def I(n,x): return sum((x/2)**(2*k+n)/math.factorial(k)/math.factorial(k+n) for k in range(80))
b=2.3; q=I(2,b)/I(1,b); p=I(3,4*b)/I(1,4*b); r=I(2,4*b)/I(1,4*b); x=p**12
al=(1+x)/(1-x)**2; c=144*al*q**12/(1-q**24)
print("qkin",q,"p=a",p,"r",r,"c",c,"c^8",c**8,"c ub",.021821,"q_B",(.002674**.125-.021821)**8)
# plaquette moment
lam=lambda m:I(m+1,b)/I(1,b); km=lambda m:I(m+1,3*b)/I(1,3*b)
B=lambda m:3*lam(2)-1 if m==0 else 4*lam(3) if m==1 else (m-1)*lam(m-2)+(m+3)*lam(m+2)
t=[(m+1)*B(m)*km(m)**4 for m in range(1,40)]; print("b0",B(0),"pos",sum(t),[round(v,5) for v in t[:7]])
# adversarial direct test of plaquette moment: worst shift by characters: phi class shift angle
th=np.linspace(0,np.pi,4001); 
def conv(phi):  # density of product of four kappa=6.9 vMF, shifted by angle phi, integrated vs class function F: only chars needed
    return None
best=-9
for phi in np.linspace(0,np.pi,721):
    ch=lambda m:(m+1) if phi<1e-12 else ((m+1)*(-1)**m if abs(phi-np.pi)<1e-12 else math.sin((m+1)*phi)/math.sin(phi))
    num=B(0)+sum(B(m)*km(m)**4*ch(m) for m in range(1,40))
    den=1+sum((m+1)*lam(m)*km(m)**4*ch(m) for m in range(1,40))
    best=max(best,num/den)
print("max E chi^2 at saturated kappa",2+best)
print("hexagon 1+3p^2",1+3*p*p, "vertex factors",q*2**.25,2*q*q*2**.5,5*q**3*2**.75)
# dense union
V=1728; s=0
from math import comb
for h in range(12,35,2):
    for k in range(1,2+(h-12)//4): s+=(6*V/5)**k*5**h*comb(h-1,k-1)*.93**(V-math.ceil(h/3))
print("dense union",s)
# bent aggregate
def cyc(a): a%=12; return min(a,12-a)
D=[(0,0),(1,0),(-1,0),(0,1),(0,-1)]
def run(k,r,a):
    f=lambda d:1 if d==0 else r if d==1 else r*r
    h=lambda d:1 if d==0 else f(d)/a
    w=[1,k,k,k,k]; S1=S2=0; M=[0,0]
    for y in range(12):
        for z in range(12):
            for idx,g in enumerate((f,h)):
                BB=np.array([[w[i]*w[j]*g(cyc(y+D[j][0]-D[i][0])+cyc(z+D[j][1]-D[i][1])) for j in range(5)] for i in range(5)])
                v=g(cyc(y)+cyc(z))**6*np.linalg.norm(BB)**6
                if idx==0:S1+=v
                else:S2+=v
    H=k**12*(S1+3*a**12*S2); tr=144*k**12*(1+4*k*k)**6*(1+3*a**12)
    return S1,S2,H,tr,tr*H**7
print("bent",run(.48,.843,.635)); print("root",run(.48,.843,.635)[4]**.125)
print("run9",144*q**9*(1+3*p**9)*4**.125)
# U(1) comparator with the same one-link cost
lo,hi=.5,3
for _ in range(60):
    m=(lo+hi)/2
    if I(1,m)/I(0,m)<q: lo=m
    else: hi=m
bu=lo; cu=144*2*sum((I(m,bu)/I(0,bu))**12 for m in (1,3,5)); print("U(1) beta with same k",bu,"straight c",cu)
for bz in (bu,bu-.2):
    e=lambda m:math.exp(-8*m*m/(2*bz*12)); print("Coulomb q",2*sum(e(m) for m in (1,3,5,7))/(1+2*sum(e(m) for m in (2,4,6,8))))
# enumeration threshold mu*k=1
lo,hi=.1,2.3
for _ in range(60):
    m=(lo+hi)/2
    if 4.684*I(2,m)/I(1,m)<1: lo=m
    else: hi=m
print("mu*k at 2.3",4.684*q,"beta where mu*k=1",lo)
print("bare energy",-12*math.log(q),"string 12*.137-pi/36",12*.137-math.pi/36)
