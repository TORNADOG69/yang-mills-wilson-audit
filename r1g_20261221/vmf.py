# conditional single-link variance on S^3 for density exp(kappa <u,a_hat>)
import mpmath as mp
mp.mp.dps=40
def A(k): return mp.besseli(2,k)/mp.besseli(1,k)
def Vpar(k): a=A(k); return 1-a*a-3*a/k
def Vperp(k): return A(k)/k
prev=None; ok=True; rows=[]
ks=[mp.mpf(10)**(e/20.) for e in range(-120,101)]
for k in ks:
    v=min(Vpar(k),Vperp(k)); 
    if prev is not None and v>prev: ok=False
    prev=v; rows.append((k,Vpar(k),Vperp(k),k*k*Vpar(k)))
print("Vmin monotone decreasing on grid 1e-6..1e5:",ok)
print("Vpar<=Vperp everywhere on grid:",all(r[1]<=r[2] for r in rows))
print("min over grid of k^2 Vpar for k>=1:",min(r[3] for r in rows if r[0]>=1))
for k in [0.001,1,3,10,30,48,100,192,1000,1e4]:
    k=mp.mpf(k); print(f"k={float(k):9.3f} Vpar={float(Vpar(k)):.5e} Vperp={float(Vperp(k)):.5e} k^2Vpar={float(k*k*Vpar(k)):.5f}")
# I_nu(x) < e^x/sqrt(2 pi x) check for nu=1
print("I1 bound holds on grid:",all(mp.besseli(1,x)*mp.sqrt(2*mp.pi*x)*mp.e**(-x)<1 for x in [mp.mpf(10)**(e/10.) for e in range(-30,51)]))
