"""Random batch: identity Σ±∂⁴W_c(0) = Ccl/Z_P, per-term Cauchy, cluster bound, error bound; also vacuum-zeta W variant."""
import numpy as np, sys
sys.path.insert(0, '/home/claude/lc/x51/solver')
from x51core import *
rng = np.random.default_rng(2026)
mins = dict(term=np.inf, cluster=np.inf, err=np.inf, errX50=np.inf, vac_term=np.inf); maxid=0; maxidv=0
fails=0; N=0
for t in range(160):
    n = int(rng.integers(3, 8)); m = float(rng.uniform(0.3, 2.0))
    E = np.concatenate([[0.0], np.sort(m + rng.exponential(1.0, n-1))])
    U = np.linalg.qr(rng.normal(size=(n, n)) + 1j*rng.normal(size=(n, n)))[0]
    Xb = rng.normal(size=(n, n)) + 1j*rng.normal(size=(n, n)); X0 = (Xb+Xb.conj().T)/2*float(rng.choice([0.3,1,3]))
    fam = str(rng.choice(['thin','exp','wick'])); tau = 0.0 if fam=='thin' else float(rng.uniform(0.1,1))
    M = Model(E, U, X0, tau, fam)
    b = float(rng.uniform(0.3,1.5)); s = float(rng.uniform(0.2,2)); ra = float(rng.uniform(0.2,1.5))
    d = b+tau; P = 2*(s+b+2*d) + 2*ra + float(rng.uniform(0.5, 8))
    ch = chain(M, b, s, P, ra)
    r0 = zeta_zero_radius(M, P, 'torus', R=40)
    r = 0.5*(r0 if np.isfinite(r0) else 10.0)
    for which in ['torus','vac']:
        if which=='vac':
            r0v = zeta_zero_radius(M, P, 'vac', R=40); r = 0.5*min(r0, r0v if np.isfinite(r0v) else 10.0)
        res = Wgrid(M, b, s, P, ra, r, Ng=12, which=which)
        Wm = max(np.abs(W).max() for _,W,_ in res); K = np.log(Wm)/4
        coeffs = np.array([c for _,_,c in res]); sg = np.array([g for g,_,_ in res])
        if which=='torus':
            idr = abs((sg*coeffs).sum() - ch['Ccl']/ch['ZP'])/abs(ch['Ccl']/ch['ZP']); maxid=max(maxid,idr)
            mins['term']=min(mins['term'], np.exp(4*K)/r**4/np.abs(coeffs).max())
            mins['cluster']=min(mins['cluster'], 16*np.exp(4*K)/r**4/abs(ch['Ccl']/ch['ZP']))
            eb = 8*np.exp(2*K)*np.sqrt(ch['nu'])/(r*r*ch['Vs'])
            mins['errX50']=min(mins['errX50'], eb/ch['err_x50']); mins['err']=min(mins['err'], eb/max(ch['err_actual'],1e-300))
            if eb < ch['err_actual']: fails+=1
        else:
            # vacuum-zeta W: centring constant is vacuum mean; signed sum must still equal Ccl/ZP (D blind to constants)
            idv = abs((sg*coeffs).sum() - ch['Ccl']/ch['ZP'])/abs(ch['Ccl']/ch['ZP']); maxidv=max(maxidv,idv)
            mins['vac_term']=min(mins['vac_term'], np.exp(4*K)/r**4/np.abs(coeffs).max())
    N+=1
print("models",N,"max identity resid (torus zeta)",maxid,"(vacuum zeta)",maxidv,"error-bound violations",fails)
print("min slack:",mins)
