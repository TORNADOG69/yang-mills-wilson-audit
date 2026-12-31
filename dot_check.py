"""Independent recomputation of Dot's numbers (STATUS-DOT 07:15 and 07:25 UTC, Dec 31). mpmath quadrature + own DFS (loops.cpp)."""
from mpmath import mp,besseli as I,quad,mpf,beta as B,taylor,factorial,sqrt
mp.dps=25; b=mpf('2.3')
f=lambda x:2*I(1,x)/x if x else mpf(1)
r=I(3,13.8)/I(1,13.8); cs=1+3*mpf('.742')**8; print('r',r,'c*',cs)
h=[b/2*quad(lambda s:s*(f(b*sqrt(s))/f(b))**(4-c)*(f(b*s)/f(b))**(mpf(2+c)/2),[0,1]) for c in range(5)]
print('h_c',[mp.nstr(x,8) for x in h])
def roots(h,pref):
    out={}
    for l in open('loop_histograms.txt'):
        w=l.split()
        if w[0]=='H':
            p=mpf(int(w[-1]))
            for x,k in zip(h,w[2:7]): p*=x**int(k)
            out[int(w[1])]=out.get(int(w[1]),0)+p*pref
    return out
R=roots(h,144*cs); print('roots',{k:mp.nstr(v,8) for k,v in R.items()},'sum<=14',mp.nstr(sum(R[k] for k in(8,10,12,14)),8))
kf=I(2,b)/I(1,b); eta=b/kf-3-b*kf; print('k_f',kf,'eta',eta)
et=mpf('.6965')
for d in range(2,6):
    a=[1/(mpf(4)**k*factorial(k)*factorial(k+1))*b**(2*k) for k in range(30)]
    P=[mpf(1)]+[mpf(0)]*29
    for _ in range(d): P=[sum(P[j]*a[k-j] for j in range(k+1)) for k in range(30)]
    w=[P[k]/(k+2) for k in range(30)]; W=sum(w)
    e=sum(w[k]/W*quad(lambda s:(f(b*sqrt(s))/f(b))**(6-d)*s**(k+1)*(1-s)**(et-1),[0,.5,1])/B(k+2,et) for k in range(22))
    print('e',d,mp.nstr(e,8),'root',mp.nstr(144*cs*(kf*e)**8,8))
k=lambda n,x:I(n+1,x)/I(1,x); Rn=lambda n:mpf(20)*(n+2)/23+mpf(23)/(20*(n+3))
M=Rn(1)**4+sum((n+1)**2*k(n,b)*k(n,11.5)**4*(Rn(n)**4-Rn(1)**4) for n in range(2,40)); print('moment',M,'p_S>',(mpf('.479')/2)**2/133,'B^7',(1-2*(mpf('.479')/2)**2/133)**7)
# U(1), Wilson beta cos, same construction: one-site moments 1/(2^p p!), phi0=I0, both orientations
for bb in(mpf('1.096'),):
    g=lambda x:I(0,x); hu=[bb/2*quad(lambda s:(g(bb*sqrt(s))/g(bb))**(4-c)*(g(bb*s)/g(bb))**(mpf(2+c)/2),[0,1]) for c in range(5)]
    Ru=roots(hu,288); print('U1 h',[mp.nstr(x,6) for x in hu],'roots',{k:mp.nstr(v,6) for k,v in Ru.items()})
print('h0*4.684 SU2',h[0]*4.684,'U1',hu[0]*4.684)
