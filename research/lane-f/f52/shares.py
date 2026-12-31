import math
def spec(M,T,mG,m2,sig=1.0,R=12):
    p=2*math.pi/M
    n0=0;n0rest=0
    for m,g in((mG,1),(m2,5)):
        for a in range(-R,R+1):
            for b in range(-R,R+1):
                for c in range(-R,R+1):
                    n0+=g*math.exp(-T*math.sqrt(m*m+p*p*(a*a+b*b+c*c)))
        n0rest+=g*math.exp(-T*m)
    nf=0
    for k,g in((1,3),(2,3),(3,1)):   # |w|^2=k; momentum transverse (k=1: 2 dims); k=2,3 same count, crude
        E2=k*M*M-2*math.pi/3
        if E2<=0: return None
        for a in range(-R,R+1):
            for b in range(-R,R+1):
                nf+=g*math.exp(-T*math.sqrt(E2+p*p*(a*a+b*b)))
    pair=3*math.exp(-T*2*math.sqrt(M*M-2*math.pi/3))*2
    return n0,n0rest,nf,pair
for mG in(3.4,3.7,4.0):
  for name,M,T in(("z",4.0,2.0),("z",4.2,2.1),("z",4.4,2.2),("h2",3.4,3.4*2/3),("h2",3.43,3.43*2/3)):
    a,r,b,pr=spec(M,T,mG,1.45*mG); a2,_,b2,_=spec(M,2*T,mG,1.45*mG)
    f=b/(1+a+b); f2=b2/(1+a2+b2)
    z0=2*math.log(1+a)-math.log(1+a2); zf=-2*math.log(1-f)+math.log(1-f2)
    print(name,"mG",mG,"M",M,"nu0 %.4f (at rest %.4f, pair at rest %.1e) nuf %.4f | z0 %.4f zf %.4f z %.4f share f %.2f"%(a,r,pr,b,z0,zf,z0+zf,zf/(z0+zf)))
print("--- single-part crossings and slack")
def nu(M,T,mG=3.7): 
    a,_,b,_=spec(M,T,mG,1.45*mG,R=9); return a,b
for shape,k,cap in(("h2",2/3,.0087),("z",.5,.022)):
    for part in(0,1):
        lo,hi=1.5,6
        for _ in range(30):
            m=(lo+hi)/2
            x=nu(m,k*m)[part]
            v=x if shape=="h2" else 2*math.log(1+x)-math.log(1+nu(m,2*k*m)[part])
            lo,hi=(m,hi) if v>cap else (lo,m)
        print(shape,"neutral" if part==0 else "flux","alone crosses at M = %.2f"%lo)
for M in(3.4,3.8,4.2,4.8):
    T=2*M/3
    a,b=nu(M,T)
    lo,hi=.2,1.0
    for _ in range(30):
        m=(lo+hi)/2
        if nu(M,T,3.7*m)[0]>.0087-b: lo=m
        else: hi=m
    print("h2 M",M,"nu0 %.5f nuf %.5f; neutral masses may be scaled down to %.2f of model"%(a,b,lo))
