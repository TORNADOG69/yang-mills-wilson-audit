"""where a real-beta certificate in absolute values of the normalised character coefficients u_j covers complex beta.
u_n = I_{n+1}(beta)/I_1(beta), n=2j (coefficient of d_j chi_j). Region R(b0)={beta: |u_n(beta)|<=u_n(b0) for all n>=1}."""
import numpy as np
from scipy.special import iv
def u(b,n): return iv(n+1,b)/iv(1,b)
def inside(b,b0,N=12): return all(abs(u(b,n))<=u(b0,n)*(1+1e-13) for n in range(1,N+1))
print("b0 : u1(b0); sup |beta| disc inside R; largest Re beta with the segment |Im beta|<=.5836 inside; same for .292")
for b0 in (.62,.70,.80,.84,1.0,1.2):
    rad=min(next(r for r in np.arange(.01,3,.002) if not inside(r*np.exp(1j*a),b0)) for a in np.linspace(0,np.pi/2,31))
    out=[]
    for Y in (.5836,.2918):
        ok=[x for x in np.arange(0,b0,.002) if all(inside(x+1j*y,b0) for y in np.linspace(0,Y,16))]; out.append(max(ok) if ok else None)
    print("%.2f %.4f  %.3f  %s"%(b0,u(b0,1),rad,["%.3f"%o if o is not None else None for o in out]), " binding n at corner:",[int(np.argmax([abs(u(out[0]+.004+.5836j,n))/u(b0,n) for n in range(1,9)])+1) if out[0] else None])
# fixed block, bounded Im beta: |E_x exp(-i eta (S-Smin))| for one plaquette and for the l=1 box would be 1-O(eta/x)
print("one-plaquette ratio |Z(x+.584i)e^{..}|/Z(x):",["%.4f"%abs(2*iv(1,x+.584j)/(x+.584j)*np.exp(-.584j)/(2*iv(1,x)/x)) for x in (1,2,4,8,16)])
