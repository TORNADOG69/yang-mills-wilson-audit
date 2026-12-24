# Strong-coupling check of main's SS-M: m(rho) >= (1/2) m(M rho), with the leading strong-coupling 0++ mass m = -4 ln c_{1/2}
import numpy as np
exec(open('claude-board/mk_flow.py').read().split("for g in ['su2','u1']")[0])
def M(rho):
    r1=np.maximum(rho,0)**4; r1/=r1.max(); c1=su2_coeffs(r1); c2=np.sign(c1)*np.abs(c1)**4; c2[0]=1
    return su2_rho(c2), c1[1], c2
for beta in [0.1,0.2,0.25,0.3,0.4,0.5,0.7,1.0,1.5]:
    rho=np.exp(beta*np.cos(th)); c=su2_coeffs(rho)
    r2,cp,c2=M(rho)
    m=-4*np.log(c[1]); m2=-4*np.log(c2[1])
    print(f"beta={beta:4}: c={c[1]:.4f} c_adj={c[2]:.2e} | after power c={cp:.4f} (4c={4*c[1]:.4f}) | M rho: c={c2[1]:.2e} c_adj={c2[2]:.1e} | m={m:.2f}  m(M rho)={m2:.2f}  ratio={m2/m:.2f}  SS-M {'holds' if m>=0.5*m2 else 'FAILS'}")
