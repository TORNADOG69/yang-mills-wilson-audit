# M164: (1) exact 2D torus plaquette mean (character expansion) vs the bound 2r/Z2; (2) Monte Carlo cross-check on a 3x3 torus at beta=1.
import math, random
from mpmath import besseli, mpf, mp
mp.dps=30
beta=1
def r(n): return besseli(n+1,beta)/besseli(1,beta)       # r_n = I_{n+1}/I_1, spin n/2, dim n+1
def Z2(A): return sum(r(n)**A for n in range(0,60))
def plaq_mean(A):  # area-1 contractible loop: Z^-1 sum_{|n-m|=1} (d_m/d_n) r_n^(A-1) r_m
    s=mpf(0)
    for n in range(0,60):
        for m in (n-1,n+1):
            if m<0: continue
            s+= mpf(m+1)/(n+1) * r(n)**(A-1) * r(m)
    return s/Z2(A)
for A in (4,6,9,12,16):
    print(f"area {A}: Z2={mp.nstr(Z2(A),12)}  <chi_1/2(U_p)>={mp.nstr(plaq_mean(A),12)}  2r/Z2={mp.nstr(2*r(1)/Z2(A),12)}")
# Monte Carlo, 3x3 periodic 2D torus, S = beta sum (1 - tr U_p/2), heat bath via rejection
def qm(x,y): return (x[0]*y[0]-x[1]*y[1]-x[2]*y[2]-x[3]*y[3], x[0]*y[1]+x[1]*y[0]+x[2]*y[3]-x[3]*y[2], x[0]*y[2]-x[1]*y[3]+x[2]*y[0]+x[3]*y[1], x[0]*y[3]+x[1]*y[2]-x[2]*y[1]+x[3]*y[0])
def qc(x): return (x[0],-x[1],-x[2],-x[3])
def haar():
    v=[random.gauss(0,1) for _ in range(4)]; n=math.sqrt(sum(t*t for t in v)); return tuple(t/n for t in v)
import sys; random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 1); L=3
U={(x,y,mu):haar() for x in range(L) for y in range(L) for mu in (0,1)}
def lk(x,y,mu): return U[(x%L,y%L,mu)]
def plaq(x,y): return qm(qm(lk(x,y,0),lk(x+1,y,1)),qm(qc(lk(x,y+1,0)),qc(lk(x,y,1))))
def staple(x,y,mu):
    if mu==0:
        a=qm(qm(lk(x+1,y,1),qc(lk(x,y+1,0))),qc(lk(x,y,1)))
        b=qm(qm(qc(lk(x+1,y-1,1)),qc(lk(x,y-1,0))),lk(x,y-1,1))
    else:
        a=qm(qm(qc(lk(x-1,y+1,0)),qc(lk(x-1,y,1))),lk(x-1,y,0))
        b=qm(qm(lk(x,y+1,0),qc(lk(x+1,y,1))),qc(lk(x,y,0)))
    return tuple(a[i]+b[i] for i in range(4))
def update(x,y,mu):
    W=staple(x,y,mu); k=math.sqrt(sum(t*t for t in W)); Wh=tuple(t/k for t in W)
    while True:
        h=haar()
        if random.random()<math.exp(beta*k*(h[0]-1)): break
    U[(x,y,mu)]=qm(h,qc(Wh))
acc=0.0; cnt=0
for it in range(40000):
    for x in range(L):
        for y in range(L):
            for mu in (0,1): update(x,y,mu)
    if it>=500:
        acc+=sum(2*plaq(x,y)[0] for x in range(L) for y in range(L))/9; cnt+=1
print("MC 3x3 beta=1 <chi_1/2(U_p)> =",round(acc/cnt,5),"(exact above for area 9)")
