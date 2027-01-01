# N=infinity map on the square lattice: beta=(1/2pi)(p K(k)+i q K'(k)), k=w/4=1+m^2/4, p,q odd; branch points d beta/dk=0
import numpy as np
NIT=14
def agm(a,b):
    for _ in range(NIT):
        a1=(a+b)/2; b1=np.sqrt(a*b); b1=np.where(abs(a1-b1)>abs(a1+b1),-b1,b1); a,b=a1,b1
    return a
def K(k): return np.pi/2/agm(np.ones_like(k),np.sqrt(1-k*k))
def d(f,k,h=1e-4): return (f(k+h)-f(k-h)+ -1j*0)/(2*h)
Kp=lambda k:K(np.sqrt(1-k*k))
def dK(k,h=3e-3): # 6th order central difference in the complex plane
    return (45*(K(k+h)-K(k-h))-9*(K(k+2*h)-K(k-2*h))+(K(k+3*h)-K(k-3*h)))/(60*h)
def dKp(k,h=3e-3): return (45*(Kp(k+h)-Kp(k-h))-9*(Kp(k+2*h)-Kp(k-2*h))+(Kp(k+3*h)-Kp(k-3*h)))/(60*h)
ys=np.linspace(1e-4,1-1e-9,100001); cx=np.real(K(ys+0j))/(2*np.pi); cy=np.real(Kp(ys+0j))/(2*np.pi)
def outside(b): # right of / above the image of the cut
    return b.imag>.25 and b.real>np.interp(-b.imag,-cy,cx)
if __name__=='__main__':
    a,b=np.meshgrid(np.linspace(.03,2.5,22),np.linspace(-2.5,2.5,44)); k0=(a+1j*(b+.007)).ravel(); res={}
    for p in range(-5,7,2):
        for q in range(1,7,2):
            F=lambda k:p*dK(k)+1j*q*dKp(k); k=k0.copy()
            with np.errstate(all='ignore'):
                for _ in range(25):
                    f=F(k); df=(F(k+1e-3)-F(k-1e-3))/2e-3; s=f/df; s=np.where(abs(s)>.2,.2*s/abs(s),s); k=k-s
                ok=(abs(F(k))<1e-7)&(k.real>.02)&(abs(k-1)>.02)&(abs(k)<50)&(abs(k.imag)>.012)
            for kk in k[ok]:
                be=(p*K(np.array(kk))+1j*q*Kp(np.array(kk)))/(2*np.pi); be=complex(abs(be.real),abs(be.imag))
                res.setdefault((round(be.real,4),round(be.imag,4)),(p,q,np.round(kk,4)))
    L=sorted(res,key=lambda z:np.hypot(*z))
    print('branch points found',len(L),' inside the image of the cut plane:',sum(not outside(complex(*z)) for z in L))
    for z in L[:14]: print(z,res[z],'outside' if outside(complex(*z)) else 'INSIDE')
    g=min(L,key=lambda z:z[1]); print('smallest Im:',g,res[g]);
