from scipy.integrate import quad
from math import sin, pi, exp, sqrt, log
from scipy.special import ive

k=6
for beta in (256,1024,4096,16384):
    # Rescaled angle y = sqrt(k beta)*theta; stable cosine deficit.
    t=k*beta
    def kernel(y):
        return sin(y/sqrt(t))**2 * exp(-2*t*sin(y/(2*sqrt(t)))**2)
    norm=quad(kernel,0,18,epsabs=1e-18)[0]
    for alpha in (.5,.25):
        s=1.0*beta**(-alpha)
        lo=s*sqrt(t)
        # Evaluate the annulus with its maximum exponential factored out.
        shift=2*t*sin(s/2)**2
        ann=quad(lambda y: sin(y/sqrt(t))**2 *
                 exp(shift-2*t*sin(y/(2*sqrt(t)))**2),lo,2*lo,epsabs=1e-16)[0]
        logp=log(ann/norm)-shift
        d=5*2*sin(s/2)**2 # five fixed equal staples, sixth rotated by s.
        a=sqrt(k*k-2*d)
        r=-beta*(k-a)**2/(2*k)+log(ive(1,beta*a)/ive(1,beta*k)*k/a)
        check_scale = beta if alpha==.5 else sqrt(beta)
        print(beta, alpha, 'annulus logp',round(logp,5),'signed r',round(r,8),
              'scaled',round(beta*r if alpha==.5 else logp/check_scale,6))
