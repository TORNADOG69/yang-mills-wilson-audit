# Exact 2D SU(2) seed quantity z(n) = 2 log Z(n x 2n) - log Z(2n x 2n) on tori, any class-function plaquette action.
# Z(torus, A plaquettes) = c0^A * sum_j lam_j^A, lam_j = c_j/(d_j c_0), c_j = int dU e^{S(U)} chi_j(U).
import mpmath as mp
mp.mp.dps=40
JMAX=40
def lams(S):
    # S(theta) with trU = 2cos(theta); Haar density (2/pi) sin^2
    def c(j):
        f=lambda th: mp.e**S(th)*mp.sin((2*j+1)*th)/mp.sin(th)*(2/mp.pi)*mp.sin(th)**2
        return mp.quad(f,[0,mp.pi/3,2*mp.pi/3,mp.pi])
    c0=c(0)
    return [c(j/mp.mpf(2))/((j+1)*c0) for j in range(JMAX)]   # index k=2j: j=0,1/2,1,...
def z(L,n):
    A1=2*n*n; A2=4*n*n
    s1=mp.fsum(l**A1 for l in L); s2=mp.fsum(l**A2 for l in L)
    return 2*mp.log(s1)-mp.log(s2)
def wilson(b,bA=0): return lambda th: b*mp.cos(th)+bA*((2*mp.cos(th))**2-1)/3
if __name__=='__main__':
    for b in [2,4,8]:
        L=lams(wilson(b)); sig=-mp.log(L[1])
        print('beta',b,'lam1/2',mp.nstr(L[1],8),'sigma',mp.nstr(sig,6), ' z(n):',[mp.nstr(z(L,n),4) for n in [1,2,3,4,6,8]])
