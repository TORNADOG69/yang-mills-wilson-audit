import mpmath as mp
mp.mp.dps=30
def F(u): return -mp.log(1-(mp.e**u-1)**2/2)
def chain(x):
    a1=F(x); a2=F(2*x+a1); return a1,a2,a2,2*a1+a2,2*x+a1
# largest e with D2(e) < e (contraction), all F-args in domain
def ok(e):
    a1,a2,D,H,arg=chain(mp.mpf(e)); return D<e and arg<mp.log(1+mp.sqrt(2))
lo,hi=mp.mpf('0.001'),mp.mpf('0.4')
for _ in range(80):
    mid=(lo+hi)/2
    if ok(mid): lo=mid
    else: hi=mid
print("2D: sup e with D2(e)<e:",mp.nstr(lo,8))
for e in ['0.05','0.1','0.2','0.25','0.3']:
    a1,a2,D,H,arg=chain(mp.mpf(e)); e=mp.mpf(e)
    c=D/e**2; cH=H/e**2
    print("e",e,"D2(e)",mp.nstr(D,6),"c=D/e^2",mp.nstr(c,6),"q=c e",mp.nstr(c*e,6),"cH",mp.nstr(cH,6),"2cH/c^2",mp.nstr(2*cH/c**2,4),"F-arg",mp.nstr(arg,4))
