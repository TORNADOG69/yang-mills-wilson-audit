import mpmath as mp
mp.mp.dps=60

def bessel(beta, n):
    i0=mp.besseli(1,beta)
    return mp.besseli(n,beta)/i0

def derivative(beta,n):
    return ((mp.besseli(n-1,beta)+mp.besseli(n+1,beta))/(2*mp.besseli(n,beta))
            -(mp.besseli(0,beta)+mp.besseli(2,beta))/(2*mp.besseli(1,beta)))

tested=0
max_ratio=0
for beta in map(mp.mpf,[4,5.2,8,16,24,64,100,250,1000]):
    for n in sorted(set([2,3,4,int(beta)//2,int(beta),int(beta)+1,2*int(beta)])):
        if n<2: continue
        h=derivative(beta,n)
        D=-mp.log(bessel(beta,n))
        assert 0<h<=85*D/beta
        if n<=beta: assert h<=17*(n*n-1)/beta**2
        else: assert h<=(16/mp.log(2))*D/beta
        max_ratio=max(max_ratio,beta*h/D)
        tested+=1
print(f'{tested} samples satisfy the bound; max beta*h/D = {float(max_ratio):.6f}')

# Direct Haar-angle integration of the normalized centered increment.
def integ(f,beta):
    return mp.quad(lambda t: mp.exp(beta*(mp.cos(t)-1))*mp.sin(t)**2*f(t),[0,mp.pi/4,mp.pi/2,mp.pi])
for beta in map(mp.mpf,[4,15,100]):
    Z=integ(lambda t:1,beta)
    q=lambda t:1-mp.cos(t)
    mean=integ(q,beta)/Z
    for n in range(1,4):
        chi=lambda t:mp.sin(n*t)/mp.sin(t)/n
        q_center=integ(lambda t:(q(t)-mean)*chi(t),beta)/Z
        expected=-bessel(beta,n)*derivative(beta,n)
        assert abs(q_center-expected)<mp.mpf('1e-55')
print('9 centered multipliers agree with direct Haar integration')
