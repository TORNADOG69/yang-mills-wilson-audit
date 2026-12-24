# Exact 2D SU(2) Wilson ring (two cylinders of A plaquettes each), center-flux mark J(W1,W2)=K(-W1,W2).
# Q = Z^-1 int J^2 E_br[exp(th*b*d_p)] ; ||h||^2 = R_k = 1 exactly (Omega unitary, commutes with T).
import mpmath as mp, sys
mp.mp.dps=60
def run(A,b,th,M=160,N=None):
    mp.mp.dps=int(40+b*1.2/A+20); b=mp.mpf(b); bp=(1-mp.mpf(th))*b
    if N is None: N=int(12*mp.sqrt(b/A)+40)
    at=[2*mp.besseli(n,b)*mp.e**(-b)/b for n in range(1,N+1)]
    bt=[2*mp.besseli(n,bp)*mp.e**(-bp)/bp for n in range(1,N+1)]
    xs=[k*mp.pi/M for k in range(0,2*M+1)]
    def ser(c,x): return mp.fsum(c[n-1]*mp.cos(n*x) for n in range(1,N+1))
    cK=[a**A for a in at]; cJ=[(-1)**(n-1)*at[n-1]**A for n in range(1,N+1)]; cT=[at[n-1]**(A-1)*bt[n-1] for n in range(1,N+1)]
    fK=[ser(cK,x) for x in xs]; fJ=[ser(cJ,x) for x in xs]; fT=[ser(cT,x) for x in xs]
    # psi_i=(i+1/2)pi/M ; psi1-psi2=(i-j)pi/M, psi1+psi2=(i+j+1)pi/M ; chi_n chi_n = [cos n(p1-p2)-cos n(p1+p2)]/(2 s1 s2)
    num=mp.mpf(0); den=mp.mpf(0); jj=mp.mpf(0)
    for i in range(M):
        for j in range(M):
            d=abs(i-j); s=i+j+1
            K=fK[d]-fK[s]; J=fJ[d]-fJ[s]; T=fT[d]-fT[s]   # common 1/(2 s1 s2) cancels against Haar sin^2 sin^2 weights
            den+=K*K; jj+=J*J; num+=J*J*T/K
    return num/den, jj/den
if __name__=="__main__":
    th=0.5
    for A in [2,4,8]:
        r=th*mp.pi**2/(2*A*(A*(1-th)+th))
        prev=None
        for b in [5,10,20,40,80]:
            Q,h2=run(A,b,th)
            sl= (mp.log(Q)-mp.log(prev[1]))/(b-prev[0]) if prev else None
            print(f"A={A} beta={b} Q={mp.nstr(Q,8)} ||h||^2={mp.nstr(h2,6)} slope={mp.nstr(sl,5) if sl else '-'} predicted rate={mp.nstr(r,5)}",flush=True)
            prev=(b,Q)
