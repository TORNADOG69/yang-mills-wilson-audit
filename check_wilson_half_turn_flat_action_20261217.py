from collections import Counter
from itertools import product
from math import cos,pi,isclose
cases=checks=0
for M,m in product(range(3,10),[1,2,3,7,11]):
    cnt=Counter()
    for x,y,z in product(range(M),repeat=3):
        for t in range(m):
            strip=[(t,0,(x+i)%M,y,z) for i in range(M)]
            strip += [(t,1,x,(y+i)%M,z) for i in range(M)]
            assert len(set(strip))==2*M
            cnt.update(strip)
            checks+=1
    assert len(cnt)==2*m*M**3 and set(cnt.values())=={M}
    lower=2*M**3*m*(1-cos(pi/(2*M*m)))
    upper=M**3*m*(1-cos(pi/(M*m)))
    assert lower+1e-12>=M/m and lower<=upper
    assert isclose(m*upper/(M*pi*pi/2),1,rel_tol=0.1)
    cases+=1
print(f'PASS: {cases} translated-sheet multiplicities, {checks} fixed-root step strips')
