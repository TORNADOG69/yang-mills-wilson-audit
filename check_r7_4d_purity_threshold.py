from fractions import Fraction as Q
def F(u):
    v=u+u*u/(2*(1-u/3)); w=v*v/2
    assert 0<=w<1
    return w/(1-w)
def check(e,bounds,Cz,Ch):
    a=[]
    for i,k in enumerate(bounds):
        u=2**i*e+sum((2**(i-j-1)*a[j] for j in range(i)),Q(0))
        v=Q(k,10**6); assert F(u)<=v,(i,u,F(u),v);a.append(v)
    H=sum((2**(3-i)*a[i] for i in range(4)),Q(0))
    assert a[-1]<=Cz*e**2 and H<=Ch*e**2 and Cz*e<1
    print(e, a[-1], H, 'PASS')
check(Q(14,1000),[100,407,1700,7475],Q(68),Q(68))
check(Q(22,1000),[248,1025,4405,20695],Q(43),Q(74))
check(Q(23,1000),[271,1123,4845,22970],Q(869,20),Q(75))
assert Q(2)*74/43**2<1
assert Q(2)*75/Q(869,20)**2<1
print('PASS conditional 4D purity thresholds; no actual crossover seed asserted')
