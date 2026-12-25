from mpmath import mp, mpf, log, findroot, sqrt
mp.dps=40
def g(r,nu): return r*log(1+nu)-log(1+nu**r)
def env(r,s,u):
    assert u < (r-1)*log(2)
    lo,hi=mpf(0),mpf(1)
    for _ in range(200):
        mid=(lo+hi)/2
        if g(r,mid)<u: lo=mid
        else: hi=mid
    nu=hi
    return s*log(1+nu**r)-log(1+nu**(r*s))
h2=mpf('0.004402071017')
# step (2,3,4) with cancellation
n,m,k=2,3,4; r=mpf(m)/n; s=mpf(k)/m
a=[None]*4; u1=log(1+h2)*mpf(k)/n  # (k/n)log(1+h2) >= 2log(1+h2)-log(1+h4)
us=[None,u1]
a[1]=env(r,s,u1)
for i in (2,3):
    ui=s**(i-1)*u1+sum(s**(i-1-j)*a[j] for j in range(1,i)); us.append(ui); a[i]=env(r,s,ui)
z34=a[3]; print('z(3,4)',z34, 'us',[mp.nstr(x,8) for x in us[1:]])
# step (3,4,8)
n,m,k=3,4,8; r=mpf(m)/n; s=mpf(k)/m
a=[None]*4
for i in range(4):
    ui=s**i*z34+sum(s**(i-1-j)*a[j] for j in range(i)); a[i]=env(r,s,ui); print(i,mp.nstr(ui,10),mp.nstr(a[i],10))
print('z(4,8)',a[3],'q',43.04*a[3],'gap',log(1/(43.04*a[3]))/4)

def run(h2):
    n,m,k=2,3,4; r=mpf(m)/n; s=mpf(k)/m
    a=[None]*4; u1=log(1+h2)*mpf(k)/n; a[1]=env(r,s,u1)
    for i in (2,3):
        ui=s**(i-1)*u1+sum(s**(i-1-j)*a[j] for j in range(1,i)); a[i]=env(r,s,ui)
    z=a[3]; n,m,k=3,4,8; r=mpf(m)/n; s=mpf(k)/m; a=[None]*4
    for i in range(4):
        ui=s**i*z+sum(s**(i-1-j)*a[j] for j in range(i)); a[i]=env(r,s,ui)
    return a[3]
lo,hi=mpf('0.0044'),mpf('0.009')
for _ in range(40):
    mid=(lo+hi)/2
    try: ok=run(mid)<mpf('0.0232')
    except AssertionError: ok=False
    if ok: lo=mid
    else: hi=mid
print('max h2 for short chain', lo)
pin=mpf('0.00280159180454')/mpf('170.453791368118'); E3=mpf('0.000180034334')
for H in (lo, mpf('0.009')):
    Dmax=((sqrt(H)-sqrt(E3))**2)/pin; print(H,'Dmax',Dmax,'z3(1,3^3) max',Dmax/mpf('132.426868245'))
