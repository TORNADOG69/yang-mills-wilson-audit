import math
from scipy.integrate import quad
from scipy.special import ive

def weight(theta,beta):
    return math.exp(-2*beta*math.sin(theta/2)**2)*math.sin(theta)**2

for beta in (1,4,32):
    z=quad(lambda t:weight(t,beta),0,math.pi)[0]
    for n in range(9):
        direct=quad(lambda t: weight(t,beta)*math.sin((n+1)*t)/math.sin(t),
                    0,math.pi,epsabs=1e-14)[0]/(z*(n+1))
        ratio=ive(n+1,beta)/ive(1,beta)
        assert abs(direct-ratio)<1e-10
for n in (1,2,3,4):
    continuum=math.exp(-n*(n+2)/2)
    errors=[]
    for N in (8,16,32,64):
        beta=N*N
        actual=(ive(n+1,beta)/ive(1,beta))**(N*N)
        assert actual<=3**(-(n//2))
        errors.append(abs(actual-continuum))
    assert errors[-1] < errors[0]/40
    print(n, 'continuum', f'{continuum:.9g}', 'errors', [f'{e:.3g}' for e in errors])
