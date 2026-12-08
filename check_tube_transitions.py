import numpy as np
from scipy.special import roots_chebyu, eval_chebyu, ive

x, w = roots_chebyu(24)
w *= 2/np.pi
chi = np.array([eval_chebyu(j,x) for j in range(5)])
assert np.allclose((chi*w)@chi.T, np.eye(5), atol=1e-13)
h, j = chi[1:3]
assert abs(w@(h*h*j)-1)<1e-14
assert abs(w@(h*j))<1e-14
assert abs(w@(h*j*h)-1)<1e-14

for b in [.1, .3, .8, 1.2]:
    u = ive(2,b)/ive(1,b)
    v = ive(3,b)/ive(1,b)
    for n in [3,4,8]:
        for ell in range(1,n-1):
            spins=[h]+[j]*ell+[h]*(n-ell-1)
            coeff=np.prod([u**4 if s is h else v**4 for s in spins])/4
            for a,c in zip(spins,spins[1:]):
                coeff *= w@(a*c*(2*u*h if a is not c else 1))
            closed=(u**4)**(n-ell)*(v**4)**ell*(2*u)**2/4
            assert abs(coeff/closed-1)<1e-12
        repeated=(w@(h*h*(1+3*v*j)))**(n-1)
        assert abs(repeated/(1+3*v)**(n-1)-1)<1e-12
    print(f'beta={b}, 3u_adjoint/u_fund²={3*v/u**2:.8f}')
print('Haar selection, mixed-spin propagation, and seam decoration checks passed')
