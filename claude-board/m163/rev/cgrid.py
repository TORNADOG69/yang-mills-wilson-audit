import json,sys
from mpmath import mp,mpf
mp.dps=60
worst=None;tot=0;fails=0;gfail=0
for l in open(sys.argv[1]):
    x=json.loads(l)
    if 'guardcheck' in x:
        if not x['pass']: gfail+=1
        continue
    Q=int(x['Q']);n,a,b=x['n'],x['a'],x['b'];h=mpf(int(x['hi']))/Q;p=mpf(a)/n;q=mpf(b)/n
    r=((p-1)-h**p)/((q-1)*(1+h**p)**2*h**(q-p)); tot+=1; fails+= r<=1
    worst=r if worst is None or r<worst else worst
print(tot,"uses; (C) fails",fails,"; guard-fail",gfail,"; min ratio",mp.nstr(worst,6) if worst else None)
